import unittest
from numeric.linear_svm import linear_svm


class LinearSVMTest(unittest.TestCase):
    def test_seed_and_weights(self):
        result = list(linear_svm(12, 4, 8))[-1]
        self.assertEqual(len(result['samples']), 12)
        self.assertEqual(len(result['result']), 3)
        self.assertTrue(any(value != 0 for value in result['result']))
        self.assertEqual(result, list(linear_svm(12, 4, 8))[-1])
        self.assertIsNone(list(linear_svm(1, 4, 8))[-1]['result'])
