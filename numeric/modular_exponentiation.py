def modular_exponentiation(base, exponent, modulus):
    if modulus <= 0:
        yield {'values': [], 'result': None, 'message': 'El modulo debe ser positivo', 'done': True}
        return
    result = 1 % modulus
    value = base % modulus
    remaining = exponent
    while remaining:
        yield {'values': [result, value, remaining],
               'message': f'Resultado {result}, base {value}, exponente restante {remaining}'}
        if remaining % 2:
            result = result * value % modulus
        value = value * value % modulus
        remaining //= 2
    yield {'values': [result], 'result': result, 'done': True,
           'message': f'{base}^{exponent} mod {modulus} = {result}'}
