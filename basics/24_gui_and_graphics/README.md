# 24 · GUI and graphics

Drawing with `turtle` and building windows with `tkinter`, with the logic kept testable.

Read the files in this order; each one runs on its own:

| # | File | What it teaches |
|---|------|-----------------|
| 1 | [`turtle_first_steps.py`](turtle_first_steps.py) | Moving and turning the turtle, squares and polygons, and a recorder that draws ASCII pictures. |
| 2 | [`turtle_patterns.py`](turtle_patterns.py) | Loops and functions for spirals, stars, colours and a recursive tree. |
| 3 | [`tkinter_first_window.py`](tkinter_first_window.py) | `Tk`, `Label`, `Button`, callbacks, `mainloop` and event-driven programs. |
| 4 | [`tkinter_layout_and_widgets.py`](tkinter_layout_and_widgets.py) | `pack` and `grid`, `Entry`, `StringVar`, `Listbox` and `Checkbutton` in a sign-up form. |
| 5 | [`tkinter_events_and_canvas.py`](tkinter_events_and_canvas.py) | Keyboard and mouse events, drawing on a `Canvas`, and animation with `after()`. |
| 6 | [`gui_app_structure.py`](gui_app_structure.py) | A temperature converter split into a tested model and a thin view. |

```bash
python3 basics/24_gui_and_graphics/turtle_first_steps.py
```

## Quiz

Check what stuck: `python3 quizzes/ch24_gui_and_graphics.py --play` asks you the questions; run it without `--play` to see every answer explained. ([`quizzes/ch24_gui_and_graphics.py`](../../quizzes/ch24_gui_and_graphics.py))

## Try it yourself

Three small changes to make to this chapter's files, from easy to harder: [challenges for chapter 24](../../docs/challenges.md#24-gui-and-graphics).


## Opening real windows

By default no file opens a window, so they run anywhere, even on a machine
with no screen. Instead they print what would be drawn or shown. Add a flag
to see the real thing:

```bash
python3 basics/24_gui_and_graphics/turtle_patterns.py --draw     # turtle files
python3 basics/24_gui_and_graphics/gui_app_structure.py --gui    # tkinter files
```

Both modules need Tk. If `python3 -m tkinter` fails with
`No module named '_tkinter'`, install it:

- python.org installers (macOS and Windows) already include it.
- Homebrew on macOS: `brew install python-tk@3.12` (use your Python's version).
- Debian or Ubuntu: `sudo apt install python3-tk`.

## Practice

Open [`exercises/ch24_gui_and_graphics.py`](../../exercises/ch24_gui_and_graphics.py), fill in each function, and run the file until every line says `[solved]`. Stuck? Compare with [`exercises/solutions/ch24_gui_and_graphics.py`](../../exercises/solutions/ch24_gui_and_graphics.py).

---

← [23_whats_new_in_python](../23_whats_new_in_python/) · [25_text_formats_and_the_web](../25_text_formats_and_the_web/) →
