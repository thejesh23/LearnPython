"""`heapq` and `bisect` — keeping data in order cheaply.

    heapq   a priority queue in a plain list: the smallest item is always at [0]
    bisect  binary search in a sorted list: find or insert in O(log n) steps

Both work on ordinary lists, so there is no special class to learn.
"""


import bisect
import heapq


def heap_basics_demo() -> None:
    heap: list[int] = []
    for n in [5, 1, 8, 3, 9, 2]:
        heapq.heappush(heap, n)
    # The list is not fully sorted, but heap[0] is always the smallest.
    print(f"heap list: {heap}, smallest: {heap[0]}")
    order = [heapq.heappop(heap) for _ in range(len(heap))]
    print(f"popped in order: {order}")

    # heapify turns an existing list into a heap in place, in O(n).
    data = [7, 4, 6, 1]
    heapq.heapify(data)
    print(f"heapified: {data}")


def priority_queue_demo() -> None:
    # Tuples compare item by item, so (priority, order, task) sorts by
    # priority first. The counter breaks ties in arrival order.
    tasks: list[tuple[int, int, str]] = []
    for order, (priority, name) in enumerate(
        [(2, "write report"), (1, "fix outage"), (3, "tidy desk"), (1, "call boss")]
    ):
        heapq.heappush(tasks, (priority, order, name))
    while tasks:
        priority, _, name = heapq.heappop(tasks)
        print(f"priority {priority}: {name}")


def top_n_demo() -> None:
    scores = {"ana": 91, "ben": 78, "cy": 85, "di": 97, "ed": 66}
    print(f"top 3 scores: {heapq.nlargest(3, scores.values())}")
    print(f"bottom 2 names: {heapq.nsmallest(2, scores, key=scores.get)}")
    # merge lazily combines lists that are already sorted.
    morning = [1, 4, 9]
    evening = [2, 3, 10]
    print(f"merged: {list(heapq.merge(morning, evening))}")


def bisect_demo() -> None:
    ages = [18, 21, 30, 45, 60]
    # bisect_left finds where a value would go to keep the list sorted.
    print(f"33 would go at index {bisect.bisect_left(ages, 33)}")
    bisect.insort(ages, 33)  # insert and stay sorted
    print(f"after insort(33): {ages}")

    # A lookup table: cut points and the label for each band.
    cutoffs = [60, 70, 80, 90]
    grades = "FDCBA"
    for score in [55, 70, 89, 90, 100]:
        print(f"score {score} -> {grades[bisect.bisect_right(cutoffs, score)]}")


def bisect_key_demo() -> None:
    # Since Python 3.10, key= lets you search a list of records sorted
    # by one field, without building a separate list of keys.
    people = [("ana", 19), ("ben", 25), ("cy", 31), ("di", 40)]
    i = bisect.bisect_left(people, 30, key=lambda p: p[1])
    print(f"first person aged 30 or more: {people[i]}")
    bisect.insort(people, ("ed", 28), key=lambda p: p[1])
    print(f"after inserting ed: {[name for name, _ in people]}")


def main() -> None:
    heap_basics_demo()
    print()
    priority_queue_demo()
    print()
    top_n_demo()
    print()
    bisect_demo()
    print()
    bisect_key_demo()


if __name__ == "__main__":
    main()
