import unittest
from numeric.fibonacci import fibonacci


class FibonacciTest(unittest.TestCase):
    def test_sequence_and_zero(self):
        self.assertEqual(list(fibonacci(7))[-1]['values'], [0, 1, 1, 2, 3, 5, 8])
        self.assertEqual(list(fibonacci(0))[-1]['values'], [])
