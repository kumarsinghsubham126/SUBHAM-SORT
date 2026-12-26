"""Small reproducible benchmark; timings depend on the machine.

The O(n^2) research baseline is intentionally tested only at modest sizes.
Python's sorted() is the reference/library baseline, not an algorithmic
competitor implemented under identical engineering constraints.
"""
import random
import statistics
import time

from algorithm.subham_sort import subham_sort


def make_cases(n, seed=2026):
    rng = random.Random(seed)
    random_values = [rng.randint(-10 * n, 10 * n) for _ in range(n)]
    reverse_values = list(range(n, 0, -1))
    sorted_values = list(range(n))
    nearly = sorted_values[:]
    for _ in range(max(1, n // 100)):
        i, j = rng.randrange(n), rng.randrange(n)
        nearly[i], nearly[j] = nearly[j], nearly[i]
    duplicate_heavy = [rng.randint(-5, 5) for _ in range(n)]
    return {
        "random": random_values,
        "reverse": reverse_values,
        "sorted": sorted_values,
        "nearly_sorted": nearly,
        "duplicate_heavy": duplicate_heavy,
    }


def median_seconds(fn, values, repeats=3):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        result = fn(values)
        elapsed = time.perf_counter() - start
        assert result == sorted(values)
        samples.append(elapsed)
    return statistics.median(samples)


if __name__ == "__main__":
    for n in (100, 300, 600):
        print(f"\nInput size n={n}")
        for name, values in make_cases(n).items():
            custom = median_seconds(subham_sort, values)
            builtin = median_seconds(sorted, values)
            print(
                f"{name:15s} SUBHAM-baseline={custom:.6f}s "
                f"sorted()={builtin:.6f}s"
            )
