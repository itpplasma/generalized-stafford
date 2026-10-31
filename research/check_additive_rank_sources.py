#!/usr/bin/env python3
"""Exact finite controls for additive rank/source-selection arguments.

Only the Python standard library is needed. These are regression controls,
not a machine proof of Gabriel localization or unrestricted Stafford.
Run: python3 check_additive_rank_sources.py
"""
from __future__ import annotations

from itertools import product
from math import comb, factorial
import json
import random
from typing import Iterable

Vector = tuple[int, ...]
Matrix = tuple[Vector, ...]  # Columns, each a vector in the target.

# F_4 = F_2[alpha]/(alpha^2+alpha+1), encoded in the basis (1,alpha).
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
INV = (0, 1, 3, 2)
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def vadd(a: Vector, b: Vector) -> Vector:
    if len(a) != len(b):
        raise ValueError('vector dimensions differ')
    return tuple(x ^ y for x, y in zip(a, b))


def scale(c: int, a: Vector) -> Vector:
    return tuple(MUL[c][x] for x in a)


def madd(a: Matrix, b: Matrix) -> Matrix:
    if len(a) != len(b):
        raise ValueError('matrix dimensions differ')
    return tuple(vadd(x, y) for x, y in zip(a, b))


def apply(a: Matrix, v: Vector) -> Vector:
    if len(a) != len(v) or not a:
        raise ValueError('invalid matrix/vector dimensions')
    out = (0,) * len(a[0])
    for c, col in zip(v, a):
        out = vadd(out, scale(c, col))
    return out


def basis(vectors: Iterable[Vector]) -> tuple[Vector, ...]:
    """A reduced independent spanning list over F_4 (also works over F_2)."""
    rows: dict[int, Vector] = {}
    width: int | None = None
    for value in vectors:
        if width is None:
            width = len(value)
        elif len(value) != width:
            raise ValueError('span vectors have different dimensions')
        v = value
        for p in sorted(rows):
            if v[p]:
                v = vadd(v, scale(v[p], rows[p]))
        p = next((i for i, x in enumerate(v) if x), None)
        if p is not None:
            v = scale(INV[v[p]], v)
            # Reducing old rows is unnecessary for rank/span membership.
            rows[p] = v
    return tuple(rows[p] for p in sorted(rows))


def rank(vectors: Iterable[Vector]) -> int:
    return len(basis(vectors))


def inside(v: Vector, u: tuple[Vector, ...]) -> bool:
    return rank((*u, v)) == len(u)


def qrank(a: Matrix, u: tuple[Vector, ...]) -> int:
    return rank((*u, *a)) - len(u)


def projective_vectors(n: int, q: int = 4) -> list[Vector]:
    """One representative of each one-dimensional subspace."""
    if q not in (2, 4) or n <= 0:
        raise ValueError('expected q=2 or 4 and a positive dimension')
    return [v for v in product(range(q), repeat=n)
            if next((x for x in v if x), 0) == 1]


def additive_span(generators: list[Matrix]) -> list[Matrix]:
    """F_2 span, intentionally NOT necessarily F_4-linear."""
    if not generators:
        raise ValueError('a shape-defining generator is required')
    zero = tuple((0,) * len(generators[0][0]) for _ in generators[0])
    values = {zero}
    for g in generators:
        values |= {madd(x, g) for x in list(values)}
    return sorted(values)


def rank_drop_certificate(family: list[Matrix], q: int = 4,
                          protected: tuple[Vector, ...] = ()) -> dict[str, int]:
    """Execute and check the quantitative proof on a rank-deficient family."""
    n = len(family[0])
    u = basis(protected)
    u0 = len(u)
    vectors = projective_vectors(n, q)
    initial_r = max(qrank(a, u) for a in family)
    if initial_r >= n:
        raise ValueError('the contrapositive requires rank deficiency')
    drops = 0
    while True:
        ranks = [qrank(a, u) for a in family]
        r = max(ranks)
        a = family[ranks.index(r)]
        kernel = [v for v in vectors if inside(apply(a, v), u)]
        check(bool(kernel), 'rank deficient maximum has a nonzero kernel')
        obstruction = next(((v, c) for v in kernel for c in family
                            if not inside(apply(c, v), u)), None)
        if obstruction is None:
            v = kernel[0]
            orbit = basis(apply(c, v) for c in family)
            check(all(inside(w, u) for w in orbit), 'entire additive orbit lies in U')
            check(len(orbit) <= u0 + initial_r * (initial_r + 1),
                  'quantitative orbit bound')
            check(len(u) <= u0 + initial_r * (initial_r + 1),
                  'protected-space growth bound')
            return {'initial_rank': initial_r, 'drops': drops,
                    'small_orbit_rank': len(orbit), 'protected_rank': len(u)}
        _, c = obstruction
        new_u = basis((*u, *a, *c))
        new_r = max(qrank(b, new_u) for b in family)
        check(new_r < r, 'the maximum rank must strictly drop')
        check(len(new_u) - len(u) <= 2 * r, 'rank-drop space increment')
        u = new_u
        drops += 1
        check(drops <= initial_r, 'finite rank-drop termination')


