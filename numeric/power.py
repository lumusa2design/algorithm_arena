def power(n, other=0):
    base, exponent, result = n, other, 1
    while exponent:
        yield {'values': [result, base, exponent], 'message': f'Resultado {result}, base {base}, exponente {exponent}'}
        if exponent % 2:
            result *= base
        base *= base
        exponent //= 2
    yield {'values': [result], 'result': result, 'message': f'{n} elevado a {other} = {result}', 'done': True}
