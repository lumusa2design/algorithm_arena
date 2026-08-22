from structures.binary_tree import BinaryTree


class Node:
    def __init__(self, value):
        self.value, self.left, self.right, self.height = value, None, None, 1


def height(node):
    return node.height if node else 0


def refresh(node):
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(root):
    new = root.left
    root.left, new.right = new.right, root
    refresh(root)
    refresh(new)
    return new


def rotate_left(root):
    new = root.right
    root.right, new.left = new.left, root
    refresh(root)
    refresh(new)
    return new


def balance(node):
    refresh(node)
    difference = height(node.left) - height(node.right)
    if difference > 1:
        if height(node.left.left) < height(node.left.right):
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if difference < -1:
        if height(node.right.right) < height(node.right.left):
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


class AVLTree(BinaryTree):
    def push(self, value):
        def insert(node):
            if node is None:
                return Node(value)
            if value < node.value:
                node.left = insert(node.left)
            else:
                node.right = insert(node.right)
            return balance(node)
        self.root = insert(self.root)

    def pop(self):
        if self.root is None:
            raise IndexError('El arbol esta vacio')
        def remove_min(node):
            if node.left is None:
                return node.right, node.value
            node.left, value = remove_min(node.left)
            return balance(node), value
        self.root, result = remove_min(self.root)
        return result
