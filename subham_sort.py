"""SUBHAM SORT research baseline v0.1.

This is a transparent O(n^2) rank-position baseline, not a claim of novelty.
Supports arbitrary-size Python integers and preserves duplicate order.
"""

from typing import List


def subham_sort(values: List[int]) -> List[int]:
    """Return a stable, nondecreasing copy using direct rank placement.

    Time complexity: O(n^2)
    Auxiliary space: O(n)

    For each occurrence i:
      rank(i) = count(values[j] < values[i])
                + count(j < i and values[j] == values[i])
    """
    n = len(values)
    output = [0] * n

    for i, value in enumerate(values):
        rank = 0
        for j, other in enumerate(values):
            if other < value or (other == value and j < i):
                rank += 1
        output[rank] = value

    return output


if __name__ == "__main__":
    samples = [
        [8, -2, 5, 1, 5, -7],
        [],
        [4],
        [3, 3, 3, 3],
        [10**100, -10**100, 0, 10**100],
    ]
    for sample in samples:
        print(f"Input : {sample}")
        print(f"Output: {subham_sort(sample)}")
        print()
