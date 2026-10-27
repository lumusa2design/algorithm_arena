import importlib
import random
import unittest

MODULES = (
    'insertion_sort', 'selection_sort', 'gnome_sort', 'cocktail_sort',
    'odd_even_sort', 'shell_sort', 'pancake_sort', 'heap_sort',
    'counting_sort', 'merge_sort', 'radix_sort', 'bucket_sort',
    'three_way_quick_sort', 'tim_sort', 'cycle_sort', 'run_aware_sort',
)


class SortingAlgorithmsTest(unittest.TestCase):
    def test_results_and_event_indices(self):
        rng = random.Random(12345)
        cases = [[], [3], [2, 2, 2], [3, -1, 0, -1]]
        cases += [[rng.randrange(-30, 31) for _ in range(length)] for length in (2, 7, 33, 40, 70)]
        for name in MODULES:
            algorithm = getattr(importlib.import_module('sorting.' + name), name)
            for original in cases:
                with self.subTest(algorithm=name, input=original):
                    values = list(original)
                    for kind, a, b in algorithm(values):
                        self.assertIn(kind, ('compare', 'swap', 'write', 'count', 'bucket', 'pivot', 'held_compare'))
                        self.assertTrue(0 <= a < len(values) and 0 <= b < len(values))
                    self.assertEqual(values, sorted(original))


if __name__ == '__main__':
    unittest.main()
