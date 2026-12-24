"""Quiz: Testing (chapter 14).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch14_testing.py --play

The lessons are in basics/14_testing/.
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
        prompt="What does `assert x > 0, 'bad'` do when x is -1?",
        choices=(
            "Raises AssertionError('bad')",
            "Prints 'bad' and continues",
            'Returns False',
        ),
        answer=0,
        explain='A failing assert raises AssertionError with the message.',
    ),
    Question(
        prompt='Why should you not use assert to validate user input?',
        choices=(
            'python -O strips assert statements',
            'assert is slower than if',
            'assert cannot carry a message',
        ),
        answer=0,
        explain=(
            'With optimisations on, asserts vanish, so the check '
            'would silently disappear.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '0 1',
            '1 0',
            '1 1',
        ),
        answer=0,
        explain='The docstring example passes: 0 failures out of 1 attempted.',
        code=(
            'import doctest\n'
            '\n'
            'def double(n):\n'
            "    '''\n"
            '    >>> double(2)\n'
            '    4\n'
            "    '''\n"
            '    return n * 2\n'
            '\n'
            "test = doctest.DocTestFinder().find(double, globs={'double': double})[0]\n"
            'result = doctest.DocTestRunner().run(test)\n'
            'print(result.failed, result.attempted)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='In unittest, which method runs before each test method?',
        choices=(
            'setUp',
            'setUpClass',
            '__init__',
        ),
        answer=0,
        explain=(
            'setUp runs before every test; setUpClass runs once for'
            ' the whole class.'
        ),
    ),
    Question(
        prompt='Which assertion checks that code raises ValueError?',
        choices=(
            'with self.assertRaises(ValueError):',
            'self.assertError(ValueError)',
            'self.assertTrue(ValueError)',
        ),
        answer=0,
        explain=(
            'assertRaises works as a context manager around the '
            'code that should fail.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1 1',
            '0 1',
            '1 0',
        ),
        answer=0,
        explain=(
            'One test ran and it failed, so testsRun and '
            'len(failures) are both 1.'
        ),
        code=(
            'import io, unittest\n'
            '\n'
            'class T(unittest.TestCase):\n'
            '    def test_x(self):\n'
            '        self.assertEqual(1 + 1, 3)\n'
            '\n'
            'suite = unittest.defaultTestLoader.loadTestsFromTestCase(T)\n'
            'r = unittest.TextTestRunner(stream=io.StringIO()).run(suite)\n'
            'print(r.testsRun, len(r.failures))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '42',
            'None',
            '<Mock ...>',
        ),
        answer=0,
        explain='Setting return_value decides what calling the mock gives back.',
        code=(
            'from unittest.mock import Mock\n'
            'm = Mock(return_value=42)\n'
            "print(m('anything'))\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
            'AttributeError',
        ),
        answer=0,
        explain=(
            'Mocks record their calls, so assert_called_once_with '
            'passes silently and we print True.'
        ),
        code=(
            'from unittest.mock import Mock\n'
            'm = Mock()\n'
            "m.send('hi')\n"
            "m.send.assert_called_once_with('hi')\n"
            'print(m.send.called)\n'
        ),
    ),
    Question(
        prompt='Where should mock.patch point?',
        choices=(
            'At the name where it is looked up',
            'At the module where it is defined',
            'Anywhere, it patches every copy',
        ),
        answer=0,
        explain=(
            'patch replaces one name in one namespace; patch where '
            'the code under test finds it.'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
