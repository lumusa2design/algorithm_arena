import importlib
import random
import sys
import types
import unittest


class RegistryIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old_pygame = sys.modules.get('pygame')
        sys.modules['pygame'] = types.ModuleType('pygame')
        cls.sorting = importlib.import_module('modes.sorting_visualizer').ALGO_MAP
        cls.search = importlib.import_module('modes.search_mode').ALGORITHMS
        cls.numeric = importlib.import_module('modes.numeric_mode').ALGORITHMS
        cls.text = importlib.import_module('modes.text_mode').ALGORITHMS
        cls.genetic = importlib.import_module('modes.genetic_mode').ALGORITHMS

    @classmethod
    def tearDownClass(cls):
        if cls.old_pygame is None:
            sys.modules.pop('pygame', None)
        else:
            sys.modules['pygame'] = cls.old_pygame

    def test_sorting_catalog(self):
        for name, algorithm in self.sorting.items():
            with self.subTest(name=name):
                random.seed(7)
                values = [4, 1, 3, 2] if 'Bogo' in name else [3, 1, 2, 1, 4, 0, 3, 2]
                original = list(values)
                steps = list(algorithm(values))
                self.assertEqual(values, sorted(values))
                if name != 'Stalin Sort':
                    self.assertEqual(values, sorted(original))
                self.assertTrue(all(len(step) == 3 for step in steps))

    def test_search_catalog(self):
        for name, algorithm in self.search.items():
            with self.subTest(name=name):
                final = list(algorithm([1, 3, 5, 7], 5))[-1]
                self.assertEqual(final[3], 'found')
                self.assertEqual(final[0], 2)

    def test_numeric_catalog(self):
        three_arg = {'Exponenciacion modular', 'K-means', 'NSGA-II seleccion', 'NSGA-II evolutivo', 'SVM lineal'}
        for name, algorithm in self.numeric.items():
            with self.subTest(name=name):
                steps = list(algorithm(8, 2, 3) if name in three_arg else algorithm(8, 2))
                self.assertTrue(steps)
                self.assertTrue(steps[-1].get('done'))

    def test_text_catalog(self):
        for name, algorithm in self.text.items():
            with self.subTest(name=name):
                steps = list(algorithm('ABABABA', '3' if name == 'Cesar' else 'ABA'))
                self.assertTrue(steps)
                self.assertIn('message', steps[-1])

    def test_genetic_catalog(self):
        for name, algorithm in self.genetic.items():
            with self.subTest(name=name):
                steps = list(algorithm([0, 1] * 6, [1, 0] * 6, 7))
                self.assertTrue(steps)
                self.assertTrue(steps[-1].get('done'))
                self.assertTrue(any(key in steps[-1] for key in ('child', 'board', 'tree')))
