"""Quiz: Collections (chapter 07).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch07_collections.py --play

The lessons are in basics/07_collections/.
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
            '[1, 2, 3, 4]',
            '[1, 2, [3, 4]]',
            '[3, 4]',
        ),
        answer=0,
        explain='extend adds each item; append would add the list as one item.',
        code=(
            'a = [1, 2]\n'
            'a.extend([3, 4])\n'
            'print(a)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '(1,)',
            '1',
            '(1)',
        ),
        answer=0,
        explain='The comma makes a one-item tuple, not the parentheses.',
        code=(
            't = 1,\n'
            'print(t)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '0',
            'None',
            'an error',
        ),
        answer=0,
        explain='dict.get returns the default instead of raising KeyError.',
        code=(
            'd = {"a": 1}\n'
            'print(d.get("b", 0))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[1, 2, 3]',
            '{1, 2, 3}',
            '[1, 2, 2, 3]',
        ),
        answer=0,
        explain='A set drops duplicates; sorted turns it back into a list.',
        code=(
            'print(sorted({3, 1, 2, 2}))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '{2}',
            '{1, 2, 3}',
            '{1, 3}',
        ),
        answer=0,
        explain='& is set intersection.',
        code=(
            'print({1, 2} & {2, 3})\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '[0, 4, 16]',
            '[0, 1, 4, 9, 16]',
            '[4, 16]',
        ),
        answer=0,
        explain='The if filters to even x before squaring.',
        code=(
            'print([x * x for x in range(5) if x % 2 == 0])\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '[[1, 9], [2]]',
            '[[1], [2]]',
            '[[9], [2]]',
        ),
        answer=0,
        explain=(
            'A shallow copy shares the inner lists; use copy.deepcopy to separate '
            'them.'
        ),
        code=(
            'import copy\n'
            'a = [[1], [2]]\n'
            'b = copy.copy(a)\n'
            'b[0].append(9)\n'
            'print(a)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "{'a': 2, 'b': 1}",
            "{'a': 1, 'b': 1}",
            "{'b': 1, 'a': 2}",
        ),
        answer=0,
        explain='Counter tallies items; dicts keep insertion order.',
        code=(
            'from collections import Counter\n'
            'print(dict(Counter("aba")))\n'
        ),
    ),
    Question(
        prompt='Which is fast for popping from the left end?',
        choices=(
            'list.pop(0)',
            'collections.deque.popleft()',
            'list.remove(list[0])',
        ),
        answer=1,
        explain=(
            'deque pops from both ends in constant time; list.pop(0) shifts every '
            'item.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
