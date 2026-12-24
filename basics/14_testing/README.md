# 14 · Testing

Checking your code automatically, from `assert` to `unittest.mock`.

Read the files in this order; each one runs on its own:

| # | File | What it teaches |
|---|------|-----------------|
| 1 | [`assert_and_doctest.py`](assert_and_doctest.py) | The two lightest ways to check code: `assert` and doctest. |
| 2 | [`unittest_basics.py`](unittest_basics.py) | `unittest` — Python's built-in test framework. |
| 3 | [`mocking_basics.py`](mocking_basics.py) | `unittest.mock` — stand-ins for things a test should not really touch. |
| 4 | [`async_tests.py`](async_tests.py) | Testing async code with `IsolatedAsyncioTestCase` and `AsyncMock`. |

```bash
python3 basics/14_testing/assert_and_doctest.py
```

## Practice

Open [`exercises/ch14_testing.py`](../../exercises/ch14_testing.py), fill in each function, and run the file until every line says `[solved]`. Stuck? Compare with [`exercises/solutions/ch14_testing.py`](../../exercises/solutions/ch14_testing.py).

## Quiz

Check what stuck: `python3 quizzes/ch14_testing.py --play` asks you the questions; run it without `--play` to see every answer explained. ([`quizzes/ch14_testing.py`](../../quizzes/ch14_testing.py))

## Try it yourself

Three small changes to make to this chapter's files, from easy to harder: [challenges for chapter 14](../../docs/challenges.md#14-testing).


## Going deeper

- [`advanced/testing_with_unittest.py`](../../advanced/testing_with_unittest.py)

---

← [13_standard_library](../13_standard_library/) · [15_typing](../15_typing/) →
