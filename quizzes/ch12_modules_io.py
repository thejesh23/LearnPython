"""Quiz: Modules and I/O (chapter 12).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch12_modules_io.py --play

The lessons are in basics/12_modules_io/.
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
            '4.0',
            '4',
            'an error',
        ),
        answer=0,
        explain='from math import sqrt imports just that name.',
        code=(
            'from math import sqrt\n'
            'print(sqrt(16))\n'
        ),
    ),
    Question(
        prompt='What does a with block guarantee for a file?',
        choices=(
            'It is closed even if an error happens',
            'It is read faster',
            'It is locked against other programs',
        ),
        answer=0,
        explain="The context manager's exit code always runs.",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'txt notes',
            'notes.txt notes',
            '.txt notes',
        ),
        answer=2,
        explain='Path.suffix includes the dot; stem is the name without it.',
        code=(
            'from pathlib import Path\n'
            "p = Path('docs/notes.txt')\n"
            'print(p.suffix, p.stem)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '{"a": [1, 2]}',
            "{'a': [1, 2]}",
            'a: [1, 2]',
        ),
        answer=0,
        explain='json.dumps writes JSON, which uses double quotes.',
        code=(
            'import json\n'
            "print(json.dumps({'a': [1, 2]}))\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'None',
            'null',
            'an error',
        ),
        answer=0,
        explain='JSON null becomes Python None.',
        code=(
            'import json\n'
            "print(json.loads('null'))\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "['name', 'age'] ['Ana', '30']",
            "['name', 'age']",
            'Ana 30',
        ),
        answer=0,
        explain='csv.reader yields each row as a list of strings.',
        code=(
            'import csv, io\n'
            "rows = list(csv.reader(io.StringIO('name,age\\nAna,30\\n')))\n"
            'print(rows[0], rows[1])\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'enter\nbody\nexit',
            'body',
            'enter\nexit',
        ),
        answer=0,
        explain='@contextmanager runs code before and after the yield.',
        code=(
            'from contextlib import contextmanager\n'
            '@contextmanager\n'
            'def tag():\n'
            "    print('enter')\n"
            '    yield\n'
            "    print('exit')\n"
            'with tag():\n'
            "    print('body')\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'ok',
            'an error',
            '',
        ),
        answer=0,
        explain='suppress swallows the listed exception.',
        code=(
            'from contextlib import suppress\n'
            'with suppress(KeyError):\n'
            "    {}['x']\n"
            "print('ok')\n"
        ),
    ),
    Question(
        prompt='Which stdlib module reads TOML config files?',
        choices=(
            'tomllib',
            'configparser',
            'toml',
        ),
        answer=0,
        explain='tomllib (3.11+) parses TOML; configparser handles INI files.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
