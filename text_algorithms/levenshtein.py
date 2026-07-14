def levenshtein(text, pattern):
    previous = list(range(len(pattern) + 1))
    for i, char in enumerate(text, 1):
        current = [i]
        for j, other in enumerate(pattern, 1):
            cost = 0 if char == other else 1
            current.append(min(current[j - 1] + 1, previous[j] + 1, previous[j - 1] + cost))
            yield {'offset': 0, 'focus': i - 1, 'matches': [],
                   'output': 'Fila actual: ' + ' '.join(map(str, current)),
                   'message': f'Distancia prefijos ({i}, {j}): {current[-1]}'}
        previous = current
    result = previous[-1]
    yield {'offset': 0, 'focus': -1, 'matches': [], 'output': str(result),
           'result': result, 'done': True, 'message': f'Distancia de edicion: {result}'}
