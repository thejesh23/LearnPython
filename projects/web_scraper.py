"""A polite web scraper: crawl a small site, read its pages, write a report.

A crawler starts at one page, finds the links on it, visits those, and so on.
A polite crawler also reads the site's robots.txt (the rules the owner sets
for robots), stays on the one site, and stops after a few pages. You build
the whole thing with the standard library:

    stage 1  a tiny site served from a temporary folder on 127.0.0.1
    stage 2  an HTML parser that pulls out the title, links and words
    stage 3  the crawler: robots.txt, depth and page limits, broken links
    stage 4  the report: titles, word counts, broken links; --url for real use

The demo never leaves your machine: the site lives in a temporary folder and
the server listens on 127.0.0.1 on a port the operating system picks.
To crawl a real site (a few pages, one second apart):

    python3 projects/web_scraper.py --url https://example.com/

Uses:
    06_functions           small helpers, keyword arguments
    07_collections         sets for "seen", deques for the queue to visit
    09_classes             subclassing HTMLParser and the request handler
    12_modules_io          temporary folders, context managers
    13_standard_library    html.parser, urllib, urllib.robotparser
    16_threads_and_processes  the server runs in a background thread
    19_networking          HTTP status codes, URLs, a local server
    25_text_formats_and_the_web  HTML and the web
"""


import re
import sys
import tempfile
import threading
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urljoin
from urllib.request import build_opener, ProxyHandler, Request


# Flags such as --url are registered here by later stages.
ENTRY_POINTS: dict[str, Callable[[list[str]], None]] = {}

SITE = {
    "index.html": """<html><head><title>Pet Club</title></head><body>
<h1>Welcome to the Pet Club</h1>
<p>We love cats, dogs and the odd parrot.</p>
<a href="cats.html">Cats</a> <a href="/dogs.html">Dogs</a>
<a href="missing.html">Old page</a> <a href="https://elsewhere.example/">Away</a>
</body></html>""",
    "cats.html": """<html><head><title>Cats</title></head><body>
<p>Cats sleep for most of the day and purr when happy.</p>
<a href="index.html">Home</a> <a href="cats/kittens.html">Kittens</a>
</body></html>""",
    "dogs.html": """<html><head><title>Dogs</title></head><body>
<p>Dogs need a walk every day.</p><a href="private/notes.html">Notes</a>
<a href="index.html#top">Home</a>
</body></html>""",
    "cats/kittens.html": """<html><head><title>Kittens</title></head><body>
<p>Kittens play.</p><a href="deeper.html">Deeper</a></body></html>""",
    "cats/deeper.html": "<html><head><title>Deep</title></head><body>Hi</body></html>",
    "private/notes.html": "<html><head><title>Secret</title></head></html>",
    "robots.txt": "User-agent: *\nDisallow: /private/\n",
}

# ProxyHandler({}) ignores any proxy settings: 127.0.0.1 is always direct.
opener = build_opener(ProxyHandler({}))
USER_AGENT = "LearnPythonScraper/1.0"


def write_site(root: Path) -> None:
    for name, text in SITE.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass  # keep the demo output clean


@contextmanager
def serve_site() -> Iterator[str]:
    """Write the sample site to a temp folder, serve it, yield its base URL."""
    with tempfile.TemporaryDirectory() as tmp:
        write_site(Path(tmp))
        handler = partial(QuietHandler, directory=tmp)
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()
            server.server_close()


def fetch(url: str) -> tuple[int, str]:
    """Return (status, text). A 404 is an answer, not a crash."""
    request = Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with opener.open(request, timeout=5) as response:
            return response.status, response.read().decode("utf-8", "replace")
    except HTTPError as exc:
        return exc.code, ""


def site_demo() -> None:
    print("== stage 1: a tiny site on 127.0.0.1 ==")
    with serve_site() as base:
        for path in ["index.html", "cats.html", "missing.html"]:
            status, text = fetch(urljoin(base, path))
            print(f"GET /{path:<13} -> {status}, {len(text)} characters")


class PageParser(HTMLParser):
    """Collect the <title>, every <a href>, and the visible words."""

    SKIP = {"script", "style"}

    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.links: list[str] = []
        self.words: list[str] = []
        self._stack: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._stack.append(tag)
        href = dict(attrs).get("href")
        if tag == "a" and href:
            self.links.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag in self._stack:
            while self._stack.pop() != tag:
                pass

    def handle_data(self, data: str) -> None:
        if self._stack and self._stack[-1] == "title":
            self.title += data.strip()
        elif not self.SKIP.intersection(self._stack):
            self.words += re.findall(r"[A-Za-z']+", data)


def parse(html: str) -> PageParser:
    parser = PageParser()
    parser.feed(html)
    parser.close()
    return parser


def parser_demo() -> None:
    print("== stage 2: parsing HTML ==")
    page = parse(SITE["index.html"])
    print(f"title: {page.title!r}")
    print(f"links: {page.links}")
    print(f"{len(page.words)} words, first five: {page.words[:5]}")


def main() -> None:
    for flag, run in ENTRY_POINTS.items():
        if flag in sys.argv:
            run(sys.argv[sys.argv.index(flag) + 1 :])
            return
    site_demo()
    print()
    parser_demo()


if __name__ == "__main__":
    main()
