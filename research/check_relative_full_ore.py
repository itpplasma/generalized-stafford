#!/usr/bin/env python3
"""Exact finite regressions for relative-full-ore-2026-10-30.md.

Standard library only. These tests check algebraic identities and finite
linear-algebra instances, NOT the infinite-dimensional theorem, Ore existence,
Gabriel quotients, novelty, or formal proof correspondence.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random
import json

Key = tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
COUNTS: Counter[str] = Counter()


def check(condition: bool, category: str, message: str) -> None:
    if not condition:
        raise AssertionError(f"{category}: {message}")
    COUNTS[category] += 1


class PBW:
    """Q[t_1,...,t_m]<x_i,p_i | [p_i,x_j]=delta_ij>, in x-p order."""
    def __init__(self, n: int, m: int, terms: dict[Key, F] | None = None):
        self.n, self.m = n, m
        self.terms = {k: F(v) for k, v in (terms or {}).items() if v}

    def scalar(self, value: int | F) -> PBW:
        return PBW(self.n, self.m, {((0,) * self.n, (0,) * self.n,
                                   (0,) * self.m): F(value)})

    def coerce(self, other: PBW | int | F) -> PBW:
        if not isinstance(other, PBW):
            return self.scalar(other)
        if (other.n, other.m) != (self.n, self.m):
            raise ValueError("Incompatible PBW rings")
        return other

    def __add__(self, other: PBW | int | F) -> PBW:
        other = self.coerce(other)
        out = dict(self.terms)
        for k, v in other.terms.items():
            out[k] = out.get(k, F(0)) + v
        return PBW(self.n, self.m, out)

    __radd__ = __add__

    def __neg__(self) -> PBW:
        return PBW(self.n, self.m, {k: -v for k, v in self.terms.items()})

    def __sub__(self, other: PBW | int | F) -> PBW:
        return self + (-self.coerce(other))

    def __rsub__(self, other: PBW | int | F) -> PBW:
        return self.coerce(other) - self

    def __mul__(self, other: PBW | int | F) -> PBW:
        other = self.coerce(other)
        out: dict[Key, F] = {}
        for (a, b, c), u in self.terms.items():
            for (aa, bb, cc), v in other.terms.items():
                for g in product(*(range(min(bi, ai) + 1)
                                   for bi, ai in zip(b, aa))):
                    coefficient = u * v
                    for bi, ai, gi in zip(b, aa, g):
                        coefficient *= comb(bi, gi) * factorial(ai) // factorial(ai - gi)
                    key = (tuple(ai + aj - gi for ai, aj, gi in zip(a, aa, g)),
                           tuple(bi + bj - gi for bi, bj, gi in zip(b, bb, g)),
                           tuple(ci + cj for ci, cj in zip(c, cc)))
                    out[key] = out.get(key, F(0)) + coefficient
        return PBW(self.n, self.m, out)

    __rmul__ = __mul__

    def __pow__(self, power: int) -> PBW:
        if power < 0:
            raise ValueError("Only nonnegative powers are supported")
        result, base = self.scalar(1), self
        while power:
            if power & 1:
                result = result * base
            base = base * base
            power //= 2
        return result

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (PBW, int, F)):
            q = self.coerce(other)
            return self.terms == q.terms
        return False

    def variable(self, kind: str, index: int) -> PBW:
        a, b, c = [0] * self.n, [0] * self.n, [0] * self.m
        target = {"x": a, "p": b, "t": c}[kind]
        target[index] = 1
        return PBW(self.n, self.m, {(tuple(a), tuple(b), tuple(c)): F(1)})

    def monomial(self, a: tuple[int, ...], b: tuple[int, ...]) -> PBW:
        return PBW(self.n, self.m, {(a, b, (0,) * self.m): F(1)})

    def central_part(self) -> PBW:
        return PBW(self.n, self.m, {k: v for k, v in self.terms.items()
                                   if not any(k[0]) and not any(k[1])})


def trim(p: list[F]) -> list[F]:
    p = p[:]
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(a: list[F], b: list[F], sign: int = 1) -> list[F]:
    r = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += sign * x
    return trim(r)


def pmul(a: list[F], b: list[F]) -> list[F]:
    if not a or not b:
        return []
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def pdiv(a: list[F], b: list[F]) -> tuple[list[F], list[F]]:
    if not b:
        raise ZeroDivisionError("Zero polynomial")
    a = trim(a)
    q = [F(0)] * max(0, len(a) - len(b) + 1)
    while a and len(a) >= len(b):
        i, c = len(a) - len(b), a[-1] / b[-1]
        q[i] = c
        for j, v in enumerate(b):
            a[i + j] -= c * v
        a = trim(a)
    return trim(q), a


def bezout(a: list[F], b: list[F]) -> tuple[list[F], list[F]]:
    r0, r1, u0, u1, v0, v1 = a, b, [F(1)], [], [], [F(1)]
    while r1:
        q, rem = pdiv(r0, r1)
        r0, r1 = r1, rem
        u0, u1 = u1, padd(u0, pmul(q, u1), -1)
        v0, v1 = v1, padd(v0, pmul(q, v1), -1)
    if len(r0) != 1:
        raise ValueError("Expected coprime polynomials")
    return [x / r0[0] for x in u0], [x / r0[0] for x in v0]


def evaluate(p: list[F], x: PBW) -> PBW:
    result = x.scalar(0)
    for c in reversed(p):
        result = result * x + c
    return result


def power_certificate(x: PBW, p: PBW, r: int) -> tuple[PBW, PBW, PBW]:
    """Return H,U,V with 1=x^r U+H x^r V, for [p,x]=1."""
    q, s = [F(1)], [F(1)]
    for i in range(r):
        q = pmul(q, [F(-i), F(1)])
        s = pmul(s, [F(i + 1), F(1)])
    u, v = bezout(q, s)
    e = x * p
    return p**r, p**r * evaluate(u, e), evaluate(v, e)


def act(vector: PBW, operator: PBW) -> PBW:
    """Right action on R/(sum_i x_i R): x_i=d/dp_i, p_i=multiplication."""
    out: dict[Key, F] = {}
    for (a0, b0, c0), u in vector.terms.items():
        if any(a0):
            raise ValueError("Module vectors must have no x exponent")
        for (a, b, c), v in operator.terms.items():
            if any(ai > bi for ai, bi in zip(a, b0)):
                continue
            coefficient = u * v
            for bi, ai in zip(b0, a):
                coefficient *= factorial(bi) // factorial(bi - ai)
            key = ((0,) * vector.n,
                   tuple(bi - ai + ci for bi, ai, ci in zip(b0, a, b)),
                   tuple(ci + di for ci, di in zip(c0, c)))
            out[key] = out.get(key, F(0)) + coefficient
    return PBW(vector.n, vector.m, out)


def extract_coefficients(s: PBW) -> dict[tuple[tuple[int, ...], tuple[int, ...]], PBW]:
    result: dict[tuple[tuple[int, ...], tuple[int, ...]], PBW] = {}
    residual = s
    while residual.terms:
        a, b, _ = max(residual.terms, key=lambda k: (sum(k[0]) + sum(k[1]), k))
        coefficient = residual
        factor = 1
        for i in range(s.n):
            p, x = s.variable("p", i), s.variable("x", i)
            for _ in range(a[i]):
                coefficient = p * coefficient - coefficient * p
            for _ in range(b[i]):
                coefficient = coefficient * x - x * coefficient
            factor *= factorial(a[i]) * factorial(b[i])
        coefficient = coefficient * F(1, factor)
        check(coefficient == coefficient.central_part(), "coefficient_extraction",
              "iterated commutator was not central")
        result[(a, b)] = coefficient
        residual = residual - coefficient * s.monomial(a, b)
    reconstruction = s.scalar(0)
    for (a, b), c in result.items():
        reconstruction += c * s.monomial(a, b)
    check(reconstruction == s, "coefficient_extraction", "reconstruction")
    return result


# Exact rational linear algebra for the module-level colon lemma in M_n(Q).
Matrix = list[list[F]]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def hcat(a: Matrix, b: Matrix) -> Matrix:
    return [x + y for x, y in zip(a, b)]


def rref(a: Matrix, columns: int | None = None) -> tuple[Matrix, list[int]]:
    a = [list(map(F, row)) for row in a]
    n = len(a[0]) if a else (columns or 0)
    pivots: list[int] = []
    row = 0
    for col in range(n):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        c = a[row][col]
        a[row] = [x / c for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                c = a[i][col]
                a[i] = [x - c * y for x, y in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivots


def rank(a: Matrix) -> int:
    return len(rref(a)[1])


def kernel(a: Matrix, n: int) -> Matrix:
    rr, pivots = rref(a, n)
    free = [i for i in range(n) if i not in pivots]
    out = [[F(0) for _ in free] for _ in range(n)]
    for j, f in enumerate(free):
        out[f][j] = F(1)
        for i, p in enumerate(pivots):
            out[p][j] = -rr[i][f]
    return out


def contained(a: Matrix, b: Matrix) -> bool:
    return rank(hcat(b, a)) == rank(b)


def regressions() -> None:
    rng = Random(20261030)
    # The normal-order engine is checked independently on defining relations.
    for n in (1, 2):
        ring = PBW(n, 3)
        for i in range(n):
            for j in range(n):
                p, x = ring.variable("p", i), ring.variable("x", j)
                check(p*x-x*p == int(i == j), "pbw_relations", "Weyl relation")
        for _ in range(12):
            terms: dict[Key, F] = {}
            for _ in range(7):
                key = (tuple(rng.randrange(3) for _ in range(n)),
                       tuple(rng.randrange(3) for _ in range(n)),
                       tuple(rng.randrange(2) for _ in range(3)))
                terms[key] = F(rng.randrange(-3, 4))
            extract_coefficients(PBW(n, 3, terms))

    # Cross-check multiplication against the separate differentiation action.
    for n in (1, 2):
        ring = PBW(n, 2)
        for _ in range(12):
            polys = []
            for which in range(3):
                terms = {}
                for _ in range(4):
                    key = (tuple(0 if which == 0 else rng.randrange(3) for _ in range(n)),
                           tuple(rng.randrange(4) for _ in range(n)),
                           tuple(rng.randrange(2) for _ in range(2)))
                    terms[key] = F(rng.randrange(-3, 4), rng.randrange(1, 4))
                polys.append(PBW(n, 2, terms))
            vector, aa, bb = polys
            check(act(act(vector, aa), bb) == act(vector, aa*bb),
                  "representation_crosscheck", "normal ordering vs differentiation")
            check((aa*bb)*vector == aa*(bb*vector),
                  "representation_crosscheck", "associativity sample")

    for m in range(4):
        ring = PBW(1, m)
        x, p = ring.variable("x", 0), ring.variable("p", 0)
        shift = sum((ring.variable("t", i) for i in range(m)), ring.scalar(0))
        d = x-shift
        for r in range(1, 4):
            h, u, v = power_certificate(d, p, r)
            check(d**r*u+h*d**r*v == 1, "power_certificates", "shifted S1 certificate")
        for q in range(4):
            h, v = p**(q+1), ring.scalar(F(1, factorial(q+1)))
            # P(E)-P(0) is divisible by d=x-shift. Construct in a fresh x first.
            polynomial = p**(q+1)*x**(q+1)-factorial(q+1)
            u0 = PBW(1, m, {((a[0]-1,), b, c): -co/F(factorial(q+1))
                            for (a, b, c), co in polynomial.terms.items()})
            u = ring.scalar(0)
            for (a, b, c), co in u0.terms.items():
                central = PBW(1, m, {((0,), (0,), c): co})
                u += central*d**a[0]*p**b[0]
            offset = shift+d*d
            u -= offset*v  # offset commutes with d
            check(d*u+(offset+h*d**q)*d*v == 1, "affine_certificates", "affine source order")

        for q in range(3):
            vectors_x = [ring.scalar(1)+shift, p+shift, p*p+1]
            vectors_y = [p**2+shift, ring.scalar(2), p**3+shift]
            t, b = x**q, x**4
            h, _, v = power_certificate(x, p, q+4)
            for xx, yy in zip(vectors_x, vectors_y):
                zz = xx+act(yy, h*t)
                check(act(xx, b) == 0 and act(yy, t*b) == 0,
                      "module_recovery", "annihilator preconditions")
                check(act(zz, b*v) == yy, "module_recovery", "recover y")
                check(act(zz, 1-b*v*h*t) == xx, "module_recovery", "recover x")

    for n in range(2, 5):
        for r in range(1, n):
            for _ in range(10):
                d = [[F(i == j and i < r) for j in range(n)] for i in range(n)]
                f = [[F(rng.randrange(-2, 3)) for _ in range(n)] for _ in range(n)]
                g = [[F(rng.randrange(-2, 3)) for _ in range(n)] for _ in range(n)]
                fd, gd = matmul(f, d), matmul(g, d)
                basis_l = kernel(fd[r:], n)
                coeffs = [[F(rng.randrange(-2, 3)) for _ in range(n)]
                          for _ in range(len(basis_l[0]))]
                l = matmul(basis_l, coeffs)
                check(all(not x for row in matmul(fd, l)[r:] for x in row),
                      "colon_subquotient", "fdL in dR")
                k = kernel(gd[r:], n)
                i_space = hcat(d, fd)
                q_space = hcat(d, matmul(gd, l))
                j_space = hcat(d, matmul(fd, k))
                check(contained(j_space, i_space), "colon_subquotient", "J subset I")
                quotient_dim = rank(hcat(d, gd))-rank(q_space)
                check(n-rank(hcat(k, l)) == quotient_dim,
                      "colon_subquotient", "isomorphism (4.1) dimension")
                check(rank(i_space)-rank(j_space) <= quotient_dim,
                      "colon_subquotient", "I/J is subquotient of R/Q")
                li, lq, lj = n-rank(i_space), n-rank(q_space), n-rank(j_space)
                # Length is additive, not a max-valued dimension function.
                check(lj <= li+lq, "colon_subquotient", "additive length bound")
                kd = lambda length: 0 if length else -1
                check(kd(lj) <= max(kd(li), kd(lq)),
                      "colon_subquotient", "Artinian Krull-dimension bound")
                for lam in (-3, -1, 0, 1, 3):
                    new = [[fd[i][j]+lam*gd[i][j] for j in range(n)] for i in range(n)]
                    check(contained(j_space, hcat(d, new)),
                          "colon_subquotient", "J subset I_lambda")

    # Fixed witness: lengths of R/I,R/Q,R/J are 1,1,2 in M_4(Q).
    d = [[F(i == j and i < 2) for j in range(4)] for i in range(4)]
    f = [[F(i == 2 and j == 0) for j in range(4)] for i in range(4)]
    g = [[F((i == 2 and j == 0) or (i == 3 and j == 1))
          for j in range(4)] for i in range(4)]
    l = [[F(i == 1 and j == 0) for j in range(4)] for i in range(4)]
    fd, gd = matmul(f, d), matmul(g, d)
    k = kernel(gd[2:], 4)
    lengths = (4-rank(hcat(d, fd)), 4-rank(hcat(d, matmul(gd, l))),
               4-rank(hcat(d, matmul(fd, k))))
    check(lengths == (1, 1, 2), "negative_controls",
          "length grows despite Krull-dimension control")

    # Finite instances do not replace the characteristic-zero pencil proof.
    for _ in range(20):
        p0 = [[F(rng.randrange(-3, 4)) if i < 3 and j < 2 else F(0)
               for j in range(3)] for i in range(6)]
        q0 = [[F(rng.randrange(-3, 4)) for _ in range(3)] for _ in range(6)]
        if rank(p0+q0[3:]) != 3:
            continue
        bad = []
        for lam in range(-5, 6):
            pencil = [[p0[i][j]+lam*q0[i][j] for j in range(3)] for i in range(6)]
            if rank(pencil) < 3:
                bad.append(lam)
        check(len(bad) <= 4, "activated_pencils", "too many finite sample exceptions")
        check(len(bad) < 11, "activated_pencils", "no sampled good scalar")

    ring = PBW(1, 1)
    t, x, p = ring.variable("t", 0), ring.variable("x", 0), ring.variable("p", 0)
    for j in range(1, 9):
        u, h, v = p**j+x, x+p, 1+p**2
        impossible = t*u+h*t*v
        check(all(c[0] > 0 for (_, _, c) in impossible.terms),
              "negative_controls", "nonfull central d must retain t factor")
        image = x*u+t*h*x*v
        specialized = PBW(1, 1, {k: val for k, val in image.terms.items() if k[2][0] == 0})
        check(all(a[0] > 0 for (a, _, _) in specialized.terms),
              "negative_controls", "forbidden central tail specialization")


if __name__ == "__main__":
    regressions()
    print(json.dumps({"status": "passed", "assertions": sum(COUNTS.values()),
                      "categories": dict(sorted(COUNTS.items())),
                      "seed": 20261030,
                      "scope": "finite exact regressions, not a proof or independent audit"},
                     indent=2, sort_keys=True))
