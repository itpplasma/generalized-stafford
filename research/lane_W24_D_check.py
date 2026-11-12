"""Exact spot checks for lane W24-D (docs/lane-W24-D-finite-kernel.md).

Run: python3 -I research/lane_W24_D_check.py

The checks are evidence for identities used in the note; the proofs are in the note.
The model ring is R = D'[X^±, Y^±; sigma_X, sigma_Y] with D' = K (x) D0, D0 a twisted
group algebra of a finite group H over the prime field, K = Q(s1, s2)^(p^-inf) with
tau_X(s) = s^p (a Frobenius-type automorphism) and tau_Y(s^m) = s^(Qm), Q = [[2,1],[1,1]].
X and Y commute; sigma_X, sigma_Y act on D0 by signed permutations of the basis.
Identities with coefficients in Z[1/2] checked here hold in every odd characteristic.

  1. Model self-test: associativity on sample elements; tau_X, tau_Y commute; the action
     of Z^2 on K is faithful on a window (p^a Q^b != I).
  2. Example A (lane W23-F, Section 5.3): D0 = F[eps], sigma_X(eps) = -eps. The corner
     support S = {(a, b) : a even}; e R_g e = 0 off S; corner units on S.
  3. Example B (D' = M_2(K), new): D0 = (1,1) quaternions, sigma_X swaps i and j.
     a in e D' sigma(e), b in sigma(e) D' e with ab = e, ba = sigma(e); x = aX, y = X^-1 b
     are mutually inverse units of eRe; x (lambda e) y = tau_X(lambda) e (faithfulness);
     e D' sigma(e) = Delta a with Delta = eD'e = Ke; support S = Z^2 on a window.
     Negative control: the naive element X e is not in eRe.
     A G3 certificate inside the corner: e = d U + (s1 e) d V for d = e - x.
  4. Control for Lemma 1(c): D0 = F_3[Z/3] untwisted, sigma trivial on D0; (h - 1) is
     central in R and (h - 1)^3 = 0 mod 3, so R is not simple.
"""
from itertools import product

import sympy as sp

ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1
    print("PASS", msg)


s1, s2 = sp.symbols("s1 s2", positive=True)


# ------------------------------------------------------------------ the model ring
class Model:
    """Elements: dict (n1, n2, basis) -> K-coefficient, meaning coeff * X^n1 Y^n2 * basis.

    table[(b, c)] = list of (coeff, basis) for the product b c in D0.
    sigX[b] = (sign, basis') with sigma_X(b) = sign * basis'; likewise sigXinv, sigY.
    tauX, tauY: substitutions on K; tauXinv, tauYinv their inverses.
    """

    def __init__(self, basis, table, sigX, sigXinv, sigY, sigYinv, p):
        self.basis, self.table = basis, table
        self.sigX, self.sigXinv, self.sigY, self.sigYinv = sigX, sigXinv, sigY, sigYinv
        r = sp.Rational(1, p)
        self.tX = {s1: s1**p, s2: s2**p}
        self.tXi = {s1: s1**r, s2: s2**r}
        self.tY = {s1: s1**2 * s2, s2: s1 * s2}
        self.tYi = {s1: s1 / s2, s2: s2**2 / s1}

    def tau(self, lam, n1, n2):
        for _ in range(abs(n2)):
            lam = lam.subs(self.tY if n2 > 0 else self.tYi, simultaneous=True)
        for _ in range(abs(n1)):
            lam = lam.subs(self.tX if n1 > 0 else self.tXi, simultaneous=True)
        return lam

    def sig_pow(self, b, m1, m2):
        """sigma_X^m1 sigma_Y^m2 (b) as (sign, basis)."""
        sign = 1
        for _ in range(abs(m2)):
            t, b = (self.sigY if m2 > 0 else self.sigYinv)[b]
            sign *= t
        for _ in range(abs(m1)):
            t, b = (self.sigX if m1 > 0 else self.sigXinv)[b]
            sign *= t
        return sign, b

    def mul(self, A, B):
        out = {}
        for (n1, n2, b), lam in A.items():
            for (m1, m2, c), mu in B.items():
                # lam X^n b * mu X^m c = lam tau^n(mu) X^(n+m) sigma^(-m)(b) c
                coef = lam * self.tau(mu, n1, n2)
                sgn, bb = self.sig_pow(b, -m1, -m2)
                for cc, prod_b in self.table[(bb, c)]:
                    key = (n1 + m1, n2 + m2, prod_b)
                    out[key] = out.get(key, 0) + sgn * cc * coef
        return clean(out)

    def d0(self, vec, n1=0, n2=0):
        """Element sum vec[b] * X^n1 Y^n2 * b (vec has K-coefficients)."""
        return clean({(n1, n2, b): c for b, c in vec.items()})

    def sigma_d0(self, vec, m1, m2):
        out = {}
        for b, c in vec.items():
            sgn, bb = self.sig_pow(b, m1, m2)
            out[bb] = out.get(bb, 0) + sgn * c
        return {k: v for k, v in out.items() if sp.simplify(v) != 0}


