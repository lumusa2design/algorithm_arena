def kmp(text, pattern):
    if not pattern:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'message': 'El patron no puede estar vacio'}
        return
    lps = [0] * len(pattern)
    length = 0
    for i in range(1, len(pattern)):
        while length and pattern[i] != pattern[length]:
            length = lps[length - 1]
        if pattern[i] == pattern[length]:
            length += 1
        lps[i] = length
    matches, i, j = [], 0, 0
    while i < len(text):
        yield {'offset': i - j, 'focus': i, 'matches': list(matches),
               'message': f'Compara texto[{i}] y patron[{j}]; LPS = {lps}'}
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                matches.append(i - j)
                yield {'offset': i - j, 'focus': i - 1, 'matches': list(matches), 'message': 'Coincidencia encontrada'}
                j = lps[j - 1]
        elif j:
            j = lps[j - 1]
        else:
            i += 1
    yield {'offset': 0, 'focus': -1, 'matches': list(matches), 'done': True, 'message': f'Coincidencias: {matches}'}
