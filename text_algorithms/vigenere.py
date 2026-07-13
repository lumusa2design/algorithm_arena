def vigenere(text, key):
    if not key or any(not ('A' <= c <= 'Z' or 'a' <= c <= 'z') for c in key):
        yield {'offset': 0, 'focus': -1, 'matches': [], 'output': '', 'message': 'La clave debe contener solo letras A-Z'}
        return
    key = key.upper()
    result, key_index = '', 0
    for i, char in enumerate(text):
        if 'A' <= char <= 'Z' or 'a' <= char <= 'z':
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            converted = chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            converted = char
        result += converted
        yield {'offset': 0, 'focus': i, 'matches': [], 'output': result, 'message': f'{char} -> {converted}'}
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': result, 'done': True, 'message': 'Conversion Vigenere terminada'}
