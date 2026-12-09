"""Quiz: Classes (chapter 09).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch09_classes.py --play

The lessons are in basics/09_classes/.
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
            'Rex says woof',
            'None',
            'an error',
        ),
        answer=0,
        explain='__init__ stores name on self; the method reads it back.',
        code=(
            'class Dog:\n'
            '    def __init__(self, name):\n'
            '        self.name = name\n'
            '    def speak(self):\n'
            "        return f'{self.name} says woof'\n"
            "print(Dog('Rex').speak())\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'P(1, 2)',
            '<P object>',
            '(1, 2)',
        ),
        answer=0,
        explain='print uses __str__, falling back to __repr__.',
        code=(
            'class P:\n'
            '    def __init__(self, x, y):\n'
            '        self.x, self.y = x, y\n'
            '    def __repr__(self):\n'
            "        return f'P({self.x}, {self.y})'\n"
            'print(P(1, 2))\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'Point(x=1, y=2) True',
            'Point(1, 2) False',
            'True',
        ),
        answer=0,
        explain='@dataclass writes __init__, __repr__ and __eq__ for you.',
        code=(
            'from dataclasses import dataclass\n'
            '@dataclass\n'
            'class Point:\n'
            '    x: int\n'
            '    y: int\n'
            'print(Point(1, 2), Point(1, 2) == Point(1, 2))\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What does this print?',
        choices=(
            'meow',
            '...',
            'an error',
        ),
        answer=0,
        explain="The subclass method overrides the parent's.",
        code=(
            'class Animal:\n'
            '    def sound(self):\n'
            "        return '...'\n"
            'class Cat(Animal):\n'
            '    def sound(self):\n'
            "        return 'meow'\n"
            'print(Cat().sound())\n'
        ),
    ),
    Question(
        prompt='What does super().__init__(...) do?',
        choices=(
            "Calls the parent class's __init__",
            'Creates a second object',
            'Makes the class abstract',
        ),
        answer=0,
        explain="It lets the subclass reuse the parent's setup.",
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '25',
            '5',
            'an error',
        ),
        answer=0,
        explain='A @property runs code but is read like an attribute.',
        code=(
            'class Box:\n'
            '    def __init__(self, w):\n'
            '        self.w = w\n'
            '    @property\n'
            '    def area(self):\n'
            '        return self.w * self.w\n'
            'print(Box(5).area)\n'
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='What is the first parameter of a @classmethod?',
        choices=(
            'self',
            'cls, the class',
            'nothing',
        ),
        answer=1,
        explain=(
            'classmethods get the class, which makes them good alternate constructors.'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'RED 1',
            'Color.RED 1',
            '1 RED',
        ),
        answer=0,
        explain='Enum members have a .name and a .value.',
        code=(
            'from enum import Enum\n'
            'class Color(Enum):\n'
            '    RED = 1\n'
            'print(Color.RED.name, Color.RED.value)\n'
        ),
    ),
    Question(
        prompt='If you define __eq__ but not __hash__, what happens?',
        choices=(
            'Instances become unhashable',
            'Hashing uses __eq__',
            'Nothing changes',
        ),
        answer=0,
        explain=(
            'Python sets __hash__ to None so equal objects never hash differently.'
        ),
    ),
    Question(
        prompt='What does __slots__ do?',
        choices=(
            'Fixes the allowed attributes and saves memory',
            'Makes the class immutable',
            'Adds slots to a list',
        ),
        answer=0,
        explain='Instances get no __dict__, only the named slots.',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
