"""Exact spot checks for lane W23-F (docs/lane-W23-F-falsifier.md).

Run: python3 -I research/lane_W23_F_check.py

The checks are evidence for identities used in the note; the proofs are in the note.
  1. Lemma 2.2 on instances: no nonzero alternating rational W with P^T W P = p^e W
     (P in GL_n(Z), e != 0); with e = 0 such W exist (the check is not vacuous).
  2. Lang isogeny (Lemma 2.4(1)): det(I - p^e M) != 0 for M in GL_n(Z), e != 0.
  3. Explicit Frobenius-stable ideals of finite codimension with a transcendental
     coefficient s (K = perfect closure of F_p(s)), for a one-variable twist and a
     hyperbolic two-variable twist, every listed p. The properness test runs in
     F_p[x, y, s] with s a variable only; properness in K[x^±, y^±] holds by inspection
     of the zeros y^M = s, x = y^(p-1) (p odd) and x = y = 1/s (p = 2).
  4. A kernel that is not virtually abelian (Example 2.5): a K-linear hyperbolic twist h
     with a translation and a commuting Frobenius element g; the common fixed point.
  5. Forcing by the Frobenius element (Lemma 2.4(2) in a small case): with a unipotent
     kernel element the cocycle relation forces a fixed point; without Frobenius a
     cocycle without fixed point exists.
"""
from fractions import Fraction
from itertools import product

import sympy as sp

ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1
    print("PASS", msg)


# ---------------------------------------------------------------- linear algebra
def det(M):
    M = [[Fraction(x) for x in row] for row in M]
    n = len(M)
    d = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return d


def rank(rows):
    M = [[Fraction(x) for x in row] for row in rows]
    if not M:
        return 0
    ncol = len(M[0])
    r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                for k in range(c, ncol):
                    M[i][k] -= f * M[r][k]
        r += 1
    return r


def gl_matrices(n, bound):
    rng = range(-bound, bound + 1)
    for ent in product(rng, repeat=n * n):
        P = [list(ent[i * n:(i + 1) * n]) for i in range(n)]
        if abs(det(P)) == 1:
            yield P


def alt_dim(P, scal):
    """Dimension of {W alternating rational : P^T W P = scal * W}."""
    n = len(P)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    rows = []
    for (k, l) in pairs:  # entry (k, l) of P^T W P - scal W, linear in w_ij
        row = []
        for (i, j) in pairs:
            # W = sum w_ij (E_ij - E_ji); (P^T E_ij P)_{kl} = P[i][k] P[j][l]
            c = Fraction(P[i][k] * P[j][l] - P[j][k] * P[i][l])
            if (i, j) == (k, l):
                c -= scal
            row.append(c)
        rows.append(row)
    return len(pairs) - rank(rows)


def check_lemma_22():
    mats = {2: list(gl_matrices(2, 3)), 3: list(gl_matrices(3, 1))}
    for n, Ps in mats.items():
        for p in (2, 3, 5):
            for e in (1, 2, -1, -2):
                scal = Fraction(p) ** e
                bad = [P for P in Ps if alt_dim(P, scal) != 0]
                check(not bad, f"Lemma 2.2: n={n}, p={p}, e={e}: no nonzero alternating W "
                      f"with P^T W P = p^e W over {len(Ps)} matrices P")
        # control: e = 0 admits solutions (e.g. P = I), so the test is not vacuous
        good = sum(1 for P in Ps if alt_dim(P, Fraction(1)) > 0)
        check(good > 0, f"control n={n}: {good} matrices P with P^T W P = W, W != 0")


def check_lang():
    for n, bound in ((2, 3), (3, 1)):
        Ps = list(gl_matrices(n, bound))
        for p in (2, 3, 5):
            for e in (1, 2, -1, -2):
                q = Fraction(p) ** e
                bad = [P for P in Ps
                       if det([[(1 if i == j else 0) - q * P[i][j] for j in range(n)]
                               for i in range(n)]) == 0]
                check(not bad, f"Lemma 2.4(1): det(I - p^e M) != 0, n={n}, p={p}, e={e}, "
                      f"{len(Ps)} matrices")


# ------------------------------------------------------- Frobenius-stable ideals
s, x, y = sp.symbols("s x y")


def frob_sigma(f, images, p):
    """sigma(f) for f in F_p[s][x, y]: s -> s^p (Frobenius on F_p(s)), x, y -> images."""
    return sp.expand(f.subs({s: s ** p, x: images[0], y: images[1]}, simultaneous=True))


def in_ideal(f, gens, p):
    G = sp.groebner(gens, x, y, s, order="lex", modulus=p)
    return G.reduce(sp.Poly(f, x, y, s, modulus=p))[1].is_zero, G


