"""Quiz: Operators (chapter 03).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch03_operators.py --play

The lessons are in basics/03_operators/.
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
        prompt='What does this print?',
        choices=(
            '-4 1',
            '-3 -1',
            '-4 -1',
        ),
        answer=0,
        explain='// floors toward minus infinity and % takes the sign of the divisor.',
        code=(
            'print(-7 // 2, -7 % 2)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '8',
            '6',
            '9',
        ),
        answer=0,
        explain='** is exponent.',
        code=(
            'print(2 ** 3)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
        ),
        answer=0,
        explain='Comparisons chain: 1 < x < 10 means 1 < x and x < 10.',
        code=(
            'x = 5\n'
            'print(1 < x < 10)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '0',
            'hi',
            'False',
        ),
        answer=1,
        explain='or returns the first truthy operand, not a bool.',
        code=(
            'print(0 or "hi")\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[]',
            '3',
            'False',
        ),
        answer=0,
        explain='and returns the first falsy operand.',
        code=(
            'print([] and 3)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True False',
            'True True',
            'False True',
        ),
        answer=0,
        explain=(
            '== compares values; `is` compares identity, and two lists are separate '
            'objects.'
        ),
        code=(
            'a = [1]\n'
            'b = [1]\n'
            'print(a == b, a is b)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
        ),
        answer=0,
        explain='`in` on a dict checks its keys.',
        code=(
            'print("a" in {"a": 1})\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '3',
            'None',
            'True',
        ),
        answer=0,
        explain='The walrus := assigns and also returns the value.',
        code=(
            'if (n := len([1, 2, 3])) > 2:\n'
            '    print(n)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '14',
            '20',
            '10',
        ),
        answer=0,
        explain='* binds tighter than +.',
        code=(
            'print(2 + 3 * 4)\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
