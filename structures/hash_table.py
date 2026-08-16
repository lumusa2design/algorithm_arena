class HashTable:
    def __init__(self, capacity=7):
        self.buckets = [[] for _ in range(capacity)]
        self.order = []

    def push(self, value):
        bucket = self.buckets[value % len(self.buckets)]
        if value not in bucket:
            bucket.append(value)
            self.order.append(value)

    def pop(self):
        if not self.order:
            raise IndexError('La tabla esta vacia')
        value = self.order.pop(0)
        self.buckets[value % len(self.buckets)].remove(value)
        return value

    def snapshot(self):
        return tuple(self.order)
