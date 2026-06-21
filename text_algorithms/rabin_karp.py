def rabin_karp(text, pattern):
    n, m = len(text), len(pattern)
    matches = []
    if not pattern:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'message': 'El patron no puede estar vacio'}
        return
    if m > n:
        yield {'offset': 0, 'focus': -1, 'matches': [], 'done': True, 'message': 'El patron es mas largo que el texto'}
        return
    base, prime = 256, 101
    power = pow(base, m - 1, prime)
    target_hash = window_hash = 0
    for i in range(m):
        target_hash = (base * target_hash + ord(pattern[i])) % prime
        window_hash = (base * window_hash + ord(text[i])) % prime
    for offset in range(n - m + 1):
        yield {'offset': offset, 'focus': offset, 'matches': list(matches),
               'message': f'Hash ventana: {window_hash}; hash patron: {target_hash}'}
        if window_hash == target_hash:
            equal = True
            for j in range(m):
                yield {'offset': offset, 'focus': offset + j, 'matches': list(matches), 'message': 'Verifica caracteres tras coincidir los hashes'}
                if text[offset + j] != pattern[j]:
                    equal = False
                    break
            if equal:
                matches.append(offset)
                yield {'offset': offset, 'focus': offset, 'matches': list(matches), 'message': 'Coincidencia encontrada'}
        if offset < n - m:
            window_hash = (base * (window_hash - ord(text[offset]) * power) + ord(text[offset + m])) % prime
    yield {'offset': 0, 'focus': -1, 'matches': list(matches), 'done': True, 'message': f'Coincidencias: {matches}'}
