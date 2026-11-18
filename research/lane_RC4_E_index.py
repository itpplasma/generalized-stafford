#!/usr/bin/env python3
"""Exact finite-window and sidedness controls for RC4-E.

The written two-tail elimination proves the universal index formula.
This checker uses rational scalar coefficients for exact kernel/cokernel
dimensions and the second Weyl algebra for noncommutative action controls.
No finite matrix calculation is treated as proof of the global theorem.
"""

from fractions import Fraction
from math import comb, factorial
from random import Random

import sympy as sp


def clean(terms):
    return {key: Fraction(value) for key, value in terms.items() if value}


def add(*expressions):
    out = {}
    for expression in expressions:
        for key, value in expression.items():
            out[key] = out.get(key, Fraction(0)) + value
    return clean(out)


def scale(expression, value):
    return clean({key: coefficient * value
                  for key, coefficient in expression.items()})


def monomial(i=0, j=0, k=0, l=0, coefficient=1):
    # coefficient*x^i*partial^j*y^k*delta^l.
    return clean({(i, j, k, l): coefficient})


def multiply(left, right):
    """PBW multiplication, independently of the Euler representation."""
    out = {}
    for (i, j, k, l), a in left.items():
        for (ip, jp, kp, lp), b in right.items():
            for h in range(min(j, ip) + 1):
                first = comb(j, h) * factorial(ip) // factorial(ip - h)
                for g in range(min(l, kp) + 1):
                    second = comb(l, g) * factorial(kp) // factorial(kp - g)
                    key = (i + ip - h, j + jp - h, k + kp - g, l + lp - g)
                    out[key] = out.get(key, Fraction(0)) + a * b * first * second
    return clean(out)


def vector(n=0, k=0, l=0, coefficient=1):
    # e_n times the S-coefficient coefficient*y^k*delta^l.
    return clean({(n, k, l): coefficient})


class Euler:
    def __init__(self, alpha):
        self.alpha = Fraction(alpha)
        self.z = sp.Symbol('z')
        self.checks = 0

    def check(self, condition, message):
        self.checks += 1
        if not condition:
            raise AssertionError(f'alpha={self.alpha}: {message}')

    def act(self, value, element):
        out = {}
        for (n, k, l), a in value.items():
            for (i, j, kp, lp), b in element.items():
                factor = Fraction(1)
                for h in range(j):
                    factor *= self.alpha + 1 - n - i + h
                # The existing coefficient is LEFT of the coefficient of b.
                for g in range(min(l, kp) + 1):
                    scalar = comb(l, g) * factorial(kp) // factorial(kp - g)
                    key = (n + i - j, k + kp - g, l + lp - g)
                    out[key] = out.get(key, Fraction(0)) + a * b * factor * scalar
        return clean(out)

    def band(self, element):
        if not element:
            raise ValueError('The zero operator has no extreme shifts.')
        result = {}
        alpha = sp.Rational(self.alpha.numerator, self.alpha.denominator)
        for (i, j, k, l), a in element.items():
            if k or l:
                raise ValueError('Scalar rank checks require coefficients in Q.')
            polynomial = sp.Rational(a.numerator, a.denominator)
            for h in range(j):
                polynomial *= alpha + 1 - self.z - i + h
            result[i - j] = result.get(i - j, 0) + polynomial
        result = {shift: sp.Poly(sp.expand(polynomial), self.z, domain=sp.QQ)
                  for shift, polynomial in result.items()
                  if sp.expand(polynomial) != 0}
        self.check(bool(result), 'a nonzero PBW element acts nontrivially')
        return result

    def root_window(self, band):
        lower, upper = min(band), max(band)
        roots = []
        for polynomial in (band[lower], band[upper]):
            roots.extend(int(root) for root in polynomial.ground_roots()
                         if root.q == 1)
        return min([-2] + roots), max([2] + roots)

    def window_dimensions(self, element, first, last):
        band = self.band(element)
        lower, upper = min(band), max(band)
        rows = list(range(first + lower, last + upper + 1))
        columns = list(range(first, last + 1))
        matrix = sp.zeros(len(rows), len(columns))
        row_index = {n: index for index, n in enumerate(rows)}
        for column, n in enumerate(columns):
            for (target, k, l), value in self.act(vector(n), element).items():
                self.check(k == 0 and l == 0, 'scalar output coefficient')
                matrix[row_index[target], column] += sp.Rational(
                    value.numerator, value.denominator)
        rank = matrix.rank()
        return len(columns) - rank, len(rows) - rank, upper - lower

    def analyze(self, element):
        band = self.band(element)
        first, last = self.root_window(band)
        results = [self.window_dimensions(element, first - pad, last + pad)
                   for pad in (0, 1, 3)]
        self.check(results[0] == results[1] == results[2],
                   'kernel and cokernel dimensions stabilize after extreme roots')
        kernel, cokernel, width = results[0]
        self.check(kernel - cokernel == -width, 'global index sign')
        self.check(cokernel != 0 or kernel == 0, 'surjectivity forces injectivity')
        for n in (-5, -1, 0, 2, 6):
            expected = clean({(n + shift, 0, 0): Fraction(polynomial.eval(n))
                              for shift, polynomial in band.items()})
            self.check(self.act(vector(n), element) == expected,
                       'coefficient-polynomial formula and direct action agree')
        return results[0]


