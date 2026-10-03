class Node:
    def __init__(self, leaf=True):
        self.leaf, self.keys, self.children = leaf, [], []


class BTree:
    """B-tree of minimum degree two with rebuild on minimum extraction."""
    def __init__(self):
        self.root = Node()

    def _split(self, parent, index):
        child = parent.children[index]
        right = Node(child.leaf)
        middle = child.keys[1]
        right.keys, child.keys = child.keys[2:], child.keys[:1]
        if not child.leaf:
            right.children, child.children = child.children[2:], child.children[:2]
        parent.keys.insert(index, middle)
        parent.children.insert(index + 1, right)

    def _insert(self, node, value):
        index = len(node.keys) - 1
        if node.leaf:
            node.keys.append(value)
            node.keys.sort()
            return
        while index >= 0 and value < node.keys[index]:
            index -= 1
        index += 1
        if len(node.children[index].keys) == 3:
            self._split(node, index)
            if value >= node.keys[index]:
                index += 1
        self._insert(node.children[index], value)

    def push(self, value):
        if len(self.root.keys) == 3:
            new_root = Node(False)
            new_root.children.append(self.root)
            self._split(new_root, 0)
            self.root = new_root
        self._insert(self.root, value)

    def pop(self):
        values = list(self.snapshot())
        if not values:
            raise IndexError('El arbol esta vacio')
        result = values.pop(0)
        self.root = Node()
        for value in values:
            self.push(value)
        return result

    def snapshot(self):
        result = []
        def walk(node):
            for i, key in enumerate(node.keys):
                if not node.leaf:
                    walk(node.children[i])
                result.append(key)
            if not node.leaf:
                walk(node.children[-1])
        walk(self.root)
        return tuple(result)

    def levels(self):
        result, frontier = [], [self.root]
        while frontier:
            result.append([list(node.keys) for node in frontier])
            frontier = [child for node in frontier for child in node.children]
        return result
