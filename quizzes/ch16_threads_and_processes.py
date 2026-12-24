"""Quiz: Threads and processes (chapter 16).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch16_threads_and_processes.py --play

The lessons are in basics/16_threads_and_processes/.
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
        prompt='Which kind of work do threads speed up in CPython (with the GIL)?',
        choices=(
            'Waiting on I/O such as network or disk',
            'Heavy pure-Python number crunching',
            'Neither',
        ),
        answer=0,
        explain='While a thread waits on I/O it releases the GIL so others can run.',
    ),
    Question(
        prompt='What does thread.join() do?',
        choices=(
            'Waits until the thread finishes',
            'Starts the thread',
            'Merges two threads',
        ),
        answer=0,
        explain='join blocks the caller until that thread is done.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 1, 4]',
            '[4, 1, 0]',
            'the order varies',
        ),
        answer=0,
        explain=(
            'Executor.map returns results in input order, whatever '
            'order they finish.'
        ),
        code=(
            'from concurrent.futures import ThreadPoolExecutor\n'
            'with ThreadPoolExecutor(3) as pool:\n'
            '    print(list(pool.map(lambda n: n * n, range(3))))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='Why can `counter += 1` from many threads lose updates?',
        choices=(
            'It is read, add, write: another thread can step in between',
            'Integers are immutable',
            'Threads copy all globals',
        ),
        answer=0,
        explain='The steps are not atomic; protect them with a Lock.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '4000',
            'less than 4000',
            'it varies',
        ),
        answer=0,
        explain='The lock makes each increment atomic, so no update is lost.',
        code=(
            'import threading\n'
            'count = 0\n'
            'lock = threading.Lock()\n'
            'def work():\n'
            '    global count\n'
            '    for _ in range(1000):\n'
            '        with lock:\n'
            '            count += 1\n'
            'ts = [threading.Thread(target=work) for _ in range(4)]\n'
            'for t in ts: t.start()\n'
            'for t in ts: t.join()\n'
            'print(count)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'a b',
            'b a',
            'Empty',
        ),
        answer=0,
        explain='queue.Queue is first in, first out.',
        code=(
            'import queue\n'
            'q = queue.Queue()\n'
            "q.put('a')\n"
            "q.put('b')\n"
            'print(q.get(), q.get())\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt="Why does multiprocessing code need `if __name__ == '__main__':`?",
        choices=(
            'Child processes may re-import the main module',
            'It makes processes faster',
            'Pickle requires it',
        ),
        answer=0,
        explain=(
            'Under the spawn start method each child imports your '
            'script; the guard stops it from launching processes '
            'again.'
        ),
    ),
    Question(
        prompt='Best tool for CPU-heavy pure-Python work on many cores?',
        choices=(
            'ProcessPoolExecutor',
            'ThreadPoolExecutor',
            'asyncio',
        ),
        answer=0,
        explain='Separate processes each have their own interpreter and GIL.',
    ),
    Question(
        prompt='What does a daemon thread do when the main program ends?',
        choices=(
            'It is stopped abruptly',
            'It keeps the program alive',
            'It raises an error',
        ),
        answer=0,
        explain='Python does not wait for daemon threads at exit.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
