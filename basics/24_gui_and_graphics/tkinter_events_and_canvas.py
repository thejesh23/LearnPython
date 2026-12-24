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


def main() -> None:
    keyboard_demo()


if __name__ == "__main__":
    main()
