"""Quiz: The standard library (chapter 13).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch13_standard_library.py --play

The lessons are in basics/13_standard_library/.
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
            '3',
            '2',
            "{'a': 2, 'b': 1}",
        ),
        answer=0,
        explain=(
            'Counter counts items; most_common(1) gives the top '
            "pair, and 'a' appears 3 times."
        ),
        code=(
            'from collections import Counter\n'
            "c = Counter('abaca')\n"
            'print(c.most_common(1)[0][1])\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[]',
            "['x']",
            'KeyError',
        ),
        answer=1,
        explain=(
            'defaultdict(list) creates an empty list for a missing '
            'key, so append works.'
        ),
        code=(
            'from collections import defaultdict\n'
            'd = defaultdict(list)\n'
            "d['k'].append('x')\n"
            "print(d['k'])\n"
        ),
    ),
    Question(
        prompt='What does functools.lru_cache do?',
        choices=(
            'Remembers results for arguments already seen',
            'Makes a function run in a thread',
            'Limits how often a function may be called',
        ),
        answer=0,
        explain=(
            'It caches return values keyed by the arguments, so '
            'repeat calls are instant.'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '8',
            '16',
            '6',
        ),
        answer=0,
        explain='partial fixes exp=3, so square(2) is pow(2, 3).',
        code=(
            'from functools import partial\n'
            'cube = partial(pow, exp=3)\n'
            'print(cube(2))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '2024-03-01',
            '2024-02-29',
            '2024-02-30',
        ),
        answer=0,
        explain='2024 is a leap year: Feb 28 + 2 days is March 1.',
        code=(
            'from datetime import date, timedelta\n'
            'print(date(2024, 2, 28) + timedelta(days=2))\n'
        ),
    ),
    Question(
        prompt="Which call turns the text '2024-05-06' into a date?",
        choices=(
            "date.fromisoformat('2024-05-06')",
            "date('2024-05-06')",
            "date.parse('2024-05-06')",
        ),
        answer=0,
        explain=(
            'fromisoformat reads ISO 8601 text; the date() '
            'constructor wants numbers.'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            "['12', '7']",
            "['1', '2', '7']",
            "['12']",
        ),
        answer=0,
        explain='\\d+ matches runs of one or more digits.',
        code="import re\nprint(re.findall(r'\\d+', 'a12b7'))\n",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'None',
            '<re.Match ...>',
            "'cat'",
        ),
        answer=0,
        explain=(
            're.match only matches at the start of the string; use '
            're.search to look anywhere.'
        ),
        code="import re\nprint(re.match('cat', 'a cat'))\n",
    ),
    Question(
        prompt='Why prefer logging over print for diagnostics?',
        choices=(
            'Levels and handlers let you filter and route messages',
            'It is faster to type',
            'print cannot write to stderr',
        ),
        answer=0,
        explain=(
            'You can turn DEBUG on or off, add timestamps and send '
            'output to files without touching the call sites.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
