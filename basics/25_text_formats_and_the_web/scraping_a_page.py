"""Scraping: fetch pages, pull out links, follow them, and be polite.

To stay offline, this lesson serves a tiny site of its own from a temporary
folder with http.server on 127.0.0.1 (port 0 = "any free port"), in a
background thread. Then it does what a small crawler does:

    urllib.request      fetch a page
    html.parser         pull the links out of it
    a queue             visit pages breadth-first, up to a limit
    urllib.robotparser  respect the site's robots.txt

Before scraping a real site: read its terms, prefer an official API, obey
robots.txt, send an honest User-Agent, wait between requests, and cache.
"""


import tempfile
import threading
import time
import urllib.request
import urllib.robotparser
from collections import deque
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urljoin


SITE = {
    "index.html": '<h1>Home</h1><a href="a.html">A</a> <a href="b.html">B</a>',
    "a.html": '<h1>Page A</h1><a href="c.html">C</a> <a href="index.html">home</a>',
    "b.html": '<h1>Page B</h1><a href="private/secret.html">secret</a>',
    "c.html": '<h1>Page C</h1><a href="https://example.org/">outside</a>',
    "private/secret.html": "<h1>Secret</h1>",
    "robots.txt": "User-agent: *\nDisallow: /private/\n",
}


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass  # keep the lesson output clean


@contextmanager
def serve_site() -> Iterator[str]:
    """Write SITE to a temp dir, serve it, yield the base URL, then stop."""
    with tempfile.TemporaryDirectory() as folder:
        for name, body in SITE.items():
            path = Path(folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        handler = partial(QuietHandler, directory=folder)
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()      # stop serve_forever()
            server.server_close()  # release the socket
            thread.join()


def fetch_raw(base: str) -> bytes:
    from urllib.request import urlopen  # explained properly in the next stage

    with urlopen(base + "index.html", timeout=5) as response:
        return response.read()


def server_demo() -> None:
    with serve_site() as base:
        print(f"serving {len(SITE)} files on 127.0.0.1 (a random free port)")
        print(f"index.html is {len(fetch_raw(base))} bytes")
    print("server stopped and temp folder removed")


USER_AGENT = "LearnPythonBot/1.0 (lesson crawler)"


def fetch(url: str) -> str:
    """GET url and return its body as text."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=5) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset)


def fetch_demo() -> None:
    with serve_site() as base:
        body = fetch(base + "index.html")
        print(f"index.html: {body}")


class LinkParser(HTMLParser):
    def __init__(self, base_url: str) -> None:
        super().__init__()
        self.base_url = base_url
        self.links: list[str] = []
        self.title = ""
        self._in_h1 = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        href = dict(attrs).get("href")
        if tag == "a" and href:
            # Relative links ("a.html") become absolute URLs.
            self.links.append(urljoin(self.base_url, href))
        self._in_h1 = tag == "h1"

    def handle_endtag(self, tag: str) -> None:
        if tag == "h1":
            self._in_h1 = False

    def handle_data(self, data: str) -> None:
        if self._in_h1:
            self.title += data


def page_links(url: str, body: str) -> tuple[str, list[str]]:
    parser = LinkParser(url)
    parser.feed(body)
    parser.close()
    return parser.title, parser.links


def extract_demo() -> None:
    with serve_site() as base:
        url = base + "a.html"
        title, links = page_links(url, fetch(url))
        print(f"title: {title}")
        for link in links:
            print(f"  -> {link.removeprefix(base)}")


def crawl(start: str, limit: int, allowed: Callable[[str], bool]) -> list[str]:
    """Visit pages breadth-first from start, at most limit pages."""
    seen = {start}
    queue = deque([start])
    visited: list[str] = []
    while queue and len(visited) < limit:
        url = queue.popleft()           # oldest first = breadth-first
        if not allowed(url):
            continue
        title, links = page_links(url, fetch(url))
        visited.append(f"{url} ({title})")
        for link in links:
            if link not in seen:
                seen.add(link)
                queue.append(link)
        time.sleep(0.01)  # be polite: real crawlers wait a second or more
    return visited


def crawl_demo() -> None:
    with serve_site() as base:
        same_site = lambda url: url.startswith(base)  # noqa: E731
        for page in crawl(base + "index.html", limit=10, allowed=same_site):
            print(f"visited {page.removeprefix(base)}")


def robots_demo() -> None:
    with serve_site() as base:
        robots = urllib.robotparser.RobotFileParser(base + "robots.txt")
        robots.read()
        for path in ("index.html", "private/secret.html"):
            ok = robots.can_fetch(USER_AGENT, base + path)
            print(f"can fetch {path}? {ok}")

        def polite(url: str) -> bool:
            return url.startswith(base) and robots.can_fetch(USER_AGENT, url)

        for page in crawl(base + "index.html", limit=10, allowed=polite):
            print(f"polite crawl visited {page.removeprefix(base)}")
    print("Politeness: obey robots.txt, identify yourself, go slowly, cache.")


def main() -> None:
    server_demo()
    print()
    fetch_demo()
    print()
    extract_demo()
    print()
    crawl_demo()
    print()
    robots_demo()


if __name__ == "__main__":
    main()
