#!/usr/bin/env python3
"""Exact finite controls for the sharp affine structural boundary note.

No sampling is used for M_2(F_2). Dual-number radical parts are seeded
samples; each successful lift is verified by an exact identity. These
checks do not prove the universal structural or semilocal theorems.
"""
from itertools import product
from random import Random
from typing import Sequence

Matrix = tuple[tuple[int, ...], ...]

def mat(flat: Sequence[int], rows: int, cols: int) -> Matrix:
    return tuple(tuple(flat[i * cols + j] for j in range(cols)) for i in range(rows))

def identity(n: int) -> Matrix:
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))

def add(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(x ^ y for x, y in zip(ar, br)) for ar, br in zip(a, b))

def scalar_mul(a: int, b: int) -> int:
    """F_2[epsilon]/(epsilon^2), encoded by a0 + 2*a1."""
    return ((a & 1) & (b & 1)) | ((((a & 1) & (b >> 1)) ^ ((a >> 1) & (b & 1))) << 1)

def mul(a: Matrix, b: Matrix) -> Matrix:
    assert len(a[0]) == len(b)
    out = []
    for ar in a:
        row = []
        for j in range(len(b[0])):
            s = 0
            for k, x in enumerate(ar):
                s ^= scalar_mul(x, b[k][j])
            row.append(s)
        out.append(tuple(row))
    return tuple(out)

def residue(a: Matrix) -> Matrix:
    return tuple(tuple(x & 1 for x in row) for row in a)

def columns(a: Matrix) -> list[tuple[int, ...]]:
    return [tuple(row[j] for row in a) for j in range(len(a[0]))]

def rank_vectors(vectors: Sequence[Sequence[int]], n: int) -> int:
    basis: dict[int, int] = {}
    for v in vectors:
        w = sum((int(x) & 1) << i for i, x in enumerate(v))
        while w:
            pivot = w.bit_length() - 1
            if pivot in basis:
                w ^= basis[pivot]
            else:
                basis[pivot] = w
                break
    return len(basis)

def rank(a: Matrix) -> int:
    return rank_vectors(columns(a), len(a))

def image_vector(a: Matrix, v: Sequence[int]) -> tuple[int, ...]:
    return tuple(sum(x * y for x, y in zip(row, v)) % 2 for row in a)

def joined(a: Matrix, b: Matrix) -> Matrix:
    return tuple(ar + br for ar, br in zip(a, b))

def predicted(d: Matrix, a: Matrix, b: Matrix) -> bool:
    n = len(d)
    ad = mul(a, d)
    bd = mul(b, d)
    ker = [v for v in product(range(2), repeat=n) if not any(image_vector(ad, v))]
    r = rank(d)
    g = rank_vectors(columns(d) + [image_vector(bd, v) for v in ker], n) - r
    return n - r <= rank(ad) + g

def right_inverse_dual(w: Matrix) -> Matrix:
    """Lift a residue right inverse using (I+epsilon E)^(-1)=I+epsilon E."""
    n, width = len(w), len(w[0])
    w0 = residue(w)
    solution_columns = []
    for j in range(n):
        target = tuple(int(i == j) for i in range(n))
        solution = next(v for v in product(range(2), repeat=width)
                        if image_vector(w0, v) == target)
        solution_columns.append(solution)
    r0 = tuple(tuple(solution_columns[j][i] for j in range(n)) for i in range(width))
    wr0 = mul(w, r0)
    assert residue(wr0) == identity(n)
    assert mul(wr0, wr0) == identity(n)
    result = mul(r0, wr0)
    assert mul(w, result) == identity(n)
    return result

def run() -> None:
    rng = Random(20261031)
    matrices = [mat(x, 2, 2) for x in product(range(2), repeat=4)]
    zero = ((0, 0), (0, 0))
    total = success = radical_lifts = offset_rescues = 0
    for d, a, b in product(matrices, repeat=3):
        total += 1
        witness = None
        for h in matrices:
            t = mul(add(b, mul(h, a)), d)
            if rank(joined(d, t)) == 2:
                witness = h
                break
        assert predicted(d, a, b) == (witness is not None), (d, a, b)
        zero_prediction = rank(d) + rank(mul(a, d)) >= 2
        if b == zero:
            assert predicted(d, a, b) == zero_prediction
        if witness is not None:
            success += 1
            if not zero_prediction:
                offset_rescues += 1
            def lift(m: Matrix) -> Matrix:
                return tuple(tuple(x | (rng.randrange(2) << 1) for x in row) for row in m)
            dl, al, bl = lift(d), lift(a), lift(b)
            tl = mul(add(bl, mul(witness, al)), dl)
            right = right_inverse_dual(joined(dl, tl))
            u, v = right[:2], right[2:]
            assert add(mul(dl, u), mul(tl, v)) == identity(2)
            radical_lifts += 1
    assert offset_rescues > 0

    # Full regular anchor diag(t,t,1) in M_3(F_2[t]) has this residue.
    # No H can overcome the residue rank obstruction, even with a=1.
    d0 = ((0, 0, 0), (0, 0, 0), (0, 0, 1))
    rank_obstructions = 0
    for flat in product(range(2), repeat=9):
        h = mat(flat, 3, 3)
        assert rank(joined(d0, mul(h, d0))) <= 2
        rank_obstructions += 1

    # Negative control: arbitrary nonzero singular anchors are not allowed.
    e11 = ((1, 0), (0, 0))
    e22 = ((0, 0), (0, 1))
    assert not predicted(e11, e22, zero)
    # Fixed offsets genuinely matter: rank-only zero-offset test is insufficient.
    assert offset_rescues > 0
    print(f'PASS: all {total} triples in M_2(F_2); {success} solvable.')
    print(f'PASS: {radical_lifts} exact certificates over M_2(F_2[epsilon]/epsilon^2).')
    print(f'PASS: {offset_rescues} fixed-offset rescues distinguish the sharper criterion.')
    print(f'PASS: all {rank_obstructions} residue corrections fail for diag(t,t,1).')
    print('Universal proofs and noncommutative division-ring cases are mathematical, not inferred from these tests.')

if __name__ == '__main__':
    run()
