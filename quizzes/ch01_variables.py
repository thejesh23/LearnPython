"""Quiz: Variables (chapter 01).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch01_variables.py --play

The lessons are in basics/01_variables/.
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
            '1',
            '2',
            'an error',
        ),
        answer=0,
        explain='y was bound to the value 1; rebinding x later does not change y.',
        code=(
            'x = 1\n'
            'y = x\n'
            'x = 2\n'
            'print(y)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2] [1, 2]',
            '[1, 2] [1]',
            '[1] [1, 2]',
        ),
        answer=0,
        explain=(
            'a and b are two names for the same list, so the append shows through '
            'both.'
        ),
        code=(
            'a = [1]\n'
            'b = a\n'
            'b.append(2)\n'
            'print(a, b)\n'
        ),
    ),
    Question(
        prompt='What does assignment do in Python?',
        choices=(
            'Copies the value into a box',
            'Binds a name to an object',
            'Declares the type of the name',
        ),
        answer=1,
        explain='Names are labels pointing at objects; nothing is copied.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '2 1',
            '1 2',
            '2 2',
        ),
        answer=0,
        explain=(
            'The right side is built as a tuple first, then unpacked, so the swap '
            'works.'
        ),
        code=(
            'a, b = 1, 2\n'
            'a, b = b, a\n'
            'print(a, b)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1 [2, 3] 4',
            '1 2 [3, 4]',
            '[1, 2] 3 4',
        ),
        answer=0,
        explain='The starred name collects everything the other names do not take.',
        code=(
            'first, *middle, last = [1, 2, 3, 4]\n'
            'print(first, middle, last)\n'
        ),
    ),
    Question(
        prompt='How do you mark a constant by convention?',
        choices=(
            'const max_size = 10',
            'MAX_SIZE = 10',
            'final max_size = 10',
        ),
        answer=1,
        explain=(
            "Python has no const keyword; UPPER_CASE names signal 'do not change'."
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='Which is a valid variable name?',
        choices=(
            '2nd_place',
            'second-place',
            'second_place',
        ),
        answer=2,
        explain='Names may not start with a digit or contain hyphens.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '0 0',
            '0 1',
            'an error',
        ),
        answer=0,
        explain='Chained assignment binds both names to the same value.',
        code=(
            'a = b = 0\n'
            'print(a, b)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '5',
            '6',
            'an error',
        ),
        answer=1,
        explain='x += 1 rebinds x to x + 1.',
        code=(
            'x = 5\n'
            'x += 1\n'
            'print(x)\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
