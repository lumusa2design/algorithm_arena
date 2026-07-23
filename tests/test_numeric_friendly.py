import unittest
from numeric.friendly_numbers import friendly_numbers


class FriendlyTest(unittest.TestCase):
    def test_amicable_pair(self):
        self.assertTrue(list(friendly_numbers(220, 284))[-1]['result'])
        self.assertFalse(list(friendly_numbers(6, 6))[-1]['result'])
        self.assertFalse(list(friendly_numbers(0, 0))[-1]['result'])
