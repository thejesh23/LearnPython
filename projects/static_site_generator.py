"""A static site generator: a folder of Markdown-ish pages in, a website out.

Tools like Jekyll, Hugo and Pelican take plain text files with a little
"front matter" at the top (title, date, tags) and turn them into HTML pages
that share one template and a navigation bar. No server code runs when
someone visits: the output is just files. You build a small one:

    stage 1  read a page: front matter, body, and a URL-friendly slug
    stage 2  convert the Markdown-ish body to HTML
    stage 3  one shared template with a nav bar; write every page
    stage 4  an index page, newest first, and the finished site tree

The demo writes sample pages into a temporary folder, builds the site there,
prints the file tree and one finished page, then cleans up. To build a real
folder:

    python3 projects/static_site_generator.py --build SRC_DIR OUT_DIR

Uses:
    04_strings             str methods, slugs, string.Template
    05_control_flow        a small line-by-line state machine
    07_collections         dicts for front matter, sorting by date
    12_modules_io          pathlib: reading, writing, walking folders
    13_standard_library    re, html.escape, datetime, string.Template
    25_text_formats_and_the_web  HTML
"""


import html
import re
import sys
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date


ENTRY_POINTS: dict[str, Callable[[list[str]], None]] = {}

SAMPLE_PAGES = {
    "about.md": """---
title: About this site
nav: 1
---
# About

I write about **Python** and the things I build with it.
""",
    "posts/first-post.md": """---
title: Hello, World!
date: 2026-11-25
tags: python, meta
---
# Hello, World!

This is my *first* post. It was built by `static_site_generator.py`.

- write pages in plain text
- run one command
- upload the folder
""",
    "posts/sockets.md": """---
title: Sockets & Threads: a Chat Server
date: 2026-12-10
tags: python, networking
---
# A chat server

Read the [chat server project](https://docs.python.org/3/library/socket.html)
and try it with *three* terminals.
""",
}


@dataclass
class Page:
    source: str
    meta: dict[str, str]
    body: str

    @property
    def title(self) -> str:
        return self.meta.get("title", self.source)

    @property
    def slug(self) -> str:
        return slugify(self.title)

    @property
    def date(self) -> date | None:
        text = self.meta.get("date")
        return date.fromisoformat(text) if text else None


def slugify(text: str) -> str:
    """'Sockets & Threads: a Chat Server' -> 'sockets-threads-a-chat-server'."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "page"


def parse_page(source: str, text: str) -> Page:
    """Split '---' front matter (key: value lines) from the body."""
    meta: dict[str, str] = {}
    if text.startswith("---\n"):
        header, _, text = text[4:].partition("\n---\n")
        for line in header.splitlines():
            key, sep, value = line.partition(":")
            if sep:
                meta[key.strip().lower()] = value.strip()
    return Page(source, meta, text.strip())


def front_matter_demo() -> None:
    print("== stage 1: front matter and slugs ==")
    for source, text in SAMPLE_PAGES.items():
        page = parse_page(source, text)
        print(f"{source:<20} slug={page.slug!r}")
        print(f"{'':<20} meta={page.meta}")


def inline(text: str) -> str:
    """Escape HTML first, then add `code`, **bold**, *em* and [links](url)."""
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)


def to_html(body: str) -> str:
    """Headings, bullet lists and paragraphs, one line at a time."""
    out: list[str] = []
    paragraph: list[str] = []
    in_list = False

    def flush() -> None:
        nonlocal in_list
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()
        if in_list:
            out.append("</ul>")
            in_list = False

    for line in body.splitlines():
        stripped = line.strip()
        if heading := re.match(r"(#{1,6}) (.*)", stripped):
            flush()
            level = len(heading[1])
            out.append(f"<h{level}>{inline(heading[2])}</h{level}>")
        elif stripped.startswith("- "):
            if paragraph:
                flush()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"  <li>{inline(stripped[2:])}</li>")
        elif not stripped:
            flush()
        else:
            if in_list:
                flush()
            paragraph.append(stripped)
    flush()
    return "\n".join(out)


def markdown_demo() -> None:
    print("== stage 2: Markdown-ish to HTML ==")
    page = parse_page("posts/first-post.md", SAMPLE_PAGES["posts/first-post.md"])
    print(to_html(page.body))
    print(inline("1 < 2 & **safe**"))


def main() -> None:
    for flag, run in ENTRY_POINTS.items():
        if flag in sys.argv:
            run(sys.argv[sys.argv.index(flag) + 1 :])
            return
    front_matter_demo()
    print()
    markdown_demo()


if __name__ == "__main__":
    main()
