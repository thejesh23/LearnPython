"""Quiz: Hello, world (chapter 00).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch00_hello_world.py --play

The lessons are in basics/00_hello_world/.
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
            'Hello, world!',
            "'Hello, world!'",
            'print(Hello, world!)',
        ),
        answer=0,
        explain='print shows the text without the quotes.',
        code=(
            'print("Hello, world!")\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'a b',
            'ab',
            'a-b',
        ),
        answer=2,
        explain='sep replaces the default space between the values.',
        code=(
            'print("a", "b", sep="-")\n'
        ),
    ),
    Question(
        prompt='What starts a comment in Python?',
        choices=(
            '//',
            '#',
            '--',
        ),
        answer=1,
        explain='Everything after # on a line is ignored by Python.',
    ),
]


QUESTIONS += [
    Question(
        prompt='Why do lesson files use if __name__ == "__main__":?',
        choices=(
            'It makes the file run faster',
            (
                'The code under it runs only when the file is run directly, not when '
                'imported'
            ),
            'Python refuses to run files without it',
        ),
        answer=1,
        explain=(
            'When a file is imported, __name__ is the module name, so the guarded code '
            'is skipped.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1 2',
            '12',
            '1\n2',
        ),
        answer=1,
        explain="end='' stops print from adding a newline after the first call.",
        code=(
            'print(1, end="")\n'
            'print(2)\n'
        ),
    ),
    Question(
        prompt='What is the triple-quoted string at the top of a file called?',
        choices=(
            'a module docstring',
            'a comment block',
            'a header import',
        ),
        answer=0,
        explain='A string as the first statement of a module becomes its docstring.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '3',
            '1 + 2',
            '12',
        ),
        answer=0,
        explain='print evaluates the expression first and prints the result.',
        code=(
            'print(1 + 2)\n'
        ),
    ),
    Question(
        prompt='How do you run hello_world.py from the repo root?',
        choices=(
            'python basics/00_hello_world/hello_world.py',
            'run hello_world',
            'import hello_world.py',
        ),
        answer=0,
        explain='You pass the file path to the python command.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '',
            'None',
            'an error',
        ),
        answer=0,
        explain='print() with no arguments prints just an empty line.',
        code=(
            'print()\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
