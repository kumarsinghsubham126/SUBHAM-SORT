# SUBHAM SORT — Sorting Algorithm Research Project

**Author:** Subham Kumar Singh  
**Affiliation:** Independent Student Researcher  
**Status:** Early-stage research prototype (v0.1)  
**Languages:** Python and Java

> **Research integrity notice:** This repository does not claim that the current implementation is a novel sorting algorithm. Version 0.1 implements a straightforward rank-position baseline (a form of rank/counting sort) to establish test infrastructure and a reproducible starting point. Novelty has not been established.

## 1. Research objective

The long-term goal is to investigate whether an independent mathematical position-mapping mechanism can sort arbitrary integers (positive, negative, and duplicates) with a provably correct and useful complexity bound.

A new name, implementation, or combination of known ideas is not by itself evidence of algorithmic novelty. Any future novelty claim must be supported by a literature review, formal definition, correctness proof, complexity analysis, and fair experiments.

## 2. Current baseline (v0.1)

For each input occurrence `a[i]`, calculate:

`rank(i) = number of input occurrences strictly smaller than a[i]`
`+ number of equal occurrences that appear before i`

The second term makes duplicate values occupy distinct output positions while preserving their input order.

This direct implementation uses pairwise comparisons:
- Time: O(n²)
- Auxiliary output space: O(n)
- It supports negative integers, positive integers, duplicates, and arbitrary-size integers (Python `int`; Java `BigInteger`).

This is a research baseline, **not the proposed novel mechanism**.

## 3. Repository structure

```text
SUBHAM-SORT/
├── README.md
├── LICENSE
├── .gitignore
├── algorithm/
│   ├── subham_sort.py
│   └── SubhamSort.java
├── tests/
│   └── test_subham_sort.py
├── benchmarks/
│   └── benchmark.py
└── research/
    ├── research_plan.md
    └── preliminary_paper.md
```

## 4. Run Python

Requires Python 3.9 or newer.

```bash
python -m unittest discover -s tests -v
python algorithm/subham_sort.py
python benchmarks/benchmark.py
```

## 5. Run Java

Requires JDK 17 or newer.

```bash
javac algorithm/SubhamSort.java
java -cp algorithm SubhamSort
```

The Java implementation uses `BigInteger`, so it is not limited to 32-bit or 64-bit integers.

## 6. Correctness idea for the baseline

For occurrence `i`, let:

`r(i) = |{j : a[j] < a[i]}| + |{j : j < i and a[j] = a[i]}|`

Every occurrence receives a unique rank in `[0, n-1]`. The first term places smaller values first; the second term breaks ties by original index. Therefore writing `a[i]` at output index `r(i)` produces a stable nondecreasing sequence.

This proves correctness of the baseline only. It does not establish novelty.

## 7. Research roadmap

1. Read and document prior work on rank sort, counting sort, distribution sorting, radix sorting, and integer sorting.
2. Define a candidate position function that is genuinely different from known methods.
3. Test it against adversarial cases, especially duplicates and extreme positive/negative values.
4. Prove that positions are unique and cover exactly `0..n-1`.
5. Derive time and space complexity from the actual operations.
6. Implement independently in Python and Java.
7. Benchmark against language-library sorting with repeated runs and multiple input distributions.
8. Only then prepare a paper with carefully qualified novelty claims.

## 8. Suggested benchmark data

The benchmark script uses deterministic random, reverse-sorted, nearly sorted, duplicate-heavy, and already-sorted inputs. Timings are machine-dependent and are not evidence of superiority from a single run.

## 9. Citation and publication policy

Do not claim "first ever", "world's fastest", or "completely new" unless a defensible literature review and evidence support the exact claim. Cite every external idea and source used in a future paper. Publication and acceptance are not guaranteed.

## 10. Author

**Subham Kumar Singh**  
Independent Student Researcher
