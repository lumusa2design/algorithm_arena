import unittest
from numeric.logic_and import logic_and
from numeric.logic_or import logic_or
from numeric.logic_not import logic_not


class LogicTest(unittest.TestCase):
    def test_and_truth_table(self):
        for a in (0, 1):
            for b in (0, 1):
                self.assertEqual(list(logic_and(a, b))[-1]['result'], bool(a and b))

    def test_or_truth_table(self):
        for a in (0, 1):
            for b in (0, 1):
                self.assertEqual(list(logic_or(a, b))[-1]['result'], bool(a or b))

    def test_not_truth_table(self):
        for value in (0, 1):
            self.assertEqual(list(logic_not(value))[-1]['result'], not bool(value))
