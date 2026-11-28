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


def main() -> None:
    forward_reference_demo()


if __name__ == "__main__":
    main()
