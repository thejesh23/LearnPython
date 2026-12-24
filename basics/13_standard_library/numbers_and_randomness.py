"""`math`, `statistics`, `random` — numbers, averages and controlled chance.

    math        rounding, square roots, gcd, combinations, careful float compares
    statistics  mean, median, mode, spread and quantiles of a list of numbers
    random      repeatable pseudo-random choices (seed it!)

Floats are binary approximations, so compare them with math.isclose, never ==.
For passwords and tokens use `secrets`, not `random`.
"""


import math


def rounding_demo() -> None:
    # floor rounds down, ceil rounds up, trunc chops toward zero.
    for x in (2.7, -2.7):
        print(f"{x}: floor={math.floor(x)} ceil={math.ceil(x)} trunc={math.trunc(x)}")

    # round() uses "banker's rounding": halves go to the even neighbour.
    print(f"round(2.5)={round(2.5)}, round(3.5)={round(3.5)}")

    # 0.1 has no exact binary form, so tiny errors creep in.
    total = 0.1 + 0.2
    print(f"0.1 + 0.2 = {total!r}, == 0.3? {total == 0.3}")
    print(f"math.isclose(0.1 + 0.2, 0.3)? {math.isclose(total, 0.3)}")


def main() -> None:
    rounding_demo()


if __name__ == "__main__":
    main()
