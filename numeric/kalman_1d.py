import random


def kalman_1d(n, seed=0):
    rng = random.Random(seed)
    state, variance, process_noise, measurement_noise = 0.0, 1.0, 0.1, 1.0
    estimates = []
    for i in range(n):
        measurement = 10 + rng.gauss(0, 1)
        predicted_variance = variance + process_noise
        gain = predicted_variance / (predicted_variance + measurement_noise)
        state += gain * (measurement - state)
        variance = (1 - gain) * predicted_variance
        estimates.append(round(state, 4))
        yield {'values': list(estimates), 'message': f'Medida {measurement:.2f}, estimacion {state:.2f}, ganancia {gain:.2f}'}
    yield {'values': estimates, 'result': state, 'variance': variance, 'done': True,
           'message': f'Estado estimado {state:.4f}; varianza {variance:.4f}'}
