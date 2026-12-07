"""Combina las galletas menos dulces usando un montón mínimo."""

import heapq
import sys


def cookies(k, A):
    """Devuelve el número de mezclas necesarias o -1 si son insuficientes."""
    heap = list(A)
    heapq.heapify(heap)

    mixes = 0
    while len(heap) > 1 and heap[0] < k:
        least = heapq.heappop(heap)
        second_least = heapq.heappop(heap)
        heapq.heappush(heap, least + 2 * second_least)
        mixes += 1

    if heap and heap[0] >= k:
        return mixes
    return -1


def main():
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    size = next(tokens)
    threshold = next(tokens)
    sweetness = [next(tokens) for _ in range(size)]
    print(cookies(threshold, sweetness))


if __name__ == "__main__":
    main()
