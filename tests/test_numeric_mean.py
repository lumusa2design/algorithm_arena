import random
import unittest
from numeric.mean import mean


class MeanTest(unittest.TestCase):
    def test_mean_and_empty(self):
        rng = random.Random(3)
        values = [rng.randrange(100) for _ in range(12)]
        self.assertEqual(list(mean(12, 3))[-1]['result'], sum(values) / len(values))
        self.assertIsNone(list(mean(0, 3))[-1]['result'])
