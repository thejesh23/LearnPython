"""Quiz: Performance (chapter 20).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch20_performance.py --play

The lessons are in basics/20_performance/.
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
        prompt='First step before optimising code?',
        choices=(
            'Measure to find what is actually slow',
            'Rewrite it in C',
            'Add caching everywhere',
        ),
        answer=0,
        explain='Guessing usually targets the wrong place; profile first.',
    ),
    Question(
        prompt='Why does timeit run a snippet many times?',
        choices=(
            'To smooth out noise from a single run',
            'To warm up the GIL',
            'Python is random',
        ),
        answer=0,
        explain='One run is too short and too noisy to compare reliably.',
    ),
    Question(
        prompt='What does cProfile report?',
        choices=(
            'Calls and time spent per function',
            'Memory per line',
            'CPU temperature',
        ),
        answer=0,
        explain='It counts calls and cumulative time for each function.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does tracemalloc measure?',
        choices=(
            'Memory allocations',
            'CPU time',
            'Disk I/O',
        ),
        answer=0,
        explain='It traces where Python allocates memory.',
    ),
    Question(
        prompt='Membership test that stays fast as data grows?',
        choices=(
            'x in a_set',
            'x in a_list',
            'x in a_tuple',
        ),
        answer=0,
        explain='Sets hash; lists and tuples scan item by item.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1 2',
            '2 1',
            '1 1',
        ),
        answer=0,
        explain='deque.popleft is O(1); the oldest item comes out first.',
        code=(
            'from collections import deque\n'
            'd = deque([1, 2, 3])\n'
            'print(d.popleft(), d.popleft())\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'abc',
            "['a', 'b', 'c']",
            'a b c',
        ),
        answer=0,
        explain=(
            'str.join builds one string in a single pass, faster '
            'than += in a loop.'
        ),
        code="print(''.join(['a', 'b', 'c']))\n",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2, 3]',
            '[3, 1, 2]',
            'None',
        ),
        answer=0,
        explain='heapq keeps a min-heap; nsmallest gives the n smallest in order.',
        code='import heapq\nprint(heapq.nsmallest(3, [5, 3, 1, 2, 4]))\n',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
            'TypeError',
        ),
        answer=0,
        explain=(
            'A generator expression produces the same total without'
            ' building a list.'
        ),
        code=(
            'print(sum(n * n for n in range(10)) == sum([n * n for '
            'n in range(10)])) '
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