def clean(E):
    out = {}
    for k, v in E.items():
        v = sp.simplify(sp.together(v))
        if v != 0:
            out[k] = v
    return out


def add(*Es):
    out = {}
    for E in Es:
        for k, v in E.items():
            out[k] = out.get(k, 0) + v
    return clean(out)


def scal(c, E):
    return clean({k: c * v for k, v in E.items()})


def eq(A, B):
    return add(A, scal(-1, B)) == {}


# ------------------------------------------------------------------ algebras D0
def quaternion_11():
    """(1,1) quaternions: i^2 = j^2 = 1, ij = k = -ji; isomorphic to M_2."""
    basis = ["1", "i", "j", "k"]
    m = {
        ("1", "1"): (1, "1"), ("1", "i"): (1, "i"), ("1", "j"): (1, "j"), ("1", "k"): (1, "k"),
        ("i", "1"): (1, "i"), ("i", "i"): (1, "1"), ("i", "j"): (1, "k"), ("i", "k"): (1, "j"),
        ("j", "1"): (1, "j"), ("j", "i"): (-1, "k"), ("j", "j"): (1, "1"), ("j", "k"): (-1, "i"),
        ("k", "1"): (1, "k"), ("k", "i"): (-1, "j"), ("k", "j"): (1, "i"), ("k", "k"): (-1, "1"),
    }
    table = {key: [(c, b)] for key, (c, b) in m.items()}
    return basis, table


def eps_algebra():
    basis = ["1", "eps"]
    table = {("1", "1"): [(1, "1")], ("1", "eps"): [(1, "eps")],
             ("eps", "1"): [(1, "eps")], ("eps", "eps"): [(1, "1")]}
    return basis, table


def mat_of_quaternion(vec):
    """i -> diag(1,-1), j -> [[0,1],[1,0]], k = ij -> [[0,1],[-1,0]]."""
    M = {"1": sp.eye(2), "i": sp.diag(1, -1), "j": sp.Matrix([[0, 1], [1, 0]]),
         "k": sp.Matrix([[0, 1], [-1, 0]])}
    out = sp.zeros(2, 2)
    for b, c in vec.items():
        out += c * M[b]
    return out


def identity_perm(basis):
    return {b: (1, b) for b in basis}


# ------------------------------------------------------------------ 1. self-test
def check_model():
    basis, table = quaternion_11()
    # quaternion table is associative and matches the 2x2 matrix model
    for a, b, c in product(basis, repeat=3):
        def mul0(x, y):
            (cx, bx), = table[(x, y)]
            return cx, bx
        c1, ab = mul0(a, b)
        c2, abc = mul0(ab, c)
        c3, bc = mul0(b, c)
        c4, abc2 = mul0(a, bc)
        assert (c1 * c2, abc) == (c3 * c4, abc2)
        assert mat_of_quaternion({a: 1}) * mat_of_quaternion({b: 1}) == c1 * mat_of_quaternion({ab: 1})
    check(True, "(1,1) quaternion table associative and equal to the M_2 matrix model")
    sw = {"1": (1, "1"), "i": (1, "j"), "j": (1, "i"), "k": (-1, "k")}
    for a, b in product(basis, repeat=2):
        (c, ab), = table[(a, b)]
        sa, ia = sw[a]
        sb, ib = sw[b]
        (c2, iab), = table[(ia, ib)]
        sab, iab_exp = sw[ab]
        assert iab == iab_exp and sa * sb * c2 == c * sab
    check(True, "the swap i <-> j, k -> -k is a ring automorphism of D0")
    p = 3
    M = Model(basis, table, sw, sw, identity_perm(basis), identity_perm(basis), p)
    for lam in [s1, s2, s1**2 / (1 + s2)]:
        a = M.tau(M.tau(lam, 1, 0), 0, 1)
        b = M.tau(M.tau(lam, 0, 1), 1, 0)
        assert sp.simplify(a - b) == 0
        assert sp.simplify(M.tau(M.tau(lam, 1, 1), -1, -1) - lam) == 0
    check(True, "tau_X (Frobenius type) and tau_Y (monomial Q) commute and are invertible")
    Q = sp.Matrix([[2, 1], [1, 1]])
    for a_, b_ in product(range(-3, 4), repeat=2):
        if (a_, b_) != (0, 0):
            assert sp.Rational(p) ** a_ * Q**b_ != sp.eye(2)
    check(True, "Z^2 acts faithfully on K on the window |a|,|b| <= 3 (p^a Q^b != I)")
    els = [
        M.d0({"1": s1, "i": 2}, 1, 0),
        M.d0({"j": s2, "k": -1}, -1, 1),
        M.d0({"i": 1 + s1}, 0, -1),
    ]
    A, B, C = els
    check(eq(M.mul(M.mul(A, B), C), M.mul(A, M.mul(B, C))), "model ring associative on sample elements")
    return M


