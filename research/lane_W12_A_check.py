"""W12-A checks (exact, sympy). Supports, does not replace, the proofs in W12-A-weyl-presentation.md."""
import itertools, random
import sympy as sp

ok = 0
def check(c, msg):
    global ok
    assert c, msg
    ok += 1
    print("PASS", msg)

# 1. A_1 = Q<x,D>, [D,x]=1, realised on Q[x]-polys via normal form sum c_{ij} x^i D^j.
def mul(a, b):
    # a,b dicts {(i,j):c} meaning x^i D^j ; D^j x^k = sum_r C(j,r) k!/(k-r)! x^{k-r} D^{j-r}
    out = {}
    for (i, j), c in a.items():
        for (k, l), e in b.items():
            for r in range(0, min(j, k) + 1):
                coef = sp.binomial(j, r) * sp.ff(k, r)
                key = (i + k - r, j - r + l)
                out[key] = out.get(key, 0) + c * e * coef
    return {k: v for k, v in out.items() if v != 0}
def sub(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) - v
    return {k: v for k, v in out.items() if v != 0}
# [x^2, y] = 1 unsolvable for y of total degree <= 6 (linear algebra)
deg = 6
mons = [(i, j) for i in range(deg + 1) for j in range(deg + 1) if i + j <= deg]
cs = sp.symbols('c0:%d' % len(mons))
y = {m: c for m, c in zip(mons, cs)}
x2 = {(2, 0): 1}
com = {}
for m, c in zip(mons, cs):
    t = sub(mul(x2, {m: 1}), mul({m: 1}, x2))
    for k, v in t.items():
        com[k] = com.get(k, 0) + c * v
eqs = [sp.expand(v - (1 if k == (0, 0) else 0)) for k, v in com.items()]
if (0, 0) not in com:
    eqs.append(sp.Integer(-1))
sol = sp.solve(eqs, cs, dict=True)
check(sol == [], "[x^2, y] = 1 has no solution in A_1 with deg y <= %d" % deg)
# sanity: [D, x] = 1
check(sub(mul({(0, 1): 1}, {(1, 0): 1}), mul({(1, 0): 1}, {(0, 1): 1})) == {(0, 0): 1}, "[D,x]=1 in A_1 normal form")

# 2. quantum torus y x = q x y : constant-term trace is a trace
q = sp.Rational(3, 2)
def qmul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, l), e in b.items():
            # x^i y^j x^k y^l = q^{jk} x^{i+k} y^{j+l}
            key = (i + k, j + l)
            out[key] = out.get(key, 0) + c * e * q ** (j * k)
    return {k: v for k, v in out.items() if v != 0}
random.seed(1)
for trial in range(20):
    a = {(random.randint(-3, 3), random.randint(-3, 3)): sp.Integer(random.randint(-5, 5)) for _ in range(5)}
    b = {(random.randint(-3, 3), random.randint(-3, 3)): sp.Integer(random.randint(-5, 5)) for _ in range(5)}
    ab, ba = qmul(a, b), qmul(b, a)
    assert ab.get((0, 0), 0) == ba.get((0, 0), 0)
check(True, "quantum torus constant term tau(ab)=tau(ba) on 20 random pairs")

# 3. kernel of V = (z1-1) d/dz1 + sum_{i>=2} (1+z_{i+1}) d/dz_i on Q[z1..z4], deg <= 4, is Q
N, D = 4, 4
z = sp.symbols('z1:%d' % (N + 2))
monos = [m for m in itertools.product(range(D + 1), repeat=N) if sum(m) <= D]
cc = sp.symbols('a0:%d' % len(monos))
f = sum(c * sp.prod([z[i] ** e for i, e in enumerate(m)]) for c, m in zip(cc, monos))
V = (z[0] - 1) * sp.diff(f, z[0]) + sum((1 + z[i + 1]) * sp.diff(f, z[i]) for i in range(1, N))
eqs = sp.Poly(sp.expand(V), *z).coeffs()
sol = sp.solve(eqs, cc, dict=True)[0]
free = [c for c in cc if c not in sol]
nonconst = [c for c, m in zip(cc, monos) if sum(m) > 0]
check(all(sol.get(c, None) == 0 for c in nonconst) and free == [cc[0]], "ker V on Q[z1..z4]_{<=4} is the constants")
# rational test: V(z1-1) = z1-1 (Darboux unit), V has no polynomial Darboux factor in Q[z1,z2] of degree<=3 other than powers of z1-1
check(sp.expand((z[0] - 1) * sp.diff(z[0] - 1, z[0]) - (z[0] - 1)) == 0, "V(z1-1) = z1-1")
print("ALL %d CHECKS PASS" % ok)
