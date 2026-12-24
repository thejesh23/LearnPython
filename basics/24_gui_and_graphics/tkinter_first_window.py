"""`tkinter` — your first window: Tk, Label, Button, callbacks, mainloop.

A GUI program is *event-driven*. It does not run top to bottom and stop.
It builds a window, then sits in a loop (mainloop) waiting for events —
a click, a key press — and calls the function you registered for each one.
Such a function is a *callback*: you hand it over, tkinter calls it later.

Good habit from day one: keep the logic (the *model*) in plain classes that
know nothing about windows, and keep the widgets (the *view*) thin. Then the
logic can be tested with no screen at all, which is what this file does by
default. Pass --gui to open the real window.

    python3 basics/24_gui_and_graphics/tkinter_first_window.py --gui
"""


import importlib.util
import inspect
import sys
from collections.abc import Callable


def tk_available() -> bool:
    """True if this Python can import tkinter (it needs the Tk library)."""
    if importlib.util.find_spec("tkinter") is None:
        return False
    try:
        import tkinter  # noqa: F401  (imported only to see if it works)
    except ImportError:  # the module exists but the C part (_tkinter) is gone
        return False
    return True


def availability_demo() -> None:
    print(f"Python {sys.version_info.major}.{sys.version_info.minor}")
    if tk_available():
        import tkinter
        print(f"tkinter is available (Tk version {tkinter.TkVersion})")
    else:
        print("tkinter is NOT available here; the README says how to add it.")
    print("Either way, this file only opens a window when you pass --gui.")


def say_hello() -> None:
    print("  callback ran: hello!")


def callbacks_demo() -> None:
    # A function is an object: you can store it and call it later.
    handler: Callable[[], None] = say_hello  # no () -> not called yet
    print(f"stored {handler.__name__}, nothing has happened yet")
    handler()  # now it runs
    # tk.Button(command=say_hello) stores it the same way. A classic bug is
    # command=say_hello() : that calls it ONCE while building the window and
    # stores its return value, None.
    wrong = say_hello()
    print(f"  command=say_hello() would have stored {wrong!r}")


class ClickCounter:
    """The model: pure logic, no tkinter anywhere."""

    def __init__(self) -> None:
        self.clicks = 0

    def click(self) -> None:
        self.clicks += 1

    def reset(self) -> None:
        self.clicks = 0

    def label_text(self) -> str:
        word = "time" if self.clicks == 1 else "times"
        return f"Clicked {self.clicks} {word}"


def model_demo() -> None:
    counter = ClickCounter()
    print(f"window opens showing: {counter.label_text()!r}")
    for _ in range(3):
        counter.click()
        print(f"after a click the label shows: {counter.label_text()!r}")
    counter.reset()
    assert counter.label_text() == "Clicked 0 times"
    print("reset works; the model is tested without any window")


def run_fake_mainloop(events: list[str],
                      handlers: dict[str, Callable[[], None]]) -> None:
    """What mainloop does, in miniature: take each event, call its handler."""
    for event in events:
        handler = handlers.get(event)
        print(f"  event {event!r:<14} -> {handler.__name__ if handler else 'ignored'}")
        if handler:
            handler()


def event_loop_demo() -> None:
    counter = ClickCounter()
    handlers = {"click Add": counter.click, "click Reset": counter.reset}
    events = ["click Add", "click Add", "mouse move", "click Add",
              "click Reset", "click Add"]
    run_fake_mainloop(events, handlers)
    print(f"final label: {counter.label_text()!r}")


def build_window(counter: ClickCounter) -> None:
    """The view: widgets that show the model and forward clicks to it."""
    import tkinter as tk

    root = tk.Tk()
    root.title("Click counter")
    label = tk.Label(root, text=counter.label_text(), font=("Helvetica", 18))
    label.pack(padx=20, pady=10)

    def on_add() -> None:  # a callback: change the model, then redraw
        counter.click()
        label.config(text=counter.label_text())

    def on_reset() -> None:
        counter.reset()
        label.config(text=counter.label_text())

    tk.Button(root, text="Add one", command=on_add).pack(fill="x", padx=20)
    tk.Button(root, text="Reset", command=on_reset).pack(fill="x", padx=20)
    tk.Button(root, text="Quit", command=root.destroy).pack(pady=10)
    root.mainloop()  # blocks here until the window closes


def window_demo() -> None:
    if "--gui" in sys.argv:
        if not tk_available():
            print("No tkinter in this Python; see the README.")
            return
        build_window(ClickCounter())
        return
    print("With --gui this code would open a window with a label and buttons:")
    print(inspect.getsource(build_window))


def main() -> None:
    availability_demo()
    print()
    callbacks_demo()
    print()
    model_demo()
    print()
    event_loop_demo()
    print()
    window_demo()


if __name__ == "__main__":
    main()
