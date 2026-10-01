import math
import unittest
from numeric.fourier import fourier


class FourierTest(unittest.TestCase):
    def test_partial_sum(self):
        result = list(fourier(2, 30))[-1]['result']
        self.assertAlmostEqual(result, 4 / math.pi * (math.sin(math.pi / 6) + math.sin(math.pi / 2) / 3))
        self.assertEqual(list(fourier(0, 30))[-1]['result'], 0)
