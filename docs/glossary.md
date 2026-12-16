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

## C

**Call stack**: The chain of active function calls; a traceback prints it from the outermost call to where the error happened. [Chapter 11](../basics/11_errors/)

**Class**: A blueprint for objects, bundling data (attributes) and behaviour (methods). [Chapter 09](../basics/09_classes/)

**Closure**: An inner function that remembers variables from the scope it was created in, even after that scope has finished. [Chapter 06](../basics/06_functions/)

**Comprehension**: A compact expression that builds a list, dict or set from an iterable: `[x * 2 for x in xs if x]`. [Chapter 07](../basics/07_collections/)

**Context manager**: An object used with `with` that sets something up and reliably tears it down, such as closing a file. [Chapter 12](../basics/12_modules_io/)

**Coroutine**: The object an `async def` function returns; it runs when awaited or scheduled as a task. [Chapter 10](../basics/10_async/)

**CPython**: The reference implementation of Python, written in C, that you download from python.org. [Chapter 00](../basics/00_hello_world/)

**CSV**: Comma-separated values, a plain-text table format read and written with the `csv` module. [Chapter 12](../basics/12_modules_io/)

## D

**Dataclass**: A class whose `__init__`, `__repr__` and `__eq__` are generated from annotated fields by `@dataclass`. [Chapter 09](../basics/09_classes/)

**Decorator**: A function that takes a function (or class) and returns a replacement, applied with `@name` above the definition. [Chapter 06](../basics/06_functions/)

**Deep copy**: A copy that also copies every nested object, made with `copy.deepcopy`. A shallow copy shares the nested objects. [Chapter 07](../basics/07_collections/)

**Descriptor**: An object that customises attribute access by defining `__get__`, `__set__` or `__delete__`; `property` is one. [Chapter 09](../basics/09_classes/)

**Dictionary (dict)**: A mutable mapping from unique, hashable keys to values, keeping insertion order. [Chapter 07](../basics/07_collections/)

**Docstring**: The string literal at the top of a module, class or function that documents it; shown by `help()`. [Chapter 06](../basics/06_functions/)

**Duck typing**: Using an object by what it can do rather than what class it is: if it has `.read()`, treat it like a file. [Chapter 09](../basics/09_classes/)

**Dunder method**: A "double underscore" special method such as `__init__` or `__len__` that Python calls for built-in syntax. [Chapter 09](../basics/09_classes/)

## E

**EAFP**: "Easier to ask forgiveness than permission": try the operation and handle the exception, instead of checking first (LBYL). [Chapter 21](../basics/21_pythonic_code/)

**Encoding**: A rule for turning text into bytes and back; UTF-8 is the one to use unless told otherwise. [Chapter 04](../basics/04_strings/)

**Enum**: A class whose members are a fixed set of named constants, from the `enum` module. [Chapter 09](../basics/09_classes/)

**Environment variable**: A named string the operating system passes to every program, read with `os.environ`. [Chapter 17](../basics/17_os_and_command_line/)

**Event loop**: The scheduler at the heart of `asyncio` that runs coroutines and switches between them while they wait. [Chapter 10](../basics/10_async/)

**Exception**: An object signalling an error; raising one unwinds the call stack until a matching `except` handles it. [Chapter 11](../basics/11_errors/)

**Exception group**: An exception bundling several others (`ExceptionGroup`), handled with `except*`. [Chapter 11](../basics/11_errors/)

**Exit code**: The integer a program returns to the operating system: 0 means success, anything else a failure. [Chapter 17](../basics/17_os_and_command_line/)

## F

**f-string**: A string literal prefixed with `f` that evaluates `{expressions}` inside it: `f"{total:.2f}"`. [Chapter 04](../basics/04_strings/)

**Float**: A 64-bit binary floating-point number. Fast but inexact: `0.1 + 0.2 != 0.3`. [Chapter 02](../basics/02_types/)

**Function**: A named, reusable block of code defined with `def` that takes parameters and returns a value (or `None`). [Chapter 06](../basics/06_functions/)

