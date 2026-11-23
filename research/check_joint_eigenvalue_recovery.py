#!/usr/bin/env python3
"""Exact controls for the joint-eigenvalue parameter bound; no universality claim."""
from itertools import product
import sys


def mul(a, b, size):
    if size == 2:
        return a & b
    assert size == 4
    # F_4 = F_2[t]/(t^2+t+1), represented in the basis 1,t.
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7
    return out


def inv(a, size):
    assert a
    return next(b for b in range(1, size) if mul(a, b, size) == 1)


def rank(mat, size):
    a = [list(row) for row in mat]
    n = len(a)
    m = len(a[0]) if n else 0
    p = 0
    for j in range(m):
        pivot = next((i for i in range(p, n) if a[i][j]), None)
        if pivot is None:
            continue
        a[p], a[pivot] = a[pivot], a[p]
        scale = inv(a[p][j], size)
        a[p] = [mul(scale, x, size) for x in a[p]]
        for i in range(n):
            if i != p and a[i][j]:
                scale = a[i][j]
                a[i] = [x ^ mul(scale, y, size) for x, y in zip(a[i], a[p])]
        p += 1
        if p == n:
            break
    return p


def bad_parameters(a, t, r, d, size):
    result = []
    for lam in product(range(2), repeat=r):
        mat = []
        for row_a, row_t in zip(a, t):
            row = row_t[:]
            for j, value in enumerate(lam):
                if value:
                    row = [x ^ row_a[j*d+i] for i, x in enumerate(row)]
            mat.append(row)
        if rank(mat, size) < d:
            result.append(lam)
    return result


def run_case(a, r, d, size):
    n = len(a)
    e = r*d-rank(a, size)
    bound = d * 2**min(e, r)
    count = 0
    maximum = 0
    for entries in product(range(size), repeat=n*d):
        t = [list(entries[i*d:(i+1)*d]) for i in range(n)]
        bad = len(bad_parameters(a, t, r, d, size))
        assert bad <= bound, (a, t, bad, bound)
        maximum = max(maximum, bad)
        count += 1
    print(f"PASS D=F{size}, r={r}, d={d}, e={e}: "
          f"{count} affine maps; max bad={maximum}; bound={bound}")
    return count


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def explicit_examples():
    # Sharpness of the new bound: D=F4,k=F2,d=r=2, two bad tuples.
    t = [[0,0], [0,1], [0,0], [0,1]]
    bad = bad_parameters(identity(4), t, 2, 2, 4)
    assert bad == [(0,0), (1,1)]
    print("PASS sharpness control: 2/4 bad; new bound=1/2")
    # Strict improvement over even the empty-fibre-screened old bound.
    # R=M5(F4), S=F4^5, M=S^3, b=E55, y=(0,0,e5).
    zero = [0] * 5
    basis = identity(5)
    u1 = [basis[0], basis[1], zero]
    u2 = [basis[2], basis[3], zero]
    y = [zero, zero, basis[4]]
    assert all(row[4] == 0 for u in (u1, u2) for row in u)
    assert [zero, zero, [0,0,0,0,y[2][4]]] == y  # yb=y != 0
    assert rank(u1, 4) == rank(u2, 4) == 2 and rank(y, 4) == 1
    assert rank([u1[i]+u2[i]+y[i] for i in range(3)], 4) == 3
    assert rank(u1[:2]+u2[:2], 4) == 4  # Q=0 after quotienting C
    full_bad = []
    for lam in product(range(2), repeat=2):
        z = [[y[i][j] ^ (u1[i][j] if lam[0] else 0)
              ^ (u2[i][j] if lam[1] else 0) for j in range(5)]
             for i in range(3)]
        if rank(z, 4) < 3:
            full_bad.append(lam)
    assert full_bad == [(0,0)]
    projective_representatives = [(1, a) for a in range(4)] + [(0,1)]
    for a, b in projective_representatives:
        images = [[a,b,0,0,0], [0,0,a,b,0]]
        assert rank(images, 4) == 2  # rho=2; F2-rank also 2
        bad_fiber = [lam for lam in product(range(2), repeat=2)
                     if not any((images[0][j] if lam[0] else 0)
                                ^ (images[1][j] if lam[1] else 0)
                                for j in range(5))]
        assert bad_fiber == [(0,0)]
    print("PASS strict improvement: 1/4 bad; new bound=1/2; "
          "five nonempty old fibres each 1/4, refined sum=5/4")
    # Independent odd-characteristic signed-fiber control, d=1,r=2,e=0.
    signed_bad = [lam for lam in product(range(3), repeat=2)
                  if (1+lam[0]) % 3 == 0 and (2+lam[1]) % 3 == 0]
    assert signed_bad == [(2,1)]
    print("PASS signed F3 control: bad parameter (-1,-2)=(2,1), fraction 1/9")


def main():
    if sys.argv[1:] == ["--examples-only"]:
        explicit_examples()
        return
    assert not sys.argv[1:], "only --examples-only is supported"
    count = run_case(identity(4), r=2, d=2, size=4)
    # One-dimensional kernel linking separate coordinate blocks, not a
    # whole discarded W-coordinate: kernel spanned by (1,0,0,1,0,0).
    a = [[1,0,0,1,0,0], [0,1,0,0,0,0], [0,0,1,0,0,0],
         [0,0,0,0,1,0], [0,0,0,0,0,1]]
    count += run_case(a, r=3, d=2, size=2)
    # Two-dimensional kernel needs two source coordinate blocks to detect.
    a = [[1,0,0,1,0,0,0,0], [0,1,0,0,0,0,0,0],
         [0,0,1,0,0,0,0,0], [0,0,0,0,1,0,0,1],
         [0,0,0,0,0,1,0,0], [0,0,0,0,0,0,1,0]]
    count += run_case(a, r=4, d=2, size=2)
    explicit_examples()
    print(f"PASS total affine maps exhaustively checked: {count}")


if __name__ == "__main__":
    main()