def all_binary_subspaces(dimension: int) -> list[frozenset[int]]:
    """Enumerate all additive subspaces of F_2^dimension."""
    seen = {frozenset({0})}
    frontier = list(seen)
    while frontier:
        u = frontier.pop()
        for v in range(1, 1 << dimension):
            if v in u:
                continue
            nxt = frozenset(u | {x ^ v for x in u})
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return sorted(seen, key=lambda u: (len(u), sorted(u)))


def small_exhaustive() -> dict[str, int]:
    subspaces = all_binary_subspaces(4)
    check(len(subspaces) == 67, 'all 67 additive subspaces of M_2(F_2)')
    deficient = 0
    affine_cases = 0
    for subspace in subspaces:
        family = [((v & 1, (v >> 1) & 1), ((v >> 2) & 1, (v >> 3) & 1))
                  for v in subspace]
        if max(rank(a) for a in family) < 2:
            rank_drop_certificate(family, q=2)
            deficient += 1
        for value in range(16):
            a = ((value & 1, (value >> 1) & 1),
                 ((value >> 2) & 1, (value >> 3) & 1))
            # Check the affine-protection inference, not just the ranks.
            protected = basis(a)
            good = [t for t in family if qrank(t, protected) == 2]
            for t in good:
                check(rank(madd(a, t)) == 2, 'injection modulo offset implies affine injection')
            affine_cases += 1
    return {'binary_additive_families': len(subspaces),
            'rank_deficient_families': deficient, 'binary_affine_cases': affine_cases}


def compression_families() -> dict[str, object]:
    """Non-F_4-linear families with no common kernel and bounded rank."""
    m, n = 8, 3
    e = [tuple(int(i == j) for i in range(m)) for j in range(m)]
    zero = (0,) * m
    generators: list[Matrix] = [(w, zero, zero) for w in e]
    generators += [(zero, e[0], zero), (zero, zero, e[0])]
    family = additive_span(generators)
    check(len(family) == 1024, 'F_2-additive family cardinality')
    check(tuple(scale(2, c) for c in generators[0]) not in set(family),
          'family is genuinely not F_4-linear')
    check(max(rank(a) for a in family) == 2, 'compression space maximum rank two')
    check(not any(all(apply(a, v) == zero for a in family)
                  for v in projective_vectors(n)), 'there is no common kernel')
    reports = [rank_drop_certificate(family)]
    # Invertible changes in the source and target preserve the assertion.
    rng = random.Random(20261031)
    for _ in range(5):
        source = tuple(tuple(rng.randrange(4) for _ in range(n)) for _ in range(n))
        while rank(source) != n:
            source = tuple(tuple(rng.randrange(4) for _ in range(n)) for _ in range(n))
        # Upper triangular target transformation with unit diagonal.
        target = tuple(tuple(1 if i == j else (rng.randrange(4) if i < j else 0)
                             for i in range(m)) for j in range(m))
        transformed = [tuple(apply(target, apply(a, c)) for c in source) for a in family]
        reports.append(rank_drop_certificate(transformed))
    check(any(r['drops'] > 0 for r in reports), 'exercise a genuine rank-drop branch')
    return {'non_scalar_closed_families': len(reports),
            'members_per_family': len(family), 'rank_drop_certificates': reports}


