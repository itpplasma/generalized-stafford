# Exact checks for lane W6-P (sympy). Run: python3 check_lane_P.py
import sympy as sp
m1,m2,u1,u2=sp.symbols('mu1 mu2 u1 u2')
P=sp.Matrix([[2,1],[1,1]]); Pi=P.inv()
def mono(v,a,b): return a**v[0]*b**v[1]
def alpha_inv(f):  # u^x -> u^{P^-1 x}, mu^m -> mu^{P^-1 m}
    return sp.simplify(f.subs({u1:mono(Pi[:,0],u1,u2),u2:mono(Pi[:,1],u1,u2),
                               m1:mono(Pi[:,0],m1,m2),m2:mono(Pi[:,1],m1,m2)},simultaneous=True))
def theta_inv(f):  # u^y -> mu^{-y} u^y
    return sp.simplify(f.subs({u1:u1/m1,u2:u2/m2},simultaneous=True))
# 1) y = (I-P)^{-1} e1 integral
y=(sp.eye(2)-P).inv()*sp.Matrix([1,0]); print("y =",list(y), "det(I-P) =",(sp.eye(2)-P).det())
assert all(sp.Integer(t)==t for t in y)
# 2) non-isotrivial 1-dim quotient of A/(1+u1 w+z)A : e z = e a, e w = e b
for c in [1,2,3]:
    muy=mono(y,m1,m2)
    beta=c*muy-1; a=-c*muy; b=beta/alpha_inv(u1)
    coc=sp.simplify(b*alpha_inv(a)-a*theta_inv(b))      # module axiom e z w = e w z
    ed=sp.simplify(1+b*alpha_inv(u1)+a)                  # e.d = e(1 + b alpha^{-1}(u1) + a)
    print("c=",c,"cocycle residual",coc,"  e.d residual",ed)
    assert coc==0 and ed==0
# 3) constant module for d=1+w+z: e z=e c, e w=e b, b,c in F_p, 1+b+c=0 -> f=1 solves
print("checks passed")
