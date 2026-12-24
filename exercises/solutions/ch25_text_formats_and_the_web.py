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


import ast
import runpy
import xml.etree.ElementTree as ET
from collections import Counter
from email.message import EmailMessage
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


def count_tags(xml_text: str) -> dict[str, int]:
    counts = Counter(element.tag for element in ET.fromstring(xml_text).iter())
    return dict(sorted(counts.items()))


def check_count_tags() -> None:
    report("2. count_tags", EXERCISES["test_count_tags"], count_tags)


def make_email(sender: str, to: list[str], subject: str, body: str) -> EmailMessage:
    message = EmailMessage()
    message["From"] = sender
    message["To"] = ", ".join(to)
    message["Subject"] = subject
    message.set_content(body)
    return message


def check_make_email() -> None:
    report("3. make_email", EXERCISES["test_make_email"], make_email)


def parse_setting(line: str) -> tuple[str, object]:
    name, _, value = line.partition("=")  # partition splits on the first "="
    # literal_eval raises ValueError for anything that is not a literal.
    return name.strip(), ast.literal_eval(value.strip())


def check_parse_setting() -> None:
    report("4. parse_setting", EXERCISES["test_parse_setting"], parse_setting)


def function_names(source: str) -> list[str]:
    defs = [
        node for node in ast.walk(ast.parse(source))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]
    return [node.name for node in sorted(defs, key=lambda node: node.lineno)]


def check_function_names() -> None:
    report("5. function_names", EXERCISES["test_function_names"], function_names)


def main() -> None:
    check_extract_links()
    check_count_tags()
    check_make_email()
    check_parse_setting()
    check_function_names()


if __name__ == "__main__":
    main()
