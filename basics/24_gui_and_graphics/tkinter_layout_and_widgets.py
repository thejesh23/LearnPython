"""tkinter layout and widgets — pack, grid, Entry, StringVar, Listbox, Checkbutton.

    pack()         stack widgets top to bottom (or side by side)
    grid()         place widgets in rows and columns, like a table
    Entry          a one-line text box
    StringVar      a box holding a string that widgets read and write
    Listbox        a list to pick from; curselection() gives chosen indexes
    Checkbutton    a tick box, usually tied to a BooleanVar

The example is a sign-up form. Its rules (what counts as valid) live in a
plain class, tested here without a window. Pass --gui to open the form.
"""


from collections.abc import Callable
from dataclasses import dataclass


def sketch_grid(cells: list[tuple[int, int, str]], width: int = 14) -> str:
    """Draw where grid(row=, column=) would put each widget."""
    rows = 1 + max(row for row, _, _ in cells)
    cols = 1 + max(col for _, col, _ in cells)
    table = [[""] * cols for _ in range(rows)]
    for row, col, text in cells:
        table[row][col] = text
    border = "+" + "+".join("-" * width for _ in range(cols)) + "+"
    lines = [border]
    for line in table:
        lines.append("|" + "|".join(f"{text:^{width}}" for text in line) + "|")
        lines.append(border)
    return "\n".join(lines)


def layout_demo() -> None:
    print("pack() stacks: each widget goes under the previous one.")
    for name in ("Label", "Entry", "Button"):
        print(f"  [{name:^12}]")
    print("grid() places each widget in a cell (row, column):")
    form = [(0, 0, "Name:"), (0, 1, "[Entry]"), (1, 0, "Email:"),
            (1, 1, "[Entry]"), (2, 1, "[Sign up]")]
    print(sketch_grid(form))
    print("Rule: never mix pack and grid inside the same parent widget.")


class FakeStringVar:
    """Acts like tk.StringVar so the idea can be shown without a window."""

    def __init__(self, value: str = "") -> None:
        self._value = value
        self._watchers: list[Callable[[], None]] = []

    def get(self) -> str:
        return self._value

    def set(self, value: str) -> None:
        self._value = value
        for watcher in self._watchers:  # tkinter calls these on every change
            watcher()

    def trace_add(self, mode: str, callback: Callable[[], None]) -> None:
        self._watchers.append(callback)


def stringvar_demo() -> None:
    name = FakeStringVar()
    # Entry(textvariable=name): typing calls name.set(...) for you.
    name.trace_add("write", lambda: print(f"  name changed to {name.get()!r}"))
    for typed in ("A", "Ad", "Ada"):
        name.set(typed)
    print(f"a Label(textvariable=name) would now show {name.get()!r}")


PLANS = ["Free", "Student", "Pro"]


@dataclass
class SignupForm:
    """The model: what the widgets hold, as plain Python values."""

    name: str = ""
    email: str = ""
    plan_index: int | None = None  # what Listbox.curselection() picked
    newsletter: bool = False  # the Checkbutton's BooleanVar

    def errors(self) -> list[str]:
        problems = []
        if not self.name.strip():
            problems.append("name is empty")
        if "@" not in self.email or self.email.startswith("@"):
            problems.append("email needs a name before an @")
        if self.plan_index is None:
            problems.append("pick a plan")
        return problems

    def summary(self) -> str:
        plan = PLANS[self.plan_index] if self.plan_index is not None else "?"
        news = "with" if self.newsletter else "without"
        return f"{self.name.strip()} <{self.email}>, {plan} plan, {news} newsletter"


def form_demo() -> None:
    form = SignupForm()
    print(f"empty form: {form.errors()}")
    form.name, form.email = "Ada", "ada.example.com"
    print(f"no @ yet:   {form.errors()}")
    form.email, form.plan_index, form.newsletter = "ada@example.com", 1, True
    assert form.errors() == []
    print(f"valid:      {form.summary()}")


def main() -> None:
    layout_demo()
    print()
    stringvar_demo()
    print()
    form_demo()


if __name__ == "__main__":
    main()
