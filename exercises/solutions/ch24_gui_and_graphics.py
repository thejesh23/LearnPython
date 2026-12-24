"""Solutions: GUI and graphics (chapter 24).

Worked answers for exercises/ch24_gui_and_graphics.py. Try each exercise
yourself before reading its solution; the struggle is where the learning
happens.

This file reuses the test functions from the exercise file, so running it
checks these solutions exactly the way your own code is checked:

    python exercises/solutions/ch24_gui_and_graphics.py

Every line should say [solved]. Your answer does not need to match these
line by line; if the tests pass, it is a valid solution.
"""


import runpy
import string
from pathlib import Path


# Run the exercise file as a module (its main() does not run) to reuse its
# report() helper and test_... functions.
EXERCISES = runpy.run_path(
    str(Path(__file__).resolve().parent.parent / "ch24_gui_and_graphics.py")
)
report = EXERCISES["report"]


def turn_angle(sides: int) -> float:
    if sides < 3:
        raise ValueError(f"a polygon needs at least 3 sides, got {sides}")
    return 360 / sides  # / always gives a float, even for 360 / 4


def check_turn_angle() -> None:
    report("1. turn_angle", EXERCISES["test_turn_angle"], turn_angle)


def square_path(x: int, y: int, size: int) -> list[tuple[int, int]]:
    # Headings east, north, west, south as (dx, dy) steps: each left(90)
    # moves on to the next one.
    points = [(x, y)]
    for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        x, y = x + dx * size, y + dy * size
        points.append((x, y))
    return points


def check_square_path() -> None:
    report("2. square_path", EXERCISES["test_square_path"], square_path)


Segment = tuple[tuple[float, float], tuple[float, float]]


def bounding_box(segments: list[Segment]) -> tuple[float, float, float, float]:
    if not segments:
        raise ValueError("no segments to frame")
    points = [point for segment in segments for point in segment]
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    return min(xs), min(ys), max(xs), max(ys)


def check_bounding_box() -> None:
    report("3. bounding_box", EXERCISES["test_bounding_box"], bounding_box)


class TemperatureModel:
    def __init__(self) -> None:
        self.to_fahrenheit = True

    def toggle(self) -> None:
        self.to_fahrenheit = not self.to_fahrenheit

    def convert(self, text: str) -> str:
        try:
            value = float(text.strip())
        except ValueError:  # the window shows a message instead of crashing
            return "not a number"
        if self.to_fahrenheit:
            return f"{value:g} C = {value * 9 / 5 + 32:.1f} F"
        return f"{value:g} F = {(value - 32) * 5 / 9:.1f} C"


def check_temperature_model() -> None:
    report("4. TemperatureModel", EXERCISES["test_temperature_model"],
           TemperatureModel)


def parse_colour(text: str) -> tuple[int, int, int]:
    digits = text[1:]
    # int(..., 16) alone would accept "-1" or " 1", so check every character.
    if (not text.startswith("#") or len(digits) != 6
            or not all(char in string.hexdigits for char in digits)):
        raise ValueError(f"expected '#rrggbb', got {text!r}")
    return int(digits[0:2], 16), int(digits[2:4], 16), int(digits[4:6], 16)


def check_parse_colour() -> None:
    report("5. parse_colour", EXERCISES["test_parse_colour"], parse_colour)


def main() -> None:
    check_turn_angle()
    check_square_path()
    check_bounding_box()
    check_temperature_model()
    check_parse_colour()


if __name__ == "__main__":
    main()
