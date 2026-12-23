import ast
from pathlib import Path
import unittest


class SelectorIntegrationTest(unittest.TestCase):
    def test_selectors_are_connected(self):
        root = Path(__file__).resolve().parents[1] / 'modes'
        for filename in ('numeric_mode.py', 'text_mode.py', 'search_mode.py',
                         'genetic_mode.py', 'structure_mode.py', 'sorting_mode.py'):
            with self.subTest(filename=filename):
                tree = ast.parse((root / filename).read_text(encoding='utf-8-sig'))
                self.assertTrue(any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                                    and node.func.id == 'choose_from_list' for node in ast.walk(tree)))