## G

**Garbage collection**: Automatic freeing of objects nothing refers to any more, by reference counting plus a cycle collector. [Chapter 20](../basics/20_performance/)

**Generator**: A function containing `yield`; calling it returns a lazy iterator that produces values one at a time. [Chapter 08](../basics/08_iterators/)

**Generic**: A class or function parametrised by a type, such as `list[int]` or `def first[T](xs: list[T]) -> T`. [Chapter 15](../basics/15_typing/)

**GIL**: The global interpreter lock: in standard CPython only one thread runs Python bytecode at a time. Free-threaded builds remove it. [Chapter 16](../basics/16_threads_and_processes/)

## H

**Hashable**: An object with a hash that never changes during its life, so it can be a dict key or set member; tuples yes, lists no. [Chapter 09](../basics/09_classes/)

**Higher-order function**: A function that takes or returns other functions, such as `map`, `sorted(key=...)` or a decorator. [Chapter 06](../basics/06_functions/)

## I

**Identity**: Which object a name refers to, compared with `is`; two equal objects can be different objects. [Chapter 03](../basics/03_operators/)

**Immutable**: Cannot be changed after creation: `int`, `str`, `tuple`, `frozenset`. Changing means making a new object. [Chapter 02](../basics/02_types/)

**Import**: Loading a module so its names can be used: `import json`, `from pathlib import Path`. [Chapter 12](../basics/12_modules_io/)

**Indentation**: Leading whitespace that marks blocks in Python. Use 4 spaces; mixing tabs and spaces is an error. [Chapter 00](../basics/00_hello_world/)

**Inheritance**: Defining a class as a specialised version of another, reusing and overriding its methods. [Chapter 09](../basics/09_classes/)

**Interpreter**: The program (`python3`) that reads and runs Python code, as a script or interactively in the REPL. [Chapter 00](../basics/00_hello_world/)

**Iterable**: Anything you can loop over with `for`: it returns an iterator from `iter()`. [Chapter 08](../basics/08_iterators/)

**Iterator**: An object that yields the next value from `next()` and raises `StopIteration` when done. [Chapter 08](../basics/08_iterators/)

## J

**JSON**: JavaScript Object Notation, a text format for nested data, read and written with the `json` module. [Chapter 12](../basics/12_modules_io/)

## K

**Keyword argument**: An argument passed by name, `f(size=3)`. Parameters after `*` must be passed this way. [Chapter 06](../basics/06_functions/)

## L

**Lambda**: A small anonymous function written as one expression: `lambda x: x * 2`. [Chapter 06](../basics/06_functions/)

**List**: An ordered, mutable sequence: `[1, 2, 3]`. The everyday container. [Chapter 07](../basics/07_collections/)

**Lock**: A synchronisation object that lets only one thread at a time run a critical section. [Chapter 16](../basics/16_threads_and_processes/)

**Logging**: Recording what a program does at levels such as DEBUG, INFO and ERROR, with the `logging` module. [Chapter 13](../basics/13_standard_library/)

## M

**match statement**: Structural pattern matching: compares a value against shapes in `case` clauses and binds the parts. [Chapter 05](../basics/05_control_flow/)

**Method**: A function defined in a class and called on an instance: `text.upper()`. [Chapter 09](../basics/09_classes/)

**Mock**: A stand-in object used in tests to replace something slow or external and record how it was used. [Chapter 14](../basics/14_testing/)

**Module**: A `.py` file; importing it runs it once and gives you its names. [Chapter 12](../basics/12_modules_io/)

**Mutable**: Can be changed in place: `list`, `dict`, `set`. Two names for the same mutable object see each other's changes. [Chapter 07](../basics/07_collections/)

## N

**Namespace**: A mapping from names to objects, such as a module's globals or a function's locals. [Chapter 06](../basics/06_functions/)

**None**: The single object meaning "no value"; functions without `return` return it. Test with `is None`. [Chapter 02](../basics/02_types/)

## P

