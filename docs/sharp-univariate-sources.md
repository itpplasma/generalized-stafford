# Sharp univariate affine sources and finite coefficient extraction

This gives a sharp source bound and a finite coefficient construction for
a univariate input family. No originality or practical efficiency is claimed.
All rings have characteristic zero and [partial,x]=1. Selected derivative
order means the largest exponent of this particular partial in PBW form.

## 1. Exact theorem, including polynomial offsets

Let R=A_n(k), n>=1, let f,g in k[x] be nonzero, with f nonconstant, and
let B in k[x]. In an algebraic closure define m_lambda=ord_lambda f and
M_lambda=ord_lambda(fg), only for roots lambda of f, and put

    r=max_(f(lambda)=0) M_lambda.

In every certificate

    1=fU+(B+Hg)fV

the selected derivative order of H is at least r. The minimum Bernstein
degree of H is also r. Both minima are attained by H=partial^r, with U,V
in the chosen A_1(k) subalgebra; in particular other Weyl pairs are unnecessary.

If k is computable, r and finite original-ring witnesses are computable by
polynomial gcds and finite k-linear algebra, without splitting f. A precise
polynomial witness-degree bound and coefficient system are given in Section 5.
If f is a nonzero constant, take U=f^-1,H=V=0; the positive lower bound is
inapplicable and r need not be defined. General non-polynomial B is excluded.

## 2. Lower bound over arbitrary many Weyl pairs

Extend k to a splitting field K and choose lambda with M_lambda=r. If the
selected derivative order h of H is <r, every term of Hfg has a LEFT factor
x-lambda. Indeed coefficients in PBW form without this partial commute with
x-lambda, and normal ordering can differentiate the factor (x-lambda)^r
at most h times. The terms fU and BfV also have this left factor. Thus the
certificate would put 1 in the proper right ideal (x-lambda)A_n(K), impossible
by PBW form. Hence h>=r and deg_B H>=r. This proves the lower bound even
when witnesses use all other Weyl pairs.

## 3. Explicit right-module decomposition of A_1(K)/fA_1(K)

Write f=c product_lambda(x-lambda)^(m_lambda), d=deg f. Define the right
A_1(K)-module Delta_lambda=K[t] by

    p partial=t p,     p x=lambda p+p'.

The sign is POSITIVE: (p partial)x-(p x)partial=(tp)'-tp'=p.
These actions therefore satisfy the actual Weyl relation [partial,x]=1.
A nonzero polynomial generates Delta_lambda: repeated action by x-lambda
gives a nonzero constant, then partial supplies all powers of t. It is simple.
Its endomorphisms are constants, since the image of 1 must be annihilated
by x-lambda. Thus End(Delta_lambda)=K. A map to Delta_mu requires its image
p to satisfy (mu-lambda)p+p'=0, which has a nonzero polynomial solution only
when mu=lambda. Distinct roots therefore give nonisomorphic simples.

Let W=direct_sum_lambda Delta_lambda^(m_lambda). Send 1 to the vector e
whose lambda-block is (1,t,...,t^(m_lambda-1)). Since f(lambda+D)t^i=0 for
i<m_lambda, this defines a right A_1-map

    Phi:A_1(K)/fA_1(K)->W.

It is an ISOMORPHISM, not only a map onto selected composition factors.
Both sides are free right K[partial]=K[t] modules of rank d; on the source
use 1,x,...,x^(d-1). The entry in row (lambda,i), column j is

    (lambda+D)^j t^i
      =sum_(h=0)^min(i,j) binom(i,h)t^(i-h)(j)_h lambda^(j-h).

The constant Hermite matrix with rows (lambda,h) and columns j has entries
(j)_h lambda^(j-h), interpreted as zero for h>j; it is invertible by
polynomial CRT/Hermite interpolation
modulo product_lambda(x-lambda)^(m_lambda). The displayed matrix is its
product with a block lower-triangular K[t]-matrix having diagonal 1. Hence
it is invertible over K[t], proving Phi is an isomorphism with the correct
right-module orientation.

## 4. Cyclicity of the single prescribed source and descent

Put p=fg and y=1-bar partial^r p. In the explicit model its lambda,i component
is

    y_(lambda,i)=p(lambda+D)t^(r+i).

Writing p(lambda+z)=sum_(j>=M_lambda)c_j z^j, c_(M_lambda)!=0, shows this
component has EXACT degree r+i-M_lambda, with nonzero leading coefficient
c_(M_lambda)(r+i)_(M_lambda). Here r>=M_lambda. Within each lambda-block
these degrees are distinct for i=0,...,m_lambda-1, so those polynomials are
K-linearly independent.

The finite-length generator criterion now proves y is cyclic. A proper
submodule yA_1 in W would have a nonzero simple quotient W/yA_1; its type
must be some Delta_lambda. Every map W->Delta_lambda is a K-linear
combination of the coordinate projections in that block, because of the
endomorphism/Hom calculations above. Killing y would give a nontrivial
K-linear relation among the y_(lambda,i), impossible. Thus yA_1=W and

    fA_1(K)+partial^r fg A_1(K)=A_1(K).

