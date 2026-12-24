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


def main() -> None:
    check_turn_angle()


if __name__ == "__main__":
    main()
