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
import time
from collections import deque
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import build_opener, ProxyHandler, Request
from urllib.robotparser import RobotFileParser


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


@dataclass
class PageInfo:
    url: str
    status: int
    depth: int
    title: str = ""
    words: int = 0


@dataclass
class CrawlResult:
    pages: list[PageInfo] = field(default_factory=list)
    broken: list[tuple[str, str]] = field(default_factory=list)  # (from, to)
    blocked: list[str] = field(default_factory=list)
    skipped_external: set[str] = field(default_factory=set)


def load_robots(base: str) -> RobotFileParser:
    """Read robots.txt ourselves (through our proxy-free opener) and parse it."""
    robots = RobotFileParser()
    status, text = fetch(urljoin(base, "/robots.txt"))
    robots.parse(text.splitlines() if status == 200 else [])
    return robots


def crawl(
    start: str, *, max_depth: int = 2, max_pages: int = 10, delay: float = 0.0
) -> CrawlResult:
    """Breadth-first crawl of one site, obeying robots.txt and the limits."""
    host = urlsplit(start).netloc
    robots = load_robots(start)
    result = CrawlResult()
    queue = deque([(start, 0, "")])
    seen = {start}
    while queue and len(result.pages) < max_pages:
        url, depth, came_from = queue.popleft()
        if not robots.can_fetch(USER_AGENT, url):
            result.blocked.append(urlsplit(url).path)
            continue
        if result.pages and delay:
            time.sleep(delay)  # be gentle with real servers
        status, html = fetch(url)
        info = PageInfo(url, status, depth)
        result.pages.append(info)
        if status != 200:
            result.broken.append((urlsplit(came_from).path, urlsplit(url).path))
            continue
        page = parse(html)
        info.title, info.words = page.title, len(page.words)
        if depth == max_depth:
            continue
        for href in page.links:
            link, _fragment = urldefrag(urljoin(url, href))
            if urlsplit(link).netloc != host:
                result.skipped_external.add(link)
            elif link not in seen:
                seen.add(link)
                queue.append((link, depth + 1, url))
    return result


def crawl_demo() -> None:
    print("== stage 3: crawling politely ==")
    with serve_site() as base:
        result = crawl(base + "index.html", max_depth=2, max_pages=10)
    for page in result.pages:
        print(f"depth {page.depth}  {page.status}  {urlsplit(page.url).path}")
    print(f"blocked by robots.txt: {result.blocked}")
    print(f"not followed (other sites): {sorted(result.skipped_external)}")


def report(result: CrawlResult, base: str) -> str:
    def short(url: str) -> str:
        return url.removeprefix(base.rstrip("/")) or "/"

    ok = [p for p in result.pages if p.status == 200]
    lines = [f"Crawled {len(result.pages)} pages, {len(ok)} OK", ""]
    lines.append(f"{'page':<22} {'words':>5}  title")
    for page in sorted(ok, key=lambda p: -p.words):
        lines.append(f"{short(page.url):<22} {page.words:>5}  {page.title}")
    lines.append(f"total words: {sum(p.words for p in ok)}")
    lines.append("")
    lines.append("broken links:")
    for source, target in result.broken or [("-", "none")]:
        lines.append(f"  {target}  (linked from {source or '/'})")
    if result.blocked:
        lines.append(f"skipped by robots.txt: {', '.join(result.blocked)}")
    return "\n".join(lines)


def crawl_real_site(args: list[str]) -> None:
    """--url URL: a small, slow crawl of a real site (one page per second)."""
    if not args:
        raise SystemExit("usage: web_scraper.py --url https://example.com/")
    result = crawl(args[0], max_depth=1, max_pages=5, delay=1.0)
    print(report(result, args[0]))


ENTRY_POINTS["--url"] = crawl_real_site


def report_demo() -> None:
    print("== stage 4: the report ==")
    with serve_site() as base:
        result = crawl(base + "index.html", max_depth=3, max_pages=10)
    print(report(result, base))


def main() -> None:
    for flag, run in ENTRY_POINTS.items():
        if flag in sys.argv:
            run(sys.argv[sys.argv.index(flag) + 1 :])
            return
    site_demo()
    print()
    parser_demo()
    print()
    crawl_demo()
    print()
    report_demo()


if __name__ == "__main__":
    main()
