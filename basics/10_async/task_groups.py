"""`asyncio.TaskGroup` — structured concurrency (Python 3.11+).

A TaskGroup is an `async with` block that owns the tasks started inside it.
The block does not end until every task has finished, so no task is left
running in the background by accident. If one task fails, the others are
cancelled and the errors come out together as an ExceptionGroup.
"""


import asyncio


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done"


async def basic_group() -> None:
    async with asyncio.TaskGroup() as tg:
        a = tg.create_task(fetch("a", 0.02))
        b = tg.create_task(fetch("b", 0.01))
    # Leaving the block means both tasks have finished.
    print(f"results: {a.result()}, {b.result()}")


def main() -> None:
    asyncio.run(basic_group())


if __name__ == "__main__":
    main()
