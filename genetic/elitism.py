def elitism(parent_a, parent_b, seed=7):
    candidates = [list(parent_a), list(parent_b)]
    best = max(candidates, key=sum)
    for i, candidate in enumerate(candidates):
        yield {'child': list(candidate), 'focus': -1,
               'message': f'Evalua candidato {"AB"[i]}: aptitud {sum(candidate)}'}
    yield {'child': list(best), 'focus': -1, 'done': True,
           'message': f'Elitismo: conserva el mejor, aptitud {sum(best)}'}
