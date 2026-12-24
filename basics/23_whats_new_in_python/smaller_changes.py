"""Smaller changes in Python 3.13 and 3.14 that you will meet in real code.

    3.13   copy.replace() makes a changed copy of dataclasses, named tuples...
    3.14   `except A, B:` without parentheses (PEP 758)
    3.14   map(..., strict=True) like zip(..., strict=True)
    3.14   compression package, including compression.zstd (Zstandard)
    3.14   Path.copy() and Path.move() in pathlib

Every demo checks the version (or whether the feature exists) first, so this
file runs on 3.12 too and says what you are missing.
"""


import copy
import sys
from dataclasses import dataclass


def version_text() -> str:
    return f"{sys.version_info.major}.{sys.version_info.minor}"


@dataclass(frozen=True)
class Point:
    x: int
    y: int


def copy_replace_demo() -> None:
    start = Point(1, 2)
    if hasattr(copy, "replace"):
        moved = copy.replace(start, y=5)  # works on anything with __replace__
        print(f"copy.replace({start}, y=5) -> {moved}")
    else:
        print(f"copy.replace needs 3.13 (this is {version_text()});")
        print("dataclasses.replace(start, y=5) does the same for dataclasses.")


def main() -> None:
    copy_replace_demo()


if __name__ == "__main__":
    main()
