import random
import unittest

from algorithm.subham_sort import subham_sort


class SubhamSortTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(subham_sort([8, -2, 5, 1, 5, -7]), [-7, -2, 1, 5, 5, 8])

    def test_empty_and_single(self):
        self.assertEqual(subham_sort([]), [])
        self.assertEqual(subham_sort([42]), [42])

    def test_duplicates(self):
        self.assertEqual(subham_sort([3, 3, 3, 3]), [3, 3, 3, 3])
        self.assertEqual(subham_sort([2, 1, 2, 1, 2]), [1, 1, 2, 2, 2])

    def test_negative_and_extreme_integers(self):
        huge = 10**150
        values = [huge, -huge, 0, huge, -1]
        self.assertEqual(subham_sort(values), sorted(values))

    def test_does_not_mutate_input(self):
        values = [3, 1, 2]
        original = values[:]
        subham_sort(values)
        self.assertEqual(values, original)

    def test_randomized_against_reference(self):
        rng = random.Random(20261226)
        for _ in range(250):
            values = [rng.randint(-30, 30) for _ in range(rng.randint(0, 35))]
            self.assertEqual(subham_sort(values), sorted(values))


if __name__ == "__main__":
    unittest.main()
