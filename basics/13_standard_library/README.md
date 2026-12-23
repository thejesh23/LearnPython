# 13 · The standard library

The batteries you will use every week: collections, functools, datetime, re, logging.

Read the files in this order; each one runs on its own:

| # | File | What it teaches |
|---|------|-----------------|
| 1 | [`collections_module.py`](collections_module.py) | `collections` — specialised containers that replace hand-written bookkeeping. |
| 2 | [`functools_tools.py`](functools_tools.py) | `functools` — tools that take functions and give back better functions. |
| 3 | [`datetime_basics.py`](datetime_basics.py) | `datetime` — dates, times, durations and time zones. |
| 4 | [`regex_basics.py`](regex_basics.py) | `re` — regular expressions for finding and rewriting text patterns. |
| 5 | [`logging_basics.py`](logging_basics.py) | `logging` — messages with levels, sources and timestamps, instead of print. |
| 6 | [`numbers_and_randomness.py`](numbers_and_randomness.py) | `math`, `statistics`, `random` — numbers, averages and controlled chance. |
| 7 | [`heapq_and_bisect.py`](heapq_and_bisect.py) | `heapq` and `bisect` — priority queues and binary search on plain lists. |
| 8 | [`zoneinfo_time_zones.py`](zoneinfo_time_zones.py) | `zoneinfo` — real time zones, daylight saving and why to store UTC. |

```bash
python3 basics/13_standard_library/collections_module.py
```

## Practice

Open [`exercises/ch13_standard_library.py`](../../exercises/ch13_standard_library.py), fill in each function, and run the file until every line says `[solved]`. Stuck? Compare with [`exercises/solutions/ch13_standard_library.py`](../../exercises/solutions/ch13_standard_library.py).

## Quiz

Check what stuck: `python3 quizzes/ch13_standard_library.py --play` asks you the questions; run it without `--play` to see every answer explained. ([`quizzes/ch13_standard_library.py`](../../quizzes/ch13_standard_library.py))

## Try it yourself

Three small changes to make to this chapter's files, from easy to harder: [challenges for chapter 13](../../docs/challenges.md#13-the-standard-library).


## Going deeper

- [`advanced/collections_module.py`](../../advanced/collections_module.py)
- [`advanced/functools_toolkit.py`](../../advanced/functools_toolkit.py)
- [`advanced/datetime_and_timezones.py`](../../advanced/datetime_and_timezones.py)
- [`advanced/regular_expressions.py`](../../advanced/regular_expressions.py)
- [`advanced/logging_setup.py`](../../advanced/logging_setup.py)
- [`advanced/decimal_and_precision.py`](../../advanced/decimal_and_precision.py)
- [`advanced/hashing_and_secrets.py`](../../advanced/hashing_and_secrets.py)

---

← [12_modules_io](../12_modules_io/) · [14_testing](../14_testing/) →
