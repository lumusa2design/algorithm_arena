import unittest
from structures.stack import Stack
from structures.queue import Queue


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


class QueueTest(unittest.TestCase):
    def test_fifo_and_empty(self):
        queue = Queue()
        queue.push(1)
        queue.push(2)
        self.assertEqual(queue.snapshot(), (1, 2))
        self.assertEqual(queue.pop(), 1)
        self.assertEqual(queue.pop(), 2)
        with self.assertRaises(IndexError):
            queue.pop()
