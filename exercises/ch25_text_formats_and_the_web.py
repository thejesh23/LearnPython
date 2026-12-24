"""Practice: text formats and the web (chapter 25).

How to work through this file:
  1. Read an exercise's docstring, then replace each `raise NotImplementedError`
     line in it with your own code.
  2. Run the file:  python exercises/ch25_text_formats_and_the_web.py
  3. Every exercise prints one line:
         [solved]                 all checks passed
         [not yet] <message>      a check failed; the message says which one
         [todo] not attempted     the stub still raises NotImplementedError
  4. Aim for all [solved]. The test_... function under each exercise shows
     exactly what is checked; read it when a message is unclear, but do not
     edit it.

The exercises go from easy to a bit challenging. Stuck? Worked solutions are
in exercises/solutions/ch25_text_formats_and_the_web.py: try first, peek second.
The lessons for this chapter are in basics/25_text_formats_and_the_web/.
"""


from collections.abc import Callable
from email.message import EmailMessage
from typing import Any


def verdict(error: BaseException) -> str:
    """Turn the exception a test raised into a short status."""
    # A stub raises NotImplementedError. Other errors may wrap it, so follow
    # the chain of causes (and look inside exception groups) before deciding.
    link: BaseException | None = error
    for _ in range(20):
        if link is None:
            break
        if isinstance(link, NotImplementedError):
            return "[todo] not attempted"
        if isinstance(link, BaseExceptionGroup) and link.subgroup(
            NotImplementedError
        ):
            return "[todo] not attempted"
        link = link.__cause__ or link.__context__
    if isinstance(error, AssertionError):
        return f"[not yet] {str(error) or 'a check failed'}"
    return f"[not yet] {type(error).__name__}: {error}"


def report(title: str, test: Callable[[Any], None], impl: Any) -> None:
    """Run one test against one implementation and print a one-line status."""
    try:
        test(impl)
        status = "[solved]"
    except KeyboardInterrupt:
        raise
    except BaseException as error:  # never crash: one line per exercise
        status = verdict(error)
    print(f"{title:<40} {status}")


# --- Exercise 1 -------------------------------------------------------------

def extract_links(page: str) -> list[str]:
    """Return the href of every <a> tag in page, in order.

    Subclass html.parser.HTMLParser and override handle_starttag. Skip <a>
    tags with no href or an empty one. Entities are decoded (&amp; -> &).

    >>> extract_links('<p><a href="/a">A</a> <a name="x">no</a></p>')
    ['/a']
    """
    raise NotImplementedError


def test_extract_links(impl: Callable[[str], list[str]]) -> None:
    got = impl('<p><a href="/a">A</a> <a name="x">no</a></p>')
    assert got == ["/a"], f"got {got}"
    page = "<A HREF='/b?x=1&amp;y=2'>b</A><div><a href=c.html>c</div><a href=''>e</a>"
    got = impl(page)
    assert got == ["/b?x=1&y=2", "c.html"], f"for {page!r} got {got}"
    assert impl("no links here") == [], "a page without links gives []"


def check_extract_links() -> None:
    report("1. extract_links", test_extract_links, extract_links)


# --- Exercise 2 -------------------------------------------------------------

def count_tags(xml_text: str) -> dict[str, int]:
    """Count every element in an XML document by tag, the root included.

    xml.etree.ElementTree.fromstring plus Element.iter() visit every element
    at any depth. Return a plain dict sorted by tag name.

    >>> count_tags("<a><b/><b><c/></b></a>")
    {'a': 1, 'b': 2, 'c': 1}
    """
    raise NotImplementedError


def test_count_tags(impl: Callable[[str], dict[str, int]]) -> None:
    got = impl("<a><b/><b><c/></b></a>")
    assert got == {"a": 1, "b": 2, "c": 1}, f"got {got}"
    assert list(got) == ["a", "b", "c"], "keys should be sorted by tag"
    xml = "<r><item><item><item/></item></item><note>hi</note></r>"
    got = impl(xml)
    assert got == {"item": 3, "note": 1, "r": 1}, f"for {xml!r} got {got}"
    assert impl("<solo/>") == {"solo": 1}, "a lone root counts once"


def check_count_tags() -> None:
    report("2. count_tags", test_count_tags, count_tags)


# --- Exercise 3 -------------------------------------------------------------

def make_email(sender: str, to: list[str], subject: str, body: str) -> EmailMessage:
    """Build an EmailMessage with From, To (comma-separated), Subject and body.

    Use email.message.EmailMessage, header assignment and set_content().

    >>> make_email("a@x.org", ["b@y.org"], "Hi", "Hello")["To"]
    'b@y.org'
    """
    raise NotImplementedError


def test_make_email(impl: Callable[[str, list[str], str, str], Any]) -> None:
    message = impl("a@x.org", ["b@y.org", "c@z.org"], "Hi there", "Hello!\n")
    assert isinstance(message, EmailMessage), "return an EmailMessage"
    assert message["From"] == "a@x.org", f"From is {message['From']!r}"
    assert message["To"] == "b@y.org, c@z.org", f"To is {message['To']!r}"
    assert message["Subject"] == "Hi there", f"Subject is {message['Subject']!r}"
    assert message.get_content_type() == "text/plain", "body should be plain text"
    assert message.get_content() == "Hello!\n", f"body is {message.get_content()!r}"


def check_make_email() -> None:
    report("3. make_email", test_make_email, make_email)


# --- Exercise 4 -------------------------------------------------------------

def parse_setting(line: str) -> tuple[str, object]:
    """Parse a config line "name = <python literal>" safely.

    Split on the first "=", strip both sides, and turn the value into a
    Python object with ast.literal_eval (never eval). If the value is not a
    literal, raise ValueError.

    >>> parse_setting("ports = [80, 443]")
    ('ports', [80, 443])
    """
    raise NotImplementedError


def test_parse_setting(impl: Callable[[str], tuple[str, object]]) -> None:
    assert impl("ports = [80, 443]") == ("ports", [80, 443])
    got = impl("  debug=True ")
    assert got == ("debug", True), f"got {got}"
    got = impl("names = {'a': 'x=y'}")
    assert got == ("names", {"a": "x=y"}), f"split on the first '=' only, got {got}"
    try:
        impl("evil = __import__('os').system('echo hi')")
    except ValueError:
        pass
    else:
        raise AssertionError("a non-literal value should raise ValueError")


def check_parse_setting() -> None:
    report("4. parse_setting", test_parse_setting, parse_setting)


# --- Exercise 5 -------------------------------------------------------------

def function_names(source: str) -> list[str]:
    """Return the names of all functions defined in source, in line order.

    Include nested functions, methods and async functions. ast.parse plus
    ast.walk (or an ast.NodeVisitor) finds FunctionDef and AsyncFunctionDef
    nodes; sort by their lineno.

    >>> function_names("def a():\n    def b(): pass")
    ['a', 'b']
    """
    raise NotImplementedError


def test_function_names(impl: Callable[[str], list[str]]) -> None:
    assert impl("def a():\n    def b(): pass") == ["a", "b"]
    source = (
        "class K:\n    def m(self): pass\n"
        "async def fetch(): pass\n"
        "x = lambda: 0\n"
        "def last(): pass\n"
    )
    got = impl(source)
    assert got == ["m", "fetch", "last"], f"got {got} (lambdas have no name)"
    assert impl("x = 1") == [], "no functions gives []"


def check_function_names() -> None:
    report("5. function_names", test_function_names, function_names)


def main() -> None:
    check_extract_links()
    check_count_tags()
    check_make_email()
    check_parse_setting()
    check_function_names()


if __name__ == "__main__":
    main()
