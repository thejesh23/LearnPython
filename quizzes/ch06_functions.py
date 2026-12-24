"""Quiz: Functions (chapter 06).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch06_functions.py --play

The lessons are in basics/06_functions/.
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
            'None',
            '5',
            'an error',
        ),
        answer=0,
        explain='A function without return gives back None.',
        code=(
            'def f():\n'
            '    x = 5\n'
            'print(f())\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[1] [1, 1]',
            '[1] [1]',
            '[1, 1] [1, 1]',
        ),
        answer=2,
        explain=(
            'The default list is made once, so both calls return the same shared list.'
        ),
        code=(
            'def add(item, box=[]):\n'
            '    box.append(item)\n'
            '    return box\n'
            'print(add(1), add(1))\n'
        ),
    ),
    Question(
        prompt='What is the safe pattern for a mutable default?',
        choices=(
            'def f(box=[])',
            'def f(box=None) then box = [] if box is None',
            'def f(box=list)',
        ),
        answer=1,
        explain='None as default gives each call a fresh list.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            "(1, 2) {'c': 3}",
            "[1, 2] {'c': 3}",
            '1 2 3',
        ),
        answer=0,
        explain=(
            '*args collects positionals into a tuple, **kwargs keywords into a dict.'
        ),
        code=(
            'def f(*args, **kwargs):\n'
            '    print(args, kwargs)\n'
            'f(1, 2, c=3)\n'
        ),
    ),
    Question(
        prompt='In def f(a, /, b, *, c), how must c be passed?',
        choices=(
            'positionally only',
            'by keyword only',
            'either way',
        ),
        answer=1,
        explain='Parameters after * are keyword-only.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1 2 3',
            '1 1 1',
            '3 3 3',
        ),
        answer=0,
        explain='nonlocal lets the inner function update the enclosing variable.',
        code=(
            'def counter():\n'
            '    n = 0\n'
            '    def inc():\n'
            '        nonlocal n\n'
            '        n += 1\n'
            '        return n\n'
            '    return inc\n'
            'c = counter()\n'
            'print(c(), c(), c())\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '120',
            '24',
            'an error',
        ),
        answer=0,
        explain='fact(5) = 5 * 4 * 3 * 2 * 1.',
        code=(
            'def fact(n):\n'
            '    return 1 if n <= 1 else n * fact(n - 1)\n'
            'print(fact(5))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "['bb', 'a', 'ccc']",
            "['a', 'bb', 'ccc']",
            "['ccc', 'bb', 'a']",
        ),
        answer=1,
        explain='key=len sorts by length.',
        code=(
            'print(sorted(["bb", "a", "ccc"], key=len))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '<hi>',
            'hi',
            '<hi',
        ),
        answer=0,
        explain='The decorator replaces greet with a wrapper that adds the brackets.',
        code=(
            'def tag(fn):\n'
            '    def wrapper():\n'
            "        return '<' + fn() + '>'\n"
            '    return wrapper\n'
            '@tag\n'
            'def greet():\n'
            "    return 'hi'\n"
            'print(greet())\n'
        ),
    ),
    Question(
        prompt='Why use functools.wraps in a decorator?',
        choices=(
            'It makes the wrapper faster',
            'It copies the name and docstring onto the wrapper',
            'It is required for decorators to work',
        ),
        answer=1,
        explain=(
            'Without it, help() and __name__ show the wrapper instead of the original.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
