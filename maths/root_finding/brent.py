class Brent:
    name = 'Brent'

    def __init__(self, f, a, b, tol=1e-6, max_iter=100):
        self.f, self.a, self.b, self.tol, self.max_iter = f, a, b, tol, max_iter

    def run(self):
        a, b = self.a, self.b
        fa, fb = self.f(a), self.f(b)
        if fa * fb > 0:
            raise ValueError('El intervalo debe contener un cambio de signo')
        if fa == 0 or fb == 0:
            yield {'done': True, 'root': a if fa == 0 else b}
            return
        if abs(fa) < abs(fb):
            a, b, fa, fb = b, a, fb, fa
        c, fc, d, bisected = a, fa, a, True
        for iteration in range(1, self.max_iter + 1):
            if abs(fb) < self.tol or abs(b - a) < self.tol:
                yield {'done': True, 'root': b}
                return
            if fa != fc and fb != fc:
                candidate = (a * fb * fc / ((fa - fb) * (fa - fc)) +
                             b * fa * fc / ((fb - fa) * (fb - fc)) +
                             c * fa * fb / ((fc - fa) * (fc - fb)))
            else:
                candidate = b - fb * (b - a) / (fb - fa)
            bound = (3 * a + b) / 4
            outside = not min(bound, b) < candidate < max(bound, b)
            slow = (bisected and abs(candidate - b) >= abs(b - c) / 2) or (not bisected and abs(candidate - b) >= abs(c - d) / 2)
            small = (bisected and abs(b - c) < self.tol) or (not bisected and abs(c - d) < self.tol)
            if outside or slow or small:
                candidate, bisected, method = (a + b) / 2, True, 'Biseccion'
            else:
                bisected, method = False, 'Interpolacion'
            fs = self.f(candidate)
            yield {'iter': iteration, 'a': a, 'b': b, 'm': candidate, 'fa': fa, 'fb': fb, 'fm': fs, 'method': method}
            d, c, fc = c, b, fb
            if fa * fs < 0:
                b, fb = candidate, fs
            else:
                a, fa = candidate, fs
            if abs(fa) < abs(fb):
                a, b, fa, fb = b, a, fb, fa
        yield {'done': True, 'root': b, 'converged': False}
