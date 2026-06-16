class NewtonRaphson:
    name = 'Newton-Raphson'

    def __init__(self, f, a, b, tol=1e-4, max_iter=50, derivative=None):
        self.f, self.a, self.b = f, a, b
        self.tol, self.max_iter, self.derivative = tol, max_iter, derivative

    def run(self):
        x = (self.a + self.b) / 2
        for iteration in range(1, self.max_iter + 1):
            fx = self.f(x)
            if abs(fx) < self.tol:
                yield {'done': True, 'root': x}
                return
            h = 1e-6 * max(1, abs(x))
            slope = self.derivative(x) if self.derivative else (self.f(x + h) - self.f(x - h)) / (2 * h)
            if abs(slope) < 1e-14:
                yield {'done': True, 'root': x, 'converged': False}
                return
            next_x = x - fx / slope
            yield {'iter': iteration, 'x': x, 'fx': fx, 'next_x': next_x, 'slope': slope}
            x = next_x
        yield {'done': True, 'root': x, 'converged': abs(self.f(x)) < self.tol}
