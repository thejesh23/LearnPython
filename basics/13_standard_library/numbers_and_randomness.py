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


def math_tools_demo() -> None:
    print(f"sqrt(2) = {math.sqrt(2):.6f}, isqrt(17) = {math.isqrt(17)}")
    print(f"gcd(48, 36) = {math.gcd(48, 36)}, lcm(4, 6) = {math.lcm(4, 6)}")
    # comb = ways to choose k items when order does not matter.
    print(f"ways to pick 2 toppings from 5: {math.comb(5, 2)}")
    print(f"ways to line up 3 runners: {math.perm(3)}")
    print(f"product of [2, 3, 4]: {math.prod([2, 3, 4])}")
    # fsum adds floats more carefully than sum().
    tenths = [0.1] * 10
    print(f"sum(tenths)={sum(tenths)!r}, fsum(tenths)={math.fsum(tenths)!r}")


def main() -> None:
    rounding_demo()
    print()
    math_tools_demo()


if __name__ == "__main__":
    main()
