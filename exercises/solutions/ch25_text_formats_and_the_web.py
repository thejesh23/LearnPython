"""Solutions: text formats and the web (chapter 25).

Worked answers for exercises/ch25_text_formats_and_the_web.py. Try each
exercise yourself before reading its solution; the struggle is where the
learning happens.

This file reuses the test functions from the exercise file, so running it
checks these solutions exactly the way your own code is checked:

    python exercises/solutions/ch25_text_formats_and_the_web.py

Every line should say [solved]. Your answer does not need to match these
line by line; if the tests pass, it is a valid solution.
"""


import runpy
from html.parser import HTMLParser
from pathlib import Path


# Run the exercise file as a module (its main() does not run) to reuse its
# report() helper and test_... functions.
EXERCISES = runpy.run_path(
    str(Path(__file__).resolve().parent.parent / "ch25_text_formats_and_the_web.py")
)
report = EXERCISES["report"]


class _LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        href = dict(attrs).get("href")
        if tag == "a" and href:  # tag names arrive lowercased
            self.links.append(href)


def extract_links(page: str) -> list[str]:
    parser = _LinkParser()
    parser.feed(page)
    parser.close()
    return parser.links


def check_extract_links() -> None:
    report("1. extract_links", EXERCISES["test_extract_links"], extract_links)


def main() -> None:
    check_extract_links()


if __name__ == "__main__":
    main()
