"""Quiz: Types (chapter 02).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch02_types.py --play

The lessons are in basics/02_types/.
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
            '2.5 2',
            '2 2.5',
            '2.5 2.5',
        ),
        answer=0,
        explain='/ always gives a float; // floors to an int.',
        code=(
            'print(5 / 2, 5 // 2)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
        ),
        answer=1,
        explain='0.1 and 0.2 are not exact in binary floating point.',
        code=(
            'print(0.1 + 0.2 == 0.3)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '0.3',
            '0.30000000000000004',
        ),
        answer=0,
        explain='Decimal built from strings does exact decimal arithmetic.',
        code=(
            'from decimal import Decimal\n'
            'print(Decimal("0.1") + Decimal("0.2"))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'True True',
            'False False',
            'True False',
        ),
        answer=2,
        explain='Empty strings are falsy, but a non-empty string like "0" is truthy.',
        code=(
            'print(bool("0"), bool(""))\n'
        ),
    ),
    Question(
        prompt='How should you test whether x is None?',
        choices=(
            'x == None',
            'x is None',
            'type(x) == None',
        ),
        answer=1,
        explain='None is a singleton, so identity with `is` is the idiom.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '3',
            '3.9',
            '4',
        ),
        answer=0,
        explain='int() truncates toward zero; it does not round.',
        code=(
            'print(int(3.9))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            "<class 'str'>",
            "<class 'int'>",
            'str',
        ),
        answer=0,
        explain='input-like text stays a str until you convert it.',
        code=(
            'print(type("42"))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1/2',
            '0.5',
            'Fraction(1, 2)',
        ),
        answer=0,
        explain='Fraction keeps exact ratios and prints as numerator/denominator.',
        code=(
            'from fractions import Fraction\n'
            'print(Fraction(1, 4) + Fraction(1, 4))\n'
        ),
    ),
    Question(
        prompt='What do type hints like def f(x: int) -> str do at run time?',
        choices=(
            'Raise an error on the wrong type',
            'Nothing; they are notes for tools and readers',
            'Convert the argument to int',
        ),
        answer=1,
        explain='Python does not enforce hints; type checkers like mypy read them.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
