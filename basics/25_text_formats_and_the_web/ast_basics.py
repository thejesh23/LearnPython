"""`ast` — Python source code as a tree you can inspect and change.

Before Python runs your code it parses it into an Abstract Syntax Tree:
nodes like FunctionDef, Call, Name and Constant. The ast module hands you
that tree. Linters, formatters and test tools are built on it.

    ast.parse(source)        source text -> tree
    ast.dump(tree)           tree -> readable text
    ast.NodeVisitor          walk the tree and look
    ast.NodeTransformer      walk the tree and change it
    ast.literal_eval(text)   safely turn "[1, 2]" into a real list
"""


import ast


def parse_demo() -> None:
    tree = ast.parse("total = price * 2")
    print(ast.dump(tree, indent=2))
    assign = tree.body[0]
    print(f"first statement: {type(assign).__name__}, "
          f"target: {assign.targets[0].id}")


SOURCE = """
import math

def area(radius):
    return math.pi * radius ** 2

def describe(shape, size):
    def helper(x):
        return round(x, 2)
    print(shape, helper(area(size)))

class Circle:
    def __init__(self, r):
        self.r = r
"""


class Inspector(ast.NodeVisitor):
    def __init__(self) -> None:
        self.functions: list[str] = []
        self.names: set[str] = set()
        self.calls: list[str] = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.functions.append(f"{node.name} (line {node.lineno})")
        self.generic_visit(node)  # keep going into the body

    def visit_Name(self, node: ast.Name) -> None:
        self.names.add(node.id)

    def visit_Call(self, node: ast.Call) -> None:
        if isinstance(node.func, ast.Name):
            self.calls.append(node.func.id)
        self.generic_visit(node)


def visitor_demo() -> None:
    inspector = Inspector()
    inspector.visit(ast.parse(SOURCE))
    print(f"{len(inspector.functions)} function defs: {inspector.functions}")
    print(f"names used: {sorted(inspector.names)}")
    print(f"calls: {inspector.calls}")
    # ast.walk visits every node without a class, in no particular order.
    classes = [n.name for n in ast.walk(ast.parse(SOURCE))
               if isinstance(n, ast.ClassDef)]
    print(f"classes: {classes}")


def literal_eval_demo() -> None:
    # literal_eval accepts only literals: numbers, strings, lists, dicts...
    for text in ["[1, 2, 3]", "{'debug': True, 'level': 3}", "(1.5, -2j, None)"]:
        print(f"{text:<30} -> {ast.literal_eval(text)!r}")
    # eval() would run this; literal_eval refuses it.
    for dangerous in ["__import__('os').getcwd()", "2 ** 1000000"]:
        try:
            ast.literal_eval(dangerous)
        except ValueError as exc:
            print(f"refused {dangerous!r}: {type(exc).__name__}")


class DoubleNumbers(ast.NodeTransformer):
    """Replace every integer constant n with n * 2."""

    def visit_Constant(self, node: ast.Constant) -> ast.AST:
        if isinstance(node.value, int) and not isinstance(node.value, bool):
            return ast.copy_location(ast.Constant(node.value * 2), node)
        return node


def transformer_demo() -> None:
    source = "x = 10\nprint('x + 1 =', x + 1)"
    tree = DoubleNumbers().visit(ast.parse(source))
    ast.fix_missing_locations(tree)  # new nodes need line numbers
    print(f"rewritten source: {ast.unparse(tree)!r}")
    code = compile(tree, filename="<doubled>", mode="exec")
    exec(code, {})  # runs the changed program


def main() -> None:
    parse_demo()
    print()
    visitor_demo()
    print()
    literal_eval_demo()
    print()
    transformer_demo()


if __name__ == "__main__":
    main()
