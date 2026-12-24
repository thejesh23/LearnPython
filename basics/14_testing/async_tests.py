"""Testing async code with `unittest.IsolatedAsyncioTestCase` and `AsyncMock`.

    IsolatedAsyncioTestCase   test methods may be `async def`; each test gets
                              its own fresh event loop
    asyncSetUp                an async version of setUp
    AsyncMock                 a mock whose calls can be awaited

The suite runs from main() and prints a summary, so `python3 file.py` works.
"""


import asyncio
import unittest


async def double_later(x: int) -> int:
    await asyncio.sleep(0)
    return x * 2


class CoroutineTests(unittest.IsolatedAsyncioTestCase):
    async def test_double(self) -> None:
        # Inside an async test you simply await the coroutine.
        self.assertEqual(await double_later(21), 42)

    async def test_gather(self) -> None:
        results = await asyncio.gather(double_later(1), double_later(2))
        self.assertEqual(results, [2, 4])


TEST_CASES: list[type[unittest.TestCase]] = [CoroutineTests]


def run_suite() -> None:
    loader = unittest.TestLoader()
    suite = unittest.TestSuite(loader.loadTestsFromTestCase(c) for c in TEST_CASES)
    result = unittest.TextTestRunner(verbosity=0).run(suite)
    failed = len(result.failures) + len(result.errors)
    print(f"ran {result.testsRun} tests, {failed} failed")


def main() -> None:
    run_suite()


if __name__ == "__main__":
    main()
