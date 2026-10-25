def nash(n=0, other=0):
    # Two fixed 2x2 games; payoffs are (row player, column player).
    game = [[(3, 3), (0, 5)], [(5, 0), (1, 1)]] if other % 2 == 0 else [[(2, 2), (0, 0)], [(0, 0), (1, 1)]]
    labels = [str(game[i][j]) for i in range(2) for j in range(2)]
    equilibria = []
    for row in range(2):
        for column in range(2):
            a, b = game[row][column]
            stable = a >= max(game[r][column][0] for r in range(2)) and b >= max(game[row][c][1] for c in range(2))
            if stable:
                equilibria.append((row, column))
            yield {'values': labels, 'focus': row * 2 + column,
                   'message': f'Casilla ({row},{column}): ' + ('equilibrio' if stable else 'hay incentivo a cambiar')}
    yield {'values': labels, 'result': equilibria, 'game': game, 'done': True,
           'message': f'Equilibrios puros: {equilibria}'}
