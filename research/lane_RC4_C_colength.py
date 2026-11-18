#!/usr/bin/env python3
"""Exact finite-field rational-function checks for RC4-C.

This is an order/recovery oracle, not a proof of criticality or a universal
generation theorem. It implements the full R_P multiplication and the new
coefficient-torsion module over F_p(mu_1,mu_2), for p=2 and p=3. No finite
specialization of the transcendental parameters is used.
"""

from functools import lru_cache
from random import Random

from sympy.polys.domains import GF
from sympy.polys.fields import field


@lru_cache(None)
def matrix_power(k):
    base = ((2, 1), (1, 1)) if k >= 0 else ((1, -1), (-1, 2))
    result = ((1, 0), (0, 1))
    for _ in range(abs(k)):
        result = tuple(tuple(sum(result[i][h] * base[h][j]
                                 for h in range(2))
                             for j in range(2)) for i in range(2))
    return result


def transform(v, k):
    matrix = matrix_power(k)
    return tuple(sum(matrix[i][j] * v[j] for j in range(2))
                 for i in range(2))


class Model:
    def __init__(self, prime):
        self.prime = prime
        self.K, self.mu1, self.mu2 = field('mu1,mu2', GF(prime))
        self.checks = 0

    def check(self, condition, message):
        self.checks += 1
        if not condition:
            raise AssertionError(f'p={self.prime}: {message}')

    def mu(self, v):
        return self.mu1**v[0] * self.mu2**v[1]

    def sigma(self, value, power):
        value = self.K(value)
        if power == 0 or not value:
            return value

        def polynomial_image(polynomial):
            result = self.K.zero
            for exponents, coefficient in polynomial.to_dict().items():
                result += self.K(int(coefficient)) * self.mu(
                    transform(exponents, power))
            return result

        return polynomial_image(value.numer) / polynomial_image(value.denom)

    def clean(self, terms):
        result = {}
        for key, value in terms.items():
            if not value:
                continue
            value = self.K(value)
            # Sympy's modular fraction representation can retain a common
            # nonzero constant (for example 2*x/2 over F_3). Fix a monic
            # denominator so dictionary equality is mathematical equality.
            scalar = self.K.domain.one / value.denom.LC
            result[key] = value.raw_new(value.numer.mul_ground(scalar),
                                        value.denom.mul_ground(scalar))
        return result

    def add(self, *terms):
        result = {}
        for expression in terms:
            for key, coefficient in expression.items():
                result[key] = result.get(key, self.K.zero) + coefficient
        return self.clean(result)

    def scale(self, expression, coefficient):
        return self.clean({key: coefficient * value
                           for key, value in expression.items()})

    def monomial(self, v=(0, 0), z=0, w=0, coefficient=1):
        # coefficient * u^v z^z w^w, with the K-coefficient on the LEFT.
        return self.clean({(v[0], v[1], z, w): self.K(coefficient)})

    def multiply(self, left, right):
        result = {}
        for (v1, v2, z, w), a in left.items():
            for (v1p, v2p, zp, wp), b in right.items():
                pv = transform((v1p, v2p), w)
                key = (v1 + pv[0], v2 + pv[1], z + zp, w + wp)
                value = a * self.sigma(b, w) * self.mu((z * pv[0], z * pv[1]))
                result[key] = result.get(key, self.K.zero) + value
        return self.clean(result)

    def vector(self, component=0, w=0, coefficient=1):
        # e_component * coefficient * w^w.
        return self.clean({(component, w): self.K(coefficient)})

    def act(self, vector, element):
        result = {}
        for (component, w), a in vector.items():
            # Evaluate each C-coefficient before multiplying by the possibly
            # large input coefficient. This also makes CRT cancellations exact
            # before polynomial expansion creates unnecessary intermediate terms.
            evaluations = {}
            for (v1, v2, z, wp), b in element.items():
                key = (z, wp)
                evaluations[key] = evaluations.get(key, self.K.zero) + b * self.mu(
                    (component * v1, component * v2))
            for (z, wp), value in evaluations.items():
                key = (component + z, w + wp)
                value = a * self.sigma(value, w)
                result[key] = result.get(key, self.K.zero) + value
        return self.clean(result)

    def project(self, vector, component, support):
        # Apply the factored polynomial E_(component,support) in right order.
        # Its factors commute in C. For each summand, apply its killing factor
        # first when present; this avoids expanding expressions that become zero.
        result = {}
        for present in {index for index, _ in vector}:
            part = {key: value for key, value in vector.items() if key[0] == present}
            others = sorted(set(support) - {component})
            if present in others:
                others.remove(present)
                others.insert(0, present)
            for other in others:
                denominator = self.mu1**component - self.mu1**other
                factor = self.add(
                    self.monomial(v=(1, 0), coefficient=1 / denominator),
                    self.monomial(coefficient=-self.mu1**other / denominator))
                part = self.act(part, factor)
                if not part:
                    break
            result = self.add(result, part)
        return result

    def orbit_factor(self, j, n):
        v = transform((1, 0), j)
        return self.add(self.monomial(v=v),
                        self.monomial(coefficient=-self.mu((n * v[0], n * v[1]))))


