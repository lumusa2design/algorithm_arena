def tournament_selection(parent_a, parent_b, seed=7):
    score_a, score_b = sum(parent_a), sum(parent_b)
    yield {'child': list(parent_a), 'focus': -1, 'message': f'Candidato A: aptitud {score_a}'}
    yield {'child': list(parent_b), 'focus': -1, 'message': f'Candidato B: aptitud {score_b}'}
    winner = parent_a if score_a >= score_b else parent_b
    yield {'child': list(winner), 'focus': -1, 'done': True,
           'message': 'Seleccionado ' + ('A' if winner is parent_a else 'B') + ' por mayor aptitud'}
