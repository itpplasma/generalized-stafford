from fractions import Fraction as F
from math import comb, factorial

def clean(a):
    return {m:c for m,c in a.items() if c}

def add(*args):
    out={}
    for a in args:
        for m,c in a.items(): out[m]=out.get(m,F(0))+c
    return clean(out)

def scale(q,a):
    return clean({m:F(q)*c for m,c in a.items()})

def mul(a,b):
    out={}
    for (i,j),u in a.items():
        for (k,l),v in b.items():
            for s in range(min(j,k)+1):
                m=(i+k-s,j+l-s)
                out[m]=out.get(m,F(0))+u*v*comb(j,s)*(factorial(k)//factorial(k-s))
    return clean(out)

one={(0,0):F(1)}
x={(1,0):F(1)}
p={(0,1):F(1)}
pm=add(p,scale(-1,one))
c=mul(p,pm)
comm=lambda a,b:add(mul(a,b),scale(-1,mul(b,a)))
assert comm(p,x)==one
assert comm(pm,x)==one
assert comm(c,x)==add(scale(2,p),scale(-1,one))
assert comm(comm(c,x),x)==scale(2,one)
u=add(scale(-1,mul(c,x)),scale(F(1,2),mul(x,c)))
v=scale(F(1,2),mul(x,x))
assert add(mul(x,u),mul(c,v))==one
y0=scale(-1,mul(p,x))
y1=c
z0=add(x,y0)
z1=c
assert y0==mul(p,scale(-1,x))
assert y1==mul(p,pm)
assert z0==mul(pm,scale(-1,x))
assert z1==mul(pm,p)
assert add(mul(pm,x),scale(-1,mul(x,pm)))==one
assert add(mul(p,x),scale(-1,mul(x,p)))==one
assert add(y0,mul(x,p))==scale(-1,one)
print('PASS: 12 exact PBW identities, with rational coefficients and no truncation.')

# The two idealizer conditions have different sides.
x2=mul(x,x)
x4=mul(x2,x2)
q=mul(p,x2)
assert mul(q,x2)==mul(x2,add(mul(x2,p),scale(4,x)))
assert {m:c for m,c in mul(p,x2).items() if m[0]==0}=={}
assert {m:c for m,c in mul(p,q).items() if m[0]==0}==scale(2,one)
print("PASS: 3 exact sidedness-control identities.")

"""Exact F_2[z] checks for the explicit R_P recovery-pencil control."""

def f2mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out

z = 0b10
g = z ^ 1
pi0 = 0b111       # z^2+z+1
pi1 = 0b1011      # z^3+z+1
product = f2mul(pi0, pi1)
offset = f2mul(pi0, pi0)
assert product == 0b110001       # z^5+z^4+1
assert offset == 0b10101         # z^4+z^2+1
assert offset ^ g == f2mul(z, pi1)
assert product.bit_count() % 2 == 1
for prime in (pi0, pi1):
    assert prime & 1
    assert prime.bit_count() % 2 == 1
assert pi0.bit_length()-1 == 2
assert pi1.bit_length()-1 == 3
print('PASS: exact F_2 factorisations, F(1)=1, and degree-2/3 irreducibility by absence of roots.')
