"""Exact checks (p=2) of the z-line criterion at anchor w-1 in R_P.
ev_1 : T -> C1 (zeta = 1 in F_2): write t = sum z^l c_l (z on the LEFT), ev_1(t) = sum_l c_l.
Normal form mu^m u^x z^l = mu^(m - l x) z^l u^x, so ev_1 maps (m,x,l) -> (m - l*x, x).
(1) ev_1 is right T-linear onto C1 with c.z = theta^{-1}(c)  [checked on random elements];
(2) ev_1 commutes with alpha                                 [checked];
(3) obstruction family: h = mu1*(1+z), a = u+v: ev_1(alpha^j(m)) = 0 for |j|<=6, and by (1),(2)
    J = sum_j alpha^j(m) T lies in ker ev_1 (proper), so S fails at (w-1, u+v, 0) for this H;
(4) control: h = mu1+z gives ev_1(m) != 0."""
import random
from ring_rp import El, mono, gens
p = 2; G = gens(p); w, wi, z, zi, u, v, mu1, mu2 = (G[k] for k in ('w','wi','z','zi','u','v','mu1','mu2'))
def alpha(t, j):
    r = t
    for _ in range(abs(j)):
        r = (w * r * wi) if j > 0 else (wi * r * w)
    return r
def ev1(t):
    c = {}
    for (m1, m2, x1, x2, l, n), val in t.c.items():
        assert n == 0
        k = (m1 - l * x1, m2 - l * x2, x1, x2, 0, 0)
        c[k] = (c.get(k, 0) + val) % p
    return El(c, p)
def theta_inv(c):  # z^{-1} c z
    return zi * c * z
random.seed(3)
def rnd():
    return El({(random.randint(-2,2),random.randint(-2,2),random.randint(-2,2),random.randint(-2,2),random.randint(-2,2),0):1 for _ in range(5)}, p)
for _ in range(30):
    t, c = rnd(), ev1(rnd())  # c in C1
    assert (ev1(t * c) - ev1(t) * c).iszero()
    assert (ev1(t * z) - theta_inv(ev1(t))).iszero()
    assert (ev1(alpha(t, 1)) - alpha(ev1(t), 1)).iszero()
print("(1),(2) ev_1 right-linear, theta-twisted, alpha-equivariant: OK")
for name, h in (("mu1*(1+z)", mu1 * (1 + z)), ("mu1+z", mu1 + z)):
    phi = h * (u + v); m = alpha(phi, -1) - phi
    vals = [ev1(alpha(m, j)).iszero() for j in range(-6, 7)]
    print(name, "ev_1(alpha^j m)=0 for all |j|<=6:", all(vals), "| ev_1(m) =", ev1(m))