# ------------------------------------------------------------------ 2. Example A
def check_example_A():
    basis, table = eps_algebra()
    sgX = {"1": (1, "1"), "eps": (-1, "eps")}
    M = Model(basis, table, sgX, sgX, identity_perm(basis), identity_perm(basis), 3)
    half = sp.Rational(1, 2)
    e_vec = {"1": half, "eps": half}
    e = M.d0(e_vec)
    check(eq(M.mul(e, e), e), "Example A: e = (1+eps)/2 is idempotent")
    sig_e = M.sigma_d0(e_vec, 1, 0)
    check(sig_e == {"1": half, "eps": -half}, "Example A: sigma_X(e) = 1 - e")
    support = set()
    for a_, b_ in product(range(-3, 4), repeat=2):
        comp = {}
        for b in basis:
            comp = add(comp, M.mul(M.mul(e, M.d0({b: 1}, a_, b_)), e))
        if comp:
            support.add((a_, b_))
    check(support == {(a_, b_) for a_, b_ in product(range(-3, 4), repeat=2) if a_ % 2 == 0},
          "Example A: e R_g e != 0 exactly for g = X^a Y^b with a even (window |a|,|b| <= 3)")
    # on the support sigma(e) = e, so a = b = e and x = e X^2 e = X^2 e
    x = M.mul(M.mul(e, M.d0({"1": 1}, 2, 0)), e)
    y = M.mul(M.mul(e, M.d0({"1": 1}, -2, 0)), e)
    check(eq(M.mul(x, y), e) and eq(M.mul(y, x), e), "Example A: x = e X^2 e is a unit of eRe")
    lam = s1 + 3 * s2**2
    lhs = M.mul(M.mul(x, scal(lam, e)), y)
    check(eq(lhs, scal(M.tau(lam, 2, 0), e)), "Example A: x (lambda e) x^-1 = Fr^2(lambda) e")


