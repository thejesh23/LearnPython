"""Practice: GUI and graphics (chapter 24).

How to work through this file:
  1. Read an exercise's docstring, then replace each `raise NotImplementedError`
     line in it with your own code.
  2. Run the file:  python exercises/ch24_gui_and_graphics.py
  3. Every exercise prints one line:
         [solved]                 all checks passed
         [not yet] <message>      a check failed; the message says which one
         [todo] not attempted     the stub still raises NotImplementedError
  4. Aim for all [solved]. The test_... function under each exercise shows
     exactly what is checked; read it when a message is unclear, but do not
     edit it.

These are the pure-logic parts of drawing programs and GUI apps, so no window
ever opens. Stuck? Worked solutions are in
exercises/solutions/ch24_gui_and_graphics.py: try first, peek second.
The lessons for this chapter are in basics/24_gui_and_graphics/.
"""


from collections.abc import Callable
from typing import Any


def verdict(error: BaseException) -> str:
    """Turn the exception a test raised into a short status."""
    # A stub raises NotImplementedError. Other errors may wrap it, so follow
    # the chain of causes (and look inside exception groups) before deciding.
    link: BaseException | None = error
    for _ in range(20):
        if link is None:
            break
        if isinstance(link, NotImplementedError):
            return "[todo] not attempted"
        if isinstance(link, BaseExceptionGroup) and link.subgroup(
            NotImplementedError
        ):
            return "[todo] not attempted"
        link = link.__cause__ or link.__context__
    if isinstance(error, AssertionError):
        return f"[not yet] {str(error) or 'a check failed'}"
    return f"[not yet] {type(error).__name__}: {error}"


def report(title: str, test: Callable[[Any], None], impl: Any) -> None:
    """Run one test against one implementation and print a one-line status."""
    try:
        test(impl)
        status = "[solved]"
    except KeyboardInterrupt:
        raise
    except BaseException as error:  # never crash: one line per exercise
        status = verdict(error)
    print(f"{title:<40} {status}")


# --- Exercise 1 -------------------------------------------------------------

def turn_angle(sides: int) -> float:
    """How many degrees a turtle turns at each corner of a regular polygon.

    Over the whole shape the turtle turns once around: 360 degrees. A shape
    needs at least 3 sides; for fewer, raise ValueError.

    >>> turn_angle(4)
    90.0
    """
    raise NotImplementedError


def test_turn_angle(impl: Callable[[int], float]) -> None:
    for sides, expected in [(3, 120.0), (4, 90.0), (6, 60.0), (8, 45.0)]:
        got = impl(sides)
        assert got == expected, f"turn_angle({sides}) gave {got}, not {expected}"
    assert abs(impl(7) - 51.428571) < 1e-5, f"turn_angle(7) gave {impl(7)}"
    for bad in (2, 0, -5):
        try:
            impl(bad)
        except ValueError:
            continue
        raise AssertionError(f"turn_angle({bad}) should raise ValueError")


def check_turn_angle() -> None:
    report("1. turn_angle", test_turn_angle, turn_angle)


# --- Exercise 2 -------------------------------------------------------------

def square_path(x: int, y: int, size: int) -> list[tuple[int, int]]:
    """The corners a turtle visits drawing a square, in order.

    The turtle starts at (x, y) facing east (x grows) and repeats
    "forward(size), left(90)" four times; left turns go anticlockwise, so it
    heads north (y grows) next. Return all 5 points, start and end included.

    >>> square_path(0, 0, 10)
    [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]
    """
    raise NotImplementedError


def test_square_path(impl: Callable[[int, int, int], list[tuple[int, int]]]) -> None:
    got = impl(0, 0, 10)
    expected = [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]
    assert got == expected, f"square_path(0, 0, 10) gave {got}"
    got = impl(5, -2, 3)
    expected = [(5, -2), (8, -2), (8, 1), (5, 1), (5, -2)]
    assert got == expected, f"square_path(5, -2, 3) gave {got}"
    assert impl(1, 1, 0) == [(1, 1)] * 5, "size 0 stays on the spot"


def check_square_path() -> None:
    report("2. square_path", test_square_path, square_path)


# --- Exercise 3 -------------------------------------------------------------

Segment = tuple[tuple[float, float], tuple[float, float]]


