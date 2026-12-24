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
import tempfile
import unicodedata
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from string import Template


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


TEMPLATE = Template("""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>$title | $site</title></head>
<body>
<nav>$nav</nav>
<main>
$content
</main>
<footer>Built with static_site_generator.py</footer>
</body>
</html>
""")
SITE_NAME = "My Python Notes"


def load_pages(src: Path) -> list[Page]:
    return [
        parse_page(path.relative_to(src).as_posix(), path.read_text("utf-8"))
        for path in sorted(src.rglob("*.md"))
    ]


def output_name(page: Page) -> str:
    folder = "posts/" if page.date else ""
    return f"{folder}{page.slug}.html"


def nav_html(pages: list[Page], here: str) -> str:
    """Links to the home page and every page that sets 'nav'."""
    depth = here.count("/")
    up = "../" * depth
    items = [("Home", "index.html")]
    items += [(p.title, output_name(p)) for p in pages if "nav" in p.meta]
    return " | ".join(
        f'<a href="{up}{href}">{html.escape(title)}</a>' for title, href in items
    )


def render(page_title: str, content: str, nav: str) -> str:
    return TEMPLATE.substitute(
        title=html.escape(page_title), site=SITE_NAME, nav=nav, content=content
    )


def write_pages(pages: list[Page], out: Path) -> list[Path]:
    written = []
    for page in pages:
        name = output_name(page)
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        content = to_html(page.body)
        if page.date:
            content += f"\n<p><small>{page.date:%d %B %Y}</small></p>"
        target.write_text(render(page.title, content, nav_html(pages, name)), "utf-8")
        written.append(target)
    return written


@contextmanager
def sample_source() -> Iterator[Path]:
    """A temporary folder holding the sample pages."""
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "content"
        for name, text in SAMPLE_PAGES.items():
            (src / name).parent.mkdir(parents=True, exist_ok=True)
            (src / name).write_text(text, "utf-8")
        yield src


def template_demo() -> None:
    print("== stage 3: one template, every page ==")
    with sample_source() as src:
        out = src.parent / "site"
        for path in write_pages(load_pages(src), out):
            size = path.stat().st_size
            print(f"wrote {path.relative_to(out).as_posix():<38} {size} bytes")


def index_html(pages: list[Page]) -> str:
    posts = sorted((p for p in pages if p.date), key=lambda p: p.date, reverse=True)
    lines = [f"<h1>{SITE_NAME}</h1>", "<ul>"]
    for post in posts:
        tags = ", ".join(t.strip() for t in post.meta.get("tags", "").split(","))
        lines.append(
            f'  <li>{post.date} <a href="{output_name(post)}">'
            f"{html.escape(post.title)}</a> <small>{tags}</small></li>"
        )
    lines.append("</ul>")
    return "\n".join(lines)


def build_site(src: Path, out: Path) -> list[Path]:
    pages = load_pages(src)
    written = write_pages(pages, out)
    index = out / "index.html"
    index.write_text(render("Home", index_html(pages), nav_html(pages, "")), "utf-8")
    return [index, *written]


def tree(root: Path) -> str:
    lines = [root.name + "/"]
    for path in sorted(root.rglob("*")):
        depth = len(path.relative_to(root).parts)
        lines.append("    " * depth + path.name + ("/" if path.is_dir() else ""))
    return "\n".join(lines)


def build_command(args: list[str]) -> None:
    """--build SRC OUT: build a real folder of .md pages."""
    if len(args) < 2:
        raise SystemExit("usage: static_site_generator.py --build SRC_DIR OUT_DIR")
    written = build_site(Path(args[0]), Path(args[1]))
    print(f"wrote {len(written)} pages to {args[1]}")


ENTRY_POINTS["--build"] = build_command


def site_demo() -> None:
    print("== stage 4: the finished site ==")
    with sample_source() as src:
        out = src.parent / "site"
        build_site(src, out)
        print(tree(out))
        print()
        print((out / "index.html").read_text("utf-8"))


def main() -> None:
    for flag, run in ENTRY_POINTS.items():
        if flag in sys.argv:
            run(sys.argv[sys.argv.index(flag) + 1 :])
            return
    front_matter_demo()
    print()
    markdown_demo()
    print()
    template_demo()
    print()
    site_demo()


if __name__ == "__main__":
    main()
