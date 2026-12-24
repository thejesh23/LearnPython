"""The capstone: a personal book library with a database, a CLI and a web API.

This project pulls the whole course together. One file holds a small but
real application, the kind you might keep using:

    stage 1  the data model: a Book dataclass stored in SQLite
    stage 2  lending: who has which book, when it is due, a report; logging
    stage 3  a command line with argparse subcommands
    stage 4  a JSON HTTP API, queried with urllib
    stage 5  its own unittest suite

By default it plays a scripted demo against a database in a temporary
folder, starts the API on 127.0.0.1 (a port the OS picks), queries it, and
runs the tests. For real use, the database lives in library.db (or --db):

    python3 projects/library_manager.py add "Dune" "Frank Herbert" --year 1965
    python3 projects/library_manager.py list
    python3 projects/library_manager.py search dune
    python3 projects/library_manager.py lend 1 Sam
    python3 projects/library_manager.py return 1
    python3 projects/library_manager.py report
    python3 projects/library_manager.py serve --port 8000
    python3 projects/library_manager.py --test

Uses:
    09_classes             dataclasses, a class that owns a connection
    11_errors              a custom LibraryError, mapping errors to HTTP codes
    12_modules_io          context managers, temporary folders
    14_testing             unittest: TestCase, setUp, assertRaises
    15_typing              type hints everywhere, Literal, TypedDict
    17_os_and_command_line argparse subcommands, exit codes
    18_data_and_storage    sqlite3, JSON
    19_networking          http.server and urllib
"""


import argparse
import io
import json
import logging
import shlex
import sqlite3
import sys
import tempfile
import threading
import unittest
from collections import Counter
from collections.abc import Callable, Iterator
from contextlib import contextmanager, redirect_stdout
from dataclasses import asdict, dataclass, field, replace
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, TypedDict
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import build_opener, ProxyHandler, Request


log = logging.getLogger("library")

# Subcommands and flags are registered here by later stages.
ENTRY_POINTS: dict[str, Callable[[list[str]], int]] = {}

SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id     INTEGER PRIMARY KEY,
    title  TEXT NOT NULL,
    author TEXT NOT NULL,
    year   INTEGER,
    tags   TEXT NOT NULL DEFAULT ''
);
"""


class LibraryError(Exception):
    """Something the user asked for cannot be done (unknown book, ...)."""


@dataclass
class Book:
    title: str
    author: str
    year: int | None = None
    tags: list[str] = field(default_factory=list)
    id: int | None = None

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "Book":
        tags = row["tags"].split(",") if row["tags"] else []
        return cls(row["title"], row["author"], row["year"], tags, row["id"])

    def line(self) -> str:
        year = f" ({self.year})" if self.year else ""
        return f"#{self.id} {self.title} by {self.author}{year}"


class Library:
    """All database access goes through this class."""

    def __init__(self, path: Path | str) -> None:
        # check_same_thread=False: the web server answers from another thread;
        # the lock makes sure only one thread uses the connection at a time.
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.RLock()
        self.db.executescript(SCHEMA)

    def close(self) -> None:
        self.db.close()

    def add(self, book: Book) -> Book:
        if not book.title.strip() or not book.author.strip():
            raise LibraryError("a book needs a title and an author")
        with self.lock, self.db:
            cur = self.db.execute(
                "INSERT INTO books (title, author, year, tags) VALUES (?, ?, ?, ?)",
                (book.title, book.author, book.year, ",".join(book.tags)),
            )
        book.id = cur.lastrowid
        log.info("added %s", book.line())
        return book

    def get(self, book_id: int) -> Book:
        with self.lock:
            row = self.db.execute(
                "SELECT * FROM books WHERE id = ?", (book_id,)
            ).fetchone()
        if row is None:
            raise LibraryError(f"no book #{book_id}")
        return Book.from_row(row)

    def books(self) -> list[Book]:
        with self.lock:
            rows = self.db.execute("SELECT * FROM books ORDER BY title").fetchall()
        return [Book.from_row(r) for r in rows]

    def search(self, text: str) -> list[Book]:
        """Case-insensitive match on title, author or tags."""
        like = f"%{text.lower()}%"
        with self.lock:
            rows = self.db.execute(
                "SELECT * FROM books WHERE lower(title) LIKE ? OR lower(author)"
                " LIKE ? OR lower(tags) LIKE ? ORDER BY title",
                (like, like, like),
            ).fetchall()
        return [Book.from_row(r) for r in rows]


STARTER_BOOKS = [
    Book("Dune", "Frank Herbert", 1965, ["sci-fi"]),
    Book("Fluent Python", "Luciano Ramalho", 2022, ["python", "programming"]),
    Book("The Hobbit", "J. R. R. Tolkien", 1937, ["fantasy"]),
    Book("Python Crash Course", "Eric Matthes", 2023, ["python"]),
]


@contextmanager
def temp_library() -> Iterator[Library]:
    with tempfile.TemporaryDirectory() as tmp:
        library = Library(Path(tmp) / "library.db")
        try:
            yield library
        finally:
            library.close()


def model_demo() -> None:
    print("== stage 1: books in SQLite ==")
    with temp_library() as library:
        for book in STARTER_BOOKS:
            library.add(replace(book))
        print("all books, by title:")
        for book in library.books():
            print(f"  {book.line()}  tags={book.tags}")
        print(f"search 'python': {[b.title for b in library.search('python')]}")
        try:
            library.get(99)
        except LibraryError as exc:
            print(f"get(99) -> LibraryError: {exc}")


LOANS_SCHEMA = """
CREATE TABLE IF NOT EXISTS loans (
    book_id  INTEGER PRIMARY KEY REFERENCES books(id),
    borrower TEXT NOT NULL,
    lent_on  TEXT NOT NULL,
    due_on   TEXT NOT NULL
);
"""
LOAN_DAYS = 14


class Loan(TypedDict):
    book: str
    borrower: str
    due_on: str
    days_overdue: int


class LendingLibrary(Library):
    """A Library that also knows who borrowed what."""

    def __init__(self, path: Path | str) -> None:
        super().__init__(path)
        self.db.executescript(LOANS_SCHEMA)

    def lend(self, book_id: int, borrower: str, on: date) -> date:
        book = self.get(book_id)  # raises LibraryError for unknown ids
        due = on + timedelta(days=LOAN_DAYS)
        try:
            with self.lock, self.db:
                self.db.execute(
                    "INSERT INTO loans VALUES (?, ?, ?, ?)",
                    (book_id, borrower, on.isoformat(), due.isoformat()),
                )
        except sqlite3.IntegrityError:
            raise LibraryError(f"{book.title!r} is already lent out") from None
        log.info("lent %r to %s, due %s", book.title, borrower, due)
        return due

    def give_back(self, book_id: int) -> str:
        book = self.get(book_id)
        with self.lock, self.db:
            cur = self.db.execute("DELETE FROM loans WHERE book_id = ?", (book_id,))
        if cur.rowcount == 0:
            raise LibraryError(f"{book.title!r} was not lent out")
        log.info("%r is back on the shelf", book.title)
        return book.title

    def loans(self, today: date) -> list[Loan]:
        with self.lock:
            rows = self.db.execute(
                "SELECT title, borrower, due_on FROM loans"
                " JOIN books ON books.id = loans.book_id ORDER BY due_on"
            ).fetchall()
        return [
            Loan(book=r["title"], borrower=r["borrower"], due_on=r["due_on"],
                 days_overdue=max(0, (today - date.fromisoformat(r["due_on"])).days))
            for r in rows
        ]

    def report(self, today: date) -> dict[str, Any]:
        books = self.books()
        loans = self.loans(today)
        authors = Counter(b.author for b in books)
        return {
            "books": len(books),
            "on_loan": len(loans),
            "on_shelf": len(books) - len(loans),
            "overdue": [l for l in loans if l["days_overdue"] > 0],
            "top_tags": Counter(t for b in books for t in b.tags).most_common(3),
            "authors": len(authors),
        }


@contextmanager
def temp_lending_library() -> Iterator[LendingLibrary]:
    with tempfile.TemporaryDirectory() as tmp:
        library = LendingLibrary(Path(tmp) / "library.db")
        try:
            yield library
        finally:
            library.close()


def lending_demo() -> None:
    print("== stage 2: lending, a report, and logging ==")
    with temp_lending_library() as library:
        for book in STARTER_BOOKS:
            library.add(replace(book))
        library.lend(1, "Sam", on=date(2026, 11, 25))
        library.lend(3, "Priya", on=date(2026, 12, 15))
        try:
            library.lend(1, "Alex", on=date(2026, 12, 1))
        except LibraryError as exc:
            print(f"lend again -> {exc}")
        report = library.report(today=date(2026, 12, 24))
        print(f"{report['books']} books, {report['on_loan']} on loan")
        for loan in report["overdue"]:
            print(f"OVERDUE: {loan['book']} ({loan['borrower']}),"
                  f" {loan['days_overdue']} days late")
        print(f"top tags: {report['top_tags']}")
        library.give_back(1)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="library_manager.py",
                                     description="A personal book library.")
    parser.add_argument("--db", default="library.db", help="database file")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a book")
    add.add_argument("title")
    add.add_argument("author")
    add.add_argument("--year", type=int)
    add.add_argument("--tags", default="", help="comma separated")

    sub.add_parser("list", help="list every book")
    search = sub.add_parser("search", help="search titles, authors and tags")
    search.add_argument("text")

    lend = sub.add_parser("lend", help="lend a book to someone")
    lend.add_argument("id", type=int)
    lend.add_argument("borrower")
    lend.add_argument("--on", type=date.fromisoformat, default=date.today())

    back = sub.add_parser("return", help="a book came back")
    back.add_argument("id", type=int)

    report = sub.add_parser("report", help="counts, loans and overdue books")
    report.add_argument("--today", type=date.fromisoformat, default=date.today())
    return parser


def run_command(args: argparse.Namespace, library: LendingLibrary) -> list[str]:
    """Carry out one parsed command and return the lines to print."""
    match args.command:
        case "add":
            tags = [t.strip() for t in args.tags.split(",") if t.strip()]
            book = library.add(Book(args.title, args.author, args.year, tags))
            return [f"added {book.line()}"]
        case "list":
            return [b.line() for b in library.books()] or ["(no books yet)"]
        case "search":
            return [b.line() for b in library.search(args.text)] or ["(no match)"]
        case "lend":
            due = library.lend(args.id, args.borrower, on=args.on)
            return [f"lent #{args.id} to {args.borrower}, due back {due}"]
        case "return":
            return [f"returned {library.give_back(args.id)!r}"]
        case "report":
            rep = library.report(today=args.today)
            lines = [f"{rep['books']} books by {rep['authors']} authors:"
                     f" {rep['on_shelf']} on the shelf, {rep['on_loan']} on loan"]
            lines += [f"overdue: {l['book']} ({l['borrower']},"
                      f" {l['days_overdue']} days)" for l in rep["overdue"]]
            return lines
    raise LibraryError(f"unknown command {args.command}")


def cli(argv: list[str], library: LendingLibrary | None = None) -> int:
    """Parse argv, run it, print the result. Exit code 1 for LibraryError."""
    args = build_parser().parse_args(argv)
    own = library is None
    lib = LendingLibrary(args.db) if library is None else library
    try:
        for line in run_command(args, lib):
            print(line)
        return 0
    except LibraryError as exc:
        print(f"error: {exc}")
        return 1
    finally:
        if own:
            lib.close()


for _name in ["add", "list", "search", "lend", "return", "report"]:
    ENTRY_POINTS[_name] = cli
ENTRY_POINTS["--db"] = cli

SESSION = [
    ["add", "Dune", "Frank Herbert", "--year", "1965", "--tags", "sci-fi"],
    ["add", "Fluent Python", "Luciano Ramalho", "--year", "2022",
     "--tags", "python,programming"],
    ["add", "The Hobbit", "J. R. R. Tolkien", "--year", "1937"],
    ["list"],
    ["search", "python"],
    ["lend", "1", "Sam", "--on", "2026-11-25"],
    ["lend", "1", "Alex", "--on", "2026-12-01"],
    ["report", "--today", "2026-12-24"],
    ["return", "1"],
    ["return", "9"],
]


def cli_demo() -> None:
    print("== stage 3: argparse subcommands ==")
    with temp_lending_library() as library:
        for argv in SESSION:
            print(f"$ library_manager.py {shlex.join(argv)}")
            code = cli(argv, library)
            if code:
                print(f"(exit code {code})")


class ApiHandler(BaseHTTPRequestHandler):
    """GET /books[?q=], GET /books/ID, GET /report, POST /books."""

    library: LendingLibrary  # set on a subclass by make_server()

    def log_message(self, format: str, *args: Any) -> None:
        log.debug("http %s", format % args)

    def reply(self, status: int, data: Any) -> None:
        body = json.dumps(data, default=str).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        url = urlsplit(self.path)
        parts = url.path.strip("/").split("/")
        try:
            match parts:
                case ["books"]:
                    query = parse_qs(url.query).get("q", [""])[0]
                    found = self.library.search(query)
                    self.reply(200, [asdict(b) for b in found])
                case ["books", book_id] if book_id.isdigit():
                    self.reply(200, asdict(self.library.get(int(book_id))))
                case ["report"]:
                    self.reply(200, self.library.report(date.today()))
                case _:
                    self.reply(404, {"error": "no such endpoint"})
        except LibraryError as exc:
            self.reply(404, {"error": str(exc)})

    def do_POST(self) -> None:
        if self.path != "/books":
            self.reply(404, {"error": "no such endpoint"})
            return
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            book = self.library.add(Book(data["title"], data["author"],
                                         data.get("year"), data.get("tags", [])))
        except (ValueError, KeyError, TypeError, LibraryError) as exc:
            self.reply(400, {"error": f"bad book: {exc}"})
            return
        self.reply(201, asdict(book))


@contextmanager
def running_api(library: LendingLibrary, port: int = 0) -> Iterator[str]:
    handler = type("BoundHandler", (ApiHandler,), {"library": library})
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


opener = build_opener(ProxyHandler({}))  # never send 127.0.0.1 via a proxy


def call(method: str, url: str, data: Any = None) -> tuple[int, Any]:
    body = None if data is None else json.dumps(data).encode()
    request = Request(url, data=body, method=method,
                      headers={"Content-Type": "application/json"})
    try:
        with opener.open(request, timeout=5) as response:
            return response.status, json.loads(response.read())
    except HTTPError as exc:
        return exc.code, json.loads(exc.read())


def serve(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="library_manager.py serve")
    parser.add_argument("--db", default="library.db")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv[1:])
    library = LendingLibrary(args.db)
    with running_api(library, args.port) as base:
        print(f"serving {args.db} at {base}/books, Ctrl+C to stop")
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            print()
    library.close()
    return 0


ENTRY_POINTS["serve"] = serve


def api_demo() -> None:
    print("== stage 4: a JSON API ==")
    with temp_lending_library() as library:
        for book in STARTER_BOOKS:
            library.add(replace(book))
        library.lend(2, "Sam", on=date(2026, 11, 25))
        with running_api(library) as base:
            status, books = call("GET", base + "/books?q=python")
            print(f"GET /books?q=python -> {status}: {[b['title'] for b in books]}")
            status, book = call("GET", base + "/books/3")
            print(f"GET /books/3        -> {status}: {book['title']}, {book['year']}")
            status, err = call("GET", base + "/books/42")
            print(f"GET /books/42       -> {status}: {err}")
            new = {"title": "Clean Code", "author": "Robert C. Martin", "year": 2008}
            status, book = call("POST", base + "/books", new)
            print(f"POST /books         -> {status}: id {book['id']}")
            status, err = call("POST", base + "/books", {"title": "No author"})
            print(f"POST bad book       -> {status}: {err['error']}")
            status, rep = call("GET", base + "/report")
            print(f"GET /report         -> {status}: {rep['books']} books,"
                  f" {len(rep['overdue'])} overdue")


class LibraryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.library = LendingLibrary(":memory:")
        self.dune = self.library.add(Book("Dune", "Frank Herbert", 1965, ["sci-fi"]))

    def tearDown(self) -> None:
        self.library.close()

    def test_add_gives_an_id_and_round_trips(self) -> None:
        self.assertEqual(self.library.get(self.dune.id or 0), self.dune)

    def test_add_needs_title_and_author(self) -> None:
        with self.assertRaises(LibraryError):
            self.library.add(Book("", "Nobody"))

    def test_search_is_case_insensitive(self) -> None:
        self.assertEqual([b.title for b in self.library.search("DUNE")], ["Dune"])
        self.assertEqual([b.title for b in self.library.search("sci")], ["Dune"])

    def test_cannot_lend_twice(self) -> None:
        self.library.lend(1, "Sam", on=date(2026, 12, 1))
        with self.assertRaises(LibraryError):
            self.library.lend(1, "Alex", on=date(2026, 12, 2))

    def test_overdue_after_loan_period(self) -> None:
        self.library.lend(1, "Sam", on=date(2026, 12, 1))
        self.assertEqual(self.library.report(date(2026, 12, 15))["overdue"], [])
        overdue = self.library.report(date(2026, 12, 20))["overdue"]
        self.assertEqual(overdue[0]["days_overdue"], 5)

    def test_return_unlent_book_fails(self) -> None:
        with self.assertRaises(LibraryError):
            self.library.give_back(1)

    def test_cli_exit_codes(self) -> None:
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cli(["list"], self.library), 0)
            self.assertEqual(cli(["return", "1"], self.library), 1)
        self.assertIn("#1 Dune", out.getvalue())

    def test_api_round_trip(self) -> None:
        with running_api(self.library) as base:
            status, book = call("POST", base + "/books",
                                {"title": "Emma", "author": "Jane Austen"})
            self.assertEqual(status, 201)
            self.assertEqual(call("GET", f"{base}/books/{book['id']}")[1]["title"],
                             "Emma")
            self.assertEqual(call("GET", base + "/nope")[0], 404)


def run_tests(verbosity: int = 1) -> unittest.TestResult:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(LibraryTests)
    logging.disable(logging.CRITICAL)  # keep test output quiet
    try:
        stream = sys.stdout if verbosity > 1 else io.StringIO()
        return unittest.TextTestRunner(stream=stream, verbosity=verbosity).run(suite)
    finally:
        logging.disable(logging.NOTSET)


def test_command(argv: list[str]) -> int:
    return 0 if run_tests(verbosity=2).wasSuccessful() else 1


ENTRY_POINTS["--test"] = test_command


def tests_demo() -> None:
    print("== stage 5: the test suite (run --test for details) ==")
    result = run_tests()
    passed = result.testsRun - len(result.failures) - len(result.errors)
    print(f"ran {result.testsRun} tests: {passed} passed,"
          f" {len(result.failures)} failed, {len(result.errors)} errors")


def main() -> None:
    logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                        format="  [log] %(message)s")
    if len(sys.argv) > 1 and sys.argv[1] in ENTRY_POINTS:
        logging.getLogger().setLevel(logging.WARNING)  # real use: quieter
        sys.exit(ENTRY_POINTS[sys.argv[1]](sys.argv[1:]))
    model_demo()
    print()
    lending_demo()
    print()
    cli_demo()
    print()
    api_demo()
    print()
    tests_demo()


if __name__ == "__main__":
    main()
