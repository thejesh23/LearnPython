"""Quiz: Strings (chapter 04).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch04_strings.py --play

The lessons are in basics/04_strings/.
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
            'yth',
            'ytho',
            'pyt',
        ),
        answer=0,
        explain='Slices include the start index and exclude the stop.',
        code=(
            's = "python"\n'
            'print(s[1:4])\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'nohtyp',
            'python',
            'n',
        ),
        answer=0,
        explain='A step of -1 walks the string backwards.',
        code=(
            's = "python"\n'
            'print(s[::-1])\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'n',
            'o',
            'an error',
        ),
        answer=0,
        explain='Negative indexes count from the end.',
        code=(
            'print("python"[-1])\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '3.14',
            '3.14159',
            '3.1',
        ),
        answer=0,
        explain=':.2f formats with two decimal places.',
        code=(
            'pi = 3.14159\n'
            'print(f"{pi:.2f}")\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'x=5',
            '5',
            'x',
        ),
        answer=0,
        explain='f"{x=}" prints the expression text and its value.',
        code=(
            'x = 5\n'
            'print(f"{x=}")\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'a,b,c',
            'abc',
            "['a', 'b', 'c']",
        ),
        answer=0,
        explain='join puts the separator between the items.',
        code=(
            'print(",".join(["a", "b", "c"]))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            "['a', 'b', 'c']",
            'a b c',
            "['a b c']",
        ),
        answer=0,
        explain='split() with no argument splits on runs of whitespace.',
        code=(
            'print("a  b c".split())\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '4 4',
            '4 5',
            '5 5',
        ),
        answer=1,
        explain='len counts characters; UTF-8 needs 2 bytes for é.',
        code=(
            'w = "café"\n'
            'print(len(w), len(w.encode()))\n'
        ),
    ),
    Question(
        prompt='Why can\'t you do s[0] = "P" on a string?',
        choices=(
            'Strings are immutable',
            'Index 0 is reserved',
            'You must use s.set(0)',
        ),
        answer=0,
        explain='Build a new string instead, e.g. "P" + s[1:].',
    ),
    Question(
        prompt='What does a raw string r"\\n" contain?',
        choices=(
            'a newline',
            'a backslash and an n',
            'nothing',
        ),
        answer=1,
        explain=(
            'Raw strings keep backslashes as-is, handy for regex and Windows paths.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
