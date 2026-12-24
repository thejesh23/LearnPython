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