Since the source partial^r and both generators are defined over k, faithful
field extension descends this unit-ideal equality. More explicitly a finite
K-coefficient PBW certificate is a finite linear system over k; consistency
over K implies consistency over k. Section 5 gives a specified finite system.
Choose U_0,V over k with 1=fU_0+partial^r fgV. Since B commutes with f,
put U=U_0-BV to obtain 1=fU+(B+partial^r g)fV. The same A_1 identity embeds
in A_n(k). This proves all assertions about the optimal source.

## 5. A bounded extraction refinement

Let ell be the number of DISTINCT roots of f in a splitting field, and set

    T=r(ell+3)-4 >=0.

There are witnesses with deg_B V<=T and

    deg_B U_0<=r+deg g+T,
    deg_B U<=max(r+deg g+T,deg B+T),

omitting the B term when B=0. These bounds need not be optimal; the power-tail
Euler construction gives smaller bounds in its special case.

Proof. Every polynomial y_(lambda,i) above has degree <=r-1, since
M_lambda>=m_lambda and i<m_lambda. For each root choose the ordinary Hermite
projector h_lambda(x) of degree <=ell*r-1, congruent to 1 modulo (x-lambda)^r
and 0 modulo (x-mu)^r for other roots. On the polynomials of degree <r in
W it isolates the lambda-block exactly, since x acts as mu+D.

On Delta_lambda put Theta=(x-lambda)partial; its right action is tD.
For 0<=a,b<r define

    E_ab=(1/b!)(x-lambda)^b
          product_(j=1)^(r-1-b)(1-Theta/j) partial^a.

It sends t^b to t^a and every other t^j, 0<=j<r, to zero: the initial
b derivatives kill j<b; the middle projector kills 1<=j-b<=r-1-b; for
j=b the first factor gives b!, leaving the final t^a. Its Bernstein degree
is at most b+2(r-1-b)+a<=3r-3. Thus all linear endomorphisms of K[t]_<r
are represented by operators of degree <=3r-3. Since the y_(lambda,i) are
independent, choose such an endomorphism q_lambda sending them to t^i.
Then V_K=sum_lambda h_lambda(x)q_lambda has degree <=T and yV_K=e.
This proves the finite degree bound before any coefficient search.

To COMPUTE r over k, form rad(f)=f/gcd(f,f'). The first j>=0 for which

    gcd(rad(f),p,p',...,p^(j))=1

is precisely r. It is found by j<=deg p. Also ell=deg rad(f), with no
factorization or splitting-field construction. List PBW monomials x^a partial^b
with a+b<=T for V. Expand partial^r pV, reduce each polynomial x-coefficient
modulo f, and equate the resulting remainder to 1. This is one finite linear
system over k, consistent by the bounded V_K construction and field descent.
A solution gives V; coefficientwise division of 1-partial^r pV by f gives
U_0. Its degree bound follows from multiplicativity of the Bernstein degree
in A_1 and deg(partial^r p)=r+deg f+deg g. Finally set U=U_0-BV and verify
both equalities by PBW reduction. No S1 oracle, source enumeration or
irreducible-factor oracle enters this extraction.

## 6. Power tails: explicit linear-degree recovery witnesses

For f=x^m, g=x^s, B=0, m>=1 and s>=0, put M=m+s. The theorem gives
r=M. In this case an Euler-polynomial construction improves the general
recovery bound:

    H=partial^M,   deg_B U<=3m+2s-2,   deg_B V<=2m-2.

Both recovery witnesses have a common coefficient denominator dividing
(2m+s-1)!. Define E=x partial and

    F_m(z)=product_(i=0)^(m-1)(z-i),
    G_M(z)=product_(j=1)^M(z+j).

Then F_m(E)=x^m partial^m and G_M(E)=partial^M x^M. Interpolate the
polynomial v(z) of degree <=m-1 with v(i)=i!/(i+M)!, 0<=i<m. Thus
A(z)=(1-G_M(z)v(z))/F_m(z) is a polynomial of degree <=M-1. The ordered
choices U=partial^m A(E), V=v(E) give the certificate directly. The bounds
follow from deg_B(E)=2. For denominators, the Lagrange summand of v is

    (-1)^(m-1-i) product_(0<=j<m,j!=i)(z-j)
      / [(i+M)!(m-1-i)!].

The two factorial arguments sum to 2m+s-1, so their product divides
Q=(2m+s-1)!. Hence Qv is integral; monic division by F_m shows QA is
integral. Integer Weyl structure constants preserve this denominator.
Increasing the prescribed tail exponent s therefore increases the minimum
source degree by exactly s, despite the unchanged two-summand identity.
The statement makes no optimality claim for the recovery degrees or heights.

For s=0 this specializes to
[the earlier power-coordinate example](effective-construction.md#8-a-sharp-order-model-family-with-much-smaller-explicit-certificates).
