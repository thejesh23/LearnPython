"""`html.parser` — reading HTML with the standard library.

HTMLParser walks a page and calls a method for every piece it meets:

    handle_starttag(tag, attrs)   <a href="...">
    handle_endtag(tag)            </a>
    handle_data(text)             the text between tags

You subclass it and override only the methods you care about. It never
raises on broken HTML; it just does its best, which is what real pages need.
html.escape() and html.unescape() convert between text and safe HTML.
"""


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


def main() -> None:
    links_demo()


if __name__ == "__main__":
    main()
