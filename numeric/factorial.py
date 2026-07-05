def factorial(n, other=0):
    result = 1
    for i in range(1, n + 1):
        result *= i
        yield {'values': [result], 'message': f'{i}! = {result}'}
    yield {'values': [result], 'result': result, 'message': f'{n}! = {result}', 'done': True}
