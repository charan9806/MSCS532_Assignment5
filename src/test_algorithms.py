import unittest
import random
import copy
from quicksort_analysis import (
    quicksort_deterministic, quicksort_randomized,
    quicksort_deterministic_iter, quicksort_randomized_iter,
    partition_deterministic, partition_randomized
)


class TestPartitionDeterministic(unittest.TestCase):

    def test_basic(self):
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        p = partition_deterministic(arr, 0, len(arr) - 1)
        # everything left of p should be <= arr[p]
        for i in range(p):
            self.assertLessEqual(arr[i], arr[p])
        for i in range(p + 1, len(arr)):
            self.assertGreater(arr[i], arr[p])

    def test_single_element(self):
        arr = [5]
        p = partition_deterministic(arr, 0, 0)
        self.assertEqual(p, 0)

    def test_two_elements_sorted(self):
        arr = [1, 2]
        p = partition_deterministic(arr, 0, 1)
        self.assertEqual(arr, [1, 2])

    def test_two_elements_unsorted(self):
        arr = [5, 3]
        p = partition_deterministic(arr, 0, 1)
        self.assertLessEqual(arr[0], arr[p])

    def test_all_same(self):
        arr = [4, 4, 4, 4]
        p = partition_deterministic(arr, 0, 3)
        self.assertTrue(0 <= p <= 3)

    def test_subarray(self):
        arr = [10, 3, 7, 2, 5, 20]
        p = partition_deterministic(arr, 1, 4)
        # only indices 1-4 should be partitioned; 0 and 5 untouched
        self.assertEqual(arr[0], 10)
        self.assertEqual(arr[5], 20)


class TestPartitionRandomized(unittest.TestCase):

    def test_valid_partition(self):
        for _ in range(10):
            arr = [random.randint(0, 100) for _ in range(20)]
            p = partition_randomized(arr, 0, len(arr) - 1)
            for i in range(p):
                self.assertLessEqual(arr[i], arr[p])
            for i in range(p + 1, len(arr)):
                self.assertGreater(arr[i], arr[p])

    def test_single(self):
        arr = [7]
        p = partition_randomized(arr, 0, 0)
        self.assertEqual(p, 0)


class TestQuicksortDeterministic(unittest.TestCase):

    def test_empty(self):
        arr = []
        quicksort_deterministic(arr)
        self.assertEqual(arr, [])

    def test_single(self):
        arr = [42]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [42])

    def test_two_sorted(self):
        arr = [1, 2]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [1, 2])

    def test_two_unsorted(self):
        arr = [5, 3]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [3, 5])

    def test_already_sorted(self):
        arr = [1, 2, 3, 4, 5, 6, 7, 8]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [1, 2, 3, 4, 5, 6, 7, 8])

    def test_reverse_sorted(self):
        arr = [8, 7, 6, 5, 4, 3, 2, 1]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [1, 2, 3, 4, 5, 6, 7, 8])

    def test_random_small(self):
        arr = [random.randint(0, 100) for _ in range(30)]
        expected = sorted(arr)
        quicksort_deterministic(arr)
        self.assertEqual(arr, expected)

    def test_random_medium(self):
        arr = [random.randint(0, 10000) for _ in range(500)]
        expected = sorted(arr)
        quicksort_deterministic(arr)
        self.assertEqual(arr, expected)

    def test_all_same(self):
        arr = [7, 7, 7, 7, 7]
        quicksort_deterministic(arr)
        self.assertEqual(arr, [7, 7, 7, 7, 7])

    def test_duplicates(self):
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
        expected = sorted(arr)
        quicksort_deterministic(arr)
        self.assertEqual(arr, expected)

    def test_negatives(self):
        arr = [-3, -1, -4, -1, -5, -9]
        expected = sorted(arr)
        quicksort_deterministic(arr)
        self.assertEqual(arr, expected)

    def test_mixed_sign(self):
        arr = [-5, 3, -1, 0, 7, -8, 2]
        expected = sorted(arr)
        quicksort_deterministic(arr)
        self.assertEqual(arr, expected)

    def test_matches_python_sort(self):
        for _ in range(10):
            arr = [random.randint(0, 500) for _ in range(200)]
            expected = sorted(arr)
            quicksort_deterministic(arr)
            self.assertEqual(arr, expected)


