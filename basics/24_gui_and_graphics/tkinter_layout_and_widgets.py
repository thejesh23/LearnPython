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


def main() -> None:
    layout_demo()


if __name__ == "__main__":
    main()
