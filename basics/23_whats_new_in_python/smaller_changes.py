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
import tempfile
from dataclasses import dataclass
from pathlib import Path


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


EXCEPT_WITHOUT_PARENS = """
for text in ["12", "twelve", None]:
    try:
        print(f"{text!r} -> {int(text)}")
    except ValueError, TypeError:
        print(f"{text!r} -> not a number")
"""


def except_demo() -> None:
    if sys.version_info >= (3, 14):
        exec(EXCEPT_WITHOUT_PARENS, {})
    else:
        print(f"`except ValueError, TypeError:` needs 3.14 (this is {version_text()}).")
        print("Before 3.14 write `except (ValueError, TypeError):`, which still works.")
        print("(Using `as error` still needs the parentheses, even on 3.14.)")


def map_strict_demo() -> None:
    names = ["ada", "grace", "linus"]
    ages = [36, 45]
    try:
        pairs = list(map(lambda n, a: f"{n}={a}", names, ages, strict=True))
        print(pairs)
    except ValueError as error:
        print(f"map(strict=True) caught the length mismatch: {error}")
    except TypeError:
        print(f"map(strict=True) needs 3.14 (this is {version_text()});")
        print("plain map() would silently drop 'linus'.")


def zstd_demo() -> None:
    try:
        from compression import zstd
    except ImportError:
        print(f"compression.zstd needs 3.14 (this is {version_text()}).")
        print("gzip, bz2 and lzma (chapter 18) work everywhere.")
        return
    data = b"hello zstandard! " * 100
    packed = zstd.compress(data)
    print(f"zstd: {len(data)} bytes -> {len(packed)} bytes")
    print(f"round trip ok: {zstd.decompress(packed) == data}")


def path_copy_move_demo() -> None:
    if not hasattr(Path, "copy"):
        print(f"Path.copy() and Path.move() need 3.14 (this is {version_text()});")
        print("use shutil.copy2() and shutil.move() instead.")
        return
    with tempfile.TemporaryDirectory() as folder:
        original = Path(folder) / "notes.txt"
        original.write_text("remember the milk\n")
        backup = original.copy(Path(folder) / "notes.bak")
        moved = backup.move(Path(folder) / "old_notes.txt")
        names = sorted(path.name for path in Path(folder).iterdir())
        print(f"copied, then moved the copy to {moved.name}: {names}")


def main() -> None:
    copy_replace_demo()
    print()
    except_demo()
    print()
    map_strict_demo()
    print()
    zstd_demo()
    print()
    path_copy_move_demo()


if __name__ == "__main__":
    main()
