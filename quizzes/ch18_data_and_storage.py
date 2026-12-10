"""Quiz: Data and storage (chapter 18).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch18_data_and_storage.py --play

The lessons are in basics/18_data_and_storage/.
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
        prompt='Why use `?` placeholders in sqlite3 queries?',
        choices=(
            'They prevent SQL injection',
            'They make queries shorter',
            'They are required',
        ),
        answer=0,
        explain=(
            'The driver passes values separately, never pasting '
            'them into SQL text.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "[('Ada',)]",
            "['Ada']",
            "('Ada',)",
        ),
        answer=0,
        explain='fetchall returns a list of row tuples.',
        code=(
            'import sqlite3\n'
            "db = sqlite3.connect(':memory:')\n"
            "db.execute('CREATE TABLE p (name TEXT)')\n"
            "db.execute('INSERT INTO p VALUES (?)', ('Ada',))\n"
            "print(db.execute('SELECT name FROM p').fetchall())\n"
        ),
    ),
    Question(
        prompt='What does `with connection:` do in sqlite3?',
        choices=(
            'Commits on success, rolls back on error',
            'Closes the connection',
            'Locks the database file forever',
        ),
        answer=0,
        explain=(
            'The connection context manager handles the '
            'transaction, not closing.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
