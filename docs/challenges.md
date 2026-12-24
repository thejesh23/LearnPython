# Try it yourself

Three small challenges for every chapter. Each one changes a lesson file, so
you practise by editing working code. Keep a copy (or use `git stash` /
`git checkout -- <file>` afterwards) to get the original back.

Run the file after every change. When you are done with a chapter, move on
to its exercise file in [`exercises/`](../exercises/README.md).

## 00 Hello, world

Chapter: [`basics/00_hello_world/`](../basics/00_hello_world/)

1. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Change the greeting to print your own name, then print it a second time using a variable.
2. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Add a second function `goodbye()` and call it from `main()` after the greeting.
3. [`hello_world.py`](../basics/00_hello_world/hello_world.py): Import the file from the REPL (`python3 -i`, then `import`) and notice that the `__main__` guard stops it printing.

## 01 Variables

Chapter: [`basics/01_variables/`](../basics/01_variables/)

1. [`assignment.py`](../basics/01_variables/assignment.py): Add a variable that counts something in your day and print it in a sentence.
2. [`multiple_assignment.py`](../basics/01_variables/multiple_assignment.py): Swap three variables in a cycle (`a, b, c = b, c, a`) and print before and after.
3. [`constants_and_naming.py`](../basics/01_variables/constants_and_naming.py): Rename one badly named example variable to a clear `snake_case` name and add a new `UPPER_CASE` constant.
