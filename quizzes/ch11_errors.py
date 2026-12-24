"""Quiz: Errors (chapter 11).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch11_errors.py --play

The lessons are in basics/11_errors/.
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
            'oops',
            'ZeroDivisionError',
            'an error',
        ),
        answer=0,
        explain='The except block catches the matching exception.',
        code=(
            'try:\n'
            '    1 / 0\n'
            'except ZeroDivisionError:\n'
            "    print('oops')\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'a c d',
            'a b c d',
            'a d',
        ),
        answer=0,
        explain='else runs only if no exception; finally always runs.',
        code=(
            'out = []\n'
            'try:\n'
            "    out.append('a')\n"
            'except ValueError:\n'
            "    out.append('b')\n"
            'else:\n'
            "    out.append('c')\n"
            'finally:\n'
            "    out.append('d')\n"
            'print(*out)\n'
        ),
    ),
    Question(
        prompt='Why avoid a bare except:?',
        choices=(
            'It is slower',
            'It hides every error, even KeyboardInterrupt and typos',
            'It is a syntax error',
        ),
        answer=1,
        explain='Catch the specific exceptions you expect.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'bad age: -1',
            'ValueError',
            '-1',
        ),
        answer=0,
        explain='str(exc) gives the message passed to the exception.',
        code=(
            'try:\n'
            "    raise ValueError('bad age: -1')\n"
            'except ValueError as e:\n'
            '    print(e)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'True',
            'False',
        ),
        answer=0,
        explain=(
            'Custom exceptions inherit, so catching the base catches the subclass.'
        ),
        code=(
            'class AppError(Exception):\n'
            '    pass\n'
            'class NotFound(AppError):\n'
            '    pass\n'
            'print(issubclass(NotFound, AppError))\n'
        ),
    ),
    Question(
        prompt='What does raise NewError(...) from err do?',
        choices=(
            'Records err as the cause in the traceback',
            'Hides err completely',
            'Raises both at once',
        ),
        answer=0,
        explain='It sets __cause__ so the chain is shown.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            '2',
            '1',
            'an error',
        ),
        answer=0,
        explain='except* lets you handle each kind of error inside an ExceptionGroup.',
        code=(
            'n = 0\n'
            'try:\n'
            "    raise ExceptionGroup('g', [ValueError(), ValueError()])\n"
            'except* ValueError as eg:\n'
            '    n = len(eg.exceptions)\n'
            'print(n)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '1',
            '0',
            'an error',
        ),
        answer=0,
        explain=(
            'catch_warnings(record=True) collects warnings instead of printing them.'
        ),
        code=(
            'import warnings\n'
            'with warnings.catch_warnings(record=True) as w:\n'
            "    warnings.simplefilter('always')\n"
            "    warnings.warn('old', DeprecationWarning)\n"
            'print(len(w))\n'
        ),
    ),
    Question(
        prompt='What does breakpoint() do?',
        choices=(
            'Starts the pdb debugger at that line',
            'Stops the program for good',
            'Prints a traceback',
        ),
        answer=0,
        explain='It drops into pdb so you can inspect variables.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