def run(prime):
    m = Model(prime)
    one = m.monomial()
    z = m.monomial(z=1)
    w = m.monomial(w=1)
    winv = m.monomial(w=-1)
    u1 = m.monomial(v=(1, 0))
    u2 = m.monomial(v=(0, 1))
    scalar_mu1 = m.monomial(coefficient=m.mu1)

    m.check(m.multiply(w, scalar_mu1) == m.multiply(
        m.monomial(coefficient=m.sigma(m.mu1, 1)), w), 'w/K relation')
    m.check(m.multiply(z, u1) == m.multiply(
        m.monomial(v=(1, 0), coefficient=m.mu1), z), 'z/u relation')
    m.check(m.multiply(w, u1) == m.multiply(
        m.monomial(v=(2, 1)), w), 'w/u relation')
    m.check(m.multiply(z, w) == m.multiply(w, z), 'commuting z,w')
    m.check(m.multiply(w, winv) == one, 'Laurent inverse')
    m.check(m.act(m.vector(), u1) == m.vector(), 'annihilator u1-1')

    rng = Random(400 + prime)

    def random_ring_element():
        return m.add(*(m.monomial(
            v=(rng.randint(-1, 1), rng.randint(-1, 1)),
            z=rng.randint(-1, 1), w=rng.randint(-1, 1),
            coefficient=m.mu((rng.randint(-1, 1), rng.randint(-1, 1))))
            for _ in range(2)))

    for _ in range(5):
        a, b, c = (random_ring_element() for _ in range(3))
        n = m.add(m.vector(-1, 1, m.mu1), m.vector(2, -1, m.mu2))
        m.check(m.multiply(m.multiply(a, b), c) == m.multiply(a, m.multiply(b, c)),
                'associativity of R')
        m.check(m.act(m.act(n, a), b) == m.act(n, m.multiply(a, b)),
                'right module associativity')

    # Component projectors retain a noncommuting B-coefficient exactly.
    n = m.add(m.vector(-1, 1, m.mu1), m.vector(1, -1, m.mu2), m.vector(2, 0))
    for component in (-1, 1, 2):
        expected = {key: value for key, value in n.items() if key[0] == component}
        m.check(m.project(n, component, {-1, 1, 2}) == expected,
                'CRT projector with skew B-coefficients')

    # Equation (14), tested as identities in R, including negative j,n.
    for j in (-2, -1, 0, 1):
        for nindex in (-1, 0, 1):
            f = m.orbit_factor(j, nindex)
            v = transform((1, 0), j)
            m.check(m.multiply(w, f) == m.multiply(m.orbit_factor(j + 1, nindex), w),
                    'alpha transforms the Ore family')
            theta_f = m.scale(m.orbit_factor(j, nindex - 1), m.mu(v))
            m.check(m.multiply(z, f) == m.multiply(theta_f, z),
                    'theta transforms the Ore family')
            for component in (nindex, nindex + 1):
                for wp in (-1, 1):
                    out = m.act(m.vector(component, wp), f)
                    value = m.sigma(m.mu((component * v[0], component * v[1])) -
                                    m.mu((nindex * v[0], nindex * v[1])), wp)
                    m.check(out == m.vector(component, wp, value),
                            'orbit-factor action and annihilation')

    print(f'p={prime}: multiplication, module action, projectors and Ore-family orders PASS.',
          flush=True)

    # Complete nontrivial affine interpolation certificate.
    # Tail: a0 + z*a1, a0=u1*(w-1)+u2*(w+mu1), a1=u1+w.
    p0 = m.add(w, m.scale(one, -m.K.one))
    a0 = m.add(m.multiply(u1, p0),
               m.multiply(u2, m.add(w, scalar_mu1)))
    a1 = m.add(u1, w)
    tail = m.add(a0, m.multiply(z, a1))
    delta = m.sigma(m.mu1, 1) - m.mu1
    # Conjugate the elementary fullness certificate by w so that beta
    # contains w and does not commute with interpolation scalars.
    beta = [m.multiply(w, m.monomial(coefficient=1 / delta)),
            m.multiply(w, m.monomial(coefficient=-m.mu1 / delta))]
    gamma = [m.monomial(w=-2, coefficient=m.mu1), m.monomial(w=-2)]
    fullness = m.add(*(m.multiply(m.multiply(b, p0), g)
                       for b, g in zip(beta, gamma)))
    m.check(fullness == one, 'ordered two-sided fullness of w-1')

    offset = m.add(m.vector(-2, 1), m.vector(-1, 0, m.mu2))
    h, wrong_h = {}, {}
    selected = []
    for group, indices in enumerate(((0, 2), (4, 6))):
        left, right = indices
        determinant = (m.mu1**left * m.mu2**right -
                       m.mu1**right * m.mu2**left)
        eta = (m.mu2**right / determinant, -m.mu2**left / determinant)
        m.check(not (sum((a * m.mu1**i for a, i in zip(eta, indices)), m.K.zero) - 1),
                'Vandermonde selected coefficient')
        m.check(not sum((a * m.mu2**i for a, i in zip(eta, indices)), m.K.zero),
                'Vandermonde discarded coefficient')
        for component, coefficient in zip(indices, eta):
            ordered = m.multiply(beta[group], m.monomial(coefficient=coefficient))
            reversed_order = m.multiply(m.monomial(coefficient=coefficient), beta[group])
            h = m.add(h, m.act(m.vector(component), ordered))
            wrong_h = m.add(wrong_h, m.act(m.vector(component), reversed_order))
            selected.append((component, gamma[group]))

    y = m.add(offset, m.act(h, tail))
    wrong_y = m.add(offset, m.act(wrong_h, tail))
    support = {component for component, _ in y} | {c for c, _ in selected}

    def recover(value):
        out = {}
        for component, right_cofactor in selected:
            term = m.project(value, component, support)
            term = m.act(term, m.monomial(z=-component))
            term = m.act(term, right_cofactor)
            out = m.add(out, term)
        return out

    m.check(recover(y) == m.vector(), 'full affine source/recovery identity')
    m.check(recover(wrong_y) != m.vector(),
            'negative control: reversing beta*eta must fail')

    # Fixed non-Ore power sequence: direct construction, not an Ore inference.
    s = m.add(u1, m.scale(one, -m.K.one))
    short_tail = m.add(z, one)
    for exponent in range(9):
        y = m.act(m.vector(1), short_tail)
        for _ in range(exponent):
            y = m.act(y, s)
        retained = m.project(y, 2, {1, 2})
        retained = m.act(retained, m.monomial(
            coefficient=(m.mu1**2 - 1)**(-exponent)))
        retained = m.act(retained, m.monomial(z=-2))
        m.check(retained == m.vector(), f'c((z+1)s^{exponent})=0 certificate')

    wrong_y = m.vector(1)
    for _ in range(2):
        wrong_y = m.act(wrong_y, s)
    wrong_y = m.act(wrong_y, short_tail)
    wrong_recovery = m.project(wrong_y, 2, {1, 2})
    wrong_recovery = m.act(wrong_recovery, m.monomial(
        coefficient=(m.mu1**2 - 1)**(-2)))
    wrong_recovery = m.act(wrong_recovery, m.monomial(z=-2))
    m.check(wrong_recovery != m.vector(),
            'negative control: reversing the tail order must fail')

    print(f'p={prime}: {m.checks} exact checks PASS; both reversed-order controls fail as required.')


if __name__ == '__main__':
    run(2)
    run(3)
