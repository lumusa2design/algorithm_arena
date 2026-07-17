import random
import unittest
from numeric.max_number import max_number


class MaxNumberTest(unittest.TestCase):
    def test_max_and_empty(self):
        rng = random.Random(3)
        values = [rng.randrange(100) for _ in range(12)]
        self.assertEqual(list(max_number(12, 3))[-1]['result'], max(values))
        self.assertIsNone(list(max_number(0, 3))[-1]['result'])
