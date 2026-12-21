"""Build the course website: turn the course's Markdown files into static HTML.

Stdlib only. Converts README.md, docs/*.md, basics/*/README.md and the
exercises/, quizzes/ and projects/ READMEs into pages under an output folder,
with a sidebar of chapters and one small stylesheet.

    python .github/scripts/build_site.py              # build into a temp dir
    python .github/scripts/build_site.py --out _site  # build for GitHub Pages
    python .github/scripts/build_site.py --check      # also fail on broken links

The Markdown converter is deliberately small: headings, paragraphs, lists,
tables, block quotes, code fences, inline code, bold, italics and links. Links
to other pages become .html links, folder links become folder/index.html, and
links to files that are not pages (such as .py lessons) point at GitHub.
"""

import argparse
import html
import re
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
REPO_URL = "https://github.com/thejesh23/LearnPython"
BLOB = REPO_URL + "/blob/main/"
TREE = REPO_URL + "/tree/main/"

INLINE = re.compile(
    r"(?P<code>`+)(?P<ctext>.+?)(?P=code)"
    r"|!?\[(?P<ltext>[^\]]*)\]\((?P<href>[^)\s]+)(?:\s+\"[^\"]*\")?\)"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|(?<![\w*])\*(?P<em>[^*\s][^*]*?)\*(?![\w*])"
    r"|(?<!\w)_(?P<em2>[^_\s][^_]*?)_(?!\w)"
)
LIST_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def inline(text: str, link: "callable") -> str:
    """Convert inline Markdown in one line of text to HTML."""
    out, pos = [], 0
    for m in INLINE.finditer(text):
        out.append(html.escape(text[pos : m.start()], quote=False))
        if m.group("code"):
            out.append(f"<code>{html.escape(m.group('ctext').strip())}</code>")
        elif m.group("href") is not None:
            label = inline(m.group("ltext"), link)
            href = html.escape(link(m.group("href")))
            if m.group(0).startswith("!"):
                out.append(f'<img src="{href}" alt="{html.escape(m.group("ltext"))}">')
            else:
                out.append(f'<a href="{href}">{label}</a>')
        elif m.group("bold"):
            out.append(f"<strong>{inline(m.group('bold'), link)}</strong>")
        else:
            em = m.group("em") or m.group("em2")
            out.append(f"<em>{inline(em, link)}</em>")
        pos = m.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def slug(text: str) -> str:
    """GitHub-style heading anchor."""
    text = re.sub(r"<[^>]+>|[`*_]", "", text).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", text))


def split_row(line: str) -> list[str]:
    line = line.strip().strip("|")
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)]


def render_list(lines: list[str], link: "callable") -> str:
    """Render a block of list lines (nested by indentation) as HTML."""
    html_out: list[str] = []
    stack: list[tuple[int, str]] = []
    for line in lines:
        m = LIST_ITEM.match(line)
        if not m:  # continuation line of the previous item
            if html_out:
                html_out[-1] = html_out[-1][:-5] + " " + inline(line.strip(), link)
                html_out[-1] += "</li>"
            continue
        indent, marker, text = len(m.group(1)), m.group(2), m.group(3)
        tag = "ol" if marker[0].isdigit() else "ul"
        while stack and indent < stack[-1][0]:
            html_out.append(f"</{stack.pop()[1]}>")
        if not stack or indent > stack[-1][0]:
            if stack and html_out and html_out[-1].endswith("</li>"):
                html_out[-1] = html_out[-1][:-5]
                stack.append((indent, tag + "|li"))
            else:
                stack.append((indent, tag))
            html_out.append(f"<{tag}>")
        box = re.match(r"\[( |x|X)\]\s+(.*)", text)
        if box:
            mark = "&#9745;" if box.group(1) != " " else "&#9744;"
            text = box.group(2)
            html_out.append(f"<li>{mark} {inline(text, link)}</li>")
        else:
            html_out.append(f"<li>{inline(text, link)}</li>")
    while stack:
        tag = stack.pop()[1]
        if tag.endswith("|li"):
            html_out.append(f"</{tag[:-3]}></li>")
        else:
            html_out.append(f"</{tag}>")
    return "\n".join(html_out)


