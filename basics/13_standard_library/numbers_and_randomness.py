"""`math`, `statistics`, `random` — numbers, averages and controlled chance.

    math        rounding, square roots, gcd, combinations, careful float compares
    statistics  mean, median, mode, spread and quantiles of a list of numbers
    random      repeatable pseudo-random choices (seed it!)

Floats are binary approximations, so compare them with math.isclose, never ==.
For passwords and tokens use `secrets`, not `random`.
"""


import math
import random
import secrets
import statistics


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


def statistics_demo() -> None:
    scores = [72, 85, 85, 90, 64, 78, 99, 85, 70]
    print(f"scores: {scores}")
    print(f"mean   {statistics.mean(scores):.2f}  (the average)")
    print(f"median {statistics.median(scores)}  (the middle value)")
    print(f"mode   {statistics.mode(scores)}  (the most common value)")
    print(f"stdev  {statistics.stdev(scores):.2f}  (how spread out)")
    # quantiles(n=4) gives the three cut points between quarters.
    print(f"quartiles: {statistics.quantiles(scores, n=4)}")
    # One outlier moves the mean a lot but the median barely.
    skewed = scores + [1000]
    print(f"with an outlier: mean {statistics.mean(skewed):.1f}, "
          f"median {statistics.median(skewed)}")


def random_demo() -> None:
    # A Random instance with a seed gives the same "random" results every run.
    rng = random.Random(42)
    colours = ["red", "green", "blue", "yellow"]
    print(f"randint(1, 6): {rng.randint(1, 6)}")
    print(f"choice: {rng.choice(colours)}")
    print(f"sample of 2 (no repeats): {rng.sample(colours, 2)}")
    deck = list(range(1, 9))
    rng.shuffle(deck)  # shuffles in place and returns None
    print(f"shuffled: {deck}")
    # choices picks WITH repeats, and weights make some picks likelier.
    picks = rng.choices(["common", "rare"], weights=[9, 1], k=10)
    print(f"weighted picks: {picks}")

    same = random.Random(42).randint(1, 6)
    print(f"re-seeding with 42 gives the same first roll: {same}")


def secrets_demo() -> None:
    # random is predictable by design: anyone who learns the seed can
    # replay it. secrets uses the operating system's secure source.
    token = secrets.token_hex(16)
    print(f"a secure token has {len(token)} hex characters (value not shown)")
    print(f"secrets.choice works like random.choice: "
          f"{secrets.choice(['a', 'b']) in ('a', 'b')}")
    print("rule: random for games and simulations, secrets for passwords")


def main() -> None:
    rounding_demo()
    print()
    math_tools_demo()
    print()
    statistics_demo()
    print()
    random_demo()
    print()
    secrets_demo()


if __name__ == "__main__":
    main()
