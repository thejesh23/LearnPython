# Glossary

Python words used across the course, A to Z. Each entry links to the chapter
that teaches it. See also the [cheat sheet](cheatsheet.md).

## A

**Abstract base class (ABC)**: A class that defines methods subclasses must implement; it cannot be instantiated itself. Built with `abc.ABC` and `@abstractmethod`. [Chapter 09](../basics/09_classes/)

**argparse**: The standard module for parsing command-line options and arguments into an object, with `--help` for free. [Chapter 17](../basics/17_os_and_command_line/)

**Argument**: A value passed to a function when calling it. Compare *parameter*, the name in the function definition. [Chapter 06](../basics/06_functions/)

**Assertion**: An `assert condition` statement that raises `AssertionError` when the condition is false; used for sanity checks and tests. [Chapter 14](../basics/14_testing/)

**Async / await**: Syntax for writing coroutines that pause at `await` while waiting for I/O, letting one thread juggle many tasks. [Chapter 10](../basics/10_async/)

**Attribute**: A name attached to an object, read with a dot: `point.x`, `text.upper`. [Chapter 09](../basics/09_classes/)

## B

**Boolean**: The type `bool`, with values `True` and `False`. Every object also has a truthiness used by `if`. [Chapter 02](../basics/02_types/)

**Bytecode**: The low-level instructions CPython compiles your source into before running it; inspect it with `dis`. [Chapter 20](../basics/20_performance/)

**Bytes**: An immutable sequence of integers 0–255, written `b"..."`. Text becomes bytes by encoding it. [Chapter 04](../basics/04_strings/)
