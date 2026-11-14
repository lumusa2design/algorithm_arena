import unittest
from genetic.expression_tree import evaluate, expression_tree


class ExpressionTreeTest(unittest.TestCase):
    def test_evaluate_and_determinism(self):
        self.assertEqual(evaluate(('+', ('*', 'x', 'x'), 3), 2), 7)
        steps = list(expression_tree([], [], 3))
        self.assertEqual(steps, list(expression_tree([], [], 3)))
        self.assertIsInstance(evaluate(steps[-1]['result'], 2), (int, float))
