class RegulaFalsi:
    name = 'Regla falsa'

    def __init__(self, f, a, b, tol=1e-4, max_iter=100):
        self.f, self.a, self.b, self.tol, self.max_iter = f, a, b, tol, max_iter

    def run(self):
        a, b = self.a, self.b
        fa, fb = self.f(a), self.f(b)
        if fa * fb > 0:
            raise ValueError('El intervalo debe contener un cambio de signo')
        if fa == 0 or fb == 0:
            yield {'done': True, 'root': a if fa == 0 else b}
            return
        for iteration in range(1, self.max_iter + 1):
            m = (a * fb - b * fa) / (fb - fa)
            fm = self.f(m)
            yield {'iter': iteration, 'a': a, 'b': b, 'm': m, 'fa': fa, 'fb': fb, 'fm': fm}
            if abs(fm) < self.tol or abs(b - a) < self.tol:
                yield {'done': True, 'root': m}
                return
            if fa * fm < 0:
                b, fb = m, fm
            else:
                a, fa = m, fm
        yield {'done': True, 'root': m, 'converged': False}
