class Trie:
    def __init__(self):
        self.root = {}
        self.order = []

    def push(self, value):
        word = str(value)
        if word in self.order:
            return
        node = self.root
        for char in word:
            node = node.setdefault(char, {})
        node[None] = True
        self.order.append(word)

    def contains(self, word):
        node = self.root
        for char in str(word):
            if char not in node:
                return False
            node = node[char]
        return None in node

    def pop(self):
        if not self.order:
            raise IndexError('El trie esta vacio')
        value = self.order.pop(0)
        node = self.root
        stack = []
        for char in value:
            stack.append((node, char))
            node = node[char]
        del node[None]
        for parent, char in reversed(stack):
            if parent[char]:
                break
            del parent[char]
        return value

    def snapshot(self):
        return tuple(self.order)

    def levels(self):
        levels, frontier = [], [('', self.root)]
        while frontier:
            levels.append([prefix or 'raiz' for prefix, _ in frontier])
            frontier = [(prefix + char, child) for prefix, node in frontier
                        for char, child in node.items() if char is not None]
        return levels
