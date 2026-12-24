"""Quiz: Control flow (chapter 05).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch05_control_flow.py --play

The lessons are in basics/05_control_flow/.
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
            'medium',
            'big',
            'small',
        ),
        answer=0,
        explain='The first true branch runs and the rest are skipped.',
        code=(
            'n = 7\n'
            'if n > 10:\n'
            '    print("big")\n'
            'elif n > 5:\n'
            '    print("medium")\n'
            'else:\n'
            '    print("small")\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 1, 2]',
            '[1, 2, 3]',
            '[0, 1, 2, 3]',
        ),
        answer=0,
        explain='range(3) stops before 3.',
        code=(
            'print(list(range(3)))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[2, 5, 8]',
            '[2, 5, 8, 11]',
            '[2, 3, 4]',
        ),
        answer=0,
        explain='range(start, stop, step) counts by step and stops before stop.',
        code=(
            'print(list(range(2, 11, 3)))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '1 a\n2 b',
            '0 a\n1 b',
            'a 1\nb 2',
        ),
        answer=0,
        explain='enumerate(..., start=1) numbers from 1.',
        code=(
            'for i, ch in enumerate("ab", start=1):\n'
            '    print(i, ch)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '3',
            '4',
            '2',
        ),
        answer=0,
        explain=(
            'The loop doubles n until it is 8 or more: 1, 2, 4, 8 is three doublings.'
        ),
        code=(
            'n, steps = 1, 0\n'
            'while n < 8:\n'
            '    n *= 2\n'
            '    steps += 1\n'
            'print(steps)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'no break',
            '',
            '2',
        ),
        answer=0,
        explain="A loop's else runs when the loop finished without break.",
        code=(
            'for x in [1, 3, 5]:\n'
            '    if x % 2 == 0:\n'
            '        break\n'
            'else:\n'
            '    print("no break")\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '1 3',
            '1 2 3',
            '1',
        ),
        answer=0,
        explain='continue skips the rest of that pass.',
        code=(
            'out = []\n'
            'for x in [1, 2, 3]:\n'
            '    if x == 2:\n'
            '        continue\n'
            '    out.append(x)\n'
            'print(*out)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'origin',
            'x-axis 3',
            'somewhere',
        ),
        answer=1,
        explain='match tries cases top to bottom and binds names in the pattern.',
        code=(
            'point = (3, 0)\n'
            'match point:\n'
            '    case (0, 0):\n'
            '        print("origin")\n'
            '    case (x, 0):\n'
            '        print("x-axis", x)\n'
            '    case _:\n'
            '        print("somewhere")\n'
        ),
    ),
    Question(
        prompt='What does case _: mean in a match statement?',
        choices=(
            'match an underscore string',
            'a catch-all that matches anything',
            'skip this case',
        ),
        answer=1,
        explain='_ is the wildcard pattern.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
