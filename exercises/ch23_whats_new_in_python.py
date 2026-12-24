"""Practice: what's new in Python 3.13 and 3.14 (chapter 23).

How to work through this file:
  1. Read an exercise's docstring, then replace each `raise NotImplementedError`
     line in it with your own code.
  2. Run the file:  python exercises/ch23_whats_new_in_python.py
  3. Every exercise prints one line:
         [solved]                 all checks passed
         [not yet] <message>      a check failed; the message says which one
         [todo] not attempted     the stub still raises NotImplementedError
  4. Aim for all [solved]. The test_... function under each exercise shows
     exactly what is checked; read it when a message is unclear, but do not
     edit it.

Every exercise works on Python 3.12 and newer: they rebuild small pieces of
the new features with tools that already exist. Stuck? Worked solutions are
in exercises/solutions/ch23_whats_new_in_python.py: try first, peek second.
The lessons for this chapter are in basics/23_whats_new_in_python/.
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

def suggest_name(name: str, known: list[str]) -> str | None:
    """Suggest the closest known name, the way "Did you mean...?" does.

    difflib.get_close_matches(name, known, n=1, cutoff=0.6) returns a list
    with at most one close match. Return that match, or None if there is
    none. An exact match is its own best suggestion.

    >>> suggest_name("prnt", ["print", "input", "len"])
    'print'
    """
    raise NotImplementedError


def test_suggest_name(impl: Callable[[str, list[str]], str | None]) -> None:
    builtins = ["print", "input", "len", "range", "sorted"]
    got = impl("prnt", builtins)
    assert got == "print", f"'prnt' should suggest 'print', got {got!r}"
    got = impl("rnage", builtins)
    assert got == "range", f"'rnage' should suggest 'range', got {got!r}"
    got = impl("xyz", builtins)
    assert got is None, f"'xyz' is close to nothing, got {got!r}"
    assert impl("len", builtins) == "len", "an exact match suggests itself"
    assert impl("prnt", []) is None, "no known names means no suggestion"


def check_suggest_name() -> None:
    report("1. suggest_name", test_suggest_name, suggest_name)


# --- Exercise 2 -------------------------------------------------------------

def clashes_with_stdlib(filename: str) -> bool:
    """True if a file or folder with this name would hide a stdlib module.

    Drop a trailing ".py", keep only the part before the first "." (for
    "email.parser" that is "email"), and look it up in
    sys.stdlib_module_names.

    >>> clashes_with_stdlib("random.py")
    True
    >>> clashes_with_stdlib("my_game.py")
    False
    """
    raise NotImplementedError


def test_clashes_with_stdlib(impl: Callable[[str], bool]) -> None:
    for name in ["random.py", "json", "email.parser", "string.py", "csv.py"]:
        assert impl(name) is True, f"{name!r} clashes with the standard library"
    for name in ["my_game.py", "data_compression", "utils.py", "randomness.py"]:
        assert impl(name) is False, f"{name!r} is a safe name"


def check_clashes_with_stdlib() -> None:
    report("2. clashes_with_stdlib", test_clashes_with_stdlib, clashes_with_stdlib)


# --- Exercise 3 -------------------------------------------------------------

def split_template(text: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Split "Hi {name}!" into its fixed strings and its field names.

    This is how a t-string is stored: always one more string than fields,
    with "" where two fields touch or a field is at either end. Fields are
    a name made of letters, digits and _ inside braces. re.split() with a
    capturing group around the name returns strings and names alternately.

    >>> split_template("Hi {name}!")
    (('Hi ', '!'), ('name',))
    """
    raise NotImplementedError


def test_split_template(
    impl: Callable[[str], tuple[tuple[str, ...], tuple[str, ...]]],
) -> None:
    got = impl("Hi {name}!")
    assert got == (("Hi ", "!"), ("name",)), f"got {got}"
    got = impl("{a}{b}")
    assert got == (("", "", ""), ("a", "b")), f"touching fields: got {got}"
    got = impl("no fields")
    assert got == (("no fields",), ()), f"plain text: got {got}"
    strings, names = impl("x={x}, y={y_2}")
    assert len(strings) == len(names) + 1, "one more string than names"
    assert names == ("x", "y_2"), f"names: got {names}"


def check_split_template() -> None:
    report("3. split_template", test_split_template, split_template)


# --- Exercise 4 -------------------------------------------------------------

def render_escaped(strings: tuple[str, ...], values: tuple[object, ...]) -> str:
    """Join template parts, HTML-escaping every value but not the strings.

    This is what a t-string HTML renderer does: strings[0], escaped
    values[0], strings[1], ... strings[-1]. Convert each value with str()
    and escape it with html.escape(). If there is not exactly one more
    string than values, raise ValueError.

    >>> render_escaped(("<p>", "</p>"), ("<b>hi</b>",))
    '<p>&lt;b&gt;hi&lt;/b&gt;</p>'
    """
    raise NotImplementedError


def test_render_escaped(
    impl: Callable[[tuple[str, ...], tuple[object, ...]], str],
) -> None:
    got = impl(("<p>", "</p>"), ("<b>hi</b>",))
    assert got == "<p>&lt;b&gt;hi&lt;/b&gt;</p>", f"got {got!r}"
    got = impl(("Total: ", " & ", ""), (3, "A&B"))
    assert got == "Total: 3 & A&amp;B", f"our own text stays as is, got {got!r}"
    assert impl(("plain",), ()) == "plain", "no values: just the string"
    try:
        impl(("a", "b"), ())
    except ValueError:
        pass
    else:
        raise AssertionError("2 strings and 0 values should raise ValueError")


def check_render_escaped() -> None:
    report("4. render_escaped", test_render_escaped, render_escaped)


# --- Exercise 5 -------------------------------------------------------------

# The Python version each feature first appeared in.
FEATURES = {
    "walrus operator": (3, 8),
    "match statement": (3, 10),
    "type statement": (3, 12),
    "new REPL": (3, 13),
    "copy.replace": (3, 13),
    "t-strings": (3, 14),
    "except without parentheses": (3, 14),
}


def features_for(version: str) -> list[str]:
    """Names from FEATURES available in `version`, sorted alphabetically.

    version looks like "3.13" or "3.14.2": compare only (major, minor) as a
    tuple of ints. Anything that is not at least "major.minor" made of
    digits (like "three" or "3") should raise ValueError.

    >>> features_for("3.12.4")
    ['match statement', 'type statement', 'walrus operator']
    """
    raise NotImplementedError


def test_features_for(impl: Callable[[str], list[str]]) -> None:
    got = impl("3.12.4")
    expected = ["match statement", "type statement", "walrus operator"]
    assert got == expected, f"3.12.4: expected {expected}, got {got}"
    got = impl("3.14")
    assert got == sorted(FEATURES), f"3.14 has everything, got {got}"
    got = impl("3.13.0")
    assert "copy.replace" in got and "t-strings" not in got, f"3.13.0: got {got}"
    assert impl("3.7") == [], "3.7 predates every feature in the table"
    for bad in ["three", "3", "3.x"]:
        try:
            impl(bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad!r} is not a version: raise ValueError")


def check_features_for() -> None:
    report("5. features_for", test_features_for, features_for)


def main() -> None:
    check_suggest_name()
    check_clashes_with_stdlib()
    check_split_template()
    check_render_escaped()
    check_features_for()


if __name__ == "__main__":
    main()
