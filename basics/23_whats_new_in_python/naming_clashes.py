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


import subprocess
import sys
import tempfile
from pathlib import Path


def stdlib_names_demo() -> None:
    # sys.stdlib_module_names (3.10+) lists every standard library module.
    names = sys.stdlib_module_names
    print(f"this Python knows {len(names)} standard library module names")
    for candidate in ["random", "email", "compression", "data_compression", "utils"]:
        verdict = "CLASH: pick another name" if candidate in names else "safe"
        print(f"  {candidate:<18} {verdict}")
    if "compression" not in names:
        print("('compression' only joined the list in 3.14.)")


SHOW_RANDOM = "import random; print('random came from:', random.__file__)"


def run_in(folder: str, *flags: str) -> str:
    """Run a one-liner with `folder` as the current directory."""
    result = subprocess.run(
        [sys.executable, *flags, "-c", SHOW_RANDOM],
        cwd=folder,
        capture_output=True,
        text=True,
        timeout=30,
    )
    return (result.stdout + result.stderr).strip()


def shadowing_demo() -> None:
    with tempfile.TemporaryDirectory() as folder:
        print(f"empty folder:    {Path(run_in(folder).split()[-1]).name}")
        # Now plant our own random.py next to the code that imports random.
        (Path(folder) / "random.py").write_text("__name__  # an impostor\n")
        found = run_in(folder).split()[-1]
        where = "our folder!" if Path(found).parent == Path(folder).resolve() else found
        print(f"with random.py:  {Path(found).name} from {where}")


def protection_demo() -> None:
    with tempfile.TemporaryDirectory() as folder:
        (Path(folder) / "random.py").write_text("# an impostor\n")
        # -P (3.11+) leaves the script/current folder out of sys.path.
        found = run_in(folder, "-P").split()[-1]
        safe = Path(found).parent != Path(folder).resolve()
        print(f"with python -P:  the real random module is used: {safe}")
    print("Python 3.13 also adds a hint to the error when this happens:")
    print("  consider renaming '.../random.py' since it has the same name")
    print("  as the standard library module named 'random' ...")
    print("Best fix: give your files names that are not in the standard library.")


def main() -> None:
    stdlib_names_demo()
    print()
    shadowing_demo()
    print()
    protection_demo()


if __name__ == "__main__":
    main()
