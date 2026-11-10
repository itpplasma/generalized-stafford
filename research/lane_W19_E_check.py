#!/usr/bin/env python3
"""Exact checks for lane W19-E (docs/lane-W19-E-endomorphisms.md).

Conventions: P = [[2,1],[1,1]], A = alpha^{-1} acts on u-exponents by P^{-1};
E_0^u is F_p(u)^2 with x.w = C0 A(x), C0 = [[0,-1],[1,-g]], g = u1 - 3;
V is F_p(u)^2 with x.w = N0 A(x), N0 = [[0,-1],[1,3]].
(1) Lattice points of the two support parallelograms (exact, in Q(sqrt5)).
(2) Hom(V, E_0^u) with support {0}: zero mod every prime (Smith form over Z).
(3) End(E_0^u) with support in the parallelogram: F_p * identity mod every prime.
(4) Convention controls: C0 has determinant 1 and the stated inverse; the
    identity solves psi C0 = C0 A(psi).
"""
import itertools
import sympy as sp

u1, u2 = sp.symbols("u1 u2")
s5 = sp.sqrt(5)
phig = (1 + s5) / 2
lam, lamp = (3 + s5) / 2, (3 - s5) / 2      # eigenvalues of P^{-1} (> 1, < 1)
phip = (1, -phig)                            # phi P^{-1} = lam phi
phim = (1, phig - 1)                         # phi P^{-1} = lamp phi
Pinv = sp.Matrix([[1, -1], [-1, 2]])
fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


for phi, l in ((phip, lam), (phim, lamp)):
    row = sp.Matrix([list(phi)])
    check(sp.simplify(row * Pinv - l * row) == sp.zeros(1, 2), f"eigencovector {phi}")


def ev(phi, v):
    return phi[0] * v[0] + phi[1] * v[1]


def lattice(width):
    """Points with 0 <= phi_+ <= width/(lam-1) and 0 <= phi_- <= width/(1-lamp).

    phi_+(e1) = phi_-(e1) = 1 > 0. The parallelogram lies in |x|,|y| <= 8
    for width <= 2 (its vertices are checked below)."""
    a, b = width / (lam - 1), width / (1 - lamp)
    # vertices: solve phi_+ = s, phi_- = t
    for s_, t_ in itertools.product((0, a), (0, b)):
        x, y = sp.symbols("x y")
        sol = sp.solve([ev(phip, (x, y)) - s_, ev(phim, (x, y)) - t_], [x, y])
        check(abs(float(sol[x])) < 8 and abs(float(sol[y])) < 8, "vertex inside box")
    pts = []
    for x in range(-8, 9):
        for y in range(-8, 9):
            vp, vm = ev(phip, (x, y)), ev(phim, (x, y))
            if (sp.simplify(vp) >= 0 and sp.simplify(vp - a) <= 0
                    and sp.simplify(vm) >= 0 and sp.simplify(vm - b) <= 0):
                pts.append((x, y))
    return pts


S1 = lattice(1)   # Hom(V, E_0^u): supports shift by {0, e1}
S2 = lattice(2)   # End(E_0^u): supports shift by {0, e1, 2e1}
check(S1 == [(0, 0)], f"S1 = {S1}")
check(sorted(S2) == [(0, 0), (1, 0), (2, 1)], f"S2 = {S2}")

g = u1 - 3
C0 = sp.Matrix([[0, -1], [1, -g]])
N0 = sp.Matrix([[0, -1], [1, 3]])
check(sp.expand(C0.det()) == 1, "det C0")
check(sp.expand(C0 * sp.Matrix([[-g, 1], [-1, 0]])) == sp.eye(2), "C0 inverse")


def A(expr):
    """alpha^{-1} on Laurent polynomials in u: u^x -> u^{P^{-1} x}."""
    expr = sp.expand(expr)
    out = 0
    for term in sp.Add.make_args(expr):
        d = term.as_powers_dict()
        x1, x2 = int(d.get(u1, 0)), int(d.get(u2, 0))
        coeff = term / (u1 ** x1 * u2 ** x2)
        y = Pinv * sp.Matrix([x1, x2])
        out += coeff * u1 ** y[0] * u2 ** y[1]
    return sp.expand(out)


def system(S, left, right):
    """Integer matrix of psi |-> psi*left - right*A(psi) for psi supported on S."""
    unknowns = []
    psi = sp.zeros(2, 2)
    for s in S:
        for i in range(2):
            for j in range(2):
                c = sp.Symbol(f"c_{s[0]}_{s[1]}_{i}{j}")
                unknowns.append(c)
                psi[i, j] += c * u1 ** s[0] * u2 ** s[1]
    Apsi = psi.applyfunc(A)
    res = (psi * left - right * Apsi).applyfunc(sp.expand)
    rows = []
    for e in res:
        e = sp.expand(e * u1 ** 10 * u2 ** 10)
        if e == 0:
            continue
        for coeff in sp.Poly(e, u1, u2).coeffs():
            rows.append([sp.Poly(coeff, *unknowns).coeff_monomial(c) for c in unknowns])
    return sp.Matrix(rows), unknowns


def invariants(M):
    from sympy.matrices.normalforms import smith_normal_form
    D = smith_normal_form(M, domain=sp.ZZ)
    diag = [D[i, i] for i in range(min(D.shape)) if D[i, i] != 0]
    return M.shape[1], diag


# (4) identity is an endomorphism of E_0^u
ident = (sp.eye(2) * C0 - C0 * sp.eye(2).applyfunc(A)).applyfunc(sp.expand)
check(ident == sp.zeros(2, 2), "identity in End(E_0^u)")

# (2) Hom(V, E_0^u): psi N0 = C0 A(psi), support S1
M2, _ = system(S1, N0, C0)
n, diag = invariants(M2)
check(len(diag) == n and all(abs(x) == 1 for x in diag),
      f"Hom(V,E0) not zero mod some prime: invariants {diag}")

# (3) End(E_0^u): psi C0 = C0 A(psi), support S2; expect nullity 1 mod every p
M3, unk = system(S2, C0, C0)
n, diag = invariants(M3)
check(len(diag) == n - 1 and all(abs(x) == 1 for x in diag),
      f"End(E0) not F_p mod some prime: n={n} invariants {diag}")

if fails:
    print("lane_W19_E_check: FAIL")
    for f in fails:
        print("  ", f)
    raise SystemExit(1)
print(f"lane_W19_E_check: PASS ({checks} exact checks)")
