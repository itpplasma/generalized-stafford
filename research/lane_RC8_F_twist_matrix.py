"""Exact checks of the lattice facts used in docs/lane-RC8-F-twist-invariance.md.

Checks, over Q and Z:
1. the exponent matrix A of tau on u-monomials of S is M_3;
2. tau is compatible with the q-commutation form c(a,b) = a x b, i.e.
   T (a x b) = (A a) x (A b) with T the exponent action of tau on q;
3. det A = 1, char poly t^3 - t - 1, discriminant -23, irreducible;
4. char poly of A^k irreducible over Q for 1 <= k <= KMAX (finite range;
   the note proves all k).
"""
import sympy as sp

KMAX = 60
t = sp.symbols("t")

# tau(u1)=u2, tau(u2)=u3, tau(u3)=u1 u2: columns are exponent vectors.
A = sp.Matrix([[0, 0, 1], [1, 0, 1], [0, 1, 0]])
# tau(q1)=q1^-1 q2, tau(q2)=q3, tau(q3)=q1 on exponent vectors of q.
T = sp.Matrix([[-1, 0, 1], [1, 0, 0], [0, 1, 0]])

e = [sp.Matrix([1 if i == j else 0 for i in range(3)]) for j in range(3)]
for a in e:
    for b in e:
        assert T * a.cross(b) == (A * a).cross(A * b), (a, b)
assert T == A.inv().T

assert A.det() == 1
cp = A.charpoly(t).as_expr()
assert sp.expand(cp - (t**3 - t - 1)) == 0
assert sp.discriminant(cp, t) == -23
assert sp.Poly(cp, t).is_irreducible

for k in range(1, KMAX + 1):
    assert sp.Poly((A**k).charpoly(t).as_expr(), t).is_irreducible, k

print("A = M_3, T = A^{-T}, charpoly t^3-t-1, disc -23, "
      f"A^k irreducible for 1<=k<={KMAX}: OK")
