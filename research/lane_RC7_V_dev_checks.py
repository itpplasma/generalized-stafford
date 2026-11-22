#!/usr/bin/env python3
"""Exact symbolic checks for lane RC7-V (R[y]-deviation theorems and controls).

Verifies:
1. Noncommutative identities in the Nagata ring T = C[b;eta][x;eps]
   (right multiplication order, [b,c]=eta(c), [x,c]=eps(c), [x,b]=0):
   - Normal-form conversion and right action of x on T/xT = C[b;eta]
     in both b^j c and c b^j representations;
   - Commutator b*w - w*b = sum b^j eta(d_j) for w = sum b^j d_j;
   - Endomorphism condition a*x in xT iff eps(a) = 0;
   - Stability of J*C[b;eta] under right x and left a in D_0.
2. Exact operator identities in R = Q(t)[d; d/dt]:
   - ad_t^n(sum_{i=0}^n d^i c_i) = (-1)^n n! c_n.
3. Partial-fraction clearing identity used in Theorem 4.1 (base case d = -1).
"""

import sympy as sp


# ---------------------------------------------------------------------------
# 1. Exact noncommutative arithmetic in T = Q(z_1,...,z_6)[b;eta][x;eps]
# Representation: dict {(i, j): expr} representing sum x^i b^j expr
# (with coefficients on the RIGHT, matching T/xT = C[b;eta] via i = 0).
# ---------------------------------------------------------------------------

Z = sp.symbols("z1 z2 z3 z4 z5 z6 z7 z8")
z1, z2, z3, z4, z5, z6, z7, z8 = Z


def eps(expr):
    return sp.diff(expr, z1)


def eta(expr):
    expr = sp.sympify(expr)
    assert sp.diff(expr, Z[-1]) == 0, "Hit truncation boundary in eta!"
    res = sp.Integer(0)
    # eta(z1) = 0, eta(z_k) = 1 + z_{k+1} for k >= 2
    for k in range(1, len(Z) - 1):
        res += sp.diff(expr, Z[k]) * (1 + Z[k + 1])
    return sp.cancel(res)


def clean(poly):
    out = {}
    for k, v in poly.items():
        v = sp.cancel(v)
        if v != 0:
            out[k] = v
    return out


def add(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, sp.Integer(0)) + v
    return clean(out)


def sub(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, sp.Integer(0)) - v
    return clean(out)


def mul_monomial_on_right(i, j, c, op):
    """Multiply (x^i b^j c) on the right by a generator op in {'x', 'b'} or a coeff."""
    if op == "x":
        # c * x = x * c - eps(c), and [x, b] = 0
        return clean({(i + 1, j): c, (i, j): -eps(c)})
    if op == "b":
        # c * b = b * c - eta(c)
        return clean({(i, j + 1): c, (i, j): -eta(c)})
    # op is a coefficient in C
    return clean({(i, j): c * op})


def mul(A, B):
    """Exact product A * B in normal form sum x^i b^j c_{ij}."""
    res = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            # Start with x^{i1} b^{j1} c1, then multiply on right by x^{i2}, b^{j2}, c2
            cur = {(i1, j1): c1}
            for _ in range(i2):
                nxt = {}
                for (ii, jj), cc in cur.items():
                    nxt = add(nxt, mul_monomial_on_right(ii, jj, cc, "x"))
                cur = nxt
            for _ in range(j2):
                nxt = {}
                for (ii, jj), cc in cur.items():
                    nxt = add(nxt, mul_monomial_on_right(ii, jj, cc, "b"))
                cur = nxt
            nxt = {}
            for (ii, jj), cc in cur.items():
                nxt = add(nxt, mul_monomial_on_right(ii, jj, cc, c2))
            res = add(res, nxt)
    return clean(res)


def mod_xT(A):
    """Reduce modulo xT: drop all terms with i >= 1."""
    return clean({(0, j): c for (i, j), c in A.items() if i == 0})


