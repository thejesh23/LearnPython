"""Solutions: what's new in Python 3.13 and 3.14 (chapter 23).

Worked answers for exercises/ch23_whats_new_in_python.py. Try each exercise
yourself before reading its solution; the struggle is where the learning
happens.

This file reuses the test functions from the exercise file, so running it
checks these solutions exactly the way your own code is checked:

    python exercises/solutions/ch23_whats_new_in_python.py

Every line should say [solved]. Your answer does not need to match these
line by line; if the tests pass, it is a valid solution.
"""


import difflib
import html
import re
import runpy
import sys
from pathlib import Path


# Run the exercise file as a module (its main() does not run) to reuse its
# report() helper and test_... functions.
EXERCISES = runpy.run_path(
    str(Path(__file__).resolve().parent.parent / "ch23_whats_new_in_python.py")
)
report = EXERCISES["report"]


def suggest_name(name: str, known: list[str]) -> str | None:
    # Python's own suggestions use a similar "how many edits apart" idea.
    matches = difflib.get_close_matches(name, known, n=1, cutoff=0.6)
    return matches[0] if matches else None


def check_suggest_name() -> None:
    report("1. suggest_name", EXERCISES["test_suggest_name"], suggest_name)


def clashes_with_stdlib(filename: str) -> bool:
    name = filename.removesuffix(".py")
    top = name.split(".")[0]  # "email.parser" lives inside the email package
    return top in sys.stdlib_module_names


def check_clashes_with_stdlib() -> None:
    report(
        "2. clashes_with_stdlib",
        EXERCISES["test_clashes_with_stdlib"],
        clashes_with_stdlib,
    )


def split_template(text: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    # With a capturing group, re.split keeps the captured names in the
    # result: [string, name, string, name, ..., string].
    pieces = re.split(r"\{(\w+)\}", text)
    return tuple(pieces[0::2]), tuple(pieces[1::2])


def check_split_template() -> None:
    report("3. split_template", EXERCISES["test_split_template"], split_template)


def render_escaped(strings: tuple[str, ...], values: tuple[object, ...]) -> str:
    if len(strings) != len(values) + 1:
        raise ValueError(f"{len(strings)} strings need {len(strings) - 1} values")
    parts = [strings[0]]
    for value, text in zip(values, strings[1:], strict=True):
        parts.append(html.escape(str(value)))  # only the values are escaped
        parts.append(text)
    return "".join(parts)


def check_render_escaped() -> None:
    report("4. render_escaped", EXERCISES["test_render_escaped"], render_escaped)


def features_for(version: str) -> list[str]:
    parts = version.split(".")
    if len(parts) < 2 or not all(part.isdigit() for part in parts[:2]):
        raise ValueError(f"not a version: {version!r}")
    wanted = (int(parts[0]), int(parts[1]))  # tuples compare item by item
    features = EXERCISES["FEATURES"]
    return sorted(name for name, since in features.items() if since <= wanted)


def check_features_for() -> None:
    report("5. features_for", EXERCISES["test_features_for"], features_for)


def main() -> None:
    check_suggest_name()
    check_clashes_with_stdlib()
    check_split_template()
    check_render_escaped()
    check_features_for()


if __name__ == "__main__":
    main()