# ------------------------------------------------------------------ 3. Example B
def check_example_B(M, p):
    half = sp.Rational(1, 2)
    e_vec = {"1": half, "i": half}
    e = M.d0(e_vec)
    check(eq(M.mul(e, e), e), f"Example B (p={p}): e = (1+i)/2 is idempotent")
    check(mat_of_quaternion(e_vec) == sp.Matrix([[1, 0], [0, 0]]), "Example B: e = E_11 in M_2")
    se_vec = M.sigma_d0(e_vec, 1, 0)
    se = M.d0(se_vec)
    check(se_vec == {"1": half, "j": half}, "Example B: sigma_X(e) = (1+j)/2 != e")
    # e D' e = K e: e b e for basis b
    def is_scalar_multiple_of_e(z):
        return eq(z, scal(2 * z.get((0, 0, "1"), 0), e))

    check(all(is_scalar_multiple_of_e(M.mul(M.mul(e, M.d0({c: 1})), e)) for c in M.basis),
          "Example B: eD'e = Ke (each e c e is a K-multiple of e)")
    a = scal(2, M.mul(e, se))
    b = M.mul(se, e)
    check(eq(M.mul(a, b), e) and eq(M.mul(b, a), se), "Example B: ab = e and ba = sigma_X(e)")
    check(eq(M.mul(M.mul(e, a), se), a) and eq(M.mul(M.mul(se, b), e), b),
          "Example B: a in e D' sigma(e), b in sigma(e) D' e")
    # e D' sigma(e) = Delta a: each e c sigma(e) equals (e c sigma(e) b) a with e c sigma(e) b in Ke
    for c in M.basis:
        z = M.mul(M.mul(e, M.d0({c: 1})), se)
        zb = M.mul(z, b)
        assert eq(M.mul(zb, a), z) and is_scalar_multiple_of_e(zb)
    check(True, "Example B: e D' sigma(e) = (eD'e) a, with e c sigma(e) b in Ke")
    X = M.d0({"1": 1}, 1, 0)
    Xi = M.d0({"1": 1}, -1, 0)
    x = M.mul(a, X)
    y = M.mul(Xi, b)
    check(eq(M.mul(M.mul(e, x), e), x) and eq(M.mul(M.mul(e, y), e), y), "Example B: x = aX, y = X^-1 b lie in eRe")
    check(eq(M.mul(x, y), e) and eq(M.mul(y, x), e), "Example B: x y = y x = e")
    naive = M.mul(X, e)
    check(not eq(M.mul(M.mul(e, naive), e), naive), "Example B (control): X e is not in eRe")
    for lam in [s1, s1 + 3 * s2**2, 1 / (1 + s1 * s2)]:
        lhs = M.mul(M.mul(x, scal(lam, e)), y)
        assert eq(lhs, scal(M.tau(lam, 1, 0), e))
    check(True, "Example B: x (lambda e) y = tau_X(lambda) e for sample lambda")
    xY = M.mul(e, M.d0({"1": 1}, 0, 1))
    yY = M.mul(e, M.d0({"1": 1}, 0, -1))
    check(eq(M.mul(xY, yY), e) and eq(M.mul(M.mul(xY, scal(s1, e)), yY), scal(s1**2 * s2, e)),
          "Example B: x_Y = eY is a unit of eRe acting on Ke as sigma_Q")
    support_all = True
    for a_, b_ in product(range(-2, 3), repeat=2):
        comp = {}
        for c in M.basis:
            comp = add(comp, M.mul(M.mul(e, M.d0({c: 1}, a_, b_)), e))
        support_all &= comp != {}
    check(support_all, "Example B: e R_g e != 0 for all g = X^a Y^b, |a|,|b| <= 2")
    # G3 certificate inside the corner at d = e - x, tail e, offset 0, multiplier s1 e
    d = add(e, scal(-1, x))
    t_inv_s1 = M.tau(s1, -1, 0)
    nu = 1 / (s1 - t_inv_s1)
    mu = -t_inv_s1 * nu
    rhs = add(M.mul(d, scal(mu, e)), M.mul(M.mul(scal(s1, e), d), scal(nu, e)))
    check(eq(rhs, e), "Example B: e = d U + (s1 e) d V in eRe with d = e - x, U = mu e, V = nu e")


# ------------------------------------------------------------------ 4. control
def check_nonsemisimple():
    p = 3
    # F_3[Z/3]: (h - 1)^3 = h^3 - 3 h^2 + 3 h - 1 with h^3 = 1
    poly = sp.Poly((sp.Symbol("h") - 1) ** p, sp.Symbol("h"))
    coeffs = poly.all_coeffs()  # h^3, h^2, h, 1
    reduced = [(coeffs[0] + coeffs[3]) % p, coeffs[1] % p, coeffs[2] % p]
    check(reduced == [0, 0, 0], "control: (h - 1)^3 = 0 in F_3[Z/3]; with sigma trivial on h, (h-1)R is a nilpotent ideal")


if __name__ == "__main__":
    M = check_model()
    check_example_A()
    check_example_B(M, 3)
    basis, table = quaternion_11()
    sw = {"1": (1, "1"), "i": (1, "j"), "j": (1, "i"), "k": (-1, "k")}
    M5 = Model(basis, table, sw, sw, identity_perm(basis), identity_perm(basis), 5)
    check_example_B(M5, 5)
    check_nonsemisimple()
    print(f"ALL {ok} CHECKS PASSED")
