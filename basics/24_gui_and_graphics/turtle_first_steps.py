"""`turtle` — drawing by giving a little robot pen simple orders.

A turtle sits on the page facing east (right). You tell it:

    forward(n)   move n steps, drawing a line if the pen is down
    left(deg)    turn anticlockwise on the spot
    right(deg)   turn clockwise on the spot
    penup()      lift the pen: moves stop drawing
    pendown()    put the pen back down
    goto(x, y)   jump straight to a point
    color(name)  pick the pen colour

Drawing in a real window needs Tk, and a test machine has no screen. So this
file builds a RecordingTurtle with the SAME method names: it remembers every
line instead of drawing it, and prints an ASCII picture. Any function that
only calls those methods works with either turtle (this is "duck typing").

    python3 basics/24_gui_and_graphics/turtle_first_steps.py          # ASCII
    python3 basics/24_gui_and_graphics/turtle_first_steps.py --draw   # window
"""


import math
import sys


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


def moving_demo() -> None:
    t = RecordingTurtle()
    t.forward(100)
    print(f"after forward(100): at ({t.x}, {t.y}) facing {t.heading} degrees")
    t.left(90)
    t.forward(50)
    print(f"after left(90), forward(50): at ({t.x}, {t.y}) facing {t.heading}")
    t.penup()
    t.goto(0, 0)
    print(f"penup + goto(0, 0): {len(t.segments)} lines drawn (the jump is not)")
    for start, end, colour in t.segments:
        print(f"  {colour} line from {start} to {end}")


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


def square(t: RecordingTurtle, size: float) -> None:
    for _ in range(4):
        t.forward(size)
        t.left(90)


def square_demo() -> None:
    t = RecordingTurtle()
    square(t, 100)
    print(f"a square is 4 x (forward, left 90): {len(t.segments)} lines")
    print(f"back where it started: ({t.x}, {t.y}), heading {t.heading}")
    print(render(t.segments, width=21))


def polygon(t: RecordingTurtle, sides: int, size: float) -> None:
    # The turtle turns all the way round (360 degrees) over the whole shape,
    # so each corner turns 360 / sides.
    for _ in range(sides):
        t.forward(size)
        t.left(360 / sides)


def polygon_demo() -> None:
    for sides in (3, 5, 6):
        t = RecordingTurtle()
        polygon(t, sides, 60)
        print(f"{sides} sides: turn {360 / sides:.1f} degrees at each corner")
        print(render(t.segments, width=25))


def house(t: RecordingTurtle) -> None:
    """Uses only turtle methods, so a real turtle can draw it too."""
    t.color("blue")
    square(t, 100)
    t.penup()
    t.goto(0, 100)
    t.pendown()
    t.color("red")
    t.left(60)
    t.forward(100)
    t.right(120)
    t.forward(100)


def draw_for_real() -> None:
    try:
        import turtle
    except ImportError as exc:  # no Tk in this Python
        print(f"turtle needs Tk, which this Python lacks ({exc}).")
        print("See the README for how to install it.")
        return
    screen = turtle.Screen()
    pen = turtle.Turtle()
    house(pen)  # the very same function as below
    print("Close the window (or click it) to finish.")
    screen.exitonclick()


def house_demo() -> None:
    if "--draw" in sys.argv:
        draw_for_real()
        return
    t = RecordingTurtle()
    house(t)
    colours = sorted({colour for _, _, colour in t.segments})
    print(f"house: {len(t.segments)} lines in colours {colours}")
    print(render(t.segments, width=31))
    print("Run with --draw to see the same house drawn by the real turtle.")


def main() -> None:
    moving_demo()
    print()
    square_demo()
    print()
    polygon_demo()
    print()
    house_demo()


if __name__ == "__main__":
    main()
