# 23 · What's new in Python 3.13 and 3.14

What the two most recent releases changed: friendlier errors, a new REPL, t-strings, lazy annotations, free threading and more.

Read the files in this order; each one runs on its own, on Python 3.12 or newer. Features from a newer Python are skipped with a message that shows what they would print:

| # | File | What it teaches |
|---|------|-----------------|
| 1 | [`better_error_messages.py`](better_error_messages.py) | "Did you mean...?" suggestions, keyword typo hints and coloured tracebacks. |
| 2 | [`the_new_repl.py`](the_new_repl.py) | The 3.13 interactive interpreter: multiline editing, F1/F2/F3, `exit` without `()`. |
| 3 | [`template_strings.py`](template_strings.py) | 3.14 t-strings: `Template` and `Interpolation`, and escaping HTML safely. |
| 4 | [`lazy_annotations.py`](lazy_annotations.py) | 3.14 lazy annotations, `annotationlib` and forward references without quotes. |
| 5 | [`free_threading.py`](free_threading.py) | The free-threaded (no GIL) build: checking for it and timing threads. |
| 6 | [`smaller_changes.py`](smaller_changes.py) | `copy.replace`, `except A, B:`, `map(strict=True)`, `compression.zstd`, `Path.copy`. |
| 7 | [`naming_clashes.py`](naming_clashes.py) | How a file named like a standard library module hides it, and how to avoid that. |

```bash
python3 basics/23_whats_new_in_python/better_error_messages.py
```

## Practice

Open [`exercises/ch23_whats_new_in_python.py`](../../exercises/ch23_whats_new_in_python.py), fill in each function, and run the file until every line says `[solved]`. Stuck? Compare with [`exercises/solutions/ch23_whats_new_in_python.py`](../../exercises/solutions/ch23_whats_new_in_python.py).

## Quiz

Check what stuck: `python3 quizzes/ch23_whats_new_in_python.py --play` asks you the questions; run it without `--play` to see every answer explained. ([`quizzes/ch23_whats_new_in_python.py`](../../quizzes/ch23_whats_new_in_python.py))

## Try it yourself

Three small changes to make to this chapter's files, from easy to harder: [challenges for chapter 23](../../docs/challenges.md#23-whats-new-in-python).


## Going deeper

- [`basics/11_errors/debugging_tools.py`](../11_errors/debugging_tools.py)
- [`basics/12_modules_io/modules_and_imports.py`](../12_modules_io/modules_and_imports.py)
- [`basics/15_typing/hints_at_runtime.py`](../15_typing/hints_at_runtime.py)
- [`basics/16_threads_and_processes/choosing_concurrency.py`](../16_threads_and_processes/choosing_concurrency.py)
- [`basics/18_data_and_storage/compression_and_archives.py`](../18_data_and_storage/compression_and_archives.py)
- [`data_compression/`](../../data_compression/), the folder that was renamed to avoid the 3.14 clash

---

← [22_packaging_and_projects](../22_packaging_and_projects/) · [24_gui_and_graphics](../24_gui_and_graphics/) →
