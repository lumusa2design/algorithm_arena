class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def push(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def pop(self):
        if self.head is None:
            raise IndexError('La lista esta vacia')
        value = self.head.value
        self.head = self.head.next
        return value

    def snapshot(self):
        result, current = [], self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return tuple(result)
