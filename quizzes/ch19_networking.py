"""Quiz: Networking (chapter 19).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch19_networking.py --play

The lessons are in basics/19_networking/.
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
            'example.com /a',
            'https example.com',
            '/a q=1',
        ),
        answer=0,
        explain=(
            'urlsplit breaks a URL into scheme, netloc, path, query'
            ' and fragment.'
        ),
        code=(
            'from urllib.parse import urlsplit\n'
            "u = urlsplit('https://example.com/a?q=1')\n"
            'print(u.netloc, u.path)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'q=a+b&n=1',
            'q=a b&n=1',
            'q=a%20b&n=1',
        ),
        answer=0,
        explain="urlencode quotes values; spaces become '+'.",
        code=(
            'from urllib.parse import urlencode\n'
            "print(urlencode({'q': 'a b', 'n': 1}))\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "{'q': ['1', '2']}",
            "{'q': '2'}",
            "{'q': ['1']}",
        ),
        answer=0,
        explain='parse_qs keeps every value for a repeated key in a list.',
        code="from urllib.parse import parse_qs\nprint(parse_qs('q=1&q=2'))\n",
    ),
]


QUESTIONS += [
    Question(
        prompt="What does socket.bind(('127.0.0.1', 0)) do?",
        choices=(
            'Picks any free port on the local machine',
            'Uses port 0 literally',
            'Connects to a remote server',
        ),
        answer=0,
        explain='Port 0 asks the OS for a free port; getsockname() tells you which.',
    ),
    Question(
        prompt='Why must TCP code loop on recv()?',
        choices=(
            'One recv may return only part of the data',
            'recv is asynchronous',
            'Sockets drop the first packet',
        ),
        answer=0,
        explain='TCP is a byte stream with no message boundaries.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "b'ping'",
            "'ping'",
            'ping',
        ),
        answer=0,
        explain='Sockets carry bytes; socketpair gives two connected ends.',
        code=(
            'import socket\n'
            'a, b = socket.socketpair()\n'
            "a.sendall(b'ping')\n"
            'print(b.recv(4))\n'
            'a.close()\n'
            'b.close()\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt="Which status code means 'not found'?",
        choices=(
            '404',
            '500',
            '301',
        ),
        answer=0,
        explain='4xx are client errors; 404 means the resource does not exist.',
    ),
    Question(
        prompt='What does urllib.request.urlopen raise for an HTTP 404?',
        choices=(
            'urllib.error.HTTPError',
            'It returns None',
            'ValueError',
        ),
        answer=0,
        explain='Non-2xx responses raise HTTPError, which you can catch and read.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '2',
            "'2'",
            '[1, 2]',
        ),
        answer=0,
        explain='json.loads turns JSON text into Python objects.',
        code=(
            'import json\n'
            'print(json.loads(\'{"items": [1, 2]}\')[\'items\'][1])\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