def test_nagata_identities():
    X = {(1, 0): sp.Integer(1)}
    B = {(0, 1): sp.Integer(1)}

    # Check fundamental commutation relations
    assert sub(mul(X, B), mul(B, X)) == {}, "[x, b] must be 0"
    for f in [z1, z2, z3, z1**2 * z2 + z3 / (1 + z4)]:
        F = {(0, 0): f}
        assert sub(mul(X, F), mul(F, X)) == clean({(0, 0): eps(f)}), "[x, c] = eps(c)"
        assert sub(mul(B, F), mul(F, B)) == clean({(0, 0): eta(f)}), "[b, c] = eta(c)"

    # Check right action of x on sum b^j c_j modulo xT equals -sum b^j eps(c_j)
    c0 = z1**3 * z2 + z3
    c1 = z1 * z2**2 / (1 + z4)
    c2 = z1**2 + z2 * z3
    u = {(0, 0): c0, (0, 1): c1, (0, 2): c2}
    ux_mod = mod_xT(mul(u, X))
    expected_ux = clean({(0, 0): -eps(c0), (0, 1): -eps(c1), (0, 2): -eps(c2)})
    assert sub(ux_mod, expected_ux) == {}, f"Right x action mismatch: {ux_mod} vs {expected_ux}"

    # Check left-coeff representation: (c * b^j) * x == -eps(c) * b^j mod xT
    for j in range(3):
        c = z1**2 * z2 + z3 / (1 + z4)
        cbj = mul({(0, 0): c}, {(0, j): sp.Integer(1)})
        lhs = mod_xT(mul(cbj, X))
        rhs = mod_xT(mul({(0, 0): -eps(c)}, {(0, j): sp.Integer(1)}))
        assert sub(lhs, rhs) == {}, f"(c b^{j}) x mod xT mismatch"

    # Check commutator b*w - w*b = sum b^j eta(d_j) for w = sum b^j d_j
    d0 = z2**2 + z3 / (1 + z4)
    d1 = z2 * z4
    d2 = z3**2 + z2
    w = {(0, 0): d0, (0, 1): d1, (0, 2): d2}
    comm = sub(mul(B, w), mul(w, B))
    expected_comm = clean({(0, 0): eta(d0), (0, 1): eta(d1), (0, 2): eta(d2)})
    assert sub(comm, expected_comm) == {}, f"b*w - w*b mismatch: {comm} vs {expected_comm}"

    # Check monic w0 = b^2 + b*d1 + d0 has deg_b(b*w0 - w0*b) < 2
    w0 = {(0, 0): d0, (0, 1): d1, (0, 2): sp.Integer(1)}
    comm0 = sub(mul(B, w0), mul(w0, B))
    assert all(j < 2 for (_, j) in comm0.keys()), "Monic commutator must drop b-degree"
    assert sub(comm0, clean({(0, 0): eta(d0), (0, 1): eta(d1)})) == {}

    # Check endomorphism condition: a*x in xT iff eps(a) = 0
    a_good = {(0, 0): z2 + z3 / (1 + z4), (0, 1): z2 * z3, (0, 2): sp.Integer(1)}
    assert mod_xT(mul(a_good, X)) == {}, "a in D_0[b;eta] must satisfy a*x in xT"
    a_bad = {(0, 0): z1 * z2, (0, 1): z2}
    assert sub(mod_xT(mul(a_bad, X)), {(0, 0): -z2}) == {}, "a with z1 must fail a*x in xT"

    # Check stability of J*C[b;eta] under right x and left a in D_0
    # Take u_J in J = (z3, z4) subset D_0, arbitrary r in C[b;eta]
    u_J = {(0, 0): z3}
    r = mul({(0, 0): z1**2 * z2 + z1 / (1 + z5)}, {(0, 2): sp.Integer(1)})
    r = add(r, mul({(0, 0): z1 + z2}, {(0, 1): sp.Integer(1)}))
    ur = mul(u_J, r)
    # Right x on (u_J * r) mod xT must equal u_J * (r * x mod xT)
    lhs = mod_xT(mul(ur, X))
    rhs = mul(u_J, mod_xT(mul(r, X)))
    assert sub(lhs, rhs) == {}, "J*C[b;eta] right-x stability identity failed"
    # Left multiplication by z2 commutes with u_J
    z2_el = {(0, 0): z2}
    assert sub(mul(z2_el, ur), mul(u_J, mul(z2_el, r))) == {}, "Left z2 stability failed"

    print("1. Nagata ring T noncommutative checks: PASS")


