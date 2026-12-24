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


import logging
import sqlite3
import sys
import tempfile
import threading
from collections import Counter
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from datetime import date, timedelta
from pathlib import Path
from typing import Any, TypedDict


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


def main() -> None:
    logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                        format="  [log] %(message)s")
    if len(sys.argv) > 1 and sys.argv[1] in ENTRY_POINTS:
        logging.getLogger().setLevel(logging.WARNING)  # real use: quieter
        sys.exit(ENTRY_POINTS[sys.argv[1]](sys.argv[1:]))
    model_demo()
    print()
    lending_demo()


if __name__ == "__main__":
    main()
