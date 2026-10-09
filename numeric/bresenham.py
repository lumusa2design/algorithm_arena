def bresenham(x_end, y_end=0):
    x = y = 0
    dx, dy = abs(x_end), abs(y_end)
    sx, sy = (1 if x_end >= 0 else -1), (1 if y_end >= 0 else -1)
    error, points = dx - dy, []
    while True:
        points.append((x, y))
        yield {'grid': list(points), 'endpoint': (x_end, y_end), 'message': f'Pixel ({x}, {y}); error {error}'}
        if (x, y) == (x_end, y_end):
            break
        twice = 2 * error
        if twice > -dy:
            error -= dy
            x += sx
        if twice < dx:
            error += dx
            y += sy
    yield {'grid': points, 'endpoint': (x_end, y_end), 'result': points, 'done': True, 'message': 'Linea completada'}
