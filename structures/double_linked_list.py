class Node:
    def __init__(self, value):
        self.value, self.prev, self.next = value, None, None


class DoubleLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def push(self, value):
        node = Node(value)
        node.prev = self.tail
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node

    def pop(self):
        if self.head is None:
            raise IndexError('La lista esta vacia')
        value = self.head.value
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        return value

    def snapshot(self):
        result, current = [], self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return tuple(result)
