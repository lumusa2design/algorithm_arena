import random
import unittest
from numeric.min_number import min_number


class MinNumberTest(unittest.TestCase):
    def test_min_and_empty(self):
        rng = random.Random(3)
        values = [rng.randrange(100) for _ in range(12)]
        self.assertEqual(list(min_number(12, 3))[-1]['result'], min(values))
        self.assertIsNone(list(min_number(0, 3))[-1]['result'])
