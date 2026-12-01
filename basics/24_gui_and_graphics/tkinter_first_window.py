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


def main() -> None:
    availability_demo()
    print()
    callbacks_demo()


if __name__ == "__main__":
    main()
