"""Quiz: Text formats and the web (chapter 25).

Run it to see every question with its answer (each code question checks itself
by running the code). Run with --play to answer them yourself:

    python quizzes/ch25_text_formats_and_the_web.py --play

The lessons are in basics/25_text_formats_and_the_web/.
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
            "['a', 'p']",
            "['p']",
            "['html']",
        ),
        answer=0,
        explain='HTMLParser calls handle_starttag for every opening tag.',
        code=(
            'from html.parser import HTMLParser\n'
            'class P(HTMLParser):\n'
            '    def __init__(self):\n'
            '        super().__init__()\n'
            '        self.tags = []\n'
            '    def handle_starttag(self, tag, attrs):\n'
            '        self.tags.append(tag)\n'
            'p = P()\n'
            "p.feed('<a href=x>hi</a><p>yo</p>')\n"
            'print(p.tags)\n'
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            '2 Ada',
            '1 Ada',
            '2 Bob',
        ),
        answer=0,
        explain="findall returns matching children; .text is the element's text.",
        code=(
            'import xml.etree.ElementTree as ET\n'
            "root = ET.fromstring('<p><n>Ada</n><n>Bob</n></p>')\n"
            "print(len(root.findall('n')), root.find('n').text)\n"
        ),
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'Hello',
            'None',
            'KeyError',
        ),
        answer=0,
        explain='EmailMessage works like a dict of headers.',
        code=(
            'from email.message import EmailMessage\n'
            'm = EmailMessage()\n'
            "m['Subject'] = 'Hello'\n"
            "print(m['Subject'])\n"
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='How does smtplib send an EmailMessage?',
        choices=(
            'smtp.send_message(msg)',
            'msg.send()',
            'smtplib.mail(msg)',
        ),
        answer=0,
        explain='Connect with SMTP(host), log in if needed, then send_message.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            "[1, 'a']",
            '"[1, \'a\']"',
            'ValueError',
        ),
        answer=0,
        explain='literal_eval safely evaluates Python literals only.',
        code='import ast\nprint(ast.literal_eval("[1, \'a\']"))\n',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'ValueError',
            'it runs the code',
            'None',
        ),
        answer=0,
        explain='literal_eval refuses calls and names, so it cannot run code.',
        code=(
            'import ast\n'
            'try:\n'
            '    ast.literal_eval(\'__import__("os")\')\n'
            'except ValueError:\n'
            "    print('ValueError')\n"
        ),
    ),
]


QUESTIONS += [
    Question(
        prompt='Why prefer ast.literal_eval to eval for data?',
        choices=(
            'eval runs any code, literal_eval only reads literals',
            'literal_eval is faster',
            'eval cannot read lists',
        ),
        answer=0,
        explain='Never eval text you did not write.',
    ),
    Question(
        prompt="What does importlib.resources.files('pkg') give you?",
        choices=(
            'A path-like Traversable for data files inside a package',
            'A list of imports',
            'The package version',
        ),
        answer=0,
        explain='It finds data shipped with a package, even inside a zip.',
    ),
    Question(
        prompt='What does this print?',
        choices=(
            'Module FunctionDef',
            'Module Call',
            'FunctionDef',
        ),
        answer=0,
        explain='ast.parse returns a Module whose body holds statement nodes.',
        code=(
            'import ast\n'
            "tree = ast.parse('def f(): pass')\n"
            'print(type(tree).__name__, type(tree.body[0]).__name__)\n'
        ),
    ),
]


def main() -> None:
    run_quiz(QUESTIONS, '--play' in sys.argv)


if __name__ == "__main__":
    main()
