class SegmentTree:
    def __init__(self):
        self.values = []
        self.size = 1
        self.tree = [0, 0]

    def push(self, value):
        self.values.append(value)
        self._rebuild()

    def pop(self):
        if not self.values:
            raise IndexError('El arbol esta vacio')
        result = self.values.pop()
        self._rebuild()
        return result

    def _rebuild(self):
        self.size = 1
        while self.size < len(self.values):
            self.size *= 2
        self.tree = [0] * (2 * self.size)
        self.tree[self.size:self.size + len(self.values)] = self.values
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def query(self, left, right):
        if not 0 <= left <= right <= len(self.values):
            raise IndexError('Intervalo fuera del arbol')
        left += self.size
        right += self.size
        total = 0
        while left < right:
            if left % 2:
                total += self.tree[left]
                left += 1
            if right % 2:
                right -= 1
                total += self.tree[right]
            left //= 2
            right //= 2
        return total

    def snapshot(self):
        return tuple(self.values)
