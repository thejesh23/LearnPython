"""Template strings (t-strings), new in Python 3.14 (PEP 750).

An f-string is turned into a finished `str` immediately:

    f"Hello {name}!"   ->   'Hello Ada!'

A t-string looks the same but starts with `t`, and gives you a Template
object instead: the fixed text and the interpolated values, kept apart.

    t"Hello {name}!"   ->   Template(strings=('Hello ', '!'),
                                     interpolations=(Interpolation('Ada', 'name'),))

Because you see each value before it is joined in, you can process it first:
escape HTML, quote SQL, redact secrets. The types live in string.templatelib.

The t"..." syntax does not even parse on 3.12 or 3.13, so the examples are
kept in source strings and only run on 3.14+. Older versions print what they
would show instead.
"""


import sys


def run_on_314(source: str, would_print: str) -> None:
    """Run source on Python 3.14+, otherwise explain what it would print."""
    if sys.version_info >= (3, 14):
        exec(source, {})
    else:
        version = f"{sys.version_info.major}.{sys.version_info.minor}"
        print(f"(t-strings need Python 3.14; this is {version}. It would print:)")
        print(would_print.strip("\n"))


ANATOMY = """
from string.templatelib import Interpolation, Template

name = "Ada"
greeting = t"Hello {name}!"
print(type(greeting).__name__, isinstance(greeting, Template))
print("strings:", greeting.strings)
print("values: ", greeting.values)
for part in greeting:
    if isinstance(part, Interpolation):
        print(f"  Interpolation: value={part.value!r} expression={part.expression!r}")
    else:
        print(f"  str: {part!r}")
"""

ANATOMY_OUTPUT = """
Template True
strings: ('Hello ', '!')
values:  ('Ada',)
  str: 'Hello '
  Interpolation: value='Ada' expression='name'
  str: '!'
"""


def anatomy_demo() -> None:
    run_on_314(ANATOMY, ANATOMY_OUTPUT)


SAFE_HTML = """
import html
from string.templatelib import Interpolation, Template

def render_html(template: Template) -> str:
    parts = []
    for part in template:
        if isinstance(part, Interpolation):
            parts.append(html.escape(str(part.value)))  # values get escaped
        else:
            parts.append(part)                          # our own text does not
    return "".join(parts)

comment = "<script>alert('hi')</script>"
print(render_html(t"<p>{comment}</p>"))
"""

SAFE_HTML_OUTPUT = """
<p>&lt;script&gt;alert(&#x27;hi&#x27;)&lt;/script&gt;</p>
"""


def safe_html_demo() -> None:
    run_on_314(SAFE_HTML, SAFE_HTML_OUTPUT)


COMPARE = """
comment = "<b>bold</b>"
print("f-string:", f"<p>{comment}</p>")   # already a str: too late to escape
template = t"<p>{comment}</p>"
print("t-string:", type(template).__name__, "(you decide how to join it)")
try:
    print(template + "!")
except TypeError as error:
    print("Template + str:", error)
"""

COMPARE_OUTPUT = """
f-string: <p><b>bold</b></p>
t-string: Template (you decide how to join it)
Template + str: can only concatenate string.templatelib.Template
    (not "str") to string.templatelib.Template
"""


def compare_demo() -> None:
    # A Template is deliberately not a str, so it cannot leak out unescaped.
    run_on_314(COMPARE, COMPARE_OUTPUT)


def main() -> None:
    anatomy_demo()
    print()
    safe_html_demo()
    print()
    compare_demo()


if __name__ == "__main__":
    main()
