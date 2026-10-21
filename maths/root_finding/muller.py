import math


class Muller:
    name = 'Muller'

    def __init__(self, f, a, b, tol=1e-5, max_iter=50):
        self.f, self.a, self.b, self.tol, self.max_iter = f, a, b, tol, max_iter

    def run(self):
        x0, x1, x2 = self.a, (self.a + self.b) / 2, self.b
        for iteration in range(1, self.max_iter + 1):
            f0, f1, f2 = self.f(x0), self.f(x1), self.f(x2)
            if abs(f2) < self.tol:
                yield {'done': True, 'root': x2}
                return
            h0, h1 = x1 - x0, x2 - x1
            if min(abs(h0), abs(h1), abs(h0 + h1)) < 1e-14:
                yield {'done': True, 'root': x2, 'converged': False}
                return
            d0, d1 = (f1 - f0) / h0, (f2 - f1) / h1
            quadratic = (d1 - d0) / (h1 + h0)
            linear = d1 + h1 * quadratic
            discriminant = linear * linear - 4 * quadratic * f2
            if discriminant < 0:
                yield {'done': True, 'root': x2, 'converged': False}
                return
            radical = math.sqrt(discriminant)
            denominator = max((linear + radical, linear - radical), key=abs)
            if abs(denominator) < 1e-14:
                yield {'done': True, 'root': x2, 'converged': False}
                return
            next_x = x2 - 2 * f2 / denominator
            yield {'iter': iteration, 'x': x2, 'fx': f2, 'next_x': next_x,
                   'parabola': (x2, quadratic, linear, f2)}
            x0, x1, x2 = x1, x2, next_x
        yield {'done': True, 'root': x2, 'converged': abs(self.f(x2)) < self.tol}
