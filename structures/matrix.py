class Matrix:
    def __init__(self, columns=3):
        self.columns = columns
        self.values = []

    def push(self, value):
        self.values.append(value)

    def pop(self):
        if not self.values:
            raise IndexError('La matriz esta vacia')
        return self.values.pop()

    def snapshot(self):
        return tuple(self.values)

    def get(self, row, column):
        if row < 0 or not 0 <= column < self.columns:
            raise IndexError('Indice fuera de la matriz')
        index = row * self.columns + column
        if index >= len(self.values):
            raise IndexError('Celda vacia')
        return self.values[index]
