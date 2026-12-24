"""Quiz: Packaging and projects (chapter 22).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch22_packaging_and_projects.py --play

The lessons are in basics/22_packaging_and_projects/.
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
        prompt='What is a virtual environment?',
        choices=(
            'An isolated folder with its own Python packages',
            'A virtual machine',
            'A Docker container',
        ),
        answer=0,
        explain='Each project gets its own site-packages, so versions do not clash.',
    ),
    Question(
        prompt='Which command creates one?',
        choices=(
            'python -m venv .venv',
            'pip venv .venv',
            'python --venv',
        ),
        answer=0,
        explain='venv is in the standard library.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
            'it varies',
        ),
        answer=0,
        explain=(
            'Outside a venv, sys.prefix equals sys.base_prefix; '
            'inside, they differ. The check itself is a bool.'
        ),
        code=(
            'import sys\n'
            'print(isinstance(sys.prefix != sys.base_prefix, bool))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='Why prefer `python -m pip` over plain `pip`?',
        choices=(
            'It uses the pip of the Python you mean',
            'It is faster',
            'pip is deprecated',
        ),
        answer=0,
        explain='It avoids installing into a different interpreter by accident.',
    ),
    Question(
        prompt="Which file declares a project's metadata and build system today?",
        choices=(
            'pyproject.toml',
            'setup.cfg only',
            'requirements.txt',
        ),
        answer=0,
        explain='PEP 517/518/621 put metadata and build backend in pyproject.toml.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'demo 0.1.0',
            "{'name': 'demo'}",
            'TOMLDecodeError',
        ),
        answer=0,
        explain='tomllib (3.11+) parses TOML into dicts.',
        code=(
            'import tomllib\n'
            'text = \'[project]\\nname = "demo"\\nversion = "0.1.0"\\n\'\n'
            "p = tomllib.loads(text)['project']\n"
            "print(p['name'], p['version'])\n"
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='Why use a src/ layout?',
        choices=(
            'Tests run against the installed package, not stray local files',
            'Python requires it',
            'It makes imports shorter',
        ),
        answer=0,
        explain='Your package is not importable from the repo root by accident.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
            'ImportError',
        ),
        answer=0,
        explain="importlib.metadata reads installed package versions, e.g. pip's.",
        code=(
            'from importlib.metadata import version, PackageNotFoundError\n'
            'try:\n'
            "    print(isinstance(version('pip'), str))\n"
            'except PackageNotFoundError:\n'
            '    print(True)\n'
        ),
    ),
    Question(
        prompt='What does `__init__.py` mark?',
        choices=(
            'A regular package folder',
            'A test file',
            'The program entry point',
        ),
        answer=0,
        explain='It makes a folder an importable regular package.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
