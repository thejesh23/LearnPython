"""Generative turtle art: spirals, a fractal tree and a snowflake.

A "turtle" is a pen with a position and a heading: move forward, turn left,
turn right, lift the pen, put it down. Simple rules repeated many times, or
rules that call themselves (recursion), draw surprisingly rich pictures.

The drawing code talks to a small Pen interface, so the same functions can
draw with the real turtle module or with a recorder that remembers every
line. The recorder needs no window: it saves an SVG file and prints a rough
ASCII preview, which is what the demo does.

    stage 1  the Pen interface, a recording pen, and a square spiral
    stage 2  a fractal tree: a function that calls itself
    stage 3  the Koch snowflake
    stage 4  export the recording as an SVG file
    stage 5  an ASCII preview, and --draw for the real turtle window

    python3 projects/turtle_art.py           # SVG + ASCII, no window
    python3 projects/turtle_art.py --draw    # opens a turtle window

Uses:
    02_types               float arithmetic, rounding
    06_functions           recursion, functions passed as arguments
    09_classes             a Protocol and a class that satisfies it
    12_modules_io          writing a file into a temporary folder
    13_standard_library    math (sin, cos, radians), turtle
    15_typing              typing.Protocol
    24_gui_and_graphics    turtle graphics, the recorder pattern
"""


import math
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Protocol


class Pen(Protocol):
    """The few turtle methods our art needs. turtle.Turtle has them all."""

    def forward(self, distance: float) -> None: ...
    def left(self, angle: float) -> None: ...
    def right(self, angle: float) -> None: ...
    def penup(self) -> None: ...
    def pendown(self) -> None: ...


Segment = tuple[float, float, float, float]


class RecordingPen:
    """A turtle without a window: it keeps a list of the lines it drew."""

    def __init__(self) -> None:
        self.x = self.y = 0.0
        self.heading = 90.0  # start facing up, like a tree trunk
        self.drawing = True
        self.segments: list[Segment] = []

    def forward(self, distance: float) -> None:
        angle = math.radians(self.heading)
        nx = self.x + distance * math.cos(angle)
        ny = self.y + distance * math.sin(angle)
        if self.drawing:
            self.segments.append((self.x, self.y, nx, ny))
        self.x, self.y = nx, ny

    def left(self, angle: float) -> None:
        self.heading = (self.heading + angle) % 360

    def right(self, angle: float) -> None:
        self.left(-angle)

    def penup(self) -> None:
        self.drawing = False

    def pendown(self) -> None:
        self.drawing = True

    def bounds(self) -> tuple[float, float, float, float]:
        xs = [v for s in self.segments for v in (s[0], s[2])]
        ys = [v for s in self.segments for v in (s[1], s[3])]
        return min(xs), min(ys), max(xs), max(ys)


def spiral(pen: Pen, steps: int = 40, grow: float = 4, turn: float = 91) -> None:
    """Each line a little longer, each turn a little past square."""
    for i in range(1, steps + 1):
        pen.forward(i * grow)
        pen.left(turn)


def describe(pen: RecordingPen) -> str:
    x0, y0, x1, y1 = pen.bounds()
    return f"{len(pen.segments)} lines, {x1 - x0:.0f} x {y1 - y0:.0f} units"


def spiral_demo() -> None:
    print("== stage 1: a square spiral ==")
    pen = RecordingPen()
    spiral(pen)
    print(f"spiral: {describe(pen)}")
    x0, y0, x1, y1 = pen.segments[0]
    print(f"first line: ({x0:.0f}, {y0:.0f}) -> ({x1:.0f}, {y1:.0f})")


def tree(pen: Pen, length: float, depth: int, angle: float = 25) -> None:
    """Draw a trunk, two smaller trees on top, then walk back down."""
    if depth == 0:
        return
    pen.forward(length)
    pen.left(angle)
    tree(pen, length * 0.7, depth - 1, angle)
    pen.right(2 * angle)
    tree(pen, length * 0.7, depth - 1, angle)
    pen.left(angle)
    pen.penup()
    pen.left(180)
    pen.forward(length)
    pen.right(180)
    pen.pendown()


def tree_demo() -> None:
    print("== stage 2: a fractal tree ==")
    for depth in [1, 2, 3, 6]:
        pen = RecordingPen()
        tree(pen, 60, depth)
        print(f"depth {depth}: {len(pen.segments):>3} branches (2**{depth} - 1)")
    print(f"back where it started: {abs(pen.x) < 1e-9 and abs(pen.y) < 1e-9}")


