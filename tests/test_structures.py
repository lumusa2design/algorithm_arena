import unittest
from structures.stack import Stack
from structures.queue import Queue
from structures.linked_list import LinkedList
from structures.double_linked_list import DoubleLinkedList
from structures.heap import Heap
from structures.binary_tree import BinaryTree
from structures.hash_table import HashTable
from structures.fenwick import Fenwick
from structures.segment_tree import SegmentTree
from structures.avl_tree import AVLTree
from structures.disjoint_set import DisjointSet
from structures.matrix import Matrix
from structures.btree import BTree
from structures.trie import Trie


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


class LinkedListTest(unittest.TestCase):
    def test_nodes_and_removal(self):
        linked = LinkedList()
        for value in (1, 2, 3):
            linked.push(value)
        self.assertEqual(linked.head.next.value, 2)
        self.assertEqual(linked.pop(), 1)
        self.assertEqual(linked.snapshot(), (2, 3))
        self.assertEqual(linked.pop(), 2)
        self.assertEqual(linked.pop(), 3)
        with self.assertRaises(IndexError):
            linked.pop()


class DoubleLinkedListTest(unittest.TestCase):
    def test_links_and_tail(self):
        linked = DoubleLinkedList()
        linked.push(1)
        linked.push(2)
        self.assertIs(linked.head.next.prev, linked.head)
        self.assertEqual(linked.pop(), 1)
        self.assertIsNone(linked.head.prev)
        self.assertEqual(linked.pop(), 2)
        self.assertIsNone(linked.tail)
        with self.assertRaises(IndexError):
            linked.pop()


class HeapTest(unittest.TestCase):
    def test_extract_minimum(self):
        heap = Heap()
        for value in (8, 3, 5, 1, 3):
            heap.push(value)
        self.assertEqual([heap.pop() for _ in range(5)], [1, 3, 3, 5, 8])
        with self.assertRaises(IndexError):
            heap.pop()


class BinaryTreeTest(unittest.TestCase):
    def test_insert_and_extract(self):
        tree = BinaryTree()
        for value in (5, 2, 8, 2, 1):
            tree.push(value)
        self.assertEqual(tree.snapshot(), (1, 2, 2, 5, 8))
        self.assertEqual([tree.pop() for _ in range(5)], [1, 2, 2, 5, 8])
        with self.assertRaises(IndexError):
            tree.pop()


class HashTableTest(unittest.TestCase):
    def test_collisions_duplicates_and_removal(self):
        table = HashTable()
        for value in (1, 8, 1):
            table.push(value)
        self.assertEqual(table.buckets[1], [1, 8])
        self.assertEqual(table.pop(), 1)
        self.assertEqual(table.snapshot(), (8,))
        self.assertEqual(table.pop(), 8)
        with self.assertRaises(IndexError):
            table.pop()


class FenwickTest(unittest.TestCase):
    def test_prefixes_after_updates(self):
        tree = Fenwick()
        for value in (3, 5, 2, 7):
            tree.push(value)
        self.assertEqual([tree.prefix_sum(i) for i in range(5)], [0, 3, 8, 10, 17])
        self.assertEqual(tree.pop(), 7)
        self.assertEqual(tree.prefix_sum(3), 10)
        with self.assertRaises(IndexError):
            tree.prefix_sum(4)


class SegmentTreeTest(unittest.TestCase):
    def test_ranges_and_updates(self):
        tree = SegmentTree()
        for value in (3, 5, 2, 7):
            tree.push(value)
        self.assertEqual(tree.query(1, 3), 7)
        self.assertEqual(tree.query(0, 4), 17)
        self.assertEqual(tree.query(2, 2), 0)
        self.assertEqual(tree.pop(), 7)
        self.assertEqual(tree.query(0, 3), 10)
        with self.assertRaises(IndexError):
            tree.query(0, 4)


class AVLTreeTest(unittest.TestCase):
    def test_balance_after_insertions_and_removals(self):
        tree = AVLTree()
        def check(node):
            if not node:
                return 0
            left, right = check(node.left), check(node.right)
            self.assertLessEqual(abs(left - right), 1)
            self.assertEqual(node.height, 1 + max(left, right))
            return node.height
        for i in range(20):
            tree.push(i)
            check(tree.root)
        for i in range(20):
            self.assertEqual(tree.pop(), i)
            check(tree.root)


class DisjointSetTest(unittest.TestCase):
    def test_union_and_find(self):
        sets = DisjointSet()
        for value in (1, 2, 3):
            sets.push(value)
        self.assertTrue(sets.union(1, 2))
        self.assertEqual(sets.find(1), sets.find(2))
        self.assertFalse(sets.union(1, 2))
        sets.pop()
        self.assertEqual(sets.find(1), sets.find(3))
        with self.assertRaises(IndexError):
            sets.pop()


class MatrixTest(unittest.TestCase):
    def test_cells_and_removal(self):
        matrix = Matrix()
        for value in (1, 2, 3, 4):
            matrix.push(value)
        self.assertEqual(matrix.get(1, 0), 4)
        self.assertEqual(matrix.pop(), 4)
        with self.assertRaises(IndexError):
            matrix.get(1, 0)
        with self.assertRaises(IndexError):
            matrix.get(-1, 0)


class BTreeTest(unittest.TestCase):
    def test_insert_and_extract(self):
        tree = BTree()
        values = [5, 1, 9, 3, 5, 7, 2, 8, 4, 6]
        for value in values:
            tree.push(value)
        self.assertEqual(tree.snapshot(), tuple(sorted(values)))
        self.assertGreater(len(tree.levels()), 1)
        self.assertEqual([tree.pop() for _ in values], sorted(values))


class TrieTest(unittest.TestCase):
    def test_prefixes_and_removal(self):
        trie = Trie()
        for word in ('12', '123', '19'):
            trie.push(word)
        self.assertTrue(trie.contains('12'))
        self.assertFalse(trie.contains('1'))
        self.assertEqual(trie.pop(), '12')
        self.assertFalse(trie.contains('12'))
        self.assertTrue(trie.contains('123'))
