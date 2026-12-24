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
