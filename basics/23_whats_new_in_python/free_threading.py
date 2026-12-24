"""Free-threaded Python: running threads in parallel without the GIL.

For decades CPython has had a Global Interpreter Lock (GIL): only one thread
runs Python code at a time, so threads help with waiting (network, disk) but
not with CPU-heavy work. Chapter 16 used processes to get around that.

    3.13   an experimental "free-threaded" build with no GIL (PEP 703),
           installed as a separate program, usually called python3.13t
    3.14   the free-threaded build is officially supported (PEP 779),
           though still optional: the normal build keeps the GIL

This file checks which build you are running and times a small CPU-bound job
with threads. Timings vary from machine to machine; nothing here asserts them.
"""


import sys
import sysconfig


def build_info() -> None:
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    # Py_GIL_DISABLED is 1 when this interpreter was *built* free-threaded.
    built_free = bool(sysconfig.get_config_var("Py_GIL_DISABLED"))
    print(f"Python {version}, free-threaded build: {built_free}")
    # sys._is_gil_enabled() (3.13+) says whether the GIL is on *right now*:
    # a free-threaded build can still turn it back on, e.g. with PYTHON_GIL=1
    # or when it imports an extension module that is not ready for it.
    check = getattr(sys, "_is_gil_enabled", None)
    if check is None:
        print("sys._is_gil_enabled() does not exist here (added in 3.13).")
    else:
        print(f"GIL enabled right now: {check()}")


def main() -> None:
    build_info()


if __name__ == "__main__":
    main()
