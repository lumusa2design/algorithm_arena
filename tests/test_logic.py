import unittest
from numeric.logic_and import logic_and


class LogicTest(unittest.TestCase):
    def test_and_truth_table(self):
        for a in (0, 1):
            for b in (0, 1):
                self.assertEqual(list(logic_and(a, b))[-1]['result'], bool(a and b))
