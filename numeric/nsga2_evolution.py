import random
from numeric.nsga2_selection import nondominated_fronts, crowding


def nsga2_evolution(generations, seed=0, population_size=3):
    if population_size < 2:
        yield {'scatter': [], 'centers': [], 'result': None, 'done': True,
               'message': 'Se necesitan al menos dos individuos'}
        return
    rng = random.Random(seed)
    population = [rng.random() for _ in range(population_size)]
    objectives = lambda x: (x*x, (1-x)*(1-x))
    def select(pop, count):
        points = [objectives(x) for x in pop]
        chosen = []
        for front in nondominated_fronts(points):
            distances = crowding(front, points)
            chosen.extend(sorted(front, key=lambda i: (-distances[i], i))[:count - len(chosen)])
            if len(chosen) == count:
                break
        return [pop[i] for i in chosen]
    for generation in range(generations):
        offspring = []
        for _ in range(population_size):
            a, b = rng.sample(population, 2)
            child = max(0.0, min(1.0, (a + b) / 2 + rng.gauss(0, 0.1)))
            offspring.append(child)
        combined = population + offspring
        points = [objectives(x) for x in combined]
        fronts = nondominated_fronts(points)
        ranks = {node: rank for rank, front in enumerate(fronts) for node in front}
        population = select(combined, population_size)
        yield {'scatter': [(x, y, ranks[i]) for i, (x, y) in enumerate(points)],
               'centers': [objectives(x) for x in population],
               'message': f'Generacion {generation + 1}; supervivientes {population_size}'}
    yield {'scatter': [(a, b, 0) for a, b in map(objectives, population)],
           'centers': [objectives(x) for x in population], 'result': population,
           'done': True, 'message': 'Evolucion multiobjetivo terminada'}
