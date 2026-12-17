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

## 3. Data and files

You want to read, clean, summarise and store data with nothing but Python.

1. [07 Collections](../basics/07_collections/) and [08 Iterators](../basics/08_iterators/): comprehensions and lazy pipelines
2. [12 Modules and I/O](../basics/12_modules_io/): CSV and JSON; [`ch12_modules_io.py`](../exercises/ch12_modules_io.py)
3. [13 The standard library](../basics/13_standard_library/): `collections.Counter`, `datetime`, `re`
4. Project: [`word_frequency_report.py`](../projects/word_frequency_report.py)
5. [18 Data and storage](../basics/18_data_and_storage/): SQLite, `struct`, archives; [`ch18_data_and_storage.py`](../exercises/ch18_data_and_storage.py)
6. Projects: [`expense_tracker.py`](../projects/expense_tracker.py), [`inventory_system.py`](../projects/inventory_system.py), [`contact_book.py`](../projects/contact_book.py)
7. [25 Text formats and the web](../basics/25_text_formats_and_the_web/)
8. [20 Performance](../basics/20_performance/): measure before you optimise
9. Deeper: [`advanced/csv_data_processing.py`](../advanced/csv_data_processing.py), [`advanced/sqlite_basics.py`](../advanced/sqlite_basics.py), [`advanced/decimal_and_precision.py`](../advanced/decimal_and_precision.py)

## 4. Web and networking

You want to understand HTTP, talk to APIs and serve pages.
Assumes chapters 00–09.

1. [11 Errors](../basics/11_errors/): network code fails often
2. [12 Modules and I/O](../basics/12_modules_io/): JSON
3. [10 Async](../basics/10_async/): `async`/`await`; [`ch10_async.py`](../exercises/ch10_async.py)
4. [19 Networking](../basics/19_networking/): URLs, sockets, HTTP server and client; [`ch19_networking.py`](../exercises/ch19_networking.py)
5. [25 Text formats and the web](../basics/25_text_formats_and_the_web/)
6. Projects: [`url_shortener.py`](../projects/url_shortener.py), [`markdown_to_html.py`](../projects/markdown_to_html.py)
7. [16 Threads and processes](../basics/16_threads_and_processes/): serving many clients
8. Deeper: [`advanced/asyncio_patterns.py`](../advanced/asyncio_patterns.py), [`advanced/futures_concurrency.py`](../advanced/futures_concurrency.py)

## 5. Interview prep

You know Python and want fluency with data structures and algorithms.

1. Refresh [07 Collections](../basics/07_collections/), [08 Iterators](../basics/08_iterators/) and [06 Functions](../basics/06_functions/) (recursion)
2. [20 Performance](../basics/20_performance/): `choosing_data_structures.py` and Big-O in practice
3. Searching: [`searches/binary_search.py`](../searches/binary_search.py)
4. Sorting: [`sorts/merge_sort.py`](../sorts/merge_sort.py), [`sorts/quick_sort.py`](../sorts/quick_sort.py), [`sorts/heap_sort.py`](../sorts/heap_sort.py)
5. Data structures: [`data_structures/hash_table.py`](../data_structures/hash_table.py), [`data_structures/min_heap.py`](../data_structures/min_heap.py), [`data_structures/trie.py`](../data_structures/trie.py), [`data_structures/lru_cache.py`](../data_structures/lru_cache.py), [`data_structures/disjoint_set.py`](../data_structures/disjoint_set.py)
6. Two pointers and arrays: [`arrays/`](../arrays/), [`linked_lists/`](../linked_lists/)
7. Trees and graphs: [`trees/`](../trees/), [`graphs/`](../graphs/)
8. Dynamic programming: [`dynamic_programming/climbing_stairs.py`](../dynamic_programming/climbing_stairs.py), [`coin_change.py`](../dynamic_programming/coin_change.py), [`longest_common_subsequence.py`](../dynamic_programming/longest_common_subsequence.py), [`knapsack_01.py`](../dynamic_programming/knapsack_01.py), [`edit_distance.py`](../dynamic_programming/edit_distance.py)
9. [`backtracking/`](../backtracking/), [`greedy/`](../greedy/), [`bit_manipulation/`](../bit_manipulation/)
10. Python trivia interviewers love: [21 Pythonic code](../basics/21_pythonic_code/) (`common_mistakes.py`), [07 `copying_and_references.py`](../basics/07_collections/copying_and_references.py), [09 `equality_and_hashing.py`](../basics/09_classes/equality_and_hashing.py)

For each algorithm file: read the docstring, close it, write your own
version, then compare.

## 6. Coming from another language

You already program (JavaScript, Java, C#, Go, Dart...) and want Python's
idioms fast. Skim, run, and stop at whatever surprises you.

1. [02 Types](../basics/02_types/): dynamic typing, `None`, integers that never overflow
2. [04 Strings](../basics/04_strings/): slicing and f-strings
3. [05 Control flow](../basics/05_control_flow/): `for` over iterables, `for ... else`, `match`
4. [06 Functions](../basics/06_functions/): keyword-only arguments, `*args`/`**kwargs`, closures, decorators
5. [07 Collections](../basics/07_collections/): comprehensions, references vs copies
6. [08 Iterators](../basics/08_iterators/): generators and `itertools`
7. [09 Classes](../basics/09_classes/): no `private`, properties, dunders, dataclasses, protocols
8. [11 Errors](../basics/11_errors/) and [12 Modules and I/O](../basics/12_modules_io/): EAFP and `with`
9. [15 Typing](../basics/15_typing/): optional static types
10. [21 Pythonic code](../basics/21_pythonic_code/): unlearn habits from other languages
11. [23 What's new in Python](../basics/23_whats_new_in_python/)
12. Do the exercise files for 06–09 and 21 without looking at the solutions,
    then any [project](../projects/README.md).
