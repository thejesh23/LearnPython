"""Turtle patterns — loops and functions turn a few moves into big pictures.

    spiral     the same move repeated, growing a little each time
    star       a polygon whose corners turn more than 360 degrees in total
    tree       a function that calls itself (recursion), stopped by a depth
    colours    a list of pen colours cycled through while drawing

As in turtle_first_steps.py, a RecordingTurtle with the real turtle's method
names records the lines so the file runs without a window. Pass --draw to
watch the real turtle draw the tree.
"""


import math
import sys
from collections import Counter


Point = tuple[float, float]
Segment = tuple[Point, Point, str]


class RecordingTurtle:
    """Pretends to be turtle.Turtle, but records lines instead of drawing."""

    def __init__(self) -> None:
        self.x = 0.0
        self.y = 0.0
        self.heading = 0.0  # degrees; 0 = east, 90 = north
        self.drawing = True
        self.pen_colour = "black"
        self.segments: list[Segment] = []

    def _move_to(self, x: float, y: float) -> None:
        # Round so 0.30000000000000004 and -0.0 never show up in output.
        x, y = round(x, 6) + 0.0, round(y, 6) + 0.0
        if self.drawing:
            self.segments.append(((self.x, self.y), (x, y), self.pen_colour))
        self.x, self.y = x, y

    def forward(self, distance: float) -> None:
        angle = math.radians(self.heading)
        self._move_to(self.x + distance * math.cos(angle),
                      self.y + distance * math.sin(angle))

    def left(self, degrees: float) -> None:
        self.heading = (self.heading + degrees) % 360

    def right(self, degrees: float) -> None:
        self.left(-degrees)

    def penup(self) -> None:
        self.drawing = False

    def pendown(self) -> None:
        self.drawing = True

    def goto(self, x: float, y: float) -> None:
        self._move_to(x, y)

    def color(self, name: str) -> None:
        self.pen_colour = name


def render(segments: list[Segment], width: int = 41) -> str:
    """Draw the recorded lines as ASCII art, `width` characters wide."""
    if not segments:
        return "(nothing drawn)"
    xs = [x for seg in segments for x, _ in seg[:2]]
    ys = [y for seg in segments for _, y in seg[:2]]
    left, bottom = min(xs), min(ys)
    span = max(max(xs) - left, max(ys) - bottom, 1.0)
    cols = width
    rows = width // 2 + 1  # a character is about twice as tall as it is wide
    grid = [[" "] * cols for _ in range(rows)]
    for (x1, y1), (x2, y2), _ in segments:
        steps = 4 * width
        for i in range(steps + 1):
            x = x1 + (x2 - x1) * i / steps
            y = y1 + (y2 - y1) * i / steps
            col = round((x - left) / span * (cols - 1))
            row = rows - 1 - round((y - bottom) / span * (rows - 1))
            grid[row][col] = "#"
    return "\n".join("".join(line).rstrip() for line in grid)


def spiral(t: RecordingTurtle, turns: int, step: float, angle: float) -> None:
    for i in range(1, turns + 1):
        t.forward(step * i)  # each side a little longer than the last
        t.left(angle)


def spiral_demo() -> None:
    t = RecordingTurtle()
    spiral(t, 20, 4, 90)
    print(f"square spiral: {len(t.segments)} sides, each 4 steps longer")
    print(render(t.segments, width=31))


def star(t: RecordingTurtle, points: int, size: float) -> None:
    # A 5-pointed star turns 144 degrees at each tip: 5 x 144 = 720, so the
    # turtle spins round twice. In general: 180 - 180 / points (odd points).
    for _ in range(points):
        t.forward(size)
        t.right(180 - 180 / points)


def star_demo() -> None:
    for points in (5, 7):
        t = RecordingTurtle()
        star(t, points, 100)
        turn = 180 - 180 / points
        print(f"{points}-pointed star: turn {turn:.1f}, total {points * turn:.0f}")
        print(render(t.segments, width=41))


def tree(t: RecordingTurtle, length: float, depth: int) -> None:
    """Draw a trunk, then two smaller trees on top of it, then come back."""
    if depth == 0:  # the base case: without it the calls never end
        return
    t.forward(length)
    t.left(30)
    tree(t, length * 0.6, depth - 1)
    t.right(60)
    tree(t, length * 0.6, depth - 1)
    t.left(30)
    t.penup()
    t.forward(-length)  # walk back down the trunk without drawing over it
    t.pendown()


def tree_demo() -> None:
    for depth in (1, 2, 3, 6):
        t = RecordingTurtle()
        t.left(90)  # face up
        tree(t, 60, depth)
        print(f"depth {depth}: {len(t.segments)} branches (2 ** {depth} - 1)")
    t = RecordingTurtle()
    t.left(90)
    tree(t, 60, 5)
    print(render(t.segments, width=41))


RAINBOW = ["red", "orange", "gold", "green", "blue", "purple"]


def rainbow_hexagons(t: RecordingTurtle, count: int) -> None:
    for i in range(count):
        t.color(RAINBOW[i % len(RAINBOW)])  # % wraps round the list
        for _ in range(6):
            t.forward(40)
            t.left(60)
        t.left(360 / count)


def draw_for_real() -> None:
    try:
        import turtle
    except ImportError as exc:
        print(f"turtle needs Tk, which this Python lacks ({exc}).")
        return
    screen = turtle.Screen()
    pen = turtle.Turtle()
    pen.speed(0)  # fastest
    rainbow_hexagons(pen, 12)
    pen.penup()
    pen.goto(0, -150)
    pen.pendown()
    pen.color("brown")
    pen.left(90)
    tree(pen, 80, 6)
    print("Click the window to close it.")
    screen.exitonclick()


def colour_demo() -> None:
    if "--draw" in sys.argv:
        draw_for_real()
        return
    t = RecordingTurtle()
    rainbow_hexagons(t, 12)
    used = Counter(colour for _, _, colour in t.segments)
    print(f"12 hexagons, {len(t.segments)} lines, by colour:")
    for colour in RAINBOW:
        print(f"  {colour:<7} {used[colour]} lines")
    print(render(t.segments, width=31))
    print("Run with --draw to see it in colour.")


def main() -> None:
    spiral_demo()
    print()
    star_demo()
    print()
    tree_demo()
    print()
    colour_demo()


if __name__ == "__main__":
    main()
