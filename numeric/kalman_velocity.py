import random


def kalman_velocity(n, seed=0):
    rng = random.Random(seed)
    position = velocity = 0.0
    p00, p01, p10, p11 = 1.0, 0.0, 0.0, 1.0
    process, measurement_noise = 0.1, 1.0
    for i in range(n):
        measured = (i + 1) + rng.gauss(0, 1)
        predicted_position = position + velocity
        q00 = p00 + p01 + p10 + p11 + process / 4
        q01 = p01 + p11 + process / 2
        q10 = p10 + p11 + process / 2
        q11 = p11 + process
        innovation = measured - predicted_position
        k0, k1 = q00 / (q00 + measurement_noise), q10 / (q00 + measurement_noise)
        position, velocity = predicted_position + k0 * innovation, velocity + k1 * innovation
        p00, p01, p10, p11 = (1 - k0) * q00, (1 - k0) * q01, q10 - k1 * q00, q11 - k1 * q01
        yield {'values': [round(position, 4), round(velocity, 4)],
               'message': f'Medida {measured:.2f}; posicion {position:.2f}; velocidad {velocity:.2f}'}
    yield {'values': [round(position, 4), round(velocity, 4)], 'result': (position, velocity), 'done': True,
           'message': f'Posicion {position:.3f}; velocidad {velocity:.3f}'}
