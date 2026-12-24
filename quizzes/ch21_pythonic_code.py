"""Quiz: Pythonic code (chapter 21).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch21_pythonic_code.py --play

The lessons are in basics/21_pythonic_code/.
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
            '0 a\n1 b',
            'a 0\nb 1',
            "(0, 'a')\n(1, 'b')",
        ),
        answer=0,
        explain='enumerate gives index and item together.',
        code="for i, ch in enumerate('ab'):\n    print(i, ch)\n",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "[('a', 1), ('b', 2)]",
            "['a1', 'b2']",
            "{'a': 1, 'b': 2}",
        ),
        answer=0,
        explain='zip pairs items from both sequences.',
        code="print(list(zip('ab', [1, 2])))\n",
    ),
    Question(
        prompt='What does EAFP mean?',
        choices=(
            (
                'Easier to ask forgiveness than permission: try it, '
                'catch the error'
            ),
            'Every argument filled properly',
            'Check everything before acting',
        ),
        answer=0,
        explain='Pythonic code often tries the operation and handles the exception.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 1] [1, 1]',
            '[1] [1, 1]',
            '[1] [1]',
        ),
        answer=0,
        explain=(
            'The default list is created once and shared: both '
            'calls return the same list. Use None as the default '
            'instead.'
        ),
        code=(
            'def add(x, items=[]):\n'
            '    items.append(x)\n'
            '    return items\n'
            'print(add(1), add(1))\n'
        ),
    ),
    Question(
        prompt='Best way to compare with None?',
        choices=(
            'x is None',
            'x == None',
            'not x',
        ),
        answer=0,
        explain=(
            'None is a singleton; `is` checks identity and `not x` '
            "also catches 0 and ''."
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '2 2 2',
            '0 1 2',
            '2 1 0',
        ),
        answer=0,
        explain='Closures look up i when called, after the loop ended at 2.',
        code='fs = [lambda: i for i in range(3)]\nprint(*[f() for f in fs])\n',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does PEP 8 recommend for function names?',
        choices=(
            'snake_case',
            'camelCase',
            'PascalCase',
        ),
        answer=0,
        explain='Functions and variables are snake_case; classes are PascalCase.',
    ),
    Question(
        prompt='What does `import this` show?',
        choices=(
            'The Zen of Python',
            "Python's license",
            'The docs',
        ),
        answer=0,
        explain="Tim Peters' 19 aphorisms on Python's design.",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '3',
            'None',
            'KeyError',
        ),
        answer=0,
        explain='dict.get with a default avoids an explicit `if key in d` check.',
        code="counts = {'a': 3}\nprint(counts.get('a', 0))\n",
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
