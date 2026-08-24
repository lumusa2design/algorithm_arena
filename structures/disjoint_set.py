class DisjointSet:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def push(self, value):
        if value not in self.parent:
            self.parent[value] = value
            self.rank[value] = 0

    def find(self, value):
        if value not in self.parent:
            raise KeyError(value)
        if self.parent[value] != value:
            self.parent[value] = self.find(self.parent[value])
        return self.parent[value]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

    def pop(self):
        roots = [value for value in self.parent if self.find(value) == value]
        if len(roots) < 2:
            raise IndexError('Se necesitan dos conjuntos')
        self.union(roots[0], roots[1])
        return (roots[0], roots[1])

    def snapshot(self):
        return tuple(self.parent)
