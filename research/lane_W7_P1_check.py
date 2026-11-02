# Exact checks for lane W7-P1-Fin.  Run: python3 -I check_lane_P1.py
# Field L1 = F_p(mu1,mu2,u1,u2); A_z = L1[z^{+-1}; theta], (sum z^i f_i), f z = z theta^{-1}(f).
# P = [[2,1],[1,1]]: alpha^{-1}: u^x -> u^{P^{-1}x}, mu^m -> mu^{P^{-1}m}; theta^{-1}: u^y -> mu^{-y} u^y.
import itertools, sympy as sp
from sympy.polys.fields import field
from sympy.polys.domains import GF

P = sp.Matrix([[2,1],[1,1]]); Pi = P.inv()

# (1) valuation data: e_+ eigenvector of P^{-T} with eigenvalue lam>1, irrational slope
lam = sp.Rational(3,2)+sp.sqrt(5)/2
ep = sp.Matrix([1, -(1+sp.sqrt(5))/2])
assert sp.simplify(Pi.T*ep - lam*ep) == sp.zeros(2,1)
em = sp.Matrix([1, (sp.sqrt(5)-1)/2])          # P^T e_- = lam e_- (expanding for alpha)
assert sp.simplify(P.T*em - lam*em) == sp.zeros(2,1)
assert not ep[1].is_rational and not em[1].is_rational and lam > 1 and P.det() == 1
print("(1) e_+, e_- irrational; nu_{e+}(alpha^{-1}f)=lam*nu(f), nu_{e-}(alpha f)=lam*nu(f), lam=", lam)

def run(p):
    Lf, m1, m2, u1, u2 = field("mu1,mu2,u1,u2", GF(p))
    def mono(v, a, b): return a**int(v[0]) * b**int(v[1])
    def sub(f, imgs):
        num, den = f.numer, f.denom
        def ev(poly):
            r = Lf(0)
            for mon, co in poly.terms():
                t = Lf(int(co))
                for g, e in zip(imgs, mon): t *= g**e
                r += t
            return r
        return ev(num)/ev(den)
    AI = [mono(Pi[:,0],m1,m2), mono(Pi[:,1],m1,m2), mono(Pi[:,0],u1,u2), mono(Pi[:,1],u1,u2)]
    TI = [m1, m2, u1/m1, u2/m2]
    alpha_inv = lambda f: sub(f, AI)
    theta_inv = lambda f: sub(f, TI)
    # skew Laurent polys: dict i -> coeff (sum z^i f_i)
    def mul(F, G):
        H = {}
        for i, f in F.items():
            for j, g in G.items():
                t = f
                for _ in range(abs(j)):
                    t = theta_inv(t) if j > 0 else None
                H[i+j] = H.get(i+j, Lf(0)) + t*g
        return {k: v for k, v in H.items() if v != 0}
    def add(F, G):
        H = dict(F)
        for k, v in G.items(): H[k] = H.get(k, Lf(0)) + v
        return {k: v for k, v in H.items() if v != 0}
    def amap(F, fn): return {k: fn(v) for k, v in F.items()}
    def rem(F, g):  # right remainder of F (support >= 0) modulo monic g (deg n, support [0,n])
        n = max(g); F = dict(F)
        while F and max(F) >= n:
            k = max(F); c = F[k]
            F = add(F, {kk: -v for kk, v in mul({k-n: Lf(1)}, mul(g, {0: c})).items()})
            # z^{k-n} g c has top coefficient c at z^k (g monic, theta^{-c} irrelevant for top)
        return F
    # (2) existence side for d = w + c(z), c in F_p[z]: V_g = A_z/gA_z, e w = -e c, check
    # the semilinear w-action is well defined (c alpha^{-1}(g) = g c) and commutes with z.
    for c in [{0: Lf(1), 1: Lf(1)}, {0: Lf(1), 1: Lf(1), 2: Lf(1)}]:   # 1+z (d=1+w+z), 1+z+z^2
        cnt = 0
        for n in (1, 2):
            for co in itertools.product(range(p), repeat=n):
                if co[0] == 0: continue
                g = {i: Lf(co[i]) for i in range(n) if co[i]}; g[n] = Lf(1)
                assert add(mul(c, amap(g, alpha_inv)), {k: -v for k, v in mul(g, c).items()}) == {}
                # w on V: (e a) w = -e c alpha^{-1}(a);  z on V: right mult.  Check (v z) w == (v w) z
                W = lambda a: rem({k: -v for k, v in mul(c, amap(a, alpha_inv)).items()}, g)
                Z = lambda a: rem(mul(a, {1: Lf(1)}), g)
                for a in [{0: Lf(1)}, {0: u1}, {0: m1*u2 + 1}] + ([{1: u1/u2}] if n > 1 else []):
                    a = rem(a, g)
                    assert add(W(Z(a)), {k: -v for k, v in Z(W(a)).items()}) == {}
                # e.d = 0 : e + e w + e c' ... for d = w + c : e w = -e c by definition (e.d = 0)
                cnt += 1
        print(f"(2) p={p} c={sorted(c)}: {cnt} constant quotients V_g (n<=2) are A-modules with e.d=0")
    # (3) sanity search: 1-dim quotients of A/(1+w+z)A <-> a in L1 with (1+a)alpha^{-1}(a) = a(1+theta^{-1}a)
    mons = [Lf(1), u1, u2, m1, m1*u1, u1/u2]
    polys = set()
    for k in (1, 2):
        for S in itertools.combinations(mons, k):
            for cs in itertools.product(range(1, p), repeat=k):
                polys.add(sum((Lf(c)*s for c, s in zip(cs, S)), Lf(0)))
    polys = sorted(polys, key=str); sols = set(); tested = 0
    for N in polys:
        for D in polys[:8]:
            a = N/D; tested += 1
            if (1+a)*alpha_inv(a) == a*(1+theta_inv(a)) and a.numer != 0 and (a+1).numer != 0:
                sols.add(str(sp.Rational(int(a.numer.LC), 1)) + '/' + str(int(a.denom.LC)) if a.numer.is_ground and a.denom.is_ground else str(a)); bad = not (a.numer.is_ground and a.denom.is_ground)
                assert not bad
    print(f"(3) p={p}: tested {tested} candidates a; solutions (num/den in F_p) = {sorted(sols)}"
          f" (theory: exactly F_p minus {{0,-1}})")
for p in (3,): run(p)
print("all checks passed")
