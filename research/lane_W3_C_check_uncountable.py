"""Exact checks for the W3-C-Dinf-uncountable note (sympy, exact arithmetic).
Run: python3 -I check_uncountable.py
(A) DI-29 identities with a SYMBOLIC lambda (hence valid for every lambda in any
    char-0 field, e.g. C): commutative identities in Q[x1,x2,lambda].
(B) Partial-fraction independence used in Theorem 1.
(C) Reversed-polynomial identity used in Proposition 2 (generic point).
"""
import sympy as sp
x1,x2,lam,s=sp.symbols('x1 x2 lam s')
n=0
def ok(c,msg):
    global n
    assert c,msg; n+=1
d=x1*(x1-1); f=1-x1; g=x2+x1-x1*x2; b=x1
ok(sp.expand(f*b+d)==0,"fb=-d")
ok(sp.expand(g*x1+f*(x1+1-x1*x2)-1)==0,"1=gx1+f(...)")
ok(sp.expand(g*x1+d*(x2-1)-x1)==0,"x1=g x1+d(x2-1)")
ok(sp.expand(f+lam*g-((1+lam*x2)+x1*(lam-1-lam*x2)))==0,"f_lam form")
ok(sp.expand(g-(f*x2+x1))==0,"g=f x2+x1, r0=x2")
# functional p0(0,-1/lam) kills generators x1 and 1+lam x2, value 1 at 1 (char 0, lam!=0)
ok(sp.simplify((1+lam*x2).subs({x1:0,x2:-1/lam}))==0,"functional kills 1+lam x2")
# (B) sum c_i prod_{j!=i}(1+l_j s) at s=-1/l_i equals c_i prod_{j!=i}(1-l_j/l_i)
for m in range(2,6):
    ls=sp.symbols('l0:%d'%m); cs=sp.symbols('c0:%d'%m)
    p=sum(cs[i]*sp.prod([1+ls[j]*s for j in range(m) if j!=i]) for i in range(m))
    for i in range(m):
        v=sp.simplify(p.subs(s,-1/ls[i])-cs[i]*sp.prod([1-ls[j]/ls[i] for j in range(m) if j!=i]))
        ok(v==0,"partial fraction")
# (C) (1+s*phi)Psi(s)=p(s) with Psi_j=sum_{i<=j}(-phi)^{j-i}p_i forces q(phi)=0,
#     q(t)=sum_{i<=M+1} p_i (-t)^{M+1-i} = (-t)^{M+1} p(-1/t)
ph=sp.symbols('phi')
for M in range(0,5):
    ps=sp.symbols('p0:%d'%(M+2))
    P=sum(ps[i]*s**i for i in range(M+2))
    Psi=[sum((-ph)**(j-i)*ps[i] for i in range(j+1)) for j in range(M+1)]
    lhs=sp.expand((1+s*ph)*sum(Psi[j]*s**j for j in range(M+1)))
    q=sum(ps[i]*(-ph)**(M+1-i) for i in range(M+2))
    ok(sp.expand(lhs-(P - q*s**(M+1)))==0,"recursion residue")
    ok(sp.expand(q-sp.expand((-ph)**(M+1)*P.subs(s,-1/ph)))==0,"reversal")
print("PASS",n,"assertions")
