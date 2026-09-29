def taylor(terms, x=0):
    total, term, history = 0.0, 1.0, []
    for i in range(terms):
        if i:
            term *= x / i
        total += term
        history.append(round(total, 6))
        yield {'values': list(history), 'message': f'Termino {i}: {term:.6g}; suma {total:.6g}'}
    yield {'values': history, 'result': total, 'done': True,
           'message': f'Aproximacion de e^{x}: {total:.6g} con {terms} terminos'}
