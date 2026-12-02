"""Structuring a GUI app — a temperature converter with a model/view split.

    model   plain Python: parse the input, convert, remember history
    view    tkinter widgets: show the model, pass user actions to it

The view is thin and boring on purpose. Everything that can go wrong (bad
input, rounding, which way to convert) lives in the model, and the model is
tested right here with no window. That is how real GUI apps stay testable.

    python3 basics/24_gui_and_graphics/gui_app_structure.py          # tests
    python3 basics/24_gui_and_graphics/gui_app_structure.py --gui    # window
"""


def c_to_f(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def formulas_demo() -> None:
    for c in (-40, 0, 37, 100):
        print(f"{c:>5} C = {c_to_f(c):6.1f} F")
    print(f"   98.6 F = {f_to_c(98.6):.1f} C  (and -40 is the same in both)")


class ConverterModel:
    """Everything the window needs to know, as plain strings and lists."""

    def __init__(self) -> None:
        self.to_fahrenheit = True
        self.history: list[str] = []

    def toggle(self) -> None:
        self.to_fahrenheit = not self.to_fahrenheit

    def units(self) -> tuple[str, str]:
        return ("C", "F") if self.to_fahrenheit else ("F", "C")

    def convert(self, text: str) -> str:
        """Turn what the user typed into the text the result label shows."""
        try:
            value = float(text.strip().replace(",", "."))
        except ValueError:
            return f"{text.strip() or 'nothing'!r} is not a number"
        source, target = self.units()
        if source == "C" and value < -273.15 or source == "F" and value < -459.67:
            return "colder than absolute zero"
        result = c_to_f(value) if self.to_fahrenheit else f_to_c(value)
        line = f"{value:g} {source} = {result:.1f} {target}"
        self.history.append(line)
        return line


def model_demo() -> None:
    model = ConverterModel()
    for typed in ("100", " 21,5 ", "hot", ""):
        print(f"  typed {typed!r:<9} -> {model.convert(typed)}")
    model.toggle()
    print(f"  after toggle, units are {model.units()}")
    print(f"  typed '212'     -> {model.convert('212')}")
    print(f"history: {model.history}")


def test_model() -> int:
    """Check the model the way a button press would use it."""
    cases = [
        (True, "0", "0 C = 32.0 F"),
        (True, "-40", "-40 C = -40.0 F"),
        (True, "abc", "'abc' is not a number"),
        (True, "-300", "colder than absolute zero"),
        (False, "212", "212 F = 100.0 C"),
        (False, "98.6", "98.6 F = 37.0 C"),
    ]
    for to_f, typed, expected in cases:
        model = ConverterModel()
        model.to_fahrenheit = to_f
        got = model.convert(typed)
        assert got == expected, f"{typed!r}: expected {expected!r}, got {got!r}"
    model = ConverterModel()
    model.convert("oops")
    assert model.history == [], "bad input must not go into the history"
    return len(cases) + 1


def tests_demo() -> None:
    print(f"model tests: {test_model()} checks passed, no window needed")


def main() -> None:
    formulas_demo()
    print()
    model_demo()
    print()
    tests_demo()


if __name__ == "__main__":
    main()
