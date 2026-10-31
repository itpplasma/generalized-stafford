#!/usr/bin/env python3
"""Exact finite regressions for multiaffine crossed-product compression.

The universal theorems are proved in the companion note, not by these tests.
Finite-field parts use the standard library. The symbolic certificate uses
SymPy over GF(2)(X,Y), with no floating point or randomized identity tests.
"""
from __future__ import annotations

from itertools import product
from random import Random
import json


class FiniteField:
    """Small GF(p^m), with polynomial-basis integer encoding."""
    def __init__(self, p: int, m: int):
        if p not in (2, 3, 5) or m < 1:
            raise ValueError('These regressions use p in {2,3,5} and m>=1.')
        self.p, self.m, self.q = p, m, p**m
        self.modulus = self._find_irreducible()
        self.add_table = [[self._add(a, b) for b in range(self.q)] for a in range(self.q)]
        self.mul_table = [[self._mul(a, b) for b in range(self.q)] for a in range(self.q)]
        self.neg_table = [self._encode([(-c) % p for c in self._digits(a)]) for a in range(self.q)]
        self.inv_table = [0] + [self.pow(a, self.q - 2) for a in range(1, self.q)]
        assert all(self.mul(a, self.inv_table[a]) == 1 for a in range(1, self.q))

    def _digits(self, n: int) -> list[int]:
        out = []
        for _ in range(self.m):
            out.append(n % self.p)
            n //= self.p
        return out

    def _encode(self, coefficients: list[int]) -> int:
        return sum((a % self.p) * self.p**i for i, a in enumerate(coefficients))

    def _remainder(self, f: list[int], g: list[int]) -> list[int]:
        f = [c % self.p for c in f]
        for i in range(len(f) - 1, len(g) - 2, -1):
            c = f[i]
            for j in range(len(g)):
                f[i - len(g) + 1 + j] = (f[i - len(g) + 1 + j] - c*g[j]) % self.p
        return f[:len(g)-1]

    def _find_irreducible(self) -> list[int]:
        if self.m == 1:
            return [0, 1]
        for coeffs in product(range(self.p), repeat=self.m):
            if not coeffs[0]:
                continue
            f = list(coeffs) + [1]
            if all(any(self._remainder(f, list(g) + [1]))
                   for degree in range(1, self.m//2 + 1)
                   for g in product(range(self.p), repeat=degree)):
                return f
        raise RuntimeError('Irreducible polynomial search failed.')

    def _add(self, a: int, b: int) -> int:
        return self._encode([x+y for x, y in zip(self._digits(a), self._digits(b))])

    def _mul(self, a: int, b: int) -> int:
        aa, bb = self._digits(a), self._digits(b)
        out = [0] * (2*self.m-1)
        for i, x in enumerate(aa):
            for j, y in enumerate(bb):
                out[i+j] = (out[i+j]+x*y) % self.p
        return self._encode(self._remainder(out, self.modulus))

    def add(self, a: int, b: int) -> int:
        return self.add_table[a][b]

    def sub(self, a: int, b: int) -> int:
        return self.add(a, self.neg_table[b])

    def mul(self, a: int, b: int) -> int:
        return self.mul_table[a][b]

    def pow(self, a: int, n: int) -> int:
        ans = 1
        while n:
            if n & 1:
                ans = self.mul(ans, a)
            a = self.mul(a, a)
            n >>= 1
        return ans

    def rank(self, matrix: list[list[int]]) -> int:
        if not matrix:
            return 0
        a = [row[:] for row in matrix]
        row = 0
        for col in range(len(a[0])):
            pivot = next((j for j in range(row, len(a)) if a[j][col]), None)
            if pivot is None:
                continue
            a[row], a[pivot] = a[pivot], a[row]
            inv = self.inv_table[a[row][col]]
            a[row] = [self.mul(x, inv) for x in a[row]]
            for j in range(row+1, len(a)):
                c = a[j][col]
                if c:
                    a[j] = [self.sub(x, self.mul(c, y)) for x, y in zip(a[j], a[row])]
            row += 1
            if row == len(a):
                break
        return row


def evaluation_matrix(field: FiniteField, max_degree: int, automorphisms: list[int]) -> list[list[int]]:
    exponents = list(product(range(max_degree + 1), repeat=len(automorphisms)))
    out = []
    for h in range(field.q):
        orbit = [field.pow(h, field.p**i) for i in automorphisms]
        row = []
        for powers in exponents:
            value = 1
            for x, n in zip(orbit, powers):
                value = field.mul(value, field.pow(x, n))
            row.append(value)
        out.append(row)
    return out


def contains_coordinate(field: FiniteField, matrix: list[list[int]]) -> bool:
    rank = field.rank(matrix)
    return any(field.rank([row + [int(i == j)] for i, row in enumerate(matrix)]) == rank
               for j in range(len(matrix)))


def specialized(field: FiniteField, a, c, e, h):
    return [aa + [field.add(cc, field.mul(field.pow(h, field.p**i), ee))
                  for cc, ee in zip(ci, ei)]
            for i, (aa, ci, ei) in enumerate(zip(a, c, e))]


def finite_checks() -> dict:
    configs = [(2, m) for m in range(1, 7)] + [(3, m) for m in range(1, 4)] + [(5, m) for m in range(1, 3)]
    reports = []
    fields = {}
    for p, m in configs:
        f = fields[p, m] = FiniteField(p, m)
        squarefree = f.rank(evaluation_matrix(f, 1, list(range(m))))
        restricted = f.rank(evaluation_matrix(f, p-1, list(range(m))))
        assert squarefree == 2**m
        assert restricted == p**m
        reports.append({'p': p, 'm': m, 'modulus': f.modulus,
                        'multiaffine_rank': squarefree, 'restricted_degree_rank': restricted})

    f = fields[2, 2]
    assert f.rank(evaluation_matrix(f, 1, [0, 0])) < 4
    # z_1-z_0^2 is a NONZERO formal polynomial, but zero at (h,h^2).
    formal_frobenius_polynomial = {(0, 1): 1, (2, 0): 1}
    assert formal_frobenius_polynomial
    for h in range(f.q):
        orbit = (h, f.pow(h, 2))
        value = 0
        for powers, coefficient in formal_frobenius_polynomial.items():
            term = coefficient
            for coordinate, degree in zip(orbit, powers):
                term = f.mul(term, f.pow(coordinate, degree))
            value = f.add(value, term)
        assert value == 0

    vectors = [(a, b) for a in range(f.q) for b in range(f.q)]
    exhaustive = 0
    central_only_failures = 0
    for av in vectors[1:]:
        for ev in vectors[1:]:
            for cv in vectors:
                a, c, e = [[x] for x in av], [[x] for x in cv], [[x] for x in ev]
                good = [contains_coordinate(f, specialized(f, a, c, e, h)) for h in range(f.q)]
                assert any(good), (av, ev, cv)
                central_only_failures += not any(good[:2])
                exhaustive += 1

    # Faithfulness is needed: repeated identity automorphisms do not work.
    assert all(not contains_coordinate(f, [[1, h], [1, h]]) for h in range(f.q))

    f = fields[2, 3]
    rng = Random(20261031)
    randomized = 0
    while randomized < 1000:
        ra = 1 + (randomized % 2)
        re = 3-ra
        a = [[rng.randrange(f.q) for _ in range(ra)] for _ in range(3)]
        e = [[rng.randrange(f.q) for _ in range(re)] for _ in range(3)]
        c = [[rng.randrange(f.q) for _ in range(re)] for _ in range(3)]
        if f.rank(a) != ra or f.rank(e) != re:
            continue
        # Since e has independent columns, c is the restriction of some M0*e.
        assert any(contains_coordinate(f, specialized(f, a, c, e, h)) for h in range(f.q))
        randomized += 1
    return {'evaluation_rank_checks': reports,
            'exhaustive_GF4_affine_matrix_cases': exhaustive,
            'GF4_cases_where_prime_field_parameters_all_fail': central_only_failures,
            'seeded_GF8_affine_matrix_cases': randomized,
            'negative_controls': ['repeated automorphism', 'degree-p Frobenius relation',
                                  'scalar diagonal with repeated identity action']}


def symbolic_certificate() -> dict:
    import sympy as s
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.domains import GF
    x, y = s.symbols('X Y')
    frame = [(0, 0), (0, 1), (1, 0)]
    support = [(0, 0), (1, 0), (0, 1)]
    target = sorted({(i+a, j+b) for i, j in frame for a, b in support})
    d = s.Matrix([[int((i-a, j-b) in support) for a, b in frame] for i, j in target])
    # K=perfection of F2(X,Y); u acts by full Frobenius, v by Frobenius on X only.
    # d=1+u+v, H=X^4+Y^4. Coefficients are on the RIGHT of group units.
    orbit = [x**(2**(2-i-j)) + y**(2**(2-i)) for i, j in target]
    matrix = d.row_join(s.diag(*orbit)*d)
    field = GF(2).frac_field(x, y)
    a = DomainMatrix.from_Matrix(matrix).convert_to(field)
    determinant = a.det()
    assert determinant != field.zero
    factored_determinant = x*(x+1)*y*(y+1)*(
        x**4+x**2+y**4*(x**2+x+1)+y**2*(x**4+x+1)+y*(x**4+x**2))
    assert determinant == field.from_sympy(factored_determinant)
    rhs = DomainMatrix.from_Matrix(s.eye(6)[:, 0]).convert_to(field)
    solution = a.inv().matmul(rhs)
    assert a.matmul(solution) == rhs
    polynomial_solution = solution.scalarmul(determinant)
    assert all(entry.denom == field.field.ring.one
               for row in polynomial_solution.to_list() for entry in row)
    assert a.matmul(polynomial_solution) == rhs.scalarmul(determinant)
    # Swapping the automorphism coordinates invalidates this specific witness.
    wrong_orbit = orbit[:]
    wrong_orbit[1], wrong_orbit[3] = wrong_orbit[3], wrong_orbit[1]
    wrong = DomainMatrix.from_Matrix(d.row_join(s.diag(*wrong_orbit)*d)).convert_to(field)
    assert wrong.matmul(solution) != rhs
    # Erroneously treating H as central also fails the exact witness.
    central = DomainMatrix.from_Matrix(d.row_join((x**4+y**4)*d)).convert_to(field)
    assert central.matmul(solution) != rhs
    return {'ring': 'perfection(F2(X,Y)) crossed with Z^2',
            'anchor': '1+u+v', 'a': '1', 'B': '0', 'H': 'X^4+Y^4',
            'right_source_frame': frame, 'right_target_frame': target,
            'matrix_shape': [6, 6], 'determinant': str(determinant.as_expr()),
            'rank': a.rank(), 'adjugate_polynomial_identity': 'passed',
            'negative_controls': ['wrong automorphism coordinate', 'treating H as central'],
            'witness_definition': '(U-coefficients,V-coefficients)=M^{-1} e_1'}


def main() -> None:
    report = {'status': 'passed', 'finite_fields': finite_checks(),
              'symbolic': symbolic_certificate(),
              'scope': 'Exact finite regressions and one rational-function certificate; not a universal proof.'}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
