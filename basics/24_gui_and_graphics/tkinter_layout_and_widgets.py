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


import inspect
import sys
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


def build_form() -> None:
    import tkinter as tk

    root = tk.Tk()
    root.title("Sign up")
    name, email = tk.StringVar(), tk.StringVar()
    newsletter = tk.BooleanVar()
    message = tk.StringVar(value="Fill in the form")

    tk.Label(root, text="Name:").grid(row=0, column=0, sticky="e")
    tk.Entry(root, textvariable=name).grid(row=0, column=1)
    tk.Label(root, text="Email:").grid(row=1, column=0, sticky="e")
    tk.Entry(root, textvariable=email).grid(row=1, column=1)
    plans = tk.Listbox(root, height=len(PLANS), exportselection=False)
    for plan in PLANS:
        plans.insert("end", plan)
    plans.grid(row=2, column=1)
    tk.Checkbutton(root, text="Newsletter", variable=newsletter).grid(
        row=3, column=1, sticky="w")

    def on_submit() -> None:
        chosen = plans.curselection()  # a tuple of indexes, maybe empty
        form = SignupForm(name.get(), email.get(),
                          chosen[0] if chosen else None, newsletter.get())
        problems = form.errors()
        message.set("; ".join(problems) if problems else "Thanks, " + form.summary())

    tk.Button(root, text="Sign up", command=on_submit).grid(row=4, column=1)
    tk.Label(root, textvariable=message, wraplength=300).grid(
        row=5, column=0, columnspan=2, pady=8)
    root.mainloop()


def gui_demo() -> None:
    if "--gui" in sys.argv:
        try:
            build_form()
        except ImportError as exc:
            print(f"No tkinter here ({exc}); see the README.")
        return
    print("With --gui this builds the form below (layout code follows):")
    print(sketch_grid([(0, 0, "Name:"), (0, 1, "[Entry]"), (1, 0, "Email:"),
                       (1, 1, "[Entry]"), (2, 1, "[Listbox]"),
                       (3, 1, "[x] Newsletter"), (4, 1, "[Sign up]")]))
    print(inspect.getsource(build_form))


def main() -> None:
    layout_demo()
    print()
    stringvar_demo()
    print()
    form_demo()
    print()
    gui_demo()


if __name__ == "__main__":
    main()