class TestQuicksortRandomized(unittest.TestCase):

    def test_empty(self):
        arr = []
        quicksort_randomized(arr)
        self.assertEqual(arr, [])

    def test_single(self):
        arr = [42]
        quicksort_randomized(arr)
        self.assertEqual(arr, [42])

    def test_two_elements(self):
        arr = [5, 3]
        quicksort_randomized(arr)
        self.assertEqual(arr, [3, 5])

    def test_already_sorted(self):
        arr = list(range(100))
        quicksort_randomized(arr)
        self.assertEqual(arr, list(range(100)))

    def test_reverse_sorted(self):
        arr = list(range(100, 0, -1))
        expected = sorted(arr)
        quicksort_randomized(arr)
        self.assertEqual(arr, expected)

    def test_random(self):
        arr = [random.randint(0, 1000) for _ in range(500)]
        expected = sorted(arr)
        quicksort_randomized(arr)
        self.assertEqual(arr, expected)

    def test_all_same(self):
        arr = [4, 4, 4, 4, 4]
        quicksort_randomized(arr)
        self.assertEqual(arr, [4, 4, 4, 4, 4])

    def test_duplicates(self):
        arr = [5, 5, 3, 3, 1, 1, 2, 2]
        expected = sorted(arr)
        quicksort_randomized(arr)
        self.assertEqual(arr, expected)

    def test_negatives(self):
        arr = [-10, -3, -7, -1, -15]
        expected = sorted(arr)
        quicksort_randomized(arr)
        self.assertEqual(arr, expected)

    def test_large_random(self):
        arr = [random.randint(-10000, 10000) for _ in range(5000)]
        expected = sorted(arr)
        quicksort_randomized(arr)
        self.assertEqual(arr, expected)

    def test_matches_python_sort(self):
        for _ in range(10):
            arr = [random.randint(0, 500) for _ in range(200)]
            expected = sorted(arr)
            quicksort_randomized(arr)
            self.assertEqual(arr, expected)


class TestIterativeVersions(unittest.TestCase):

    def test_det_iter_empty(self):
        arr = []
        quicksort_deterministic_iter(arr)
        self.assertEqual(arr, [])

    def test_det_iter_sorted(self):
        arr = list(range(1000))
        quicksort_deterministic_iter(arr)
        self.assertEqual(arr, list(range(1000)))

    def test_det_iter_reverse(self):
        arr = list(range(1000, 0, -1))
        expected = sorted(arr)
        quicksort_deterministic_iter(arr)
        self.assertEqual(arr, expected)

    def test_det_iter_random(self):
        arr = [random.randint(0, 10000) for _ in range(2000)]
        expected = sorted(arr)
        quicksort_deterministic_iter(arr)
        self.assertEqual(arr, expected)

    def test_rand_iter_empty(self):
        arr = []
        quicksort_randomized_iter(arr)
        self.assertEqual(arr, [])

    def test_rand_iter_sorted(self):
        arr = list(range(1000))
        quicksort_randomized_iter(arr)
        self.assertEqual(arr, list(range(1000)))

    def test_rand_iter_reverse(self):
        arr = list(range(1000, 0, -1))
        expected = sorted(arr)
        quicksort_randomized_iter(arr)
        self.assertEqual(arr, expected)

    def test_rand_iter_random(self):
        arr = [random.randint(0, 10000) for _ in range(2000)]
        expected = sorted(arr)
        quicksort_randomized_iter(arr)
        self.assertEqual(arr, expected)

    def test_rand_iter_duplicates(self):
        arr = [random.randint(1, 5) for _ in range(1000)]
        expected = sorted(arr)
        quicksort_randomized_iter(arr)
        self.assertEqual(arr, expected)


class TestBothVersionsAgree(unittest.TestCase):

    def test_random_inputs(self):
        for _ in range(5):
            base = [random.randint(0, 1000) for _ in range(300)]
            a1 = copy.deepcopy(base)
            a2 = copy.deepcopy(base)
            quicksort_deterministic(a1)
            quicksort_randomized(a2)
            self.assertEqual(a1, a2)

    def test_adversarial_inputs(self):
        for gen in [lambda n: list(range(n)),
                    lambda n: list(range(n, 0, -1)),
                    lambda n: [1] * n,
                    lambda n: [random.randint(1, 3) for _ in range(n)]]:
            base = gen(200)
            a1 = copy.deepcopy(base)
            a2 = copy.deepcopy(base)
            quicksort_deterministic(a1)
            quicksort_randomized(a2)
            self.assertEqual(a1, a2)

    def test_iterative_matches_recursive(self):
        for _ in range(5):
            base = [random.randint(0, 1000) for _ in range(300)]
            a1 = copy.deepcopy(base)
            a2 = copy.deepcopy(base)
            a3 = copy.deepcopy(base)
            a4 = copy.deepcopy(base)
            quicksort_deterministic(a1)
            quicksort_deterministic_iter(a2)
            quicksort_randomized(a3)
            quicksort_randomized_iter(a4)
            self.assertEqual(a1, a2)
            self.assertEqual(a3, a4)
            self.assertEqual(a1, a3)


if __name__ == "__main__":
    unittest.main()