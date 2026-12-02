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


def main() -> None:
    formulas_demo()


if __name__ == "__main__":
    main()
