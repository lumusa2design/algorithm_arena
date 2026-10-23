from collections import deque


def gale_shapley(n=0, other=0):
    proposers = [[0, 1, 2], [1, 0, 2], [0, 1, 2]]
    receivers = [[1, 0, 2], [0, 2, 1], [2, 1, 0]]
    rank = [{candidate: i for i, candidate in enumerate(order)} for order in receivers]
    free, next_choice, partners = deque(range(3)), [0] * 3, [None] * 3
    while free:
        proposer = free.popleft()
        receiver = proposers[proposer][next_choice[proposer]]
        next_choice[proposer] += 1
        previous = partners[receiver]
        accepted = previous is None or rank[receiver][proposer] < rank[receiver][previous]
        if accepted:
            partners[receiver] = proposer
            if previous is not None:
                free.append(previous)
        else:
            free.append(proposer)
        labels = [f'R{i}: P{p}' if p is not None else f'R{i}: libre' for i, p in enumerate(partners)]
        yield {'values': labels, 'focus': receiver,
               'message': f'P{proposer} propone a R{receiver}: ' + ('acepta' if accepted else 'rechaza')}
    yield {'values': labels, 'result': partners, 'proposers': proposers, 'receivers': receivers,
           'done': True, 'message': 'Emparejamiento estable completado'}
