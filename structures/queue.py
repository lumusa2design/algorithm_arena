from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise IndexError('La cola esta vacia')
        return self.items.popleft()

    def snapshot(self):
        return tuple(self.items)
