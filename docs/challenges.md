# Try it yourself

Three small challenges for every chapter. Each one changes a lesson file, so
you practise by editing working code. Keep a copy (or use `git stash` /
`git checkout -- <file>` afterwards) to get the original back.

Run the file after every change. When you are done with a chapter, move on
to its exercise file in [`exercises/`](../exercises/README.md).

## 00 Hello, world

Chapter: [`basics/00_hello_world/`](../basics/00_hello_world/)

1. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Change the greeting to print your own name, then print it a second time using a variable.
2. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Add a second function `goodbye()` and call it from `main()` after the greeting.
3. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Import the file from the REPL (`python3 -i`, then `import`) and notice that the `__main__` guard stops it printing.

## 01 Variables

Chapter: [`basics/01_variables/`](../basics/01_variables/)

1. [`assignment.py`](../basics/01_variables/assignment.py): Add a variable that counts something in your day and print it in a sentence.
2. [`multiple_assignment.py`](../basics/01_variables/multiple_assignment.py): Swap three variables in a cycle (`a, b, c = b, c, a`) and print before and after.
3. [`constants_and_naming.py`](../basics/01_variables/constants_and_naming.py): Rename one badly named example variable to a clear `snake_case` name and add a new `UPPER_CASE` constant.

## 02 Types

Chapter: [`basics/02_types/`](../basics/02_types/)

1. [`type_conversion.py`](../basics/02_types/type_conversion.py): Try converting `"3.5"` straight to `int` and catch the `ValueError`; then fix it by going through `float`.
2. [`int_and_float.py`](../basics/02_types/int_and_float.py): Show that `0.1 + 0.2 == 0.3` is false, then compare with `math.isclose`.
3. [`decimal_and_fractions.py`](../basics/02_types/decimal_and_fractions.py): Add a shopping-bill example that sums three prices with `Decimal` and with `float`, and print both.

## 03 Operators

Chapter: [`basics/03_operators/`](../basics/03_operators/)

1. [`arithmetic.py`](../basics/03_operators/arithmetic.py): Print `divmod` for a few negative numbers and explain the result in a comment.
2. [`comparison.py`](../basics/03_operators/comparison.py): Add a chained comparison that checks whether a temperature is between 18 and 24.
3. [`walrus_operator.py`](../basics/03_operators/walrus_operator.py): Rewrite one of the walrus examples without `:=` and compare which reads better.

## 04 Strings

Chapter: [`basics/04_strings/`](../basics/04_strings/)

1. [`slicing.py`](../basics/04_strings/slicing.py): Print every second character of a sentence, and the last word using only slicing and `rfind`.
2. [`f_strings.py`](../basics/04_strings/f_strings.py): Print a three-row table of names and prices aligned with format specs like `:<10` and `:>8.2f`.
3. [`common_methods.py`](../basics/04_strings/common_methods.py): Write a check that a string is a palindrome, ignoring case and spaces.

## 05 Control flow

Chapter: [`basics/05_control_flow/`](../basics/05_control_flow/)

1. [`for_loop.py`](../basics/05_control_flow/for_loop.py): Print a multiplication table from 1 to 5 with nested loops.
2. [`while_loop.py`](../basics/05_control_flow/while_loop.py): Add a countdown that stops early with `break` when it reaches a number you choose.
3. [`match_statement.py`](../basics/05_control_flow/match_statement.py): Add a new `case` that handles a command with two arguments, such as `move 3 4`.

## 06 Functions

Chapter: [`basics/06_functions/`](../basics/06_functions/)

1. [`default_arguments.py`](../basics/06_functions/default_arguments.py): Write a function with a `None` default that appends to a fresh list each call, and show it beats `[]`.
2. [`decorators.py`](../basics/06_functions/decorators.py): Write a `@timed` decorator that prints how long the wrapped function took.
3. [`recursion.py`](../basics/06_functions/recursion.py): Add a recursive function that sums the digits of a number, with its base case clearly commented.

## 07 Collections

Chapter: [`basics/07_collections/`](../basics/07_collections/)

1. [`comprehensions.py`](../basics/07_collections/comprehensions.py): Build a dict mapping each word in a sentence to its length, keeping only words longer than three letters.
2. [`sorting.py`](../basics/07_collections/sorting.py): Sort a list of `(name, age)` tuples by age descending, then name ascending.
3. [`copying_and_references.py`](../basics/07_collections/copying_and_references.py): Show a nested list changing through a shallow copy, then fix it with `copy.deepcopy`.

## 08 Iterators and generators

Chapter: [`basics/08_iterators/`](../basics/08_iterators/)

1. [`generators.py`](../basics/08_iterators/generators.py): Write a generator that yields the Fibonacci numbers below a limit.
2. [`itertools_tour.py`](../basics/08_iterators/itertools_tour.py): Use `itertools.groupby` to group a sorted list of words by their first letter.
3. [`generator_pipelines.py`](../basics/08_iterators/generator_pipelines.py): Add a stage to the pipeline that skips blank lines, without building any list.

