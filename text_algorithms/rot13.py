def rot13(text, pattern=''):
    result = ''
    for i, char in enumerate(text):
        if 'A' <= char <= 'Z':
            converted = chr((ord(char) - ord('A') + 13) % 26 + ord('A'))
        elif 'a' <= char <= 'z':
            converted = chr((ord(char) - ord('a') + 13) % 26 + ord('a'))
        else:
            converted = char
        result += converted
        yield {'offset': 0, 'focus': i, 'matches': [], 'output': result, 'message': f'{char} -> {converted}'}
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': result, 'done': True, 'message': 'Conversion ROT13 terminada'}
