class Secant:
    name = 'Secante'

    def __init__(self, f, a, b, tol=1e-4, max_iter=50):
        self.f, self.a, self.b, self.tol, self.max_iter = f, a, b, tol, max_iter

    def run(self):
        previous, x = self.a, self.b
        for iteration in range(1, self.max_iter + 1):
            f_previous, fx = self.f(previous), self.f(x)
            if abs(fx) < self.tol:
                yield {'done': True, 'root': x}
                return
            denominator = fx - f_previous
            if abs(denominator) < 1e-14 or x == previous:
                yield {'done': True, 'root': x, 'converged': False}
                return
            slope = denominator / (x - previous)
            next_x = x - fx / slope
            yield {'iter': iteration, 'x': x, 'fx': fx, 'next_x': next_x,
                   'slope': slope, 'previous': previous, 'f_previous': f_previous}
            previous, x = x, next_x
        yield {'done': True, 'root': x, 'converged': abs(self.f(x)) < self.tol}