## 09 Classes

Chapter: [`basics/09_classes/`](../basics/09_classes/)

1. [`basic_class.py`](../basics/09_classes/basic_class.py): Add a method that returns a nicely formatted description, and a `__repr__` if it has none.
2. [`properties.py`](../basics/09_classes/properties.py): Make a property reject negative values by raising `ValueError`, and show the error.
3. [`dataclasses_intro.py`](../basics/09_classes/dataclasses_intro.py): Add `order=True` to a dataclass and sort a list of instances.

## 10 Async

Chapter: [`basics/10_async/`](../basics/10_async/)

1. [`async_await.py`](../basics/10_async/async_await.py): Run three coroutines with different sleeps and show the total time is the longest, not the sum.
2. [`tasks_and_cancellation.py`](../basics/10_async/tasks_and_cancellation.py): Cancel a task halfway and print a message from inside it when it is cancelled.
3. [`timeouts_and_threads.py`](../basics/10_async/timeouts_and_threads.py): Change a timeout so the work finishes in time, then so it does not, and print each outcome.

## 11 Errors

Chapter: [`basics/11_errors/`](../basics/11_errors/)

1. [`try_except.py`](../basics/11_errors/try_except.py): Add an `else` and a `finally` to one example and print which blocks ran.
2. [`custom_exceptions.py`](../basics/11_errors/custom_exceptions.py): Add a subclass of the custom exception with an extra attribute, and catch it by its base class.
3. [`raising_exceptions.py`](../basics/11_errors/raising_exceptions.py): Re-raise a `KeyError` as your own error with `raise ... from` and read the chained traceback.

## 12 Modules and I/O

Chapter: [`basics/12_modules_io/`](../basics/12_modules_io/)

1. [`files_and_pathlib.py`](../basics/12_modules_io/files_and_pathlib.py): List every `.py` file in a temporary folder you create, sorted by size.
2. [`json_io.py`](../basics/12_modules_io/json_io.py): Round-trip a dict containing a date by converting the date to an ISO string and back.
3. [`context_managers.py`](../basics/12_modules_io/context_managers.py): Write a context manager class that prints how long its block took.

## 13 The standard library

Chapter: [`basics/13_standard_library/`](../basics/13_standard_library/)

1. [`collections_module.py`](../basics/13_standard_library/collections_module.py): Use `Counter` to find the three most common letters in a paragraph.
2. [`datetime_basics.py`](../basics/13_standard_library/datetime_basics.py): Print how many days remain from a fixed date until the next New Year.
3. [`regex_basics.py`](../basics/13_standard_library/regex_basics.py): Write a pattern that pulls every email-like address out of a block of text.

## 14 Testing

Chapter: [`basics/14_testing/`](../basics/14_testing/)

1. [`unittest_basics.py`](../basics/14_testing/unittest_basics.py): Add a test that checks an exception is raised, with `assertRaises`.
2. [`assert_and_doctest.py`](../basics/14_testing/assert_and_doctest.py): Add a doctest with one deliberately wrong expected value and read the failure report.
3. [`mocking_basics.py`](../basics/14_testing/mocking_basics.py): Mock a function that returns the time, and assert how many times it was called.

## 15 Typing

Chapter: [`basics/15_typing/`](../basics/15_typing/)

1. [`generics.py`](../basics/15_typing/generics.py): Write a generic `last[T](items: list[T]) -> T` using the 3.12 syntax.
2. [`typed_dict_and_literal.py`](../basics/15_typing/typed_dict_and_literal.py): Add an optional key to a `TypedDict` with `NotRequired`.
3. [`callables_and_overloads.py`](../basics/15_typing/callables_and_overloads.py): Type a function that takes a callback `Callable[[int], str]` and calls it.

## 16 Threads and processes

Chapter: [`basics/16_threads_and_processes/`](../basics/16_threads_and_processes/)

1. [`race_conditions_and_locks.py`](../basics/16_threads_and_processes/race_conditions_and_locks.py): Increase the thread count and show the unlocked counter going wrong more often.
2. [`thread_and_process_pools.py`](../basics/16_threads_and_processes/thread_and_process_pools.py): Swap a thread pool for a process pool on CPU work and compare the times.
3. [`thread_safe_queues.py`](../basics/16_threads_and_processes/thread_safe_queues.py): Add a second consumer thread and print which consumer handled each item.

## 17 The OS and the command line

Chapter: [`basics/17_os_and_command_line/`](../basics/17_os_and_command_line/)

1. [`command_line_arguments.py`](../basics/17_os_and_command_line/command_line_arguments.py): Add a `--verbose` flag and print extra output only when it is passed.
2. [`environment_and_platform.py`](../basics/17_os_and_command_line/environment_and_platform.py): Read a custom environment variable with a default, and run it once with the variable set.
3. [`exit_codes_and_cleanup.py`](../basics/17_os_and_command_line/exit_codes_and_cleanup.py): Make the script exit with code 2 on bad input and check `$?` (or `%ERRORLEVEL%`).

