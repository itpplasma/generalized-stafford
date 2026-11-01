"""Polynomial identities for the worked check in bilateral-merge-proof.md, Section 4.
All elements lie in the commutative subring Q[x1,x2] of A_2(Q), so commutative
arithmetic is exact there. Run: python3 -I check_bilateral_merge.py
"""
import sympy as sp

x1, x2, lam = sp.symbols('x1 x2 lam')
d = x1*(x1-1)
f = 1 - x1
g = x2 + x1 - x1*x2
b = x1
checks = {
    "g = f*x2 + x1": sp.expand(g - (f*x2 + x1)) == 0,
    "g = x2 + x1*(1-x2)": sp.expand(g - (x2 + x1*(1-x2))) == 0,
    "g = 1 + (x1-1)*(1-x2)": sp.expand(g - (1 + (x1-1)*(1-x2))) == 0,
    "f*b = -d": sp.expand(f*b + d) == 0,
    "1 = f + g*b + d*(x2-1)": sp.expand(f + g*b + d*(x2-1) - 1) == 0,
    "x1 = g*b + d*(x2-1)": sp.expand(g*b + d*(x2-1) - x1) == 0,
    "comaximal: x1 - (x1-1) = 1": sp.expand(x1 - (x1-1)) == 1,
    # f + lam g = f*(1 + lam*x2) + lam*x1  (so f+lam g = f(1+lam r0) mod x1R, r0 = x2)
    "f+lam g = f(1+lam x2) + lam x1": sp.expand(f + lam*g - (f*(1+lam*x2) + lam*x1)) == 0,
    # f is 1 mod x1 and 0 mod (x1-1)
    "f mod x1 = 1": sp.expand(f.subs(x1, 0)) == 1,
    "f mod x1-1 = 0": sp.expand(f.subs(x1, 1)) == 0,
}
for k, v in checks.items():
    print(("PASS " if v else "FAIL ") + k)
assert all(checks.values())
print("ALL PASS", len(checks))
