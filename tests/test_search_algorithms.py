import importlib
import unittest

MODULES = ['binary_search', 'linear_search']


class SearchAlgorithmsTest(unittest.TestCase):
    def test_found_missing_and_empty(self):
        for name in MODULES:
            algorithm = getattr(importlib.import_module('search.' + name), name)
            for values, target in [([], 1), ([1], 1), ([1], 2),
                                   ([1, 2, 2, 4, 9], 2), ([1, 2, 3], 0),
                                   ([1, 2, 3], 4), (list(range(0, 60, 2)), 22)]:
                with self.subTest(algorithm=name, values=values, target=target):
                    steps = list(algorithm(values, target))
                    self.assertTrue(steps)
                    for index, low, high, status in steps:
                        self.assertIn(status, ('compare', 'found', 'not_found'))
                        if status != 'not_found':
                            self.assertTrue(0 <= index < len(values))
                    index, _, _, status = steps[-1]
                    self.assertEqual(status, 'found' if target in values else 'not_found')
                    if status == 'found':
                        self.assertEqual(values[index], target)


if __name__ == '__main__':
    unittest.main()
