import unittest
from numeric.missing_number import missing_number


class MissingNumberTest(unittest.TestCase):
    def test_all_positions(self):
        for n in range(10):
            for missing in range(n + 1):
                self.assertEqual(list(missing_number(n, missing))[-1]['result'], missing)
