"""tkinter events and Canvas — keys, mouse clicks, drawing and animation.

    widget.bind("<Key>", handler)        handler(event) on every key press
    widget.bind("<Button-1>", handler)   handler(event) on a left click
    event.keysym, event.x, event.y       which key, where the mouse was
    canvas.create_oval(x1, y1, x2, y2)   draw a shape, get back its id
    canvas.coords(item_id, ...)          move a shape you drew earlier
    root.after(ms, function)             call function once, ms from now

after() is how tkinter animates: a function draws one frame and asks
after() to call it again shortly. Never use time.sleep() in a GUI: it
freezes the window. The logic below runs without a screen; --gui opens it.
"""


import sys
from dataclasses import dataclass


@dataclass
class FakeEvent:
    """The few fields of a tkinter Event that handlers usually read."""

    keysym: str = ""
    x: int = 0
    y: int = 0


MOVES = {"Left": (-1, 0), "Right": (1, 0), "Up": (0, -1), "Down": (0, 1)}


class Player:
    """A dot moved by the arrow keys, kept inside a width x height box."""

    def __init__(self, width: int, height: int) -> None:
        self.width, self.height = width, height
        self.x, self.y = width // 2, height // 2

    def on_key(self, event: FakeEvent) -> None:
        dx, dy = MOVES.get(event.keysym, (0, 0))  # other keys do nothing
        self.x = min(max(self.x + dx, 0), self.width - 1)
        self.y = min(max(self.y + dy, 0), self.height - 1)


def keyboard_demo() -> None:
    player = Player(5, 3)
    for key in ["Left", "Left", "Left", "Up", "a", "Down", "Down", "Down"]:
        player.on_key(FakeEvent(keysym=key))  # what bind("<Key>") would do
        print(f"  key {key:<5} -> player at ({player.x}, {player.y})")
    print("canvas y grows DOWNWARDS: Up makes y smaller; the edges stop it")


class Clicks:
    """Remember where the mouse was clicked, like a <Button-1> handler."""

    def __init__(self) -> None:
        self.points: list[tuple[int, int]] = []

    def on_click(self, event: FakeEvent) -> None:
        self.points.append((event.x, event.y))

    def nearest(self, x: int, y: int) -> tuple[int, int]:
        return min(self.points, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)


def mouse_demo() -> None:
    clicks = Clicks()
    for x, y in [(10, 10), (200, 40), (120, 150)]:
        clicks.on_click(FakeEvent(x=x, y=y))
    print(f"clicked at {clicks.points}")
    print(f"closest click to (190, 60): {clicks.nearest(190, 60)}")


class RecordingCanvas:
    """Has Canvas's drawing methods, but keeps shapes in a dict instead."""

    def __init__(self, width: int, height: int) -> None:
        self.width, self.height = width, height
        self.items: dict[int, tuple[str, list[int]]] = {}

    def _add(self, kind: str, coords: list[int]) -> int:
        item_id = len(self.items) + 1  # tkinter ids also count up from 1
        self.items[item_id] = (kind, coords)
        return item_id

    def create_rectangle(self, x1: int, y1: int, x2: int, y2: int) -> int:
        return self._add("rectangle", [x1, y1, x2, y2])

    def create_oval(self, x1: int, y1: int, x2: int, y2: int) -> int:
        return self._add("oval", [x1, y1, x2, y2])

    def coords(self, item_id: int, *new: int) -> list[int]:
        kind, old = self.items[item_id]
        if new:
            self.items[item_id] = (kind, list(new))
        return self.items[item_id][1]

    def ascii(self, cell: int = 10) -> str:
        grid = [["." for _ in range(self.width // cell)]
                for _ in range(self.height // cell)]
        for kind, (x1, y1, x2, y2) in self.items.values():
            mark = "#" if kind == "rectangle" else "o"
            for row in range(y1 // cell, min(y2 // cell, len(grid))):
                for col in range(x1 // cell, min(x2 // cell, len(grid[0]))):
                    grid[row][col] = mark
        return "\n".join("".join(row) for row in grid)


def canvas_demo() -> None:
    canvas = RecordingCanvas(200, 80)
    paddle = canvas.create_rectangle(70, 70, 130, 80)
    ball = canvas.create_oval(20, 10, 30, 20)
    print(f"paddle id {paddle}, ball id {ball}: {canvas.items}")
    print(canvas.ascii())
    canvas.coords(ball, 100, 40, 110, 50)  # move the ball
    print("after canvas.coords(ball, 100, 40, 110, 50):")
    print(canvas.ascii())


class Ball:
    """Moves by (dx, dy) each frame and bounces off the walls."""

    def __init__(self, x: int, y: int, dx: int, dy: int, size: int,
                 width: int, height: int) -> None:
        self.x, self.y, self.dx, self.dy = x, y, dx, dy
        self.size, self.width, self.height = size, width, height

    def step(self) -> None:
        self.x += self.dx
        self.y += self.dy
        if self.x <= 0 or self.x + self.size >= self.width:
            self.dx = -self.dx
        if self.y <= 0 or self.y + self.size >= self.height:
            self.dy = -self.dy

    def box(self) -> tuple[int, int, int, int]:
        return self.x, self.y, self.x + self.size, self.y + self.size


def animation_demo() -> None:
    # In a window: def tick(): ball.step(); canvas.coords(...); root.after(30, tick)
    canvas = RecordingCanvas(120, 50)
    ball = Ball(10, 10, 20, 10, 10, 120, 50)
    item = canvas.create_oval(*ball.box())
    for frame in range(1, 7):
        ball.step()
        canvas.coords(item, *ball.box())
        print(f"frame {frame}: ball at {ball.box()[:2]}, moving ({ball.dx}, {ball.dy})")
    print(canvas.ascii())


def run_window() -> None:
    import tkinter as tk

    root = tk.Tk()
    root.title("Arrows move the paddle, click to place a dot")
    canvas = tk.Canvas(root, width=400, height=300, bg="white")
    canvas.pack()
    ball = Ball(20, 20, 4, 3, 16, 400, 300)
    ball_id = canvas.create_oval(*ball.box(), fill="tomato")
    paddle_id = canvas.create_rectangle(170, 280, 230, 290, fill="navy")

    def on_key(event: tk.Event) -> None:
        dx = {"Left": -20, "Right": 20}.get(event.keysym, 0)
        canvas.move(paddle_id, dx, 0)

    def on_click(event: tk.Event) -> None:
        canvas.create_oval(event.x - 3, event.y - 3, event.x + 3, event.y + 3)

    def tick() -> None:
        ball.step()
        canvas.coords(ball_id, *ball.box())
        root.after(20, tick)  # schedule the next frame; do not loop or sleep

    root.bind("<Key>", on_key)
    canvas.bind("<Button-1>", on_click)
    tick()
    root.mainloop()


def gui_demo() -> None:
    if "--gui" not in sys.argv:
        print("Run with --gui for a bouncing ball, arrow keys and mouse clicks.")
        return
    try:
        run_window()
    except ImportError as exc:
        print(f"No tkinter here ({exc}); see the README.")


def main() -> None:
    keyboard_demo()
    print()
    mouse_demo()
    print()
    canvas_demo()
    print()
    animation_demo()
    print()
    gui_demo()


if __name__ == "__main__":
    main()
