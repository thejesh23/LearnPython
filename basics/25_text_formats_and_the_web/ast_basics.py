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


def main() -> None:
    parse_demo()


if __name__ == "__main__":
    main()