# ---------------------------------------------------------------------------
# 2. Exact operator identities in R = Q(t)[d; d/dt], [d, t] = 1
# Representation: dict {i: expr(t)} for sum d^i c_i(t) (coeffs on right)
# ---------------------------------------------------------------------------

t = sp.Symbol("t")


def r_mul_d(poly):
    # (d^i c) * d = d^{i+1} c - d^i c'  since [d, c] = c' => c*d = d*c - c'
    out = {}
    for i, c in poly.items():
        out[i + 1] = out.get(i + 1, sp.Integer(0)) + c
        out[i] = out.get(i, sp.Integer(0)) - sp.diff(c, t)
    return {k: sp.simplify(v) for k, v in out.items() if sp.simplify(v) != 0}


def r_mul_left_t(poly):
    # t * (d^i c): use t*d = d*t - 1, so t*d^i = d^i * t - i * d^{i-1}
    out = {}
    for i, c in poly.items():
        out[i] = out.get(i, sp.Integer(0)) + t * c
        if i >= 1:
            out[i - 1] = out.get(i - 1, sp.Integer(0)) - i * c
    return {k: sp.simplify(v) for k, v in out.items() if sp.simplify(v) != 0}


def r_mul_right_t(poly):
    out = {i: sp.simplify(c * t) for i, c in poly.items()}
    return {k: v for k, v in out.items() if v != 0}


def ad_t(poly):
    lt = r_mul_left_t(poly)
    rt = r_mul_right_t(poly)
    keys = set(lt.keys()) | set(rt.keys())
    out = {}
    for k in keys:
        val = sp.simplify(lt.get(k, 0) - rt.get(k, 0))
        if val != 0:
            out[k] = val
    return out


def test_qt_diff_ring():
    # Verify [t, d^n] = -n d^{n-1}
    for n in range(1, 6):
        dn = {n: sp.Integer(1)}
        assert ad_t(dn) == {n - 1: sp.Integer(-n)}, f"[t, d^{n}] mismatch"

    # Verify ad_t^n(sum_{i=0}^n d^i c_i) = (-1)^n n! c_n for rational functions
    c0 = 1 / (t**2 + 1)
    c1 = (t + 3) / (t - 2)
    c2 = t**3 / (t**2 + 5)
    c3 = (2 * t - 1) / (t**4 + 7)
    u = {0: c0, 1: c1, 2: c2, 3: c3}
    cur = u
    for _ in range(3):
        cur = ad_t(cur)
    assert cur == {0: sp.simplify((-1) ** 3 * sp.factorial(3) * c3)}, "ad_t^3 extraction mismatch"

    print("2. Q(t)[d; d/dt] operator extraction checks: PASS")


# ---------------------------------------------------------------------------
# 3. Partial-fraction clearing identity for Theorem 4.1 (base case d = -1)
# ---------------------------------------------------------------------------

def test_partial_fraction_identity():
    y = sp.Symbol("y")
    c = sp.symbols("c1 c2 c3 c4")
    a = sp.symbols("a1 a2 a3 a4")
    Q = sp.prod(y - cj for cj in c)
    P = sp.expand(sum(aj * sp.prod(y - cl for l, cl in enumerate(c) if l != j) for j, aj in enumerate(a)))
    # Check Q * sum(a_j / (y - c_j)) == P
    lhs = sp.simplify(Q * sum(aj / (y - cj) for aj, cj in zip(a, c)))
    assert sp.simplify(lhs - P) == 0, "Partial fraction clearing identity failed"
    # Check evaluation at each c_j
    for j in range(len(c)):
        expected = a[j] * sp.prod(c[j] - c[l] for l in range(len(c)) if l != j)
        assert sp.simplify(P.subs(y, c[j]) - expected) == 0, f"Evaluation at c_{j+1} failed"

    print("3. Partial-fraction clearing identity checks: PASS")


if __name__ == "__main__":
    test_nagata_identities()
    test_qt_diff_ring()
    test_partial_fraction_identity()
    print("ALL RC7-V CHECKS PASSED.")