def bounding_box(segments: list[Segment]) -> tuple[float, float, float, float]:
    """The smallest box holding every drawn line: (min_x, min_y, max_x, max_y).

    Each segment is ((x1, y1), (x2, y2)). With no segments there is nothing
    to frame: raise ValueError.

    >>> bounding_box([((0, 0), (4, 1)), ((4, 1), (-2, 3))])
    (-2, 0, 4, 3)
    """
    raise NotImplementedError


def test_bounding_box(impl: Callable[[list[Segment]], tuple]) -> None:
    got = impl([((0, 0), (4, 1)), ((4, 1), (-2, 3))])
    assert got == (-2, 0, 4, 3), f"got {got}"
    got = impl([((5, 5), (5, 5))])
    assert got == (5, 5, 5, 5), f"a single point gives a zero-size box, got {got}"
    got = impl([((1.5, -1), (0, 2)), ((10, 0), (3, -7))])
    assert got == (0, -7, 10, 2), f"got {got}"
    try:
        impl([])
    except ValueError:
        pass
    else:
        raise AssertionError("no segments should raise ValueError")


def check_bounding_box() -> None:
    report("3. bounding_box", test_bounding_box, bounding_box)


# --- Exercise 4 -------------------------------------------------------------

class TemperatureModel:
    """The model behind a converter window: no tkinter needed.

    - to_fahrenheit starts True (Celsius in, Fahrenheit out).
    - toggle() flips the direction.
    - convert(text) strips the text, parses it as a float and returns a
      string like "100 C = 212.0 F" (input with :g, result with :.1f), or
      "F" and "C" swapped when converting the other way.
      Text that is not a number returns "not a number" instead of raising.
    Formulas: F = C * 9 / 5 + 32 and C = (F - 32) * 5 / 9.
    """

    def __init__(self) -> None:
        raise NotImplementedError

    def toggle(self) -> None:
        raise NotImplementedError

    def convert(self, text: str) -> str:
        raise NotImplementedError


def test_temperature_model(impl: type) -> None:
    model = impl()
    assert model.to_fahrenheit is True, "start by converting C to F"
    for typed, expected in [("100", "100 C = 212.0 F"), (" -40 ", "-40 C = -40.0 F"),
                            ("37", "37 C = 98.6 F"), ("warm", "not a number"),
                            ("", "not a number")]:
        got = model.convert(typed)
        assert got == expected, f"convert({typed!r}) gave {got!r}, not {expected!r}"
    model.toggle()
    assert model.to_fahrenheit is False, "toggle() should flip to_fahrenheit"
    got = model.convert("212")
    assert got == "212 F = 100.0 C", f"after toggle, convert('212') gave {got!r}"
    model.toggle()
    assert model.convert("0") == "0 C = 32.0 F", "toggling twice goes back"


def check_temperature_model() -> None:
    report("4. TemperatureModel", test_temperature_model, TemperatureModel)


# --- Exercise 5 -------------------------------------------------------------

def parse_colour(text: str) -> tuple[int, int, int]:
    """Turn a "#rrggbb" colour (as tkinter and turtle accept) into (r, g, b).

    Each pair is a hex number from 00 to ff: int(pair, 16) reads it. Upper
    or lower case are both fine. Anything not exactly "#" plus 6 hex digits
    raises ValueError.

    >>> parse_colour("#ff8000")
    (255, 128, 0)
    """
    raise NotImplementedError


def test_parse_colour(impl: Callable[[str], tuple[int, int, int]]) -> None:
    cases = [("#ff8000", (255, 128, 0)), ("#000000", (0, 0, 0)),
             ("#FFFFFF", (255, 255, 255)), ("#1a2B3c", (26, 43, 60))]
    for text, expected in cases:
        got = impl(text)
        assert got == expected, f"parse_colour({text!r}) gave {got}"
    for bad in ("ff8000", "#ff800", "#ff80000", "#gg0000", "", "#-10000"):
        try:
            impl(bad)
        except ValueError:
            continue
        raise AssertionError(f"parse_colour({bad!r}) should raise ValueError")


def check_parse_colour() -> None:
    report("5. parse_colour", test_parse_colour, parse_colour)


def main() -> None:
    check_turn_angle()
    check_square_path()
    check_bounding_box()
    check_temperature_model()
    check_parse_colour()


if __name__ == "__main__":
    main()
