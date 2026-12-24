"""Quiz: Iterators and generators (chapter 08).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch08_iterators.py --play

The lessons are in basics/08_iterators/.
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
            '1 2',
            '1 1',
            '2 2',
        ),
        answer=0,
        explain='Each next() call advances the iterator.',
        code=(
            'it = iter([1, 2, 3])\n'
            'print(next(it), next(it))\n'
        ),
    ),
    Question(
        prompt='What does a for loop call to get its items?',
        choices=(
            'iter() once, then next() until StopIteration',
            'len() then indexing',
            'list() on the iterable',
        ),
        answer=0,
        explain='That is the iterator protocol.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2] []',
            '[1, 2] [1, 2]',
            '[] []',
        ),
        answer=0,
        explain='An iterator is used up after one pass.',
        code=(
            'it = iter([1, 2])\n'
            'print(list(it), list(it))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 1, 2]',
            '[1, 2, 3]',
            '<generator>',
        ),
        answer=0,
        explain='yield hands out one value each time the generator resumes.',
        code=(
            'def count(n):\n'
            '    i = 0\n'
            '    while i < n:\n'
            '        yield i\n'
            '        i += 1\n'
            'print(list(count(3)))\n'
        ),
    ),
    Question(
        prompt="When does a generator function's body start running?",
        choices=(
            'When you call it',
            'On the first next()',
            'When the module loads',
        ),
        answer=1,
        explain='Calling it just creates the generator object; work is lazy.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2, 3, 4]',
            '[[1, 2], [3, 4]]',
            '[1, 2]',
        ),
        answer=0,
        explain='yield from passes along every value of the inner iterable.',
        code=(
            'def flat(rows):\n'
            '    for row in rows:\n'
            '        yield from row\n'
            'print(list(flat([[1, 2], [3, 4]])))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 1, 2]',
            '[0, 1, 2, 3, ...]',
            'an error',
        ),
        answer=0,
        explain='islice takes a finite slice of an infinite iterator.',
        code=(
            'from itertools import count, islice\n'
            'print(list(islice(count(), 3)))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "[('a', 2), ('b', 1)]",
            "[('a', 1), ('b', 1), ('a', 1)]",
            "[('a', 3)]",
        ),
        answer=0,
        explain='groupby groups consecutive equal items.',
        code=(
            'from itertools import groupby\n'
            'print([(k, len(list(g))) for k, g in groupby("aab")])\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '14',
            '[0, 1, 4, 9]',
            '30',
        ),
        answer=0,
        explain='A generator expression feeds sum lazily: 0 + 1 + 4 + 9.',
        code=(
            'print(sum(x * x for x in range(4)))\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
