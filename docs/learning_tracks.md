# Learning tracks

The course is numbered for reading straight through, but you do not have to.
Pick the track that matches why you are here and follow its steps in order.
Each step is a chapter to read, then the matching exercise file and quiz.
Quizzes live in [`quizzes/`](../quizzes/README.md): run
`python3 quizzes/chNN_<name>.py --play` for the chapter you just finished.

Every track assumes you can run a file; if not, start with
[chapter 00](../basics/00_hello_world/) and
[troubleshooting](troubleshooting.md).

## Contents

- [1. Absolute beginner](#1-absolute-beginner)
- [2. Automation and scripting](#2-automation-and-scripting)
- [3. Data and files](#3-data-and-files)
- [4. Web and networking](#4-web-and-networking)
- [5. Interview prep](#5-interview-prep)
- [6. Coming from another language](#6-coming-from-another-language)

## 1. Absolute beginner

Never programmed before. Go slowly, run everything, change things.

1. [00 Hello, world](../basics/00_hello_world/)
2. [01 Variables](../basics/01_variables/) and [`exercises/ch01_variables.py`](../exercises/ch01_variables.py)
3. [02 Types](../basics/02_types/) and [`ch02_types.py`](../exercises/ch02_types.py)
4. [03 Operators](../basics/03_operators/) and [`ch03_operators.py`](../exercises/ch03_operators.py)
5. [04 Strings](../basics/04_strings/) and [`ch04_strings.py`](../exercises/ch04_strings.py)
6. [05 Control flow](../basics/05_control_flow/) and [`ch05_control_flow.py`](../exercises/ch05_control_flow.py)
7. Project: [`hangman.py`](../projects/hangman.py)
8. [06 Functions](../basics/06_functions/) and [`ch06_functions.py`](../exercises/ch06_functions.py)
9. [07 Collections](../basics/07_collections/) and [`ch07_collections.py`](../exercises/ch07_collections.py)
10. [08 Iterators](../basics/08_iterators/) and [`ch08_iterators.py`](../exercises/ch08_iterators.py)
11. [09 Classes](../basics/09_classes/) and [`ch09_classes.py`](../exercises/ch09_classes.py)
12. Projects: [`quiz_game.py`](../projects/quiz_game.py), then [`text_adventure.py`](../projects/text_adventure.py)
13. [11 Errors](../basics/11_errors/) and [12 Modules and I/O](../basics/12_modules_io/), with their exercises
14. Project: [`todo_cli.py`](../projects/todo_cli.py)
15. [21 Pythonic code](../basics/21_pythonic_code/) to polish your style

Keep the [cheat sheet](cheatsheet.md) and [glossary](glossary.md) open.

## 2. Automation and scripting

You want scripts that rename files, run commands and save you time.
Assumes chapters 00–07 (or track 6).

1. [12 Modules and I/O](../basics/12_modules_io/): `pathlib`, `with`, JSON, CSV, config files; [`ch12_modules_io.py`](../exercises/ch12_modules_io.py)
2. [13 The standard library](../basics/13_standard_library/): `datetime`, `re`, `logging`; [`ch13_standard_library.py`](../exercises/ch13_standard_library.py)
3. [17 The OS and the command line](../basics/17_os_and_command_line/): `argparse`, `subprocess`, exit codes; [`ch17_os_and_command_line.py`](../exercises/ch17_os_and_command_line.py)
4. Project: [`todo_cli.py`](../projects/todo_cli.py)
5. Project: [`log_analyzer.py`](../projects/log_analyzer.py)
6. [16 Threads and processes](../basics/16_threads_and_processes/): run many jobs at once
7. [11 Errors](../basics/11_errors/): fail loudly and clearly
8. [22 Packaging and projects](../basics/22_packaging_and_projects/): turn a script into a tool
9. Deeper: [`advanced/argparse_cli.py`](../advanced/argparse_cli.py), [`advanced/subprocess_and_processes.py`](../advanced/subprocess_and_processes.py), [`advanced/logging_setup.py`](../advanced/logging_setup.py)
