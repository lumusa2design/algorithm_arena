class Fenwick:
    def __init__(self):
        self.values = []
        self.tree = [0]

    def push(self, value):
        self.values.append(value)
        self._rebuild()

    def pop(self):
        if not self.values:
            raise IndexError('El arbol esta vacio')
        value = self.values.pop()
        self._rebuild()
        return value

    def _rebuild(self):
        self.tree = [0] * (len(self.values) + 1)
        for i, value in enumerate(self.values, 1):
            j = i
            while j < len(self.tree):
                self.tree[j] += value
                j += j & -j

    def prefix_sum(self, end):
        if not 0 <= end <= len(self.values):
            raise IndexError('Indice fuera del arbol')
        total = 0
        while end:
            total += self.tree[end]
            end -= end & -end
        return total

    def snapshot(self):
        return tuple(self.values)
