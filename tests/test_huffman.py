import unittest
from text_algorithms.huffman import huffman


class HuffmanTest(unittest.TestCase):
    def test_prefix_free_and_single_character(self):
        result = list(huffman('banana'))[-1]
        codes = result['codes']
        self.assertEqual(result['output'], ''.join(codes[c] for c in 'banana'))
        self.assertTrue(all(not codes[a].startswith(codes[b]) for a in codes for b in codes if a != b))
        self.assertEqual(list(huffman('aaa'))[-1]['output'], '000')
        self.assertEqual(list(huffman(''))[-1]['output'], '')