def run(alpha):
    model = Euler(alpha)
    one = monomial()
    x, partial = monomial(i=1), monomial(j=1)
    y, delta = monomial(k=1), monomial(l=1)
    d = add(multiply(x, partial), scale(one, -model.alpha))
    shift = add(x, scale(one, -1))
    model.check(add(multiply(partial, x), scale(multiply(x, partial), -1)) == one,
                'first Weyl sign')
    model.check(add(multiply(delta, y), scale(multiply(y, delta), -1)) == one,
                'second Weyl sign')
    model.check(model.act(vector(), d) == {}, 'Euler anchor annihilates e_0')

    cases = {
        'unit': one,
        'x': x,
        'partial': partial,
        'd': d,
        'd^2': multiply(d, d),
        'x+partial': add(x, partial),
        'x-1': shift,
        'd*x': multiply(d, x),
        'x*d': multiply(x, d),
        '(x-1)*d': multiply(shift, d),
        'd*(x-1)': multiply(d, shift),
        'd*(d-3)': multiply(d, add(d, scale(one, -3))),
        '(d+4)*partial': multiply(add(d, scale(one, 4)), partial),
        'x^2+partial^3': add(monomial(i=2), monomial(j=3)),
        'mixed': add(monomial(i=2, j=1), monomial(i=1, j=2), one),
    }
    results = {name: model.analyze(element) for name, element in cases.items()}
    model.check(results['d'] == (1, 1, 0), 'one diagonal zero gives ker=coker=1')
    model.check(results['d^2'] == (1, 1, 0), 'root multiplicity does not count twice')
    model.check(results['x+partial'] == (0, 2, 2), 'both tails contribute to cokernel')

    # Every nonzero tail has finite-codimensional image. The image-kernel
    # intersection is ker(t*b)/ker(t), with map induced by right t.
    pairs = [('unit', 'd'), ('d', 'd'), ('d', 'x'), ('d', 'partial'),
             ('x-1', 'd'), ('d', 'x-1'), ('x+partial', 'd'), ('d*x', 'mixed')]
    for left, right in pairs:
        kt, ct, _ = results[left]
        _, _, wb = results[right]
        ktb, ctb, _ = model.analyze(multiply(cases[left], cases[right]))
        intersection_dimension = ktb - kt
        model.check(intersection_dimension >= 0, 'kernel quotient for image source')
        model.check(ctb == ct + wb + intersection_dimension,
                    'exact source codimension formula')

    # A window omitting the diagonal zero computes the wrong global spaces.
    omitted = model.window_dimensions(d, 1, 3)
    model.check(omitted[:2] == (0, 0) and omitted[:2] != results['d'][:2],
                'negative control: a window must contain extreme roots')

    # A=Md=Ad is allowed although d has a kernel outside A.
    for n in (-4, -1, 1, 3):
        preimage = vector(n, coefficient=Fraction(-1, n))
        model.check(model.act(preimage, d) == vector(n), 'preimages stay in Md')
    model.check(model.act(vector(), d) == {}, 'the external kernel is retained')

    # Reversing d*x to x*d changes the action and its kernel location.
    model.check(model.act(vector(), multiply(d, x)) == {}, 'e_0*d*x=0')
    model.check(model.act(vector(), multiply(x, d)) != {},
                'negative control: reversed operator order changes the kernel')

    # These checks use genuinely noncommutative S-coefficients.
    rng = Random(417)

    def random_element():
        return add(*(monomial(*(rng.randrange(3) for _ in range(4)),
                              coefficient=rng.choice((-2, -1, 1, 2)))
                     for _ in range(2)))

    for _ in range(10):
        a, b = random_element(), random_element()
        v = add(vector(-2, 1, 1), vector(1, 0, 2, Fraction(2, 3)))
        model.check(model.act(model.act(v, a), b) == model.act(v, multiply(a, b)),
                    'right module associativity with second-Weyl coefficients')
    ordered = model.act(vector(k=1), delta)
    reversed_coefficient_product = model.act(vector(l=1), y)
    model.check(ordered != reversed_coefficient_product,
                'negative control: coefficient multiplication cannot be reversed')

    try:
        model.band({})
    except ValueError:
        pass
    else:
        raise AssertionError('The zero operator must be excluded from the index lemma.')

    print(f'alpha={model.alpha}: {len(cases)} operators, {len(pairs)} source pairs, '
          f'{model.checks} exact checks PASS; root and order controls distinguish errors.')


if __name__ == '__main__':
    for parameter in (Fraction(1, 2), Fraction(-3, 2), Fraction(7, 3)):
        run(parameter)