def check_stable_ideals():
    for p in (2, 3, 5, 7):
        # one variable: sigma(x) = s x, J = (x^(p-1) - s)
        g = x ** (p - 1) - s
        img = frob_sigma(g, (s * x, y), p)
        check(sp.Poly(sp.expand(img - s ** (p - 1) * g), x, y, s, modulus=p).is_zero,
              f"p={p}: sigma(x^(p-1) - s) = s^(p-1) (x^(p-1) - s) for sigma(x) = s x")
        # hyperbolic P = [[2,1],[1,1]]: sigma(x) = s x^2 y, sigma(y) = x y
        imgs = (s * x ** 2 * y, x * y)
        if p == 2:
            gens = [s * y - 1, x - y]
        else:
            Mexp = (p - 1) * (p - 2) - 1
            gens = [y ** Mexp - s, x - y ** (p - 1)]
        allin = True
        for gg in gens:
            r, G = in_ideal(frob_sigma(gg, imgs, p), gens, p)
            allin = allin and r
        proper = not (len(G.exprs) == 1 and G.exprs[0] == 1)
        check(allin and proper,
              f"p={p}: J = {gens} is proper in F_p[x, y, s] and sigma(J) in J for the "
              f"hyperbolic Frobenius twist")


def check_nonabelian_kernel():
    # h: K-linear, sigma_h(x) = s x^2 y, sigma_h(y) = x y (hyperbolic, translation s)
    # g: Frobenius on K, sigma_g(x) = c_x x, sigma_g(y) = c_y y. Commutation forces
    # c_x = 1, c_y = s^(1-p); the point (1, 1/s) is fixed by both.
    for p in (2, 3, 5):
        cx, cy = sp.symbols("cx cy")

        def sh(f):
            return sp.expand(f.subs({x: s * x ** 2 * y, y: x * y}, simultaneous=True))

        def sg(f, cxv, cyv):
            return sp.expand(f.subs({s: s ** p, x: cxv * x, y: cyv * y}, simultaneous=True))
        # commutation on x and y (coefficients of the single monomials)
        eqx = sp.expand(sg(sh(x), cx, cy) - sh(sg(x, cx, cy)))
        eqy = sp.expand(sg(sh(y), cx, cy) - sh(sg(y, cx, cy)))
        sol = sp.solve([sp.Poly(eqx, x, y).coeffs()[0], sp.Poly(eqy, x, y).coeffs()[0]],
                       [cx, cy], dict=True)
        sol = [d for d in sol if d[cx] != 0 and d[cy] != 0]
        check(len(sol) == 1 and sp.simplify(sol[0][cx] - 1) == 0
              and sp.simplify(sol[0][cy] - s ** (1 - p)) == 0,
              f"p={p}: commutation forces sigma_g(x) = x, sigma_g(y) = s^(1-p) y")
        gens = [x - 1, s * y - 1]
        good = True
        for gg in gens:
            for img in (sh(gg), sg(gg, 1, s ** (1 - p))):
                num = sp.numer(sp.together(img))
                r, _ = in_ideal(num, gens, p)
                good = good and r
        check(good, f"p={p}: the ideal (x - 1, s y - 1) is stable under sigma_h and sigma_g")


def check_forcing():
    # W_0 = Q^2, rho(h) = U unipotent (kernel element), rho(g) = p^e I (Frobenius).
    # Relation g h = h g gives (U - I) chi_g = (p^e - 1) chi_h.
    a, b, c1, c2 = sp.symbols("a b c1 c2")
    U = sp.Matrix([[1, 1], [0, 1]])
    I2 = sp.eye(2)
    for p in (2, 3):
        for e in (1, -1):
            q = sp.Integer(p) ** e
            chi_h = sp.Matrix([a, b])
            chi_g = sp.Matrix([c1, c2])
            rel = (U - I2) * chi_g - (q - 1) * chi_h
            solv = sp.solve(list(rel), [c2, b], dict=True)
            check(len(solv) == 1 and sp.simplify(solv[0][b]) == 0,
                  f"Lemma 2.4(2), p={p}, e={e}: the relation forces chi_h in Im(U - I) (b = 0)")
            sub = solv[0]
            chi_h_s = chi_h.subs(sub)
            chi_g_s = chi_g.subs(sub)
            w = chi_g_s / (1 - q)
            fix_h = sp.simplify((I2 - U) * w - chi_h_s)
            fix_g = sp.simplify((I2 - q * I2) * w - chi_g_s)
            check(fix_h == sp.zeros(2, 1) and fix_g == sp.zeros(2, 1),
                  f"p={p}, e={e}: w = chi_g/(1 - p^e) is a common fixed point")
    # without Frobenius (rho(g) = I): chi_h = (0, 1), chi_g = 0 satisfy the relation,
    # but (I - U) w = chi_h has no solution, so h has no fixed point
    chi_h = sp.Matrix([0, 1])
    chi_g = sp.Matrix([0, 0])
    check((U - I2) * chi_g - (1 - 1) * chi_h == sp.zeros(2, 1)
          and sp.Matrix.hstack(I2 - U, chi_h).rank() > (I2 - U).rank(),
          "control: without the Frobenius factor a cocycle without fixed point exists")


if __name__ == "__main__":
    check_lemma_22()
    check_lang()
    check_stable_ideals()
    check_nonabelian_kernel()
    check_forcing()
    print(f"{ok} checks passed")