def koch(pen: Pen, length: float, depth: int) -> None:
    """A line becomes four lines with a bump in the middle, again and again."""
    if depth == 0:
        pen.forward(length)
        return
    for turn in [60, -120, 60, 0]:
        koch(pen, length / 3, depth - 1)
        pen.left(turn)


def snowflake(pen: Pen, length: float = 180, depth: int = 3) -> None:
    pen.right(90)  # face right
    for _ in range(3):
        koch(pen, length, depth)
        pen.right(120)


def snowflake_demo() -> None:
    print("== stage 3: the Koch snowflake ==")
    for depth in range(4):
        pen = RecordingPen()
        snowflake(pen, 180, depth)
        perimeter = sum(math.dist(s[:2], s[2:]) for s in pen.segments)
        print(f"depth {depth}: {len(pen.segments):>3} lines, perimeter {perimeter:.0f}")
    print("each step multiplies the perimeter by 4/3, the area barely grows")


def to_svg(pen: RecordingPen, margin: float = 10) -> str:
    """One <line> per segment. SVG's y axis points down, so flip y."""
    x0, y0, x1, y1 = pen.bounds()
    width, height = x1 - x0 + 2 * margin, y1 - y0 + 2 * margin
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" '
        f'height="{height:.0f}" stroke="darkgreen" stroke-width="1">'
    ]
    for ax, ay, bx, by in pen.segments:
        coords = [ax - x0, y1 - ay, bx - x0, y1 - by]
        a, b, c, d = (round(v + margin, 1) for v in coords)
        lines.append(f'  <line x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


ARTWORKS: dict[str, Callable[[Pen], None]] = {
    "spiral": spiral,
    "tree": lambda pen: tree(pen, 60, 7),
    "snowflake": lambda pen: snowflake(pen, 180, 3),
}


def svg_demo() -> None:
    print("== stage 4: saving SVG files ==")
    with tempfile.TemporaryDirectory() as tmp:
        for name, draw in ARTWORKS.items():
            pen = RecordingPen()
            draw(pen)
            path = Path(tmp) / f"{name}.svg"
            path.write_text(to_svg(pen), encoding="utf-8")
            print(f"{path.name:<14} {path.stat().st_size:>6} bytes  {describe(pen)}")
    print("(the files were in a temporary folder, now removed)")


def ascii_preview(pen: RecordingPen, cols: int = 48, rows: int = 20) -> str:
    """Rasterise the lines onto a grid of characters."""
    x0, y0, x1, y1 = pen.bounds()
    grid = [[" "] * cols for _ in range(rows)]
    sx = (cols - 1) / ((x1 - x0) or 1)
    sy = (rows - 1) / ((y1 - y0) or 1)
    for ax, ay, bx, by in pen.segments:
        steps = max(1, int(max(abs(bx - ax) * sx, abs(by - ay) * sy) * 2))
        for i in range(steps + 1):
            t = i / steps
            col = round((ax + (bx - ax) * t - x0) * sx)
            row = round((y1 - (ay + (by - ay) * t)) * sy)
            grid[row][col] = "#"
    return "\n".join("".join(r).rstrip() for r in grid)


def draw_for_real(names: list[str]) -> None:
    """--draw: the same functions, drawn by the real turtle module."""
    import turtle  # imported here: it needs a display, the demo does not

    screen = turtle.Screen()
    screen.title("turtle_art.py")
    pen = turtle.Turtle()
    pen.speed(0)
    for name in names or list(ARTWORKS):
        pen.reset()
        pen.speed(0)
        pen.left(90)  # match RecordingPen: start facing up
        ARTWORKS[name](pen)
    screen.exitonclick()


def ascii_demo() -> None:
    print("== stage 5: ASCII previews (run with --draw for a window) ==")
    for name in ["tree", "snowflake"]:
        pen = RecordingPen()
        ARTWORKS[name](pen)
        print(f"-- {name} --")
        print(ascii_preview(pen))


def main() -> None:
    spiral_demo()
    print()
    tree_demo()
    print()
    snowflake_demo()
    print()
    svg_demo()
    print()
    if "--draw" in sys.argv:
        draw_for_real(sys.argv[sys.argv.index("--draw") + 1 :])
        return
    ascii_demo()


if __name__ == "__main__":
    main()
