"""Checks for W15-T-polynomial-monic (beta = theta'^2).  Exact sympy/Fraction arithmetic.
A = K[b; eta], eta = sum_{i>=2} (1+z_{i+1}) d/dz_i, eps = d/dz_1, D(a) = eps(a) + r[b^2, a].
"""
import random
from fractions import Fraction
from math import comb
import sympy as sp

M = 14
z = sp.symbols('z1:%d' % (M + 1))           # z[0] = z_1
w = z[0] - 1
r = 1 / w                                     # residue coefficient (task anchor)

def eta(f):
    return sp.expand(sum((1 + z[i + 1]) * sp.diff(f, z[i]) for i in range(1, M - 1)))

def etan(f, n):
    for _ in range(n):
        f = eta(f)
    return f

def eps(f):
    return sp.diff(f, z[0])

# skew polynomials: list of coefficients c[i] meaning sum c_i b^i (coefficients on the left)
def mul_poly_scalar(p, k):
    """p * k for p in K[b;eta], k in K:  b^i k = sum_j C(i,j) eta^{i-j}(k) b^j."""
    out = [0] * len(p)
    for i, a in enumerate(p):
        for j in range(i + 1):
            out[j] += a * comb(i, j) * etan(k, i - j)
    return [sp.expand(c) for c in out]

def Dpoly(p):
    """D(sum a_i b^i) = sum D(a_i) b^i, D(a) = eps(a) + r(2 eta(a) b + eta^2(a))."""
    out = [0] * (len(p) + 1)
    for i, a in enumerate(p):
        out[i] += eps(a) + r * etan(a, 2)
        out[i + 1] += 2 * r * eta(a)
    return out

ok = True
# 1. recursion c_0 = 1, c_{m+1} = C(n,m+1) - c_m/2 ; obstruction value c_n = 2^{-n}
for n in range(1, 41):
    c = Fraction(1)
    for m in range(n):
        c = comb(n, m + 1) - c / 2
    ok &= (c == Fraction(1, 2 ** n))
print('1 recursion c_n == 2^-n for n<=40:', ok)

random.seed(1)
def rpoly(top, deg=2):
    vs = [z[0]] + list(z[1:top])
    f = sum(random.randint(-3, 3) * sp.Mul(*random.choices(vs, k=random.randint(0, deg))) for _ in range(4))
    return sp.expand(f + random.randint(1, 3) * z[top - 1] ** random.randint(1, 2) * (1 + z[0]))

# 2. [d_{j+1}, eta] = d_j (j >= 2) and top-variable lemma for eta^m
f = rpoly(5, 3)
ok2 = all(sp.simplify(sp.diff(eta(f), z[j]) - eta(sp.diff(f, z[j])) - sp.diff(f, z[j - 1])) == 0 for j in range(2, 7))
F = rpoly(4, 3); Mtop = 4
ok2 &= all(sp.expand(sp.diff(etan(F, m), z[Mtop + m - 1]) - sp.diff(F, z[Mtop - 1])) == 0 for m in range(1, 5))
print('2 commutator and top-coefficient lemma:', ok2); ok &= ok2

# 3. main coefficient identity: for a_{n-1} with top z_N, a_i with top <= N+n-1-i,
#    d/dz_{N+m+2} of the b^j-coefficient of D(p) - p k  (j = n-1-m, k = 2 r eta(a_{n-1}))
#    equals r( d_{N+m} a_j + 2 d_{N+m+1} a_{j-1} - 2 C(n,m+1) d_N a_{n-1} ).
for n in (1, 2, 3):
    N = 2
    a = [rpoly(N + n - 1 - i, 2) for i in range(n)] + [sp.Integer(1)]
    k = sp.expand(2 * r * eta(a[n - 1]))
    R = [sp.together(x - y) for x, y in zip(Dpoly(a), mul_poly_scalar(a, k) + [0])]
    ok3 = sp.simplify(R[n]) == 0
    for m in range(n):
        j = n - 1 - m
        lhs = sp.diff(R[j], z[N + m + 1])
        prev = a[j - 1] if j >= 1 else 0
        rhs = r * (sp.diff(a[j], z[N + m - 1]) + 2 * sp.diff(prev, z[N + m]) - 2 * comb(n, m + 1) * sp.diff(a[n - 1], z[N - 1]))
        ok3 &= sp.simplify(lhs - rhs) == 0
        # nothing above z_{N+m+2} occurs in R_j
        ok3 &= all(sp.simplify(sp.diff(R[j], z[t])) == 0 for t in range(N + m + 2, M))
    print('3 coefficient identity, n=%d:' % n, ok3); ok &= ok3

# 4. Riccati form of degree one (Lemma 6 over K): D(b-u) - (b-u)(-2 r eta(u)) = -eps(u) + r(eta^2 u - 2u eta u)
u = (z[1] + z[0] * z[2]) / (1 + z[1] ** 2)
lhs = [x - y for x, y in zip(Dpoly([-u, 1]), mul_poly_scalar([-u, 1], -2 * r * eta(u)) + [0])]
ok4 = sp.simplify(lhs[0] - (-eps(u) + r * (etan(u, 2) - 2 * u * eta(u)))) == 0 and all(sp.simplify(c) == 0 for c in lhs[1:])
print('4 degree-one Riccati identity (rational u):', ok4); ok &= ok4

# 5. D(z_1)=1 and D annihilates Q[b]
ok5 = Dpoly([z[0]])[0] == 1 and all(sp.simplify(c) == 0 for c in Dpoly([3, -2, 0, 1]))
print('5 D(z_1)=1, D(Q[b])=0:', ok5); ok &= ok5
print('ALL PASS' if ok else 'FAILURE')
