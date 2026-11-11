"""Checks for lane W22-E, Section 5 (finite computations, not proofs).

In A_1 = <x, d> with d x - x d = 1 and L = A_1/xA_1 with basis [d^i]
([d^i] d = [d^(i+1)], [d^i] x = i [d^(i-1)]):
- the right action on L is compatible with the product of A_1 (spot checks);
- d (x d - 1) ... (x d - s) = x^s d^(s+1) for s <= 8;
- the factors d and x d - j (j >= 1) act nonzero on [1], so they lie outside xA_1;
- applying the factors one by one kills every [d^i] with i < s;
- [1] x d = 0 and [d] (1 - x d) = 0 (the W0 relation of Proposition 5.1(1));
- u x^s = s! c_s [1] for u = sum_(i <= s) c_i [d^i] (simplicity argument).
Run: python3 -I research/lane_W22_E_check.py
"""
from fractions import Fraction
from math import comb, factorial, perm
import random


def mul(a, b):
    """Product of normally ordered elements {(i, j): c} = sum c x^i d^j, d x = x d + 1."""
    out = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            for l in range(min(j1, i2) + 1):
                key = (i1 + i2 - l, j1 + j2 - l)
                out[key] = out.get(key, 0) + c1 * c2 * comb(j1, l) * perm(i2, l)
    return {k: v for k, v in out.items() if v != 0}


def act(v, a):
    """Right action of a in A_1 on v = {i: c} in L: v.(x^i d^j) = ((v.x)...x).d...d."""
    out = {}
    for (i, j), c in a.items():
        w = dict(v)
        for _ in range(i):
            w = {k - 1: k * cw for k, cw in w.items() if k >= 1}
        w = {k + j: cw for k, cw in w.items()}
        for k, cw in w.items():
            out[k] = out.get(k, 0) + c * cw
    return {k: c for k, c in out.items() if c != 0}


ONE, X, D = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}


def xd_minus(j):
    return {(1, 1): 1, (0, 0): -j} if j else {(1, 1): 1}


def rand_elt(rng, deg=3):
    return {(i, j): rng.randint(-3, 3) for i in range(deg) for j in range(deg)}


def main():
    rng = random.Random(22)
    n = 0
    assert mul(D, X) == {(1, 1): 1, (0, 0): 1}
    n += 1
    for _ in range(40):  # action is a right module structure
        p, q = rand_elt(rng), rand_elt(rng)
        v = {i: rng.randint(-3, 3) for i in range(4)}
        assert act(v, mul(p, q)) == act(act(v, p), q)
        n += 1
    for s in range(1, 9):  # product identity
        prod = D
        for j in range(1, s + 1):
            prod = mul(prod, xd_minus(j))
        assert prod == {(s, s + 1): 1}, (s, prod)
        n += 1
    assert act({0: 1}, D) == {1: 1}
    n += 1
    for j in range(1, 10):  # x d - j acts on [1] as -j
        assert act({0: 1}, xd_minus(j)) == {0: -j}
        n += 1
    for s in range(1, 8):  # factor by factor, every [d^i], i < s, is killed
        for i in range(s):
            w = act({i: 1}, D)
            for j in range(1, s + 1):
                w = act(w, xd_minus(j))
            assert w == {}, (s, i, w)
            n += 1
    assert act({0: 1}, mul(X, D)) == {}
    assert act({1: 1}, {(0, 0): 1, (1, 1): -1}) == {}
    n += 2
    for s in range(0, 7):  # u x^s = s! c_s [1]
        u = {i: Fraction(rng.randint(-5, 5)) for i in range(s)}
        u[s] = Fraction(rng.choice([-2, -1, 1, 3]))
        w = act(u, {(s, 0): 1})
        assert w == {0: factorial(s) * u[s]}, (s, w)
        n += 1
    print(f"lane W22-E checks passed: {n}")


if __name__ == "__main__":
    main()
