"""Quiz: The OS and the command line (chapter 17).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch17_os_and_command_line.py --play

The lessons are in basics/17_os_and_command_line/.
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
        prompt='What is sys.argv[0]?',
        choices=(
            'The script name',
            'The first argument',
            'The Python path',
        ),
        answer=0,
        explain='The arguments the user typed start at sys.argv[1].',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '3 True',
            "'3' True",
            '3 False',
        ),
        answer=0,
        explain='type=int converts the text; store_true sets the flag.',
        code=(
            'import argparse\n'
            'p = argparse.ArgumentParser()\n'
            "p.add_argument('n', type=int)\n"
            "p.add_argument('-v', action='store_true')\n"
            "args = p.parse_args(['3', '-v'])\n"
            'print(args.n, args.v)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'guest',
            'None',
            'KeyError',
        ),
        answer=0,
        explain='os.environ.get returns the default when the variable is missing.',
        code="import os\nprint(os.environ.get('SURELY_NOT_SET_123', 'guest'))\n",
    ),
]


QUESTIONS += [
    Question(
        prompt='Which call runs a program and captures its output safely?',
        choices=(
            'subprocess.run([...], capture_output=True, text=True)',
            "os.system('...')",
            "exec('...')",
        ),
        answer=0,
        explain=(
            'A list of arguments avoids the shell; capture_output '
            'gives you stdout/stderr.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'hi',
            "b'hi'",
            '0',
        ),
        answer=0,
        explain='text=True decodes stdout to str; strip removes the newline.',
        code=(
            'import subprocess, sys\n'
            'r = subprocess.run([sys.executable, \'-c\', \'print("hi")\'],\n'
            '                   capture_output=True, text=True)\n'
            'print(r.stdout.strip())\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'report.txt .txt report',
            'report .txt report.txt',
            'txt',
        ),
        answer=0,
        explain=(
            'Path.name is the last part, suffix the extension, stem'
            ' the name without it.'
        ),
        code=(
            'from pathlib import Path\n'
            "p = Path('docs/report.txt')\n"
            'print(p.name, p.suffix, p.stem)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What exit code means success by convention?',
        choices=(
            '0',
            '1',
            '-1',
        ),
        answer=0,
        explain='Zero is success; any non-zero value signals failure.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '2',
            'None',
            'nothing',
        ),
        answer=0,
        explain='sys.exit raises SystemExit carrying the code, which you can catch.',
        code=(
            'import sys\n'
            'try:\n'
            '    sys.exit(2)\n'
            'except SystemExit as e:\n'
            '    print(e.code)\n'
        ),
    ),
    Question(
        prompt='Which runs even when a script ends with sys.exit()?',
        choices=(
            'finally blocks and atexit handlers',
            'Nothing',
            'Only print statements',
        ),
        answer=0,
        explain=(
            'SystemExit is an exception, so finally runs; atexit '
            'handlers run at shutdown.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
