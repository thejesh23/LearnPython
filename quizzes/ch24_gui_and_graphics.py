"""Quiz: GUI and graphics (chapter 24).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch24_gui_and_graphics.py --play

The lessons are in basics/24_gui_and_graphics/.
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
        prompt="What does tkinter's root.mainloop() do?",
        choices=(
            'Runs the event loop until the window closes',
            'Draws the window once and exits',
            'Starts a thread',
        ),
        answer=0,
        explain='GUI programs wait for events; mainloop dispatches them.',
    ),
    Question(
        prompt='How do you run code when a Button is clicked?',
        choices=(
            'Pass a function: Button(root, command=on_click)',
            'Call on_click() in a loop',
            "Button(root, onclick='on_click')",
        ),
        answer=0,
        explain='Pass the function itself, not its result: no parentheses.',
    ),
    Question(
        prompt='Why must callbacks return quickly?',
        choices=(
            'While a callback runs the window cannot redraw or react',
            'Tk limits them to 1 s',
            'They run in a thread',
        ),
        answer=0,
        explain='Long work freezes the GUI; split it with after().',
    ),
]


QUESTIONS += [
    Question(
        prompt='What does root.after(1000, tick) do?',
        choices=(
            'Calls tick once after about 1000 ms',
            'Calls tick every second forever',
            'Sleeps the program for 1 s',
        ),
        answer=0,
        explain='To repeat, tick schedules itself again with after.',
    ),
    Question(
        prompt='Can you mix pack and grid in the same container?',
        choices=(
            'No: use one geometry manager per container',
            'Yes, freely',
            'Only on Windows',
        ),
        answer=0,
        explain='Mixing them in one parent makes Tk hang or raise an error.',
    ),
    Question(
        prompt="What does widget.bind('<Key>', handler) pass to handler?",
        choices=(
            'An event object with details like event.char',
            'Nothing',
            'The widget only',
        ),
        answer=0,
        explain='Bound handlers receive an Event.',
    ),
]


QUESTIONS += [
    Question(
        prompt='On a tkinter Canvas, what does create_rectangle return?',
        choices=(
            'An integer item id',
            'A Rectangle widget',
            'None',
        ),
        answer=0,
        explain='Use the id with coords, move, itemconfig or delete.',
    ),
    Question(
        prompt='In turtle, what do forward(100) then left(90) do?',
        choices=(
            'Draw a 100-pixel line, then turn 90 degrees left',
            'Move to (100, 90)',
            'Draw a 90-pixel line',
        ),
        answer=0,
        explain='Turtle moves relative to its own heading.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '90.0',
            '0.0',
            '-90.0',
        ),
        answer=0,
        explain=(
            'Pure maths, no window: the heading after a left turn '
            'of 90 from east.'
        ),
        code='import math\nprint(round(math.degrees(math.atan2(1, 0)), 1))\n',
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
