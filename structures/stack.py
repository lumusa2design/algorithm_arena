class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise IndexError('La pila esta vacia')
        return self.items.pop()

    def snapshot(self):
        return tuple(self.items)
