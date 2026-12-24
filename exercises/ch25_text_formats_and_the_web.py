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


def main() -> None:
    check_extract_links()


if __name__ == "__main__":
    main()
