def caesar(text, key):
    try:
        shift = int(key)
    except ValueError:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'output': '', 'message': 'La clave debe ser un numero entero'}
        return
    result = ''
    for i, char in enumerate(text):
        if 'A' <= char <= 'Z':
            converted = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        elif 'a' <= char <= 'z':
            converted = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            converted = char
        result += converted
        yield {'offset': 0, 'focus': i, 'matches': [], 'output': result, 'message': f'{char} -> {converted} (desplazamiento {shift})'}
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': result, 'done': True, 'message': 'Conversion Cesar terminada'}
