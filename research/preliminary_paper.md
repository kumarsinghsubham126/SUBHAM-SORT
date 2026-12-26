# SUBHAM SORT: An Independent Position-Mapping Research Program

**Author:** Subham Kumar Singh  
**Affiliation:** Independent Student Researcher  
**Version:** Preliminary project note, v0.1

## Abstract

This note introduces an exploratory research program on independent mathematical position mapping for sorting signed integers. The accompanying v0.1 implementation is a direct rank-position baseline. It is included to establish a correct, testable implementation and experimental framework; it is not presented as a novel sorting algorithm. The baseline supports duplicates and arbitrary-size signed integers and runs in quadratic time. Future work will investigate whether a distinct position-mapping mechanism can be formally defined and shown to improve on established approaches.

## 1. Problem definition

Given a finite sequence of integers `A = [a_0, ..., a_(n-1)]`, produce a permutation `S` of the same multiset such that `S` is nondecreasing. The domain includes negative values, positive values, repeated values, and values of arbitrary magnitude.

## 2. Baseline method

For each input occurrence `i`, define:

`r(i) = |{j : a_j < a_i}| + |{j : j < i and a_j = a_i}|`.

Place `a_i` at output index `r(i)`.

The first term counts all strictly smaller values. The second term breaks ties by original position, so duplicates receive distinct ranks.

## 3. Correctness proof for the baseline

**Lemma 1 (Range).** For every occurrence `i`, `0 <= r(i) < n`.

There are at most `n-1` other occurrences that can precede occurrence `i` under the lexicographic ordering by `(a_i, i)`. Thus the rank is in the required range.

**Lemma 2 (Distinctness).** If `i != k`, then `r(i) != r(k)`.

Order the occurrences by the pair `(a_i, i)`. Since input indices are unique, these pairs are all distinct. The rank of each pair in this total order is unique.

**Theorem (Correctness).** The output is a permutation of the input and is nondecreasing.

By Lemma 2, all `n` occurrences are assigned distinct indices in a set of size `n`; by Lemma 1, those indices are exactly `0, ..., n-1`. If `a_i < a_k`, every occurrence preceding `(a_i, i)` also precedes `(a_k, k)`, and `(a_i, i)` itself precedes `(a_k, k)`. Therefore `r(i) < r(k)`. The output positions consequently contain the original values in nondecreasing order.

## 4. Complexity

The implementation examines all `n` input occurrences for each of the `n` elements, giving `O(n^2)` comparisons and `O(n)` auxiliary output storage. This is not competitive with general-purpose `O(n log n)` comparison sorting for large arbitrary inputs.

## 5. Research limitations

The rank-position formula is a known style of rank-based sorting. The current implementation and proof do not establish originality. No claim of novelty, speed superiority, or publication acceptance is made.

## 6. Future work

The next research task is a documented prior-art review followed by the search for a genuinely distinct position function. Any candidate must prove range, injectivity, order consistency, and its time/space complexity before it can replace this baseline.
