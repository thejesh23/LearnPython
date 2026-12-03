"""`html.parser` — reading HTML with the standard library.

HTMLParser walks a page and calls a method for every piece it meets:

    handle_starttag(tag, attrs)   <a href="...">
    handle_endtag(tag)            </a>
    handle_data(text)             the text between tags

You subclass it and override only the methods you care about. It never
raises on broken HTML; it just does its best, which is what real pages need.
html.escape() and html.unescape() convert between text and safe HTML.
"""


import html
from html.parser import HTMLParser


PAGE = """<html><head><title>Garden notes</title></head>
<body>
  <h1>Tomatoes</h1>
  <p>Read the <a href="/water.html">watering guide</a> and
     the <a href="https://example.org/soil">soil tips</a>.</p>
  <h2>Pests</h2>
  <p>See <a href="/pests.html" title="bugs">pests</a>.</p>
</body></html>"""


class LinkCollector(HTMLParser):
    """Remember the href of every <a> tag."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # attrs is a list of (name, value) pairs; dict() makes lookup easy.
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def links_demo() -> None:
    parser = LinkCollector()
    parser.feed(PAGE)
    parser.close()
    for link in parser.links:
        print(f"link: {link}")


class OutlineParser(HTMLParser):
    """Collect headings (h1-h6) and all visible text."""

    def __init__(self) -> None:
        super().__init__()
        self.headings: list[tuple[str, str]] = []
        self.words: list[str] = []
        self._heading: str | None = None
        self._skip = 0  # inside <script>/<style>/<title>

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._heading = tag
        elif tag in {"script", "style", "title"}:
            self._skip += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == self._heading:
            self._heading = None
        elif tag in {"script", "style", "title"}:
            self._skip -= 1

    def handle_data(self, data: str) -> None:
        text = " ".join(data.split())  # collapse newlines and runs of spaces
        if not text or self._skip:
            return
        if self._heading:
            self.headings.append((self._heading, text))
        self.words.append(text)


def outline_demo() -> None:
    parser = OutlineParser()
    parser.feed(PAGE)
    for level, text in parser.headings:
        print(f"{level}: {text}")
    print(f"text: {' '.join(parser.words)}")


def entities_demo() -> None:
    # By default (convert_charrefs=True) the parser decodes &amp; and friends
    # before handle_data sees the text.
    parser = OutlineParser()
    parser.feed("<p>Fish &amp; chips &lt;3 caf&eacute; &#8364;5</p>")
    print(f"parsed text: {parser.words}")
    # html.unescape does the same for a string you already have.
    print(f"unescape: {html.unescape('a &lt; b &amp;&amp; c &gt; d')}")


def malformed_demo() -> None:
    # Unclosed tags, a stray </div> and an unquoted attribute: no exception.
    broken = "<h1>Title<p>para <a href=/x>one<a href='/y'>two</div>"
    links = LinkCollector()
    links.feed(broken)
    links.close()  # flush anything still buffered
    print(f"links from broken HTML: {links.links}")
    outline = OutlineParser()
    outline.feed(broken)
    print(f"headings from broken HTML: {outline.headings}")
    print("HTMLParser is forgiving, not validating: check what you extract.")


def escape_demo() -> None:
    # Text from users must be escaped before it goes into HTML you produce,
    # or <script> tags in it would run in the reader's browser.
    comment = 'I <3 "tomatoes" & <script>alert(1)</script>'
    safe = html.escape(comment)  # quote=True also escapes " and '
    print(f"escaped: {safe}")
    print(f"<li>{safe}</li>")
    print(f"round trip ok: {html.unescape(safe) == comment}")


def main() -> None:
    links_demo()
    print()
    outline_demo()
    print()
    entities_demo()
    print()
    malformed_demo()
    print()
    escape_demo()


if __name__ == "__main__":
    main()
