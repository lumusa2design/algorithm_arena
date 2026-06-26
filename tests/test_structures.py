import unittest
from structures.stack import Stack


class StackTest(unittest.TestCase):
    def test_lifo_and_empty(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.snapshot(), (1, 2))
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        with self.assertRaises(IndexError):
            stack.pop()
