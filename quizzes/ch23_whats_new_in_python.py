"""Quiz: What's new in Python (chapter 23).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch23_whats_new_in_python.py --play

The lessons are in basics/23_whats_new_in_python/.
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
        prompt=(
            'Python 3.13 ships a new interactive REPL. Which is one'
            ' of its features?'
        ),
        choices=(
            'Multi-line editing and colour',
            'A built-in debugger GUI',
            'Type checking',
        ),
        answer=0,
        explain=(
            'The new REPL (from PyPy) adds multi-line editing, '
            'history and colour.'
        ),
    ),
    Question(
        prompt=(
            'You name your file random.py and `import random` '
            'breaks. What does 3.13 add?'
        ),
        choices=(
            'A hint that your file shadows the stdlib module',
            'It refuses to run the file',
            'It renames the file',
        ),
        answer=0,
        explain='Error messages now point out the shadowing file.',
    ),
    Question(
        prompt="What does a t-string (3.14) like t'Hi {name}' produce?",
        choices=(
            'A Template object, not a str',
            'A str like an f-string',
            'A bytes object',
        ),
        answer=0,
        explain=(
            'PEP 750: you get the static parts and values '
            'separately, for safe processing.'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='In 3.14 annotations are evaluated lazily. What does that change?',
        choices=(
            'Forward references work without quotes',
            'Hints are now enforced',
            'Annotations are removed',
        ),
        answer=0,
        explain=(
            'PEP 649/749: annotations are computed only when '
            'someone asks for them.'
        ),
    ),
    Question(
        prompt='What is the free-threaded build (3.13t/3.14t)?',
        choices=(
            (
                'CPython without the GIL, so threads run Python code in'
                ' parallel'
            ),
            'A build without threads',
            'A faster asyncio',
        ),
        answer=0,
        explain=(
            'It is an optional separate build; 3.14 made it '
            'officially supported.'
        ),
    ),
    Question(
        prompt=(
            'Python 3.14 allows `except ValueError, TypeError:`. '
            'What did older versions need?'
        ),
        choices=(
            'Parentheses: except (ValueError, TypeError):',
            'Two except blocks',
            'except ValueError | TypeError:',
        ),
        answer=0,
        explain='PEP 758 drops the parentheses only when there is no `as` clause.',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print (any version)?',
        choices=(
            'True',
            'False',
            'SyntaxError',
        ),
        answer=0,
        explain='sys.version_info compares like a tuple; the course needs 3.12+.',
        code='import sys\nprint(sys.version_info >= (3, 12))\n',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'ValueError',
            'TypeError',
            'nothing',
        ),
        answer=0,
        explain='The parenthesised form works on every version.',
        code=(
            'try:\n'
            "    int('x')\n"
            'except (ValueError, TypeError) as e:\n'
            '    print(type(e).__name__)\n'
        ),
    ),
    Question(
        prompt="A typo `prinnt('x')` in 3.12+ gives NameError with...",
        choices=(
            "A 'Did you mean: print?' suggestion",
            'Only the line number',
            'A warning',
        ),
        answer=0,
        explain='Recent versions suggest close names for typos.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
