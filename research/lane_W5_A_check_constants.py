# Exact check (finite instances): for P=[[2,1],[1,1]], the exponent matrix of z^a w^b on the
# torus (mu1,mu2,u1,u2) is [[P^b, a P^b],[0, P^b]]; for b != 0 its characteristic polynomial
# has no cyclotomic factor (no root-of-unity eigenvalue), so L1^{conj by z^a w^b} = F_p (Lemma 1.2).
# For b = 0 (a != 0) eigenvalue 1 occurs (constants K).  Also checks that z and w matrices commute.
import sympy as sp
P = sp.Matrix([[2,1],[1,1]]); I2 = sp.eye(2); Z2 = sp.zeros(2)
Wm = sp.BlockMatrix([[P,Z2],[Z2,P]]).as_explicit()
Zm = sp.BlockMatrix([[I2,I2],[Z2,I2]]).as_explicit()
assert Wm*Zm == Zm*Wm
x = sp.symbols('x')
cyclo = [sp.cyclotomic_poly(n, x) for n in range(1, 13)]   # degree-4 char poly: only n with phi(n)<=4 matter
for a in range(-3,4):
    for b in range(-3,4):
        M = (Zm**a)*(Wm**b) if a>=0 else (Zm.inv()**(-a))*(Wm**b)
        assert M == sp.BlockMatrix([[P**b, a*P**b],[Z2, P**b]]).as_explicit()
        cp = M.charpoly(x).as_expr()
        bad = any(sp.rem(cp, c, x) == 0 for c in cyclo)
        assert bad == (b == 0), (a,b)
print("PASS: z^a w^b (|a|,|b|<=3) has a root-of-unity eigenvalue iff b == 0")
