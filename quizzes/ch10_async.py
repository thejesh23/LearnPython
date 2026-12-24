"""Quiz: Async (chapter 10).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch10_async.py --play

The lessons are in basics/10_async/.
"""


import contextlib
import io
import sys
from dataclasses import dataclass


# --- Quiz engine (identical in every quiz file; do not edit) ----------------


@dataclass(frozen=True)
class Question:
    """One multiple-choice question.

    If `code` is given, the question asks what the code prints, and the quiz
    checks itself: it runs the code and confirms the right choice matches.
    """

    prompt: str
    choices: tuple[str, ...]
    answer: int  # index into choices
    explain: str
    code: str = ""


def printed_by(code: str) -> str:
    """Run a snippet and return what it printed, stripped."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(code, {"__name__": "__quiz__"})
    return buffer.getvalue().strip()


def check_question(question: Question) -> None:
    if question.code:
        actual = printed_by(question.code)
        expected = question.choices[question.answer]
        assert actual == expected, f"{question.prompt!r}: prints {actual!r}"


def ask(question: Question, number: int, play: bool) -> bool:
    print(f"Q{number}. {question.prompt}")
    if question.code:
        for line in question.code.strip().splitlines():
            print(f"      {line}")
    for i, choice in enumerate(question.choices):
        print(f"   {chr(97 + i)}) {choice}")
    if play:
        reply = input("your answer: ").strip().lower()
        correct = reply == chr(97 + question.answer)
        print("   correct!" if correct else "   not quite.")
    else:
        correct = True
        print(f"   answer: {chr(97 + question.answer)}")
    print(f"   why: {question.explain}")
    print()
    return correct


def run_quiz(questions: list[Question], play: bool) -> None:
    for question in questions:
        check_question(question)
    score = sum(ask(q, n, play) for n, q in enumerate(questions, 1))
    if play:
        print(f"score: {score}/{len(questions)}")
    else:
        print(f"{len(questions)} questions, all answers self-checked.")
        print("Run with --play to answer them yourself.")


QUESTIONS: list[Question] = [
    Question(
        prompt='What does calling an async def function return?',
        choices=(
            'Its result',
            'A coroutine object that must be awaited',
            'A thread',
        ),
        answer=1,
        explain='Nothing runs until the coroutine is awaited or scheduled.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '42',
            '<coroutine>',
            'None',
        ),
        answer=0,
        explain='asyncio.run drives the coroutine and returns its result.',
        code=(
            'import asyncio\n'
            'async def answer():\n'
            '    return 42\n'
            'print(asyncio.run(answer()))\n'
        ),
    ),
    Question(
        prompt='Why use await asyncio.sleep() instead of time.sleep() in async code?',
        choices=(
            'It is more precise',
            'It lets other tasks run while waiting',
            'time.sleep does not exist',
        ),
        answer=1,
        explain='time.sleep blocks the whole event loop.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2]',
            '[2, 1]',
            '(1, 2)',
        ),
        answer=0,
        explain='gather returns results in argument order, whatever finishes first.',
        code=(
            'import asyncio\n'
            'async def v(x, d):\n'
            '    await asyncio.sleep(d)\n'
            '    return x\n'
            'async def main():\n'
            '    return await asyncio.gather(v(1, 0.02), v(2, 0))\n'
            'print(asyncio.run(main()))\n'
        ),
    ),
    Question(
        prompt='What does asyncio.create_task do?',
        choices=(
            'Schedules a coroutine to run concurrently',
            'Runs it in a new process',
            'Awaits it immediately',
        ),
        answer=0,
        explain='The task starts as soon as the loop gets control.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'timeout',
            'done',
            'an error',
        ),
        answer=0,
        explain=(
            'wait_for cancels the coroutine and raises TimeoutError when time is up.'
        ),
        code=(
            'import asyncio\n'
            'async def main():\n'
            '    try:\n'
            '        await asyncio.wait_for(asyncio.sleep(1), 0.01)\n'
            '    except TimeoutError:\n'
            "        print('timeout')\n"
            'asyncio.run(main())\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 1, 2]',
            '[]',
            'an error',
        ),
        answer=0,
        explain='async for consumes an async generator.',
        code=(
            'import asyncio\n'
            'async def gen():\n'
            '    for i in range(3):\n'
            '        yield i\n'
            'async def main():\n'
            '    return [i async for i in gen()]\n'
            'print(asyncio.run(main()))\n'
        ),
    ),
    Question(
        prompt='How do you run blocking code without freezing the loop?',
        choices=(
            'await asyncio.to_thread(fn)',
            'call fn() directly',
            'asyncio.block(fn)',
        ),
        answer=0,
        explain='to_thread runs it in a worker thread and awaits the result.',
    ),
    Question(
        prompt='What exception does a task see when it is cancelled?',
        choices=(
            'asyncio.CancelledError',
            'KeyboardInterrupt',
            'TimeoutError',
        ),
        answer=0,
        explain='cancel() raises CancelledError inside the task at its next await.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
