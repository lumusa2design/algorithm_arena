def dda(x_end, y_end=0):
    steps = max(abs(x_end), abs(y_end))
    points = []
    if not steps:
        points.append((0, 0))
        yield {'grid': list(points), 'endpoint': (x_end, y_end), 'message': 'Un unico pixel'}
    else:
        for i in range(steps + 1):
            point = (round(i * x_end / steps), round(i * y_end / steps))
            points.append(point)
            yield {'grid': list(points), 'endpoint': (x_end, y_end), 'message': f'Paso {i}: pixel {point}'}
    yield {'grid': points, 'endpoint': (x_end, y_end), 'result': points, 'done': True, 'message': 'Linea completada'}
