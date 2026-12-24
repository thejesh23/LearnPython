"""Naming clashes: when your file or folder hides a standard library module.

`import random` searches the folders in sys.path in order, and the folder of
the script you ran (or the current folder, for `python -c` and the REPL)
comes first. So a file of yours called random.py wins over the real one,
and the "real" import mysteriously breaks.

New Python releases add new standard library modules, so a name that was
safe yesterday can clash tomorrow. That happened in this very repository:
we had a folder called `compression/`, and Python 3.14 added a standard
library package called `compression` (home of compression.zstd). We renamed
our folder to `data_compression/` so the two can never be confused.
"""


import sys


def stdlib_names_demo() -> None:
    # sys.stdlib_module_names (3.10+) lists every standard library module.
    names = sys.stdlib_module_names
    print(f"this Python knows {len(names)} standard library module names")
    for candidate in ["random", "email", "compression", "data_compression", "utils"]:
        verdict = "CLASH: pick another name" if candidate in names else "safe"
        print(f"  {candidate:<18} {verdict}")
    if "compression" not in names:
        print("('compression' only joined the list in 3.14.)")


def main() -> None:
    stdlib_names_demo()


if __name__ == "__main__":
    main()
