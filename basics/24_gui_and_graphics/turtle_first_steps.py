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


def main() -> None:
    moving_demo()


if __name__ == "__main__":
    main()
