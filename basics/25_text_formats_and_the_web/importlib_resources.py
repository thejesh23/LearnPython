"""`importlib.resources` — reading data files that ship inside a package.

A package often needs non-code files: templates, word lists, sample data.
Building paths from __file__ breaks when the package is installed as a zip
or wheel. importlib.resources asks the import system instead:

    files("pkg")                    a Traversable for the package folder
    files("pkg") / "data.txt"       a file inside it
    .read_text() / .read_bytes()    read it
    as_file(resource)               a real filesystem path, when you need one
"""


import sys
import tempfile
from importlib.resources import as_file, files
from pathlib import Path


def stdlib_demo() -> None:
    package = files("email")  # any importable package works
    data_files = sorted(
        item.name for item in package.iterdir()
        if not item.name.endswith(".py") and item.name != "__pycache__"
    )
    print(f"non-code entries in the email package: {data_files}")
    python_files = sum(1 for item in package.iterdir() if item.name.endswith(".py"))
    print(f"plus {python_files} .py modules")


def read_text_demo() -> None:
    # The email package ships a design note, architecture.rst, as a resource.
    note = files("email") / "architecture.rst"
    text = note.read_text(encoding="utf-8")
    print(f"{note.name}: {len(text.splitlines())} lines")
    for line in text.splitlines()[:3]:
        print(f"  | {line}")


def as_file_demo() -> None:
    # Some APIs insist on a real path (a C library, a subprocess). as_file
    # gives one, extracting to a temporary file first if it has to.
    note = files("email") / "architecture.rst"
    with as_file(note) as path:
        print(f"real path exists: {path.exists()}, suffix: {path.suffix}")
        print(f"size on disk: {path.stat().st_size > 0}")


def own_package_demo() -> None:
    with tempfile.TemporaryDirectory() as folder:
        package = Path(folder, "plantdb")
        (package / "data").mkdir(parents=True)
        (package / "__init__.py").write_text("", encoding="utf-8")
        (package / "data" / "plants.csv").write_text(
            "name,days\ntomato,70\nbasil,30\n", encoding="utf-8"
        )
        sys.path.insert(0, folder)  # make plantdb importable
        try:
            csv_file = files("plantdb") / "data" / "plants.csv"
            for row in csv_file.read_text(encoding="utf-8").splitlines():
                print(f"  {row}")
        finally:
            sys.path.remove(folder)
            sys.modules.pop("plantdb", None)
    print("temporary package removed")


PYPROJECT = """
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "plantdb"
version = "0.1.0"

[tool.setuptools.package-data]
plantdb = ["data/*.csv"]
"""


def packaging_demo() -> None:
    print("To ship data files, tell the build backend to include them:")
    print(PYPROJECT.rstrip())
    print("Then code reads them with files('plantdb') / 'data' / 'plants.csv',")
    print("which works from a source checkout, a wheel or a zip alike.")


def main() -> None:
    stdlib_demo()
    print()
    read_text_demo()
    print()
    as_file_demo()
    print()
    own_package_demo()
    print()
    packaging_demo()


if __name__ == "__main__":
    main()
