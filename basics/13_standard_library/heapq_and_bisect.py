"""`heapq` and `bisect` — keeping data in order cheaply.

    heapq   a priority queue in a plain list: the smallest item is always at [0]
    bisect  binary search in a sorted list: find or insert in O(log n) steps

Both work on ordinary lists, so there is no special class to learn.
"""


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


def main() -> None:
    heap_basics_demo()


if __name__ == "__main__":
    main()
