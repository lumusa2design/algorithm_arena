def sieve(n, other=0):
    candidates = list(range(2, n + 1))
    prime = 2
    while prime * prime <= n:
        if prime in candidates:
            candidates = [x for x in candidates if x == prime or x % prime]
            yield {'values': list(candidates), 'message': f'Elimina multiplos de {prime}'}
        prime += 1
    yield {'values': candidates, 'result': candidates, 'message': f'Primos hasta {n}: {candidates}', 'done': True}
