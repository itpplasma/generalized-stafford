#!/usr/bin/env python3
"""Exact controls for finite-centre activation, not a universal proof.

Includes an actual ordered skew-Laurent example over GF(2^24), embedded
in the infinite simple ring over algebraic-closure(F_2).  The finite
coefficient subring is NOT asserted to be simple.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import argparse
import json
import random

def pmod(a: int, b: int) -> int:
    if not b:
        raise ZeroDivisionError
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def pgcd(a: int, b: int) -> int:
    while b:
        a, b = b, pmod(a, b)
    return a


def prime_divisors(n: int) -> list[int]:
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


@dataclass(frozen=True)
class GF2:
    m: int
    modulus: int

    def mul(self, a: int, b: int) -> int:
        out = 0
        while b:
            if b & 1:
                out ^= a
            b >>= 1
            a <<= 1
            if a >> self.m:
                a ^= self.modulus
        return out

    def pow(self, a: int, n: int) -> int:
        out = 1
        while n:
            if n & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            n >>= 1
        return out

    def inv(self, a: int) -> int:
        if not a:
            raise ZeroDivisionError
        u, v, g1, g2 = a, self.modulus, 1, 0
        while u != 1:
            j = u.bit_length() - v.bit_length()
            if j < 0:
                u, v, g1, g2 = v, u, g2, g1
                j = -j
            u ^= v << j
            g1 ^= g2 << j
        return pmod(g1, self.modulus)

    def frob(self, a: int, exponent: int) -> int:
        for _ in range(exponent % self.m):
            a = self.mul(a, a)
        return a

    def irreducible(self) -> bool:
        if self.modulus.bit_length() != self.m + 1 or not (self.modulus & 1):
            return False
        x = 2
        y = x
        checks = {self.m // p for p in prime_divisors(self.m)}
        for j in range(1, self.m + 1):
            y = self.mul(y, y)
            if j in checks and pgcd(y ^ x, self.modulus) != 1:
                return False
        return y == x


def find_field(m: int) -> GF2:
    if m == 1:
        return GF2(1, 0b11)
    rng = random.Random(71031 + m)
    for _ in range(10000):
        f = GF2(m, (1 << m) | rng.getrandbits(m) | 1)
        if f.irreducible():
            return f
    raise RuntimeError('No irreducible polynomial found within search limit')


def eliminate(A: list[list[int]], field: GF2, rhs: list[int] | None = None):
    rows, cols = len(A), len(A[0])
    a = [row[:] + ([] if rhs is None else [rhs[i]]) for i, row in enumerate(A)]
    pivots = []
    row = 0
    for col in range(cols):
        p = next((i for i in range(row, rows) if a[i][col]), None)
        if p is None:
            continue
        a[row], a[p] = a[p], a[row]
        inv = field.inv(a[row][col])
        a[row][col:] = [field.mul(x, inv) for x in a[row][col:]]
        for i in range(rows):
            if i != row and a[i][col]:
                c = a[i][col]
                for j in range(col, len(a[i])):
                    a[i][j] ^= field.mul(c, a[row][j])
        pivots.append(col)
        row += 1
        if row == rows:
            break
    if rhs is None:
        return len(pivots)
    for line in a:
        if not any(line[:cols]) and line[cols]:
            return None
    answer = [0] * cols
    for i, col in enumerate(pivots):
        answer[col] = a[i][cols]
    return answer



COUNTS: dict[str, int] = {}

def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    COUNTS[name] = COUNTS.get(name, 0) + 1


def binary_basis(vectors: list[int]) -> list[int]:
    pivots: dict[int, int] = {}
    selected = []
    for v in vectors:
        w = v
        while w:
            k = w.bit_length()-1
            if k in pivots:
                w ^= pivots[k]
            else:
                pivots[k] = w
                selected.append(v)
                break
    return selected


def binary_system(columns: list[int], rhs: int, n: int) -> list[int] | None:
    rows = [[(c >> i) & 1 for c in columns] for i in range(n)]
    return eliminate(rows, GF2(1, 3), [(rhs >> i) & 1 for i in range(n)])


def binary_preimage(columns: list[int], rhs: int, n: int) -> int:
    sol = binary_system(columns, rhs, n)
    if sol is None:
        raise ValueError('Requested finite-field preimage not in this field')
    return sum(c << j for j, c in enumerate(sol))


def subfield_basis(field: GF2, degree: int) -> list[int]:
    # Relative trace maps onto the subfield even when the extension degree
    # is divisible by the characteristic. It is not the trace of 1 alone.
    if field.m % degree:
        raise ValueError('Subfield degree must divide extension degree')
    vectors = []
    for j in range(field.m):
        a = 1 << j
        tr = 0
        for k in range(field.m // degree):
            tr ^= field.frob(a, degree*k)
        vectors.append(tr)
    basis = binary_basis(vectors)
    if len(basis) != degree:
        raise AssertionError('Relative trace rank')
    return basis


# Right-coefficient normal form t^i*c, with t*c=c^2*t.
Poly = dict[int, int]

def add(*ps: Poly) -> Poly:
    out: Poly = {}
    for p in ps:
        for j, c in p.items():
            out[j] = out.get(j, 0) ^ c
    return {j: c for j, c in out.items() if c}


def mul(a: Poly, b: Poly, field: GF2) -> Poly:
    out: Poly = {}
    for i, c in a.items():
        for j, e in b.items():
            coeff = field.mul(field.frob(c, -j), e)
            out[i+j] = out.get(i+j, 0) ^ coeff
    return {j: c for j, c in out.items() if c}


def act(a: int, p: Poly, field: GF2) -> int:
    out = 0
    for j, c in p.items():
        out ^= field.mul(field.frob(a, -j), c)
    return out


def vecact(v: list[int], p: Poly, field: GF2) -> list[int]:
    return [act(a, p, field) for a in v]


def principal_remainder(p: Poly, m: int) -> Poly:
    # Since d=t^m-1 has prime-field coefficients, grouping exponents mod m
    # is the right-module remainder for the right ideal dR.
    out: Poly = {}
    for j, c in p.items():
        out[j % m] = out.get(j % m, 0) ^ c
    return {j: c for j, c in out.items() if c}


def divide_by_t_power_minus_one(p: Poly, m: int) -> Poly:
    work = p.copy()
    quotient: Poly = {}
    while work and max(work) >= m:
        j = max(work)
        c = work.pop(j)
        quotient[j-m] = quotient.get(j-m, 0) ^ c
        work[j-m] = work.get(j-m, 0) ^ c
        if not work[j-m]:
            del work[j-m]
    if work:
        raise ValueError('Polynomial not in the requested principal right ideal')
    return {j: c for j, c in quotient.items() if c}


def skew_example() -> dict:
    field = find_field(24)
    check('irreducible_modulus', field.irreducible())
    m = 3
    eta = subfield_basis(field, m)
    vv = subfield_basis(field, 2)
    d = {m: 1, 0: 1}
    T = {2: 1, 0: 1}
    L = mul(T, d, field)
    columns_d = [act(1 << j, d, field) for j in range(field.m)]
    columns_L = [act(1 << j, L, field) for j in range(field.m)]
    w = binary_preimage(columns_L, 1, field.m)
    v = vv + [0]
    u = [vv[0], 0, w]
    check('anchor_kills_cyclic_vector', vecact(eta, d, field) == [0]*m)
    check('cyclic_anchor_vector', len(binary_basis(eta)) == m)
    check('old_source_killed_by_L', vecact(v, L, field) == [0]*m)
    check('auxiliary_source_L', vecact(u, L, field) == [0, 0, 1])
    M = [[field.frob(a, -j) for j in range(m)] for a in eta]
    check('Moore_invertible', eliminate(M, field) == m)

    def source(target: list[int]) -> Poly:
        before_d = [binary_preimage(columns_d, a, field.m) for a in target]
        coeff = eliminate(M, field, before_d)
        if coeff is None:
            raise AssertionError('Moore reconstruction failed')
        result = {j: c for j, c in enumerate(coeff) if c}
        check('ordered_source_reconstruction', vecact(eta, mul(result, d, field), field) == target)
        return result

    f, g, h = [source(target) for target in (v, u, eta)]
    check('Ore_relation_is_integral', principal_remainder(mul(mul(f, d, field), T, field), m) == {})
    check('old_relation_is_integral', principal_remainder(mul(mul(f, d, field), L, field), m) == {})
    gdL = mul(mul(g, d, field), L, field)
    check('ordered_auxiliary_reconstruction', vecact(eta, gdL, field) == [0, 0, 1])
    F2 = mul(mul(g, d, field), T, field)
    check('second_call_factor_order', mul(F2, d, field) == gdL)

    # Every F_2-projective direction is bad: f, g, f+g.
    pencil_ranks = []
    for A, B in ((1, 0), (0, 1), (1, 1)):
        candidate = add(f if A else {}, g if B else {})
        coordinates = vecact(eta, mul(candidate, d, field), field)
        rank = len(binary_basis(coordinates))
        check('all_projective_pencil_directions_bad', rank < m)
        pencil_ranks.append({'A': A, 'B': B, 'rank': rank})

    # Yet this SAME anchor has an actual scalar solution, V=1.
    one = {0: 1}
    U = divide_by_t_power_minus_one(add(one, mul(h, d, field)), m)
    check('good_scalar_certificate', add(mul(d, U, field), mul(h, d, field)) == one)
    check('good_offset_certificate', add(mul(d, U, field), mul(add(f, add(h, f)), d, field)) == one)
    check('good_source_outside_bad_plane', all(h != z for z in ({}, f, g, add(f, g))))
    check('negative_commuted_anchor', add(mul(d, U, field), mul(d, h, field)) != one)
    check('negative_corrupted_U', add(mul(d, add(U, one), field), mul(h, d, field)) != one)
    for a, b, c in product([one, {1: 1}, {0: vv[1]}, f, g], repeat=3):
        check('skew_associativity', mul(mul(a, b, field), c, field) == mul(a, mul(b, c, field), field))
    return {'coefficient_field_degree': field.m, 'modulus_hex': hex(field.modulus),
            'right_normal_form': 't^j times coefficient; t*c=c^2*t',
            'eta': eta, 'v': v, 'u': u, 'w': w,
            'd': d, 'T': T, 'L': L, 'f': f, 'g': g,
            'good_H': h, 'good_U': U, 'good_V': one,
            'pencil_ranks': pencil_ranks}


def scalar_controls() -> list[dict]:
    results = []
    for m in range(1, 5):
        field = find_field(m)
        q = 1 << m
        diag = [field.inv(c) for c in range(1, q)]
        bad = []
        for lam in range(q):
            rank = sum((1 ^ field.mul(lam, c)) != 0 for c in diag)
            check('sharp_scalar_count', (rank < q-1) == (lam != 0))
            if rank < q-1:
                bad.append(lam)
        augmented = diag + [0]
        matrix = [[augmented[i] if i == j else 0 for j in range(q)] for i in range(q)]
        check('infinity_added_failure', eliminate(matrix, field) == q-1)
        results.append({'q': q, 'head_multiplicity': q-1, 'bad_nonzero_scalars': len(bad)})
    for p in (3, 5, 7, 11):
        diag = [-pow(c, -1, p) % p for c in range(1, p)]
        for lam in range(p):
            rank = sum((1 + lam*c) % p != 0 for c in diag)
            check('sharp_scalar_count', (rank < p-1) == (lam != 0))
        results.append({'q': p, 'head_multiplicity': p-1, 'bad_nonzero_scalars': p-1})
    rng = random.Random(20261031)
    for m in (1, 2, 3):
        field = find_field(m)
        q = 1 << m
        for n in (1, 2, 3, 4):
            for _ in range(40):
                A = [[rng.randrange(q) for j in range(n)] for i in range(n)]
                bad = 0
                for lam in range(q):
                    pencil = [[(int(i == j) ^ field.mul(lam, A[i][j]))
                               for j in range(n)] for i in range(n)]
                    bad += eliminate(pencil, field) < n
                check('pencil_bound_random_controls', bad <= n)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=None,
                        help='Optionally write the certificate and results to this directory.')
    args = parser.parse_args()
    certificate = skew_example()
    scalar = scalar_controls()
    recorded = Path(__file__).with_name('finite_centre_activation_certificate.json')
    # JSON normalizes the integer exponent keys to strings.
    normalized = json.loads(json.dumps(certificate))
    check('committed_certificate_replay',
          normalized == json.loads(recorded.read_text()))
    result = {'status': 'passed', 'assertions': sum(COUNTS.values()),
              'checks': COUNTS, 'finite_scalar_families': scalar,
              'scope': 'Finite exact identities only. Infinite-ring simplicity and all-q statements use the written proof.'}
    if args.output_dir is not None:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        (args.output_dir / 'activation-certificate.json').write_text(
            json.dumps(certificate, indent=2)+'\n')
        (args.output_dir / 'check-results.json').write_text(
            json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
