# Python cheat sheet

One page of the Python you will use every day. Every section links to the
chapter that teaches it properly. Everything here runs on Python 3.12+.

## Running code ([00](../basics/00_hello_world/))

```bash
python3 file.py          # Windows: py file.py
python3 -i file.py       # run, then stay in the REPL
python3 -m venv .venv    # make a virtual environment (chapter 22)
```

```python
def main() -> None:
    print("Hello, world!")

if __name__ == "__main__":   # run only when executed, not when imported
    main()
```

## Variables and types ([01](../basics/01_variables/), [02](../basics/02_types/))

```python
count = 3                  # int (unbounded)
price = 9.99               # float
name = "Ada"               # str (immutable)
ready = True               # bool: True / False
nothing = None             # the "no value" value
a, b = 1, 2                # unpacking;  a, b = b, a  swaps
first, *rest = [1, 2, 3]   # first=1, rest=[2, 3]
MAX_SIZE = 100             # constant by convention (UPPER_CASE)
int("42"), float("1.5"), str(7), bool("")   # 42 1.5 '7' False
type(x), isinstance(x, (int, float))
from decimal import Decimal; Decimal("0.1") + Decimal("0.2")  # exact 0.3
```

Falsy values: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `()`.

## Operators ([03](../basics/03_operators/))

| Kind | Operators |
|------|-----------|
| Arithmetic | `+ - * /` (true division) `//` (floor) `%` `**` |
| Comparison | `== != < <= > >=`, chains: `0 <= x < 10` |
| Logic | `and or not` (short-circuit, return an operand) |
| Identity / membership | `is`, `is not` (use for `None`), `in`, `not in` |
| Walrus | `if (n := len(items)) > 3: ...` |

## Strings ([04](../basics/04_strings/))

```python
s = "Hello, World"
s[0], s[-1], s[0:5], s[::-1]       # 'H' 'd' 'Hello' 'dlroW ,olleH'
s.lower(), s.upper(), s.title()
s.strip(), s.split(", "), ", ".join(["a", "b"])
s.replace("World", "Py"), s.startswith("He"), s.find("o"), s.count("l")
f"{name!r:>10} {price:.2f} {count:03d} {1234567:,} {0.25:.0%}"
f"{value=}"                        # debug: prints value=...
r"C:\path\new"                     # raw string: backslashes kept
"""multi
line"""
"café".encode("utf-8"), b"caf\xc3\xa9".decode("utf-8")
```

## Control flow ([05](../basics/05_control_flow/))

```python
if x > 0:
    ...
elif x == 0:
    ...
else:
    ...

for i, item in enumerate(items, start=1): ...
for a, b in zip(xs, ys, strict=True): ...
for n in range(10, 0, -2): ...      # 10 8 6 4 2
while queue:
    item = queue.pop()
    if item is None:
        break                       # also: continue
else:
    print("ran without break")      # for/while ... else

match command.split():
    case ["go", direction]: move(direction)
    case ["quit" | "exit"]: stop()
    case {"type": "point", "x": x}: ...
    case _: print("unknown")
```

## Collections ([07](../basics/07_collections/))

```python
nums = [3, 1, 2]                  # list: ordered, mutable
nums.append(4); nums.extend([5]); nums.insert(0, 0); nums.pop(); nums.remove(3)
sorted(nums), nums.sort(reverse=True), len(nums), sum(nums), min(nums)
point = (1, 2)                    # tuple: immutable
ages = {"ada": 36}                # dict: key -> value, keeps insertion order
ages["bob"] = 25; ages.get("eve", 0); ages.pop("bob"); "ada" in ages
for key, value in ages.items(): ...
merged = ages | {"eve": 30}
seen = {1, 2, 3}                  # set: unique, unordered
seen & {2, 9}, seen | {9}, seen - {1}
from collections import Counter, defaultdict, deque
Counter("banana").most_common(1)  # [('a', 3)]
sorted(people, key=lambda p: (p.age, p.name))
copy = nums[:]; import copy as c; deep = c.deepcopy(nested)
```

## Comprehensions and generators ([07](../basics/07_collections/), [08](../basics/08_iterators/))

```python
squares = [n * n for n in range(10) if n % 2 == 0]
lookup = {w: len(w) for w in words}
unique = {w.lower() for w in words}
total = sum(n * n for n in range(10))    # generator expression: lazy

def countdown(n: int):
    while n > 0:
        yield n                          # a generator function
        n -= 1

import itertools as it
it.chain(a, b), it.islice(gen, 5), it.groupby(sorted(xs)), it.pairwise(xs)
it.batched(range(7), 3)                  # (0,1,2) (3,4,5) (6,)
```

## Functions ([06](../basics/06_functions/))

