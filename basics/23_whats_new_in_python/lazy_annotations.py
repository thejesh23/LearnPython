"""Lazy annotations: Python 3.14 evaluates type hints only when asked.

Before 3.14, `def f(x: Later)` evaluated `Later` the moment the function was
defined, so a class that mentioned itself (or a class defined further down)
needed quotes: `next: "Node"`. Python 3.14 (PEP 649 and PEP 749) stores the
annotations un-evaluated and works them out the first time someone looks.

The new annotationlib module reads them in three formats:

    Format.VALUE       real objects; raises NameError if a name is missing
    Format.FORWARDREF  real objects where possible, ForwardRef for the rest
    Format.STRING      the annotations as source text

Code that uses this does not work before 3.14, so it sits in source strings
and only runs on 3.14+; older versions print what they would show.
"""


import sys
import traceback


FORWARD = """
def connect(left: Node, right: Node) -> Edge:
    return Edge()

print("defined connect() before Node and Edge exist")
"""


def forward_reference_demo() -> None:
    # The same unquoted forward reference fails on 3.12/3.13, works on 3.14.
    try:
        exec(FORWARD, {})
    except NameError as error:
        message = traceback.format_exception_only(error)[-1].rstrip()
        print(f"Python {sys.version_info.major}.{sys.version_info.minor}: {message}")
        print("Before 3.14 you had to write quotes: left: 'Node'")


def run_on_314(source: str, would_print: str) -> None:
    """Run source on Python 3.14+, otherwise explain what it would print."""
    if sys.version_info >= (3, 14):
        exec(source, {})
    else:
        print("(annotationlib needs Python 3.14; it would print:)")
        print(would_print.strip("\n"))


FORMATS = """
from annotationlib import Format, get_annotations

def area(shape: Shape, scale: float = 1.0) -> float:
    return 0.0

print("STRING:    ", get_annotations(area, format=Format.STRING))
refs = get_annotations(area, format=Format.FORWARDREF)
shape = refs["shape"]
print("FORWARDREF:", type(shape).__name__, repr(shape.__forward_arg__), refs["scale"])
try:
    get_annotations(area, format=Format.VALUE)
except NameError as error:
    print("VALUE:      NameError:", error)

class Shape:
    pass

print("VALUE now:  shape ->", get_annotations(area, format=Format.VALUE)["shape"])
"""

FORMATS_OUTPUT = """
STRING:     {'shape': 'Shape', 'scale': 'float', 'return': 'float'}
FORWARDREF: ForwardRef 'Shape' <class 'float'>
VALUE:      NameError: name 'Shape' is not defined
VALUE now:  shape -> <class 'Shape'>
"""


def formats_demo() -> None:
    run_on_314(FORMATS, FORMATS_OUTPUT)


SELF_REFERENCE = """
from annotationlib import get_annotations

class Node:
    value: int
    next: Node | None = None   # mentions itself, no quotes

print(get_annotations(Node))
"""

SELF_REFERENCE_OUTPUT = """
{'value': <class 'int'>, 'next': Node | None}
"""


def self_reference_demo() -> None:
    run_on_314(SELF_REFERENCE, SELF_REFERENCE_OUTPUT)


FUTURE = """
from __future__ import annotations

def connect(left: Node, right: Node) -> Edge:
    return None

print(connect.__annotations__)
"""


def future_import_demo() -> None:
    # The old opt-in (PEP 563) works on every version, but turns every hint
    # into a plain string. 3.14's lazy annotations give real objects instead,
    # and the __future__ import is expected to be deprecated eventually.
    print("with `from __future__ import annotations` (any version):")
    exec(FUTURE, {})


def main() -> None:
    forward_reference_demo()
    print()
    formats_demo()
    print()
    self_reference_demo()
    print()
    future_import_demo()


if __name__ == "__main__":
    main()
