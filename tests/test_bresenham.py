import unittest
from numeric.bresenham import bresenham


class BresenhamTest(unittest.TestCase):
    def test_endpoints_and_adjacency(self):
        for endpoint in ((0, 0), (7, 3), (2, 8), (-4, -2)):
            points = list(bresenham(*endpoint))[-1]['result']
            self.assertEqual(points[0], (0, 0))
            self.assertEqual(points[-1], endpoint)
            self.assertTrue(all(max(abs(a[0] - b[0]), abs(a[1] - b[1])) == 1 for a, b in zip(points, points[1:])))
