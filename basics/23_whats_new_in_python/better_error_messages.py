"""Better error messages: how recent Pythons help you fix mistakes faster.

Every release since 3.10 has made error messages friendlier:

    3.10+   "Did you mean: 'print'?" for misspelled names and attributes
    3.12+   suggestions for `from module import nmae` and missing `self.`
    3.13    coloured tracebacks in the terminal, and a hint when your own
            file shadows a standard library module (see naming_clashes.py)
    3.14    "Did you mean 'while'?" for misspelled keywords, and a clear
            message when `elif` comes after `else`

Each demo catches an error and prints only its message line with
traceback.format_exception_only(), so you can compare versions side by side.
The exact wording depends on which Python runs this file.
"""


import sys
import traceback


def last_line(error: BaseException) -> str:
    """The final line of the message Python would print for this error."""
    return traceback.format_exception_only(error)[-1].rstrip()


def run_and_show(label: str, source: str) -> None:
    """Run a snippet, catch whatever it raises, and print the message."""
    try:
        exec(source, {})
    except Exception as error:
        print(f"{label:<22} {last_line(error)}")
    else:
        print(f"{label:<22} (no error)")


def name_suggestions_demo() -> None:
    version = ".".join(str(part) for part in sys.version_info[:3])
    print(f"Running on Python {version}")
    run_and_show("misspelled builtin:", "prnt('hi')")
    run_and_show("misspelled variable:", "total = 3\nprint(totl)")
    run_and_show("misspelled attribute:", "'abc'.uper()")


def import_and_self_demo() -> None:
    # 3.12 added suggestions for names imported from a module...
    run_and_show("import typo:", "from math import sqr")
    # ...and a nudge when a method forgets `self.` in front of an attribute.
    source = (
        "class Counter:\n"
        "    def __init__(self):\n"
        "        self.count = 0\n"
        "    def bump(self):\n"
        "        count += 1\n"
        "Counter().bump()\n"
    )
    run_and_show("forgot self.:", source)


def syntax_line(source: str) -> str:
    """Compile source (never run it) and return the SyntaxError message."""
    try:
        compile(source, "<demo>", "exec")
    except SyntaxError as error:
        return last_line(error)
    return "(compiled fine)"


def keyword_typos_demo() -> None:
    cases = {
        "misspelled while:": "whille True:\n    pass\n",
        "misspelled import:": "improt os\n",
        "elif after else:": (
            "if x:\n    pass\nelse:\n    pass\nelif y:\n    pass\n"
        ),
    }
    for label, source in cases.items():
        print(f"{label:<22} {syntax_line(source)}")
    if sys.version_info < (3, 14):
        print("Python 3.14 adds hints here, for example:")
        print("    SyntaxError: invalid syntax. Did you mean 'while'?")
        print("    SyntaxError: 'elif' block follows an 'else' block")


def colour_demo() -> None:
    # Colour is only used when the output is a real terminal, so a log file
    # or a pipe never fills up with escape codes.
    print("3.13 colours tracebacks when printing to a terminal.")
    print("Turn colour off with the environment variable NO_COLOR=1,")
    print("or force it on (for example in CI) with FORCE_COLOR=1.")
    print(f"Is this output a terminal right now? {sys.stdout.isatty()}")


def main() -> None:
    name_suggestions_demo()
    print()
    import_and_self_demo()
    print()
    keyword_typos_demo()
    print()
    colour_demo()


if __name__ == "__main__":
    main()
