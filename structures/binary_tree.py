class Node:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None


class BinaryTree:
    def __init__(self):
        self.root = None

    def push(self, value):
        node = Node(value)
        if self.root is None:
            self.root = node
            return
        current = self.root
        while True:
            side = 'left' if value < current.value else 'right'
            child = getattr(current, side)
            if child is None:
                setattr(current, side, node)
                return
            current = child

    def pop(self):
        if self.root is None:
            raise IndexError('El arbol esta vacio')
        parent, current = None, self.root
        while current.left is not None:
            parent, current = current, current.left
        if parent is None:
            self.root = current.right
        else:
            parent.left = current.right
        return current.value

    def snapshot(self):
        result = []
        def walk(node):
            if node:
                walk(node.left)
                result.append(node.value)
                walk(node.right)
        walk(self.root)
        return tuple(result)

    def nodes(self):
        result = []
        def walk(node, path):
            if node:
                result.append((path, node.value))
                walk(node.left, path + 'L')
                walk(node.right, path + 'R')
        walk(self.root, '')
        return result
