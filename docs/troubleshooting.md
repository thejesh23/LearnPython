# Troubleshooting

Answers to the problems people hit most often while working through the
course. Find your error message below. If nothing fits, see
[Where to ask for help](#where-to-ask-for-help) at the end.

## Contents

- [`python3` is not found](#python3-is-not-found)
- [My Mac says Python 3.9](#my-mac-says-python-39)
- [`SyntaxError` on code that looks fine](#syntaxerror-on-code-that-looks-fine)
- [`IndentationError` or `TabError`](#indentationerror-or-taberror)
- [`ModuleNotFoundError`, or an import gives the wrong module](#modulenotfounderror-or-an-import-gives-the-wrong-module)
- [`tkinter` is missing](#tkinter-is-missing)
- [Activating a virtual environment](#activating-a-virtual-environment)
- [`pip` or `python -m pip`?](#pip-or-python--m-pip)
- [`UnicodeDecodeError` on Windows](#unicodedecodeerror-on-windows)
- [`KeyboardInterrupt` when I press Ctrl+C](#keyboardinterrupt-when-i-press-ctrlc)
- [How to read a traceback](#how-to-read-a-traceback)
- [Where to ask for help](#where-to-ask-for-help)

## `python3` is not found

**macOS / Linux.** Install Python 3.12 or newer from
[python.org/downloads](https://www.python.org/downloads/) or your package
manager, then open a *new* terminal and check:

```bash
python3 --version
```

**Windows.** The python.org installer adds the `py` launcher. Use it instead
of `python3`:

```bat
py --version
py basics\00_hello_world\hello_world.py
py -3.13 file.py      # pick a specific installed version
```

If typing `python` opens the Microsoft Store, either install from the Store
or turn off the "App execution aliases" for `python.exe` in Settings and use
`py`. Tick "Add python.exe to PATH" in the installer if you want `python` to
work too. See [chapter 00](../basics/00_hello_world/).

## My Mac says Python 3.9

macOS ships an old `python3` (3.9) with the Xcode command-line tools. This
course needs **3.12 or newer**. Install a current version from python.org (or
`brew install python@3.13`), open a new terminal, and check which one runs:

```bash
which -a python3        # every python3 on your PATH, first one wins
python3 --version
python3.13 --version    # the versioned name always works
```

If the old one still comes first, run files with `python3.13` (or whichever
version you installed), or put `/usr/local/bin` / `/opt/homebrew/bin` before
`/usr/bin` in your `PATH`.

## `SyntaxError` on code that looks fine

If a lesson file fails before printing anything, with a `SyntaxError`
pointing at code like this, your Python is too old:

```python
type Pair[T] = tuple[T, T]          # needs 3.12
def first[T](items: list[T]) -> T:  # needs 3.12
f"{', '.join(names)}"               # quotes reused inside f-strings: 3.12
match command: ...                  # needs 3.10
```

Run `python3 --version`. Anything below 3.12 will not run this course; see
[above](#my-mac-says-python-39). A few files show 3.13 or 3.14 features;
they check the version themselves and explain what they would print (see
[chapter 23](../basics/23_whats_new_in_python/)).

A genuine `SyntaxError` in your own code is usually a missing `:` after
`if`/`for`/`def`, an unclosed bracket or quote (the error points at the line
*after*), or `=` where you meant `==`.

## `IndentationError` or `TabError`

Python uses indentation to mark blocks, so it must be consistent.

- `IndentationError: expected an indented block`: the line after a `:` must
  be indented.
- `IndentationError: unexpected indent`: a line is indented for no reason,
  often from pasting.
- `TabError: inconsistent use of tabs and spaces`: the file mixes the two.

Set your editor to insert **4 spaces** when you press Tab, and to show
whitespace. Most editors have a "convert indentation to spaces" command.
See [chapter 00](../basics/00_hello_world/) and
[chapter 21](../basics/21_pythonic_code/).

## `ModuleNotFoundError`, or an import gives the wrong module

**Run files from the repository root**, the folder that contains `README.md`:

```bash
cd LearnPython
python3 basics/12_modules_io/modules_and_imports.py
```

**Every module in this course is in the standard library**, so there is
nothing to `pip install`. If `import requests` or `import numpy` fails, that
code did not come from this course.

**Shadowing.** If you save your own file as `random.py`, `json.py`,
`email.py`, `test.py` or `string.py`, then `import random` loads *your* file
instead of the standard one, and you get strange errors such as
`AttributeError: module 'random' has no attribute 'randint'` or a circular
import. Rename your file (and delete any `__pycache__` folder next to it).
Find out what was imported with:

```python
import random
print(random.__file__)
```

See [chapter 12](../basics/12_modules_io/).

## `tkinter` is missing

`ModuleNotFoundError: No module named '_tkinter'` (or `tkinter`) means your
Python was built without Tk, which
[chapter 24](../basics/24_gui_and_graphics/) uses for windows and turtle
graphics. Those lessons only open a window when you pass `--gui` / `--draw`,
so their default run still works.

- **python.org installers** (Windows, macOS) include Tk. Prefer them.
- **Homebrew:** `brew install python-tk@3.13` (match your version).
- **Debian / Ubuntu:** `sudo apt install python3-tk`.
- **Fedora:** `sudo dnf install python3-tkinter`.

Check with `python3 -m tkinter`, which opens a tiny test window.

## Activating a virtual environment

This course needs no virtual environment, but
[chapter 22](../basics/22_packaging_and_projects/) shows you how they work.

```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux (bash, zsh)
.venv\Scripts\activate.bat         # Windows cmd
.venv\Scripts\Activate.ps1         # Windows PowerShell
deactivate                         # leave it
```

If PowerShell says running scripts is disabled, run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use cmd. You
can always skip activation and call the environment's interpreter directly:
`.venv/bin/python file.py` (Windows: `.venv\Scripts\python file.py`).

## `pip` or `python -m pip`?

Use **`python -m pip`** (Windows: `py -m pip`). Plain `pip` may belong to a
different Python than the one you run, so the package lands in the wrong
place and `import` still fails. `python -m pip` always installs for exactly
that interpreter.

If pip refuses with `externally-managed-environment`, your system Python is
managed by the OS. Make a virtual environment (above) and install there.

## `UnicodeDecodeError` on Windows

```text
UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d ...
```

On Windows, `open()` without an encoding may use a legacy code page instead
of UTF-8. Always say which encoding you mean:

```python
Path("notes.txt").read_text(encoding="utf-8")
with open("data.csv", newline="", encoding="utf-8") as f: ...
```

You can also turn on UTF-8 mode for everything with `python -X utf8 file.py`
or by setting the environment variable `PYTHONUTF8=1`. Garbled characters
printed in the console usually go away in Windows Terminal, or after
`chcp 65001`. See [chapter 04](../basics/04_strings/) on Unicode and bytes.

## `KeyboardInterrupt` when I press Ctrl+C

That is expected: Ctrl+C raises `KeyboardInterrupt` to stop a running
program, and Python prints a traceback ending in it. To exit cleanly, catch it
at the top of your program:

```python
try:
    main()
except KeyboardInterrupt:
    print("\nbye")
```

A program stuck waiting for `input()` can also be ended with Ctrl+D
(macOS / Linux) or Ctrl+Z then Enter (Windows). Exiting the REPL works the
same way, or type `exit()`. See
[chapter 17](../basics/17_os_and_command_line/) on exit codes and signals.

## How to read a traceback

```text
Traceback (most recent call last):
  File "shop.py", line 12, in <module>
    main()
  File "shop.py", line 9, in main
    print(total(cart))
          ^^^^^^^^^^^
  File "shop.py", line 5, in total
    return sum(item["price"] for item in items)
               ~~~~^^^^^^^^^
KeyError: 'price'
```

1. **Read the last line first.** It names the exception (`KeyError`) and the
   detail (`'price'`).
2. **Then the frame just above it**: the file, line number and function
   where it happened (`line 5, in total`), with markers under the exact
   expression.
3. **Walk upwards** to see how you got there: `main` called `total`.
4. The bug is often in *your* code nearest the bottom, even when the last
   frame is inside the standard library.

Common ones: `NameError` (typo or used before assignment), `TypeError`
(wrong type or wrong number of arguments), `AttributeError` (no such
method, or the value is `None`), `IndexError` / `KeyError` (missing
position or key), `ValueError` (right type, bad value). See
[chapter 11](../basics/11_errors/), including `debugging_tools.py` for
`breakpoint()` and `pdb`.

## Where to ask for help

1. Re-read the lesson file and its chapter README, then the
   [glossary](glossary.md) and [cheat sheet](cheatsheet.md).
2. Use Python's built-in help: `help(str.split)`, `dir(obj)`, and the
   official docs at [docs.python.org](https://docs.python.org/3/).
3. Search the exact last line of the traceback.
4. Ask on the [Python Discourse](https://discuss.python.org/c/users/7) "Python
   Help" category. Include your Python version, operating system, the
   smallest code that shows the problem, and the full traceback.
5. Found a mistake in this course? Open an issue on
   [GitHub](https://github.com/thejesh23/LearnPython/issues); see
   [CONTRIBUTING.md](../CONTRIBUTING.md).
