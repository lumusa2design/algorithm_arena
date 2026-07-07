def binary_conversion(n, other=0):
    current, digits = n, []
    while current:
        digits.append(current % 2)
        yield {'values': list(reversed(digits)), 'message': f'{current} / 2, resto {current % 2}'}
        current //= 2
    result = ''.join(map(str, reversed(digits))) or '0'
    yield {'values': [result], 'result': result, 'message': f'{n} en binario = {result}', 'done': True}
