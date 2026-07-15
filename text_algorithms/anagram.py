from collections import Counter


def anagram(text, pattern):
    left = Counter()
    for i, char in enumerate(text.lower()):
        if char != ' ':
            left[char] += 1
        yield {'offset': 0, 'focus': i, 'matches': [], 'output': str(dict(left)),
               'message': 'Cuenta letras del primer texto'}
    right = Counter(c for c in pattern.lower() if c != ' ')
    result = left == right
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': 'SI' if result else 'NO',
           'result': result, 'done': True, 'message': 'Son anagramas' if result else 'No son anagramas'}