**Package**: A folder of modules importable as a unit; also, a distribution you install with pip. [Chapter 22](../basics/22_packaging_and_projects/)

**Parameter**: A name in a function definition that receives an argument when the function is called. [Chapter 06](../basics/06_functions/)

**pathlib**: The standard module of path objects: `Path("a") / "b.txt"`, `.read_text()`, `.glob()`. [Chapter 12](../basics/12_modules_io/)

**PEP**: Python Enhancement Proposal, the documents that define new features and conventions, such as PEP 8 for style. [Chapter 21](../basics/21_pythonic_code/)

**pip**: The package installer for Python. Run it as `python -m pip` so it matches your interpreter. [Chapter 22](../basics/22_packaging_and_projects/)

**Process**: A running program with its own memory; `multiprocessing` and process pools sidestep the GIL for CPU work. [Chapter 16](../basics/16_threads_and_processes/)

**Property**: A method accessed like an attribute, defined with `@property`, often to validate or compute a value. [Chapter 09](../basics/09_classes/)

**Protocol**: A structural type: any class with the right methods matches, no inheritance needed (`typing.Protocol`). [Chapter 15](../basics/15_typing/)

**pyproject.toml**: The configuration file that describes a Python project: name, version, dependencies and build tool. [Chapter 22](../basics/22_packaging_and_projects/)

## R

**Race condition**: A bug where the result depends on the timing of threads touching shared data. [Chapter 16](../basics/16_threads_and_processes/)

**Recursion**: A function calling itself on a smaller problem until it reaches a base case. [Chapter 06](../basics/06_functions/)

**Regular expression**: A pattern language for matching text, used through the `re` module. [Chapter 13](../basics/13_standard_library/)

**REPL**: Read-eval-print loop: the interactive `>>>` prompt you get by running `python3` with no file. [Chapter 00](../basics/00_hello_world/)

## S

**Scope**: Where a name is visible: local, enclosing, global or built-in (the LEGB rule). [Chapter 06](../basics/06_functions/)

**Set**: An unordered collection of unique hashable items, with fast membership tests and set algebra. [Chapter 07](../basics/07_collections/)

**Slice**: A sub-sequence taken with `seq[start:stop:step]`; the stop index is excluded. [Chapter 04](../basics/04_strings/)

**Socket**: An endpoint for network communication; HTTP and everything else is built on top of them. [Chapter 19](../basics/19_networking/)

**Standard library**: The modules that ship with Python, such as `json`, `pathlib` and `sqlite3`. This course uses nothing else. [Chapter 13](../basics/13_standard_library/)

**String (str)**: An immutable sequence of Unicode characters. [Chapter 04](../basics/04_strings/)

## T

**Thread**: A path of execution inside a process that shares memory with the others; good for waiting on I/O. [Chapter 16](../basics/16_threads_and_processes/)

**Traceback**: The report Python prints for an unhandled exception: the call stack, then the exception type and message. [Chapter 11](../basics/11_errors/)

**Tuple**: An ordered, immutable sequence: `(1, 2)`. Often used for fixed records and multiple return values. [Chapter 07](../basics/07_collections/)

**Type hint**: An annotation such as `def f(x: int) -> str` that documents types for readers and checkers; not enforced at run time. [Chapter 15](../basics/15_typing/)

## U

**Unicode**: The standard that gives every character a number (code point); Python strings are sequences of them. [Chapter 04](../basics/04_strings/)

**Unpacking**: Assigning the items of an iterable to several names at once: `x, y = point`, `first, *rest = items`. [Chapter 01](../basics/01_variables/)

## V

**Virtual environment**: An isolated folder with its own interpreter link and installed packages, made with `python -m venv`. [Chapter 22](../basics/22_packaging_and_projects/)

## W

**Walrus operator**: `:=`, which assigns and returns a value inside an expression: `while (line := f.readline()):`. [Chapter 03](../basics/03_operators/)

## Z

**Zen of Python**: Tim Peters' 19 aphorisms on Python's design; print them with `import this`. [Chapter 21](../basics/21_pythonic_code/)
