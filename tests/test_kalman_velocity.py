import random
import unittest
from numeric.kalman_velocity import kalman_velocity


class KalmanVelocityTest(unittest.TestCase):
    def test_initial_update_and_reproducibility(self):
        measured = 1 + random.Random(7).gauss(0, 1)
        position, velocity = list(kalman_velocity(1, 7))[-1]['result']
        self.assertAlmostEqual(position, (2.025 / 3.025) * measured)
        self.assertAlmostEqual(velocity, (1.05 / 3.025) * measured)
        self.assertEqual(list(kalman_velocity(8, 7)), list(kalman_velocity(8, 7)))
