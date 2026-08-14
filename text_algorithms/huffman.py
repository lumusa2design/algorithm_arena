import heapq
from collections import Counter
from itertools import count


def huffman(text, pattern=''):
    frequencies = Counter(text)
    if not frequencies:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'output': '', 'codes': {}, 'done': True, 'message': 'Texto vacio'}
        return
    serial = count()
    heap = [(frequency, next(serial), char) for char, frequency in sorted(frequencies.items())]
    heapq.heapify(heap)
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': str(dict(frequencies)), 'message': 'Cuenta las frecuencias'}
    while len(heap) > 1:
        left_freq, _, left = heapq.heappop(heap)
        right_freq, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (left_freq + right_freq, next(serial), (left, right)))
        yield {'offset': 0, 'focus': -1, 'matches': [], 'output': str([item[0] for item in heap]),
               'message': f'Une nodos de frecuencias {left_freq} y {right_freq}'}
    codes = {}
    def walk(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix or '0'
        else:
            walk(node[0], prefix + '0')
            walk(node[1], prefix + '1')
    walk(heap[0][2], '')
    encoded = ''.join(codes[char] for char in text)
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': encoded, 'codes': codes,
           'done': True, 'message': 'Codigos: ' + str(codes)}
