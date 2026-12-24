"""Testing async code with `unittest.IsolatedAsyncioTestCase` and `AsyncMock`.

    IsolatedAsyncioTestCase   test methods may be `async def`; each test gets
                              its own fresh event loop
    asyncSetUp                an async version of setUp
    AsyncMock                 a mock whose calls can be awaited

The suite runs from main() and prints a summary, so `python3 file.py` works.
"""


import asyncio
import unittest
from unittest.mock import AsyncMock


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


class Inbox:
    def __init__(self) -> None:
        self.messages: list[str] = []

    async def load(self) -> None:
        await asyncio.sleep(0)
        self.messages = ["hi", "meeting at 3"]


class SetUpTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        # Runs before every test, and may await things.
        self.inbox = Inbox()
        await self.inbox.load()

    async def test_loaded(self) -> None:
        self.assertEqual(len(self.inbox.messages), 2)


TEST_CASES.append(SetUpTests)


async def greet_user(client: object, user_id: int) -> str:
    profile = await client.get_profile(user_id)  # type: ignore[attr-defined]
    return f"Hello, {profile['name']}!"


class AsyncMockTests(unittest.IsolatedAsyncioTestCase):
    async def test_greet(self) -> None:
        client = AsyncMock()
        client.get_profile.return_value = {"name": "Ana"}
        self.assertEqual(await greet_user(client, 7), "Hello, Ana!")
        client.get_profile.assert_awaited_once_with(7)

    async def test_error(self) -> None:
        client = AsyncMock()
        client.get_profile.side_effect = ConnectionError("offline")
        with self.assertRaises(ConnectionError):
            await greet_user(client, 7)


TEST_CASES.append(AsyncMockTests)


def main() -> None:
    run_suite()


if __name__ == "__main__":
    main()
