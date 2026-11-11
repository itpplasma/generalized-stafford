"""Checks for lane W22-A, Sections 6 and 7 (finite computations, not proofs).

6.1: in A_1(x, d) with d x - x d = 1, the identity d (1 - x d) = -x d^2, so the class
m_0 = 1 + xA satisfies m_0 d (1 - x d) = 0; and [d^j] x = j [d^(j-1)] in A/xA.
6.2: in the ring B' of W21-F Remark 3.6 (elements sum u^n c_n, c u = u c^p), for
Y = fO the element f^(p-1) is an explicit right combination of the generators
u - g^(p-1) of ann(g), g in Y; f^(p-1) is not in ann(g); and the generators lie
in the kernel of x -> theta, u -> 0 for every root theta of f.
7.2: in A_1, d (x d - 1) ... (x d - t) = x^t d^(t+1).
"""
from sympy import Poly, symbols, invert, gcdex

X = symbols("x")


# ---------- 6.1: Weyl algebra A_1, elements {(i, j): c} for x^i d^j ----------
def weyl_mul(a, b):
    """Product with d x = x d + 1: d^j x^k = sum_l C(j,l) k!/(k-l)! x^(k-l) d^(j-l)."""
    from math import comb, perm
    out = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            for l in range(min(j1, i2) + 1):
                key = (i1 + i2 - l, j1 + j2 - l)
                out[key] = out.get(key, 0) + c1 * c2 * comb(j1, l) * perm(i2, l)
    return {k: v for k, v in out.items() if v != 0}


def check_61():
    x, d, one = {(1, 0): 1}, {(0, 1): 1}, {(0, 0): 1}
    assert weyl_mul(d, x) == {(1, 1): 1, (0, 0): 1}  # convention d x - x d = 1
    lhs = weyl_mul(d, {(0, 0): 1, (1, 1): -1})  # d (1 - x d)
    assert lhs == {(1, 2): -1}, lhs  # = -x d^2, lies in xA
    for j in range(1, 8):  # [d^j] x = j [d^(j-1)] modulo xA
        prod = weyl_mul({(0, j): 1}, x)
        rest = {k: v for k, v in prod.items() if k[0] == 0}
        assert rest == {(0, j - 1): j}, (j, prod)
    del one
    print("6.1 ok: d(1 - x d) = -x d^2; [d^j] x = j [d^(j-1)] mod xA")


# ---------- 6.2: the ring B' over O = F_p[x] ----------
def act(g, elt, p):
    """g . (sum u^n c_n) = sum g^(p^n) c_n, for elt = {n: Poly}."""
    tot = Poly(0, X, modulus=p)
    for n, c in elt.items():
        tot += g ** (p ** n) * c
    return tot


def check_62(p, f):
    P = lambda e: Poly(e, X, modulus=p)
    f = P(f)
    gens = [f] + [f * P(X - b) for b in range(p)]
    # f^(p-1) = sum_b [(u - (f c_b)^(p-1)) - (u - f^(p-1))] e_b with
    # sum_b ((x-b)^(p-1) - 1) e_b = 1; compute e_b by iterated gcdex.
    polys = [P(X - b) ** (p - 1) - P(1) for b in range(p)]
    coeffs, g = [P(1)], polys[0]
    for q in polys[1:]:
        s, t, h = gcdex(g, q)
        coeffs = [c * s for c in coeffs] + [t]
        g = h
    assert g.degree() == 0 and g != P(0)
    inv = P(int(invert(int(g.LC()), p)))
    coeffs = [c * inv for c in coeffs]
    total = Poly(0, X, modulus=p)
    for b, e in enumerate(coeffs):
        # u-parts cancel; the O-part of the difference is f^(p-1) - (f c_b)^(p-1)
        diff = f ** (p - 1) - (f * P(X - b)) ** (p - 1)
        total += diff * e
    assert total == -(f ** (p - 1)), total
    # each u - g^(p-1) kills g; f^(p-1) does not kill g
    for g in gens:
        assert act(g, {1: P(1), 0: -(g ** (p - 1))}, p) == P(0)
        assert act(g, {0: f ** (p - 1)}, p) != P(0)
    # x -> theta, u -> 0 kills u - g^(p-1) for g in fO: g^(p-1) vanishes at theta
    for g in gens:
        assert (g ** (p - 1)).rem(f) == P(0) or f.degree() == 0
    print(f"6.2 ok: p={p}, f={f.as_expr()}: f^(p-1) in a_Y, not in ann(g)")


def check_72(tmax=6):
    """In A_1 with d x - x d = 1: d (x d - 1) ... (x d - t) = x^t d^(t+1) (Section 7)."""
    prod = {(0, 1): 1}
    for t in range(1, tmax + 1):
        prod = weyl_mul(prod, {(1, 1): 1, (0, 0): -t})
        assert prod == {(t, t + 1): 1}, (t, prod)
    print(f"7.2 ok: d (xd-1)...(xd-t) = x^t d^(t+1) for t <= {tmax}")


if __name__ == "__main__":
    check_61()
    check_72()
    for p in (3, 5, 7):
        for f in (X, X**2 + 1, X**3 + X + 1):
            check_62(p, f)
