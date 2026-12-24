"""Quiz: Typing (chapter 15).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch15_typing.py --play

The lessons are in basics/15_typing/.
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
        prompt='Does Python check type hints when the program runs?',
        choices=(
            'No, hints are for tools like mypy and readers',
            'Yes, always',
            'Only in --strict mode',
        ),
        answer=0,
        explain='The interpreter stores hints but does not enforce them.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'hello',
            'TypeError',
            'None',
        ),
        answer=0,
        explain='The hint says int, but nothing stops a str at runtime.',
        code="def f(x: int) -> int:\n    return x\nprint(f('hello'))\n",
    ),
    Question(
        prompt='What does `def first[T](items: list[T]) -> T` declare?',
        choices=(
            'A generic function: the return type matches the item type',
            'A function that only takes lists of T objects',
            'A class named T',
        ),
        answer=0,
        explain='PEP 695 syntax (3.12+) declares the type variable T inline.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            "{'name': 'Ada'}",
            "Movie(name='Ada')",
            'TypeError',
        ),
        answer=0,
        explain=(
            'A TypedDict is a plain dict at runtime; it only guides'
            ' type checkers.'
        ),
        code=(
            'from typing import TypedDict\n'
            'class Movie(TypedDict):\n'
            '    name: str\n'
            "print(Movie(name='Ada'))\n"
        ),
    ),
    Question(
        prompt="Which hint says a value must be exactly 'r' or 'w'?",
        choices=(
            "Literal['r', 'w']",
            "str['r', 'w']",
            "Union['r', 'w']",
        ),
        answer=0,
        explain='Literal lists the allowed exact values.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '5 int',
            '5 UserId',
            'UserId(5) UserId',
        ),
        answer=0,
        explain=(
            'NewType returns the value unchanged at runtime; it is '
            'still an int.'
        ),
        code=(
            'from typing import NewType\n'
            "UserId = NewType('UserId', int)\n"
            'u = UserId(5)\n'
            'print(u, type(u).__name__)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does Final tell a type checker?',
        choices=(
            'The name must not be reassigned',
            'The value is immutable',
            'The class cannot be imported',
        ),
        answer=0,
        explain='Final forbids rebinding; it does not freeze the object.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "{'x': <class 'int'>, 'return': <class 'str'>}",
            "{'x': 'int'}",
            '{}',
        ),
        answer=0,
        explain="get_type_hints reads the annotations, including 'return'.",
        code=(
            'from typing import get_type_hints\n'
            'def f(x: int) -> str:\n'
            "    return ''\n"
            'print(get_type_hints(f))\n'
        ),
    ),
    Question(
        prompt='Callable[[int, str], bool] describes...',
        choices=(
            'A function taking an int and a str and returning bool',
            'A function returning a tuple (int, str, bool)',
            'A list of three callables',
        ),
        answer=0,
        explain=(
            'The first list is the parameter types, the second item'
            ' is the return type.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
