# SUBHAM SORT — Research Plan

## Research question

Can we define an independent mathematical position-mapping function for arbitrary integers that assigns every input occurrence one unique output position, handles duplicates and negative values, and has a useful provable complexity bound?

## Current status

- v0.1 implementation: direct rank-position baseline.
- Novel mechanism: not established.
- Correctness proof: established for the baseline only (see preliminary paper).
- Complexity: O(n^2) time and O(n) output space for the direct implementation.
- Literature review: not yet complete.
- Performance superiority: not claimed.

## Candidate requirements

A future candidate function `F(A, i)` must satisfy:

1. Range: `F(A, i)` is an integer in `[0, n-1]`.
2. Injectivity: distinct input occurrences receive distinct positions.
3. Order consistency: if `A[i] < A[j]`, then `F(A, i) < F(A, j)`.
4. Stability (optional but desirable): if `i < j` and `A[i] = A[j]`, then `F(A, i) < F(A, j)`.
5. Efficiency: the cost of computing all positions must be derived, not assumed.
6. Domain: arbitrary signed integers, unless a restricted domain is explicitly stated.

## Prior-art topics to investigate

Search academic books, papers, and reliable algorithm references for:
- rank sort / rank-based sorting
- counting sort and distribution counting
- bucket sort
- radix sort and integer sorting
- permutation ranking and order statistics
- parallel sorting and sorting networks

Maintain a bibliography with exact titles, authors, publication venues, years, and DOI/URLs. Do not cite a source that has not been read and verified.

## Experimental protocol

- Verify every output against a trusted reference sort.
- Include empty, singleton, sorted, reverse, all-equal, duplicate-heavy, negative, extreme-magnitude, and random inputs.
- Use fixed seeds and disclose hardware/software versions.
- Warm up where appropriate; run multiple repetitions and report medians and spread.
- Compare identical input arrays and avoid timing file I/O or setup.
- Report memory as well as time if making efficiency claims.

## Publication gate

Do not describe the method as novel until:
- a focused literature review is documented;
- the precise algorithm is fully specified;
- correctness is proved;
- complexity is rigorously analyzed;
- experiments are reproducible;
- claims are limited to what the evidence supports.
