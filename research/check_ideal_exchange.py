#!/usr/bin/env python3
"""Exact finite controls for docs/ideal-exchange-2026-10-31.md.

Python standard library only. No truncated products, floating arithmetic,
or assertions about a universal theorem based on bounded experiments.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import json

COUNTS: Counter[str] = Counter()


def check(condition: bool, group: str) -> None:
    if not condition:
        raise AssertionError(group)
    COUNTS[group] += 1


class Weyl:
    """PBW polynomials in x_1,...,x_n,p_1,...,p_n over Q; [p_i,x_j]=delta_ij."""

    def __init__(self, n: int, terms: dict[tuple[int, ...], Q | int] | None = None):
        if n < 1:
            raise ValueError("positive Weyl rank required")
        self.n = n
        self.terms = {m: Q(c) for m, c in (terms or {}).items() if c}
        if any(len(m) != 2*n or any(e < 0 for e in m) for m in self.terms):
            raise ValueError("invalid PBW monomial")

    @classmethod
    def scalar(cls, n: int, c: Q | int) -> Weyl:
        return cls(n, {(0,) * (2*n): Q(c)})

    @classmethod
    def variable(cls, n: int, j: int) -> Weyl:
        if not 0 <= j < 2*n:
            raise ValueError("invalid variable")
        mon = [0] * (2*n)
        mon[j] = 1
        return cls(n, {tuple(mon): 1})

    def coerce(self, other: Weyl | Q | int) -> Weyl:
        if isinstance(other, Weyl):
            if self.n != other.n:
                raise ValueError("different Weyl ranks")
            return other
        return Weyl.scalar(self.n, other)

    def __add__(self, other: Weyl | Q | int) -> Weyl:
        other = self.coerce(other)
        out = dict(self.terms)
        for m, c in other.terms.items():
            out[m] = out.get(m, Q(0)) + c
        return Weyl(self.n, out)

    __radd__ = __add__

    def __neg__(self) -> Weyl:
        return Weyl(self.n, {m: -c for m, c in self.terms.items()})

    def __sub__(self, other: Weyl | Q | int) -> Weyl:
        return self + (-self.coerce(other))

    def __rsub__(self, other: Weyl | Q | int) -> Weyl:
        return self.coerce(other) - self

    def __mul__(self, other: Weyl | Q | int) -> Weyl:
        other = self.coerce(other)
        n = self.n
        out: dict[tuple[int, ...], Q] = {}
        for ab, c1 in self.terms.items():
            a, b = ab[:n], ab[n:]
            for cd, c2 in other.terms.items():
                c, d = cd[:n], cd[n:]
                for k in product(*(range(min(bi, ci)+1) for bi, ci in zip(b, c))):
                    coeff = c1 * c2
                    for bi, ci, ki in zip(b, c, k):
                        coeff *= comb(bi, ki) * factorial(ci) // factorial(ci-ki)
                    mon = tuple(ai+ci-ki for ai, ci, ki in zip(a, c, k)) + tuple(
                        bi+di-ki for bi, di, ki in zip(b, d, k))
                    out[mon] = out.get(mon, Q(0)) + coeff
        return Weyl(n, out)

    def __rmul__(self, other: Weyl | Q | int) -> Weyl:
        return self.coerce(other) * self

    def __pow__(self, exponent: int) -> Weyl:
        if exponent < 0:
            raise ValueError("negative exponent")
        result = Weyl.scalar(self.n, 1)
        for _ in range(exponent):
            result *= self
        return result

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (int, Q)):
            other = Weyl.scalar(self.n, other)
        return isinstance(other, Weyl) and self.n == other.n and self.terms == other.terms

    def degree(self) -> int:
        return max((sum(m) for m in self.terms), default=-1)

    def left_x_divide(self, j: int = 0) -> Weyl:
        """Exact division by x_j on the LEFT, only when all PBW terms allow it."""
        out = {}
        for mon, coeff in self.terms.items():
            if mon[j] == 0:
                raise ValueError("not in the specified principal right ideal")
            new = list(mon)
            new[j] -= 1
            out[tuple(new)] = coeff
        return Weyl(self.n, out)

    def coefficient_evaluate(self, coordinates: dict[int, Q | int]) -> Weyl:
        """Evaluate left PBW x-coefficients; NOT a ring homomorphism on Weyl."""
        out: dict[tuple[int, ...], Q] = {}
        for mon, coeff in self.terms.items():
            new = list(mon)
            for j, value in coordinates.items():
                if not 0 <= j < self.n:
                    raise ValueError("only x-coefficients may be evaluated")
                coeff *= Q(value) ** new[j]
                new[j] = 0
            key = tuple(new)
            out[key] = out.get(key, Q(0)) + coeff
        return Weyl(self.n, out)

    def key(self) -> tuple:
        return tuple(sorted(self.terms.items()))


# Exact free-associative expansion for the offset transport; no relations imposed.
def fadd(*polynomials: dict[str, int]) -> dict[str, int]:
    result: Counter[str] = Counter()
    for polynomial in polynomials:
        result.update(polynomial)
    return {w: c for w, c in result.items() if c}


def fmul(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    out: Counter[str] = Counter()
    for u, c in a.items():
        for v, d in b.items():
            out[u+v] += c*d
    return {w: c for w, c in out.items() if c}


def free_controls() -> None:
    d, u, c, v, B, H, a, b = ({x: 1} for x in "ducvBHab")
    def neg(f: dict[str, int]) -> dict[str, int]:
        return {w: -coeff for w, coeff in f.items()}
    lhs = fadd(fmul(d, fadd(u, neg(fmul(c, v)))),
               fmul(fmul(fadd(B, fmul(H, a)), d), fmul(b, v)),
               neg(fadd(fmul(d, u), fmul(fmul(fmul(fmul(H, a), d), b), v))))
    rhs = fmul(fadd(fmul(fmul(B, d), b), neg(fmul(d, c))), v)
    check(lhs == rhs, "free_offset_identity")
    wrong = fadd(lhs, fmul(fmul(d, c), v), neg(fmul(fmul(d, v), c)))
    check(wrong != rhs, "negative_noncommuting_order")


def weyl_controls() -> None:
    x, p = (Weyl.variable(1, j) for j in range(2))
    check(p*x-x*p == 1, "PBW_relations")
    samples = [Weyl.scalar(1, 1), x, p, x+p, x*p-1, p**2+x**2]
    for u, v, w in product(samples[:4], repeat=3):
        check((u*v)*w == u*(v*w), "PBW_associativity_controls")
    # Bad-source subgroup C_{xR}(x) contains 1, but not 1*p.
    check(x.coefficient_evaluate({0: 0}) == 0, "bad_set_not_right_ideal")
    check((p*x).coefficient_evaluate({0: 0}) == 1, "bad_set_not_right_ideal")
    # Infinite-cover negative control at I=0, where the regular-containing
    # hypothesis is deliberately absent. Universal impossibility is proved in the note.
    for h, v in product(samples, repeat=2):
        result = h*x*v
        check(result != 1, "no_regular_anchor_negative_control")
        check(result.degree() == h.degree()+1+v.degree(), "PBW_degree_controls")
    # Full certificates for the offset transport with d=x, including noncentral B.
    offsets = [0, 1, p, p**2, x+p, x*p+p**3]
    tails = [1, x, p, x+p, x*p-1, p**2+x**2]
    for B0, a0 in product(offsets, tails):
        B = x.coerce(B0)
        a = x.coerce(a0)
        pdegree = max((mon[1] for mon in B.terms), default=0)
        b = x**(pdegree+1)
        c = (B*x*b).left_x_divide()
        check(B*x*b == x*c, "Ore_equation_certificates")
        t = a*x*b
        for j in range(32):
            H = p**j
            residue = (H*t).coefficient_evaluate({0: 0})
            if residue != 0:
                break
        else:
            raise AssertionError("test-specific finite search exhausted")
        degree = max(mon[1] for mon in residue.terms)
        lead = residue.terms[(0, degree)]
        v = Q(1, 1)/(lead*factorial(degree)) * x**degree
        u = (1-H*t*v).left_x_divide()
        check(x*u+H*t*v == 1, "zero_offset_certificates")
        U, V = u-c*v, b*v
        check(x*U+(B+H*a)*x*V == 1, "affine_transport_certificates")
    # Two exact source exchanges in A_2.
    x1, x2, p1, p2 = (Weyl.variable(2, j) for j in range(4))
    for i, pi in enumerate((p1, p2)):
        for j, xj in enumerate((x1, x2)):
            check(pi*xj-xj*pi == int(i == j), "PBW_relations")
    y, shifted = x2, x2+1
    check(y.coefficient_evaluate({0: 0, 1: -1}) != 0,
          "incomparable_source_ideals")
    check(shifted.coefficient_evaluate({0: 0, 1: 0}) != 0,
          "incomparable_source_ideals")
    check(shifted-y == 1, "incomparable_source_ideals")
    s = p1+p2
    f, z = s*x2, (s-1)*x2
    check(f*x1-x2 == x1*f, "strict_exchange_certificate")
    check(z.coefficient_evaluate({0: 0, 1: 0}) == 1,
          "strict_exchange_certificate")
    check(x1*(f*s)+f*(1-x1*s) == 1, "strict_exchange_certificate")
    check(z*x1 == x1*z+x2, "separate_recovery_negative_control")
    for q in [Weyl.scalar(2, 1), x1, x2, p1, p2, f]:
        check((z*x1*q).coefficient_evaluate({0: 0, 1: 0}) == 0,
              "separate_recovery_negative_control")
    check(z.coefficient_evaluate({0: 0, 1: 0}) != 0,
          "separate_recovery_negative_control")


def additive_counting_controls() -> None:
    # Severe collisions of tuple sums are intentional. Count tuples, not distinct sums.
    for m in range(1, 6):
        q = m+1
        counts = [0]*m
        good = 0
        for choices in product(range(q), repeat=m):
            h = sum(choices) % q
            bad = [h == i for i in range(m)]
            for i, hit in enumerate(bad):
                counts[i] += int(hit)
            good += int(not any(bad))
        for count in counts:
            check(count <= q**(m-1), "additive_coset_count")
        check(good >= q**(m-1), "additive_coset_count")
    # Additive characteristic two; the counting proof does not need scalar pencils.
    for m in range(1, 6):
        q = m+1
        good = 0
        bad_counts = [0]*m
        for choices in product(range(q), repeat=m):
            h = 0
            for item in choices:
                h ^= item
            hits = [h == i for i in range(m)]
            for i, hit in enumerate(hits):
                bad_counts[i] += int(hit)
            good += int(not any(hits))
        for count in bad_counts:
            check(count <= q**(m-1), "characteristic_two_coset_count")
        check(good >= q**(m-1), "characteristic_two_coset_count")


def affine_avoidance_controls() -> None:
    x, p = (Weyl.variable(1, j) for j in range(2))
    tests = [(Q(0), x, p), (Q(1), p, x-1), (Q(-1), x*p-1, p**2+1)]
    m, q = len(tests), len(tests)+1
    representatives = []
    for coordinate, tail, _ in tests:
        seen = set()
        selected = []
        for j in range(64):
            h = p**j
            key = (h*tail).coefficient_evaluate({0: coordinate}).key()
            if key not in seen:
                seen.add(key)
                selected.append(h)
            if len(selected) == q:
                break
        if len(selected) != q:
            raise AssertionError("test-specific representative search exhausted")
        representatives.append(selected)
        check(len(seen) == q, "Weyl_distinct_bad_cosets")
    bad_counts = [0]*m
    good = 0
    for selection in product(*representatives):
        H = sum(selection, Weyl.scalar(1, 0))
        hits = [(offset+H*tail).coefficient_evaluate({0: coordinate}) == 0
                for coordinate, tail, offset in tests]
        for i, hit in enumerate(hits):
            bad_counts[i] += int(hit)
        if not any(hits):
            good += 1
            for coordinate, tail, offset in tests:
                check((offset+H*tail).coefficient_evaluate({0: coordinate}) != 0,
                      "Weyl_affine_avoidance_witnesses")
    for count in bad_counts:
        check(count <= q**(m-1), "Weyl_avoidance_count_bound")
    check(good >= q**(m-1), "Weyl_avoidance_count_bound")


def main() -> None:
    free_controls()
    weyl_controls()
    additive_counting_controls()
    affine_avoidance_controls()
    print(json.dumps({"status": "passed", "assertions": sum(COUNTS.values()),
                      "groups": dict(sorted(COUNTS.items())),
                      "scope": "Exact finite algebra/counting controls only; no universal proof or Lean replay."},
                     indent=2))


if __name__ == "__main__":
    main()
