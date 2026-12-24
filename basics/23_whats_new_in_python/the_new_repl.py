"""The new interactive interpreter (REPL) that arrived in Python 3.13.

Type `python3` with no file and you get the REPL: a prompt (>>>) where each
line runs as soon as you press Enter. Python 3.13 replaced the old one with a
new REPL (based on PyPy's) that is much nicer to use:

    multiline editing   edit a whole function block, not one line at a time
    F1                  interactive help browser
    F2                  history view without the >>> prompts (easy to copy)
    F3                  paste mode for pasting large blocks of code
    exit / quit         work without parentheses
    colour              prompts and tracebacks in colour

This file cannot be interactive (it runs top to bottom), so it explains the
features and checks what your Python has. Try them yourself in `python3`.
"""


import importlib.util
import sys


KEYS = [
    ("F1", "help browser", "type a topic like `str` or `for`; q to leave"),
    ("F2", "history view", "your past input without >>> or ... prompts"),
    ("F3", "paste mode", "paste a big block, then F3 again to run it"),
    ("Up / Down", "whole blocks", "recall a full `def` or `for` block at once"),
    ("exit", "leave", "no () needed any more; Ctrl-D also works"),
]


def keys_table() -> None:
    print(f"{'Key':<10} {'Feature':<14} What it does")
    print(f"{'-' * 10} {'-' * 14} {'-' * 44}")
    for key, feature, detail in KEYS:
        print(f"{key:<10} {feature:<14} {detail}")


def which_repl() -> None:
    has_new = importlib.util.find_spec("_pyrepl") is not None
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    if has_new:
        print(f"Python {version} ships the new REPL (the _pyrepl module).")
    else:
        print(f"Python {version} has only the classic REPL; 3.13+ has the new one.")


def main() -> None:
    keys_table()
    print()
    which_repl()


if __name__ == "__main__":
    main()