def markdown(text: str, link: "callable" = lambda h: h) -> str:
    """Convert a Markdown document to an HTML fragment."""
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            fence, lang = stripped[:3], stripped[3:].strip()
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence):
                body.append(lines[i])
                i += 1
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            code = html.escape("\n".join(body))
            out.append(f"<pre><code{cls}>{code}</code></pre>")
            i += 1
            continue
        if not stripped or stripped.startswith("<!--"):
            i += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", stripped)
        if heading:
            n, title = len(heading.group(1)), heading.group(2)
            out.append(f'<h{n} id="{slug(title)}">{inline(title, link)}</h{n}>')
            i += 1
            continue
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", stripped):
            out.append("<hr>")
            i += 1
            continue
        if (
            stripped.startswith("|")
            and i + 1 < len(lines)
            and re.fullmatch(r"\|?[\s:|-]+\|?", lines[i + 1].strip())
        ):
            head = split_row(stripped)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            th = "".join(f"<th>{inline(c, link)}</th>" for c in head)
            trs = "".join(
                "<tr>" + "".join(f"<td>{inline(c, link)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(
                f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"
            )
            continue
        if stripped.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].removeprefix(" "))
                i += 1
            inner = markdown("\n".join(quote), link)
            out.append(f"<blockquote>{inner}</blockquote>")
            continue
        if LIST_ITEM.match(line):
            block = []
            while i < len(lines):
                cur = lines[i]
                if LIST_ITEM.match(cur) or (cur.startswith(" ") and cur.strip()):
                    if cur.strip().startswith("```"):
                        break
                    block.append(cur)
                    i += 1
                elif not cur.strip() and i + 1 < len(lines) and (
                    LIST_ITEM.match(lines[i + 1])
                ):
                    i += 1
                else:
                    break
            out.append(render_list(block, link))
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not (
            lines[i].strip().startswith(("#", "```", "~~~", ">", "|"))
            or LIST_ITEM.match(lines[i])
        ):
            para.append(lines[i].strip())
            i += 1
        if not para:  # a line that looked special but was not; keep it as text
            para.append(stripped)
            i += 1
        out.append(f"<p>{inline(' '.join(para), link)}</p>")
    return "\n".join(out)


def page_sources(root: Path) -> list[Path]:
    """Every Markdown file that becomes a page, as paths relative to root."""
    found = [root / "README.md"]
    found += sorted((root / "docs").glob("*.md"))
    found += sorted((root / "basics").glob("*/README.md"))
    for folder in ("exercises", "quizzes", "projects"):
        found.append(root / folder / "README.md")
    return [p.relative_to(root) for p in found if p.is_file()]


def page_url(src: PurePosixPath) -> PurePosixPath:
    """Where a Markdown source lands in the site."""
    if src.name == "README.md":
        return src.with_name("index.html")
    return src.with_suffix(".html")


def relative(target: PurePosixPath, start: PurePosixPath) -> str:
    """Relative URL from the folder of `start` to `target`."""
    up = len(start.parent.parts)
    return "../" * up + str(target)


class Linker:
    """Rewrites links in one page and records the broken ones."""

    def __init__(self, root: Path, src: PurePosixPath, pages: set[str]) -> None:
        self.root, self.src, self.pages = root, src, pages
        self.broken: list[str] = []

    def __call__(self, href: str) -> str:
        if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^//", href, re.I):
            return href
        path, _, frag = href.partition("#")
        frag = "#" + frag if frag else ""
        target = PurePosixPath(*self._resolve(path))
        if target.parts and target.parts[0] == "..":
            self.broken.append(href)
            return href
        here = page_url(self.src)
        disk = self.root / target
        if not disk.exists():
            self.broken.append(href)
            return href
        if disk.is_dir():
            readme = target / "README.md"
            if str(readme) in self.pages:
                return relative(target / "index.html", here) + frag
            return TREE + str(target) + frag
        if str(target) in self.pages:
            return relative(page_url(target), here) + frag
        return BLOB + str(target) + frag

    def _resolve(self, path: str) -> list[str]:
        parts: list[str] = list(self.src.parent.parts)
        for piece in path.split("/"):
            if piece in ("", "."):
                continue
            if piece == "..":
                if parts:
                    parts.pop()
                else:
                    return [".."]
            else:
                parts.append(piece)
        return parts


