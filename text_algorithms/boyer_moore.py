def boyer_moore(text, pattern):
    matches = []
    if not pattern:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'message': 'El patron no puede estar vacio'}
        return
    last = {char: i for i, char in enumerate(pattern)}
    offset = 0
    while offset <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0:
            yield {'offset': offset, 'focus': offset + j, 'matches': list(matches),
                   'message': f'Compara de derecha a izquierda: patron[{j}]'}
            if pattern[j] != text[offset + j]:
                break
            j -= 1
        if j < 0:
            matches.append(offset)
            yield {'offset': offset, 'focus': offset, 'matches': list(matches), 'message': 'Coincidencia encontrada'}
            offset += 1
        else:
            offset += max(1, j - last.get(text[offset + j], -1))
    yield {'offset': 0, 'focus': -1, 'matches': list(matches), 'done': True, 'message': f'Coincidencias: {matches}'}
