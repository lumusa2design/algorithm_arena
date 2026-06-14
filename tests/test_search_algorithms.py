import importlib
import ast
from pathlib import Path
import unittest

MODULES = ['linear_search', 'sentinel_search', 'binary_search', 'jump_search', 'exponential_search',
           'interpolation_search', 'ternary_search', 'fibonacci_search']


class SearchAlgorithmsTest(unittest.TestCase):
    def test_all_searches_are_registered_in_the_ui(self):
        path = Path(__file__).resolve().parents[1] / 'modes' / 'search_mode.py'
        tree = ast.parse(path.read_text(encoding='utf-8'))
        registry = next(node.value for node in tree.body if isinstance(node, ast.Assign)
                        and any(isinstance(target, ast.Name) and target.id == 'ALGORITHMS' for target in node.targets))
        self.assertEqual({value.id for value in registry.values}, set(MODULES))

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
