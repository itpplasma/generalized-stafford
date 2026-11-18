"""Exact controls for a shared Weyl multiplier, spectral tensors and reduced norms."""

from itertools import product
from math import comb, factorial

from sympy import Function, Matrix, diff, expand, eye, symbols, zeros


def weyl_sources():
    z = symbols('z')
    for sign in (1, -1):
        # In A/xA the right coordinate x differentiates. In A/∂A the right ∂ acts as -d/dz.
        h = 1
        for _ in range(8):
            h = expand(z * h + sign * diff(h, z))
        corrected = z + sign * diff(h, z)
        assert sign**7 * diff(corrected, z, 7) / factorial(8) == 1
        assert diff(z, z, 7) == 0

    m, degree = 4, 16
    exponents = {
        i + (degree + 1) * j + (degree + 1)**2 * k
        for i, j, k in product(range(degree + 1), repeat=3) if i + j + k <= degree
    }
    assert len(exponents) == comb(degree + m - 1, m - 1) and max(exponents) == 4624

    for m in (2, 4, 6):
        def h(j):
            return comb(j + m, m) if j >= 0 else 0

        for bound in (1, 2, 4):
            n = 4 * m * bound
            for d, t in product(range(bound + 1), repeat=2):
                codim = 2 * h(n) - h(n - d) - h(n - t) + h(n - t + bound) - h(n - t + bound - d)
                assert codim < h(n)


def spectral_tensor():
    # X³-2 has three distinct roots and nonsquare discriminant.
    d = Matrix([[0, 0, 2], [1, 0, 0], [0, 1, 0]])
    b = Matrix.diag(1, 3, 8)
    assert d**3 == 2*eye(3) and d*b != b*d
    evaluated = [d**i * b * d**j for i, j in product(range(3), repeat=2)]
    commutators = Matrix.hstack(*[(a*d - d*a).reshape(9, 1) for a in evaluated])
    assert commutators.rank() == 6
    divided_difference = Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    tensors = [d**k * divided_difference for k in range(3)]
    assert divided_difference.det() == -1
    cols = Matrix.hstack(*(u.reshape(9, 1) for u in tensors))
    assert cols.rank() == 3 and commutators * cols == zeros(9, 3)
    for v in product((-1, 0, 1), repeat=3):
        if any(v):
            assert sum((a*u for a, u in zip(v, tensors)), zeros(3)).det() != 0


def auxiliary_norm():
    # Quaternionic left multiplication over the complement of the origin.
    i = Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
    j = Matrix([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]])
    basis = [eye(4), i, j, i*j]
    x, y = symbols('x:4'), symbols('y:4')
    d = sum((u*a for u, a in zip(basis, x)), zeros(4))
    v = sum((u.T*a for u, a in zip(basis, y)), zeros(4))
    trace_projection = sum((u*d*v*u.T for u in basis), zeros(4)) / 4
    assert trace_projection.applyfunc(expand) == sum(a*b for a, b in zip(x, y))*eye(4)
    norm = sum(b*b for b in y)
    assert (v*v.T).applyfunc(expand) == norm*eye(4)
    t = symbols('t', nonzero=True)
    for k in range(4):
        free_sum = sum(a*b for h, (a, b) in enumerate(zip(x, y)) if h != k)
        specialized = norm.subs(y[k], (1 - t*free_sum)/(t*x[k]))
        assert expand(t**2 * specialized).subs(t, 0) == 1 / x[k]**2


def parameter_specialization():
    # An affine Weyl input with an admissible special point at a cofactor pole.
    x, t = symbols('x t')
    f = Function('f')(x)
    first = -x * diff(f, x)
    generic = t * diff(x * f / t, x)
    special = diff(x * f, x)
    assert expand(first + generic - f) == 0
    assert expand(first + special - f) == 0
    assert expand(first - f) != 0


if __name__ == '__main__':
    weyl_sources()
    spectral_tensor()
    auxiliary_norm()
    parameter_specialization()
    print('PASS: shared Weyl source, Hilbert bounds, sharp cubic spectral tensors, quaternionic norm poles and rational specialization')
