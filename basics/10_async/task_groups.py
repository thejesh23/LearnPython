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


async def many_tasks() -> None:
    names = ["red", "green", "blue"]
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch(n, 0.01 * i)) for i, n in enumerate(names)]
    # Results stay in the order the tasks were created.
    print([t.result() for t in tasks])


async def fail_after(delay: float) -> None:
    await asyncio.sleep(delay)
    raise ValueError("bad data")


async def slow(log: list[str]) -> None:
    try:
        await asyncio.sleep(1)
        log.append("slow finished")
    except asyncio.CancelledError:
        log.append("slow was cancelled")
        raise  # always let cancellation continue


async def failing_group() -> None:
    log: list[str] = []
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(slow(log))
            tg.create_task(fail_after(0.01))
    except* ValueError as group:
        # except* handles the matching errors inside an ExceptionGroup.
        print(f"caught: {[str(e) for e in group.exceptions]}")
    print(f"sibling: {log}")


async def timeout_demo() -> None:
    # asyncio.timeout (3.11+) cancels everything inside if time runs out.
    try:
        async with asyncio.timeout(0.05):
            async with asyncio.TaskGroup() as tg:
                tg.create_task(fetch("quick", 0.01))
                tg.create_task(fetch("too slow", 1))
    except TimeoutError:
        print("timed out: the whole group was cancelled")


def main() -> None:
    asyncio.run(basic_group())
    print()
    asyncio.run(many_tasks())
    print()
    asyncio.run(failing_group())
    print()
    asyncio.run(timeout_demo())


if __name__ == "__main__":
    main()
