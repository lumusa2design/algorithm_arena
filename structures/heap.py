import heapq


class Heap:
    def __init__(self):
        self.items = []

    def push(self, value):
        heapq.heappush(self.items, value)

    def pop(self):
        if not self.items:
            raise IndexError('El monticulo esta vacio')
        return heapq.heappop(self.items)

    def snapshot(self):
        return tuple(self.items)
