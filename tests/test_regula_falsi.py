import unittest
from maths.root_finding.regula_falsi import RegulaFalsi


class RegulaFalsiTest(unittest.TestCase):
    def test_root(self):
        steps = list(RegulaFalsi(lambda x: x**3 - x - 2, 1, 2).run())
        self.assertTrue(steps[-1]['done'])
        self.assertAlmostEqual(steps[-1]['root'], 1.52138, places=4)

    def test_endpoint_and_invalid_interval(self):
        self.assertEqual(list(RegulaFalsi(lambda x: x, 0, 2).run())[-1]['root'], 0)
        with self.assertRaises(ValueError):
            list(RegulaFalsi(lambda x: x*x + 1, -1, 1).run())