CSS = """
:root { --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; --accent: #3572a5;
  --code: #f6f8fa; --side: #f6f8fa; }
* { box-sizing: border-box; }
body { margin: 0; font: 16px/1.6 system-ui, -apple-system, "Segoe UI", sans-serif;
  color: var(--fg); display: flex; min-height: 100vh; }
nav { width: 260px; flex-shrink: 0; background: var(--side);
  border-right: 1px solid var(--line); padding: 1.2rem 1rem; font-size: 14px;
  position: sticky; top: 0; height: 100vh; overflow-y: auto; }
nav .brand { font-weight: 700; font-size: 18px; display: block;
  margin-bottom: 1rem; color: var(--fg); }
nav h2 { font-size: 12px; text-transform: uppercase; color: var(--muted);
  margin: 1.2rem 0 .3rem; letter-spacing: .05em; }
nav ul { list-style: none; padding: 0; margin: 0; }
nav li a { display: block; padding: 2px 6px; border-radius: 4px;
  color: var(--fg); text-decoration: none; }
nav li a:hover { background: #e7ecf0; }
nav li a.here { background: var(--accent); color: #fff; }
main { flex: 1; max-width: 860px; padding: 2rem 2.5rem 4rem; min-width: 0; }
a { color: var(--accent); }
h1, h2, h3 { line-height: 1.25; }
h1 { border-bottom: 1px solid var(--line); padding-bottom: .3rem; }
h2 { margin-top: 2rem; }
code { background: var(--code); padding: .1em .35em; border-radius: 4px;
  font: 0.9em ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
pre { background: var(--code); padding: 1rem; border-radius: 6px;
  overflow-x: auto; border: 1px solid var(--line); }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; margin: 1rem 0; display: block;
  overflow-x: auto; }
th, td { border: 1px solid var(--line); padding: .35rem .7rem; text-align: left;
  vertical-align: top; }
th { background: var(--side); }
blockquote { margin: 1rem 0; padding: .2rem 1rem; color: var(--muted);
  border-left: 4px solid var(--line); }
img { max-width: 100%; }
footer { margin-top: 3rem; color: var(--muted); font-size: 13px; }
@media (max-width: 800px) {
  body { display: block; }
  nav { width: auto; height: auto; position: static; border-right: none;
    border-bottom: 1px solid var(--line); }
  main { padding: 1rem; }
}
""".strip()


def title_of(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return re.sub(r"[`*_]", "", line[2:]).strip()
    return fallback


def sidebar(pages: dict[str, str], here: PurePosixPath) -> str:
    """The navigation sidebar for one page."""
    groups: dict[str, list[tuple[str, str]]] = {"Start": [], "Chapters": [],
                                                "Practise": [], "Guides": []}
    for src, title in pages.items():
        p = PurePosixPath(src)
        if src == "README.md":
            groups["Start"].append((src, "Home"))
        elif p.parts[0] == "basics":
            num = p.parts[1][:2]
            groups["Chapters"].append((src, f"{num} {title}"))
        elif p.parts[0] == "docs":
            groups["Guides"].append((src, title))
        else:
            groups["Practise"].append((src, p.parts[0].capitalize()))
    me = page_url(here)
    parts = [f'<a class="brand" href="{relative(PurePosixPath("index.html"), me)}">'
             "LearnPython</a>"]
    for name, items in groups.items():
        if not items:
            continue
        parts.append(f"<h2>{name}</h2><ul>")
        for src, label in items:
            cls = ' class="here"' if PurePosixPath(src) == here else ""
            href = relative(page_url(PurePosixPath(src)), me)
            parts.append(f'<li><a{cls} href="{href}">{html.escape(label)}</a></li>')
        parts.append("</ul>")
    return "\n".join(parts)


def build(root: Path, out: Path) -> tuple[int, list[str]]:
    """Build the site into `out`. Returns (page count, broken links)."""
    sources = page_sources(root)
    texts = {str(s): (root / s).read_text(encoding="utf-8") for s in sources}
    titles = {src: title_of(t, src) for src, t in texts.items()}
    pages = set(texts)
    broken: list[str] = []
    for src, text in texts.items():
        here = PurePosixPath(src)
        linker = Linker(root, here, pages)
        body = markdown(text, linker)
        broken += [f"{src}: {href}" for href in linker.broken]
        css = relative(PurePosixPath("style.css"), page_url(here))
        doc = (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(titles[src])} | LearnPython</title>\n"
            f'<link rel="stylesheet" href="{css}">\n</head>\n<body>\n'
            f"<nav>\n{sidebar(titles, here)}\n</nav>\n<main>\n{body}\n"
            f'<footer>Source: <a href="{BLOB}{src}">{src}</a> on GitHub.</footer>\n'
            "</main>\n</body>\n</html>\n"
        )
        target = out / page_url(here)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(doc, encoding="utf-8")
    (out / "style.css").write_text(CSS + "\n", encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return len(texts), broken


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", help="output folder (default: a temp folder)")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if any internal link is broken")
    args = parser.parse_args()
    if args.out:
        out = Path(args.out)
        count, broken = build(ROOT, out)
        print(f"built {count} pages into {out}")
    else:
        with tempfile.TemporaryDirectory() as tmp:
            count, broken = build(ROOT, Path(tmp))
            print(f"built {count} pages into a temporary folder (not kept)")
    print(f"broken internal links: {len(broken)}")
    for item in broken:
        print("  " + item)
    if args.check and broken:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