## 18 Data and storage

Chapter: [`basics/18_data_and_storage/`](../basics/18_data_and_storage/)

1. [`sqlite3_queries.py`](../basics/18_data_and_storage/sqlite3_queries.py): Add a query that groups rows and counts them with `GROUP BY`.
2. [`binary_data_and_struct.py`](../basics/18_data_and_storage/binary_data_and_struct.py): Pack a record with a new field and unpack it again.
3. [`hashing_and_secrets.py`](../basics/18_data_and_storage/hashing_and_secrets.py): Generate a URL-safe token and check that two tokens are never equal over 1,000 tries.

## 19 Networking

Chapter: [`basics/19_networking/`](../basics/19_networking/)

1. [`urls_and_query_strings.py`](../basics/19_networking/urls_and_query_strings.py): Build a URL with three query parameters, one containing spaces, using `urlencode`.
2. [`sockets_echo_server.py`](../basics/19_networking/sockets_echo_server.py): Make the server reply in upper case and adjust the client's expected output.
3. [`http_server_and_client.py`](../basics/19_networking/http_server_and_client.py): Add a new path to the handler that returns JSON, and fetch it from the client.

## 20 Performance

Chapter: [`basics/20_performance/`](../basics/20_performance/)

1. [`measuring_with_timeit.py`](../basics/20_performance/measuring_with_timeit.py): Time a list comprehension against an equivalent `for` loop with `append`.
2. [`choosing_data_structures.py`](../basics/20_performance/choosing_data_structures.py): Measure membership tests in a list versus a set for 100,000 items.
3. [`profiling_with_cprofile.py`](../basics/20_performance/profiling_with_cprofile.py): Profile a slow function of your own and sort the report by cumulative time.

## 21 Pythonic code

Chapter: [`basics/21_pythonic_code/`](../basics/21_pythonic_code/)

1. [`idiomatic_loops.py`](../basics/21_pythonic_code/idiomatic_loops.py): Rewrite a `range(len(...))` loop of your own using `enumerate` or `zip`.
2. [`eafp_vs_lbyl.py`](../basics/21_pythonic_code/eafp_vs_lbyl.py): Write the same dict lookup both ways and decide which you prefer.
3. [`common_mistakes.py`](../basics/21_pythonic_code/common_mistakes.py): Add another classic mistake (such as `is` with integers) with its fix.

## 22 Packaging and projects

Chapter: [`basics/22_packaging_and_projects/`](../basics/22_packaging_and_projects/)

1. [`virtual_environments.py`](../basics/22_packaging_and_projects/virtual_environments.py): Create a virtual environment by hand following the file, and print `sys.prefix` inside it.
2. [`pyproject_and_packages.py`](../basics/22_packaging_and_projects/pyproject_and_packages.py): Add a console script entry to the example `pyproject.toml` text.
3. [`project_layout_and_tests.py`](../basics/22_packaging_and_projects/project_layout_and_tests.py): Add one more module and test to the generated example project.

## 23 What's new in Python

Chapter: [`basics/23_whats_new_in_python/`](../basics/23_whats_new_in_python/)

1. [`better_error_messages.py`](../basics/23_whats_new_in_python/better_error_messages.py): Trigger a `NameError` from a typo and read the "Did you mean" suggestion.
2. [`template_strings.py`](../basics/23_whats_new_in_python/template_strings.py): Write your own t-string processor that upper-cases every interpolated value (3.14 only).
3. [`naming_clashes.py`](../basics/23_whats_new_in_python/naming_clashes.py): Save a scratch file named after a stdlib module and see the warning, then delete it.

## 24 GUI and graphics

Chapter: [`basics/24_gui_and_graphics/`](../basics/24_gui_and_graphics/)

1. [`tkinter_first_window.py`](../basics/24_gui_and_graphics/tkinter_first_window.py): Add a second button that changes the label's text, and run it with `--gui`.
2. [`turtle_patterns.py`](../basics/24_gui_and_graphics/turtle_patterns.py): Change the pattern's angle and repeat count and draw a new shape with `--draw`.
3. [`tkinter_events_and_canvas.py`](../basics/24_gui_and_graphics/tkinter_events_and_canvas.py): Make the canvas draw a dot wherever you click.

## 25 Text formats and the web

Chapter: [`basics/25_text_formats_and_the_web/`](../basics/25_text_formats_and_the_web/)

1. [`html_parser_basics.py`](../basics/25_text_formats_and_the_web/html_parser_basics.py): Collect every link's text as well as its `href`.
2. [`xml_etree_basics.py`](../basics/25_text_formats_and_the_web/xml_etree_basics.py): Add a new element to the XML document and print it back out.
3. [`email_messages.py`](../basics/25_text_formats_and_the_web/email_messages.py): Add an attachment to the example message and print its headers.
