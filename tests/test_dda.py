import unittest
from numeric.dda import dda


class DDATest(unittest.TestCase):
    def test_endpoints(self):
        for endpoint in ((0, 0), (7, 3), (2, 8), (-4, -2)):
            points = list(dda(*endpoint))[-1]['result']
            self.assertEqual(points[0], (0, 0))
            self.assertEqual(points[-1], endpoint)
            self.assertEqual(len(points), max(map(abs, endpoint)) + 1)