```python
def greet(name: str, greeting: str = "Hi", *args, sep: str = " ", **kwargs) -> str:
    """Docstring: what it does."""
    return f"{greeting}{sep}{name}"

def f(pos_only, /, normal, *, kw_only): ...
square = lambda x: x * x                 # prefer def for anything named
map(str, nums), filter(None, items), sorted(items, key=len)

def make_counter():
    count = 0
    def step() -> int:
        nonlocal count                   # closures remember their scope
        count += 1
        return count
    return step

import functools
def logged(func):                        # a decorator
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper
```

Never use a mutable default (`def f(x=[])`); use `None` and create it inside.

## Classes ([09](../basics/09_classes/))

```python
from dataclasses import dataclass, field
from enum import Enum

class Account:
    interest = 0.02                       # class attribute

    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner = owner
        self._balance = balance           # "_" = internal by convention

    @property
    def balance(self) -> float:
        return self._balance

    def __repr__(self) -> str:
        return f"Account({self.owner!r}, {self._balance})"

    @classmethod
    def empty(cls, owner: str) -> "Account": return cls(owner)

    @staticmethod
    def valid(amount: float) -> bool: return amount > 0

class Savings(Account):                   # inheritance
    def __init__(self, owner: str) -> None:
        super().__init__(owner)

@dataclass(frozen=True, slots=True)
class Point:
    x: float
    y: float = 0.0
    tags: list[str] = field(default_factory=list)

class Color(Enum):
    RED = 1
    GREEN = 2
```

Common dunders: `__init__ __repr__ __str__ __eq__ __hash__ __lt__ __len__
__iter__ __getitem__ __contains__ __call__ __enter__ __exit__`.

## Errors ([11](../basics/11_errors/))

```python
try:
    value = int(text)
except ValueError as err:
    print("not a number:", err)
except (KeyError, IndexError):
    ...
else:
    print("no error")
finally:
    print("always runs")

raise ValueError("bad input")
raise RuntimeError("load failed") from err     # chain the cause

class AppError(Exception):
    """Base class for this program's errors."""

try:
    ...
except* OSError as group:                      # exception groups
    ...
```

## Files and I/O ([12](../basics/12_modules_io/))

```python
from pathlib import Path
import json, csv

path = Path("data") / "notes.txt"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("hi\n", encoding="utf-8")
text = path.read_text(encoding="utf-8")
with path.open(encoding="utf-8") as f:          # closes the file for you
    for line in f:
        print(line.rstrip())
for p in Path(".").glob("*.py"): print(p.name, p.suffix, p.stem)

data = json.loads('{"a": 1}'); json.dumps(data, indent=2)
with open("rows.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f): ...
```

## Common standard library ([13](../basics/13_standard_library/) and later)

| Need | Module | Example |
|------|--------|---------|
| Counting, grouping, queues | `collections` | `Counter`, `defaultdict(list)`, `deque` |
| Caching, partials | `functools` | `@cache`, `partial`, `reduce` |
| Dates and times | `datetime` | `date(2026, 1, 31)`, `timedelta(days=7)`, `.isoformat()` |
| Regular expressions | `re` | `re.findall(r"\d+", s)`, `re.sub(r"\s+", " ", s)` |
| Logging | `logging` | `logging.basicConfig(level=logging.INFO)` |
| Randomness | `random`, `secrets` | `random.seed(1)`, `secrets.token_hex(16)` |
| Maths, stats | `math`, `statistics` | `math.isclose`, `statistics.mean` |
| Command line | `argparse`, `sys` | `sys.argv`, `sys.exit(1)` ([17](../basics/17_os_and_command_line/)) |
| Running programs | `subprocess` | `subprocess.run([...], check=True)` |
| Databases | `sqlite3` | `sqlite3.connect(":memory:")` ([18](../basics/18_data_and_storage/)) |
| HTTP | `urllib.request`, `http.server` | ([19](../basics/19_networking/)) |
| Timing | `timeit`, `cProfile` | ([20](../basics/20_performance/)) |
| Testing | `unittest`, `doctest` | ([14](../basics/14_testing/)) |
| Concurrency | `asyncio`, `threading`, `concurrent.futures` | ([10](../basics/10_async/), [16](../basics/16_threads_and_processes/)) |
| Type hints | `typing` | `def first[T](xs: list[T]) -> T` ([15](../basics/15_typing/)) |

## Style in one breath ([21](../basics/21_pythonic_code/))

4-space indents, `snake_case` names, `CapWords` classes, lines under ~88
columns, `is None` not `== None`, iterate directly instead of `range(len(x))`,
ask forgiveness (`try`) when it reads better than checking first.

See also: [glossary](glossary.md), [troubleshooting](troubleshooting.md).