def affine_large_orbits() -> dict[str, int]:
    """Finite versions with a quantitative escape bound strong enough to apply."""
    rng = random.Random(3102026)
    count = 0
    scalar_failure_count = 0
    for _ in range(24):
        m, n = 9, 2
        gens = [tuple(tuple(rng.randrange(4) for _ in range(m)) for _ in range(n))
                for _ in range(8)]
        family = additive_span(gens)
        offset = tuple(tuple(rng.randrange(4) for _ in range(m)) for _ in range(n))
        protected = (tuple(int(i == 0) for i in range(m)),)
        combined = basis((*protected, *offset))
        bound = len(combined) + n * (n - 1)
        orbit_ranks = [rank(apply(g, v) for g in gens) for v in projective_vectors(n)]
        check(min(orbit_ranks) > bound, 'finite escape exceeds the contrapositive bound')
        witness = next((t for t in family if qrank(t, combined) == n), None)
        check(witness is not None, 'additive source exists outside all protected images')
        assert witness is not None
        check(qrank(madd(offset, witness), basis(protected)) == n,
              'the selected affine source is injective modulo protection')
        count += 1
    identity = ((1, 0), (0, 1))
    zero = ((0, 0), (0, 0))
    for q in (2, 4):
        bad = [lam for lam in range(q)
               if rank(madd(identity, tuple(scale(lam, c) for c in identity))) < 2]
        check(bad == [1], 'scalar pencil has the predicted bad parameter')
        if q == 2:
            check(all(lam == 0 or lam in bad for lam in range(q)),
                  'over F_2 only zero is good')
            scalar_failure_count += 1
    check(rank(madd(identity, identity)) == 0 and rank(zero) == 0,
          'two injective maps can sum to zero')
    return {'protected_affine_escape_families': count,
            'finite_centre_nonzero_scalar_failures': scalar_failure_count}


# Ordered A_1(Z) normal form x^i p^j, with px-xp=1.
Poly = dict[tuple[int, int], int]


def padd(a: Poly, b: Poly, coefficient: int = 1) -> Poly:
    out = dict(a)
    for monomial, value in b.items():
        out[monomial] = out.get(monomial, 0) + coefficient * value
    return {m: c for m, c in out.items() if c}


def pmul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for (i, j), c in a.items():
        for (k, ell), d in b.items():
            for s in range(min(j, k) + 1):
                monomial = i + k - s, j + ell - s
                value = c * d * comb(j, s) * factorial(k) // factorial(k - s)
                out[monomial] = out.get(monomial, 0) + value
    return {m: c for m, c in out.items() if c}


def weyl_containment_boundary() -> dict[str, int]:
    one, x, p = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
    px, xp = pmul(p, x), pmul(x, p)
    check(padd(px, xp, -1) == one, 'Q=xR+pxR contains one')
    check(any(i == 0 and c for (i, j), c in one.items()), 'one is not in xR')
    h = x
    correction = pmul(pmul(h, p), x)
    check(all(i >= 1 for i, j in correction), 'noncentral replacement lies in xR')
    check(pmul(h, p) != pmul(p, h), 'replacement is noncentral')
    samples = 0
    for i, j in product(range(5), repeat=2):
        monomial = {(i, j): 1}
        check(all(k >= 1 for k, ell in pmul(x, monomial)), 'xR is a right ideal')
        check(all(k >= 1 for k, ell in pmul(correction, monomial)),
              'all sampled multiples of the new correction remain in xR')
        samples += 1
    # The semilocal principal quotient R/x^2R is S_0 direct_sum S_0.
    # Check annihilation and the exact two-component normal-form map.
    w0 = padd(one, xp, -1)
    check(all(i >= 2 for i, j in pmul(w0, x)), 'first split vector is killed by x modulo x^2R')
    check(all(i >= 2 for i, j in pmul(x, x)), 'second split vector is killed by x modulo x^2R')
    for degree in range(8):
        a = {(0, degree): 1}
        b = {(0, degree + 1): 2}
        g = padd(b, pmul(p, a))
        reconstructed = padd(pmul(w0, a), pmul(x, g))
        check(reconstructed == padd(a, pmul(x, b)), 'explicit semisimple-quotient reconstruction')
    wrong = padd(one, px, -1)
    check(any(i < 2 for i, j in pmul(wrong, x)), 'swapped Weyl factor fails the splitting test')
    # The finite proof uses arbitrary PBW supports, not just these samples:
    # x times a normal-form monomial always has positive x exponent.
    return {'weyl_right_multiple_samples': samples,
            'exact_noncentral_containment_counterexamples': 1,
            'semisimple_principal_quotient_reconstructions': 8}


def main() -> None:
    for a, b, c in product(range(4), repeat=3):
        check(MUL[a][MUL[b][c]] == MUL[MUL[a][b]][c], 'F_4 associativity')
        check(MUL[a][b ^ c] == MUL[a][b] ^ MUL[a][c], 'F_4 distributivity')
    report: dict[str, object] = {}
    report.update(small_exhaustive())
    report.update(compression_families())
    report.update(affine_large_orbits())
    report.update(weyl_containment_boundary())
    report['assertions'] = CHECKS
    report['status'] = 'PASS'
    report['scope'] = ('Exact finite controls only; not a proof of infinite-dimensional '
                       'escape, Gabriel localization, or unrestricted Stafford.')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
