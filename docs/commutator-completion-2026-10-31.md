# One commutator completes a central row: a uniform order-four theorem

31 October 2026. Standalone algebraic proof. This note does not consume a general Stafford theorem, cancellation theorem, rank-preservation theorem, or a K-theory comparison. The proof is the identity [y+cp,x+ct]=c^2 and three elementary shears. Its historical novelty has not been established.

Let C be ANY nonzero commutative unital ring and R=A_1(C), with pt-tp=1 and t,p commuting with C. This is the ordinary Weyl algebra. PBW p-degree will be called operator order. In characteristic zero it is the usual differential order. This statement about central rows does not assert stable range two for the entire Weyl algebra in positive characteristic.

## 1. The theorem

Let n>=3 and let

    a=(x,y,z_3,...,z_(n-1),c) in C^n

be a unimodular row. Empty middle lists are allowed. There are EXPLICIT matrices E,F over R such that

    EF=FE=I_n,        aE=(0,...,0,1),
    ord(E)<=4,       ord(F)<=4.                              (1)

Thus the kernel of a:R^n->R is free, with basis the first n-1 columns of E and inverse coordinates the first n-1 rows of F. The order bound is independent of n, the dimension of C, Noetherianity, reducedness and characteristic.

Equivalently, if a finite projective C-module P of rank r>=2 satisfies

    P direct_sum C ~= C^(r+1),

then P tensor_C A_1(C) is explicitly free of rank r, using mutually inverse maps of order at most four. The hypothesis is ONE trivial stabilizing line, not an unspecified number of stabilizing summands.

## 2. A squared coefficient witness

The ideal (x^2,y^2,c^2,z_3,...,z_(n-1)) is C. Indeed its radical contains all entries of the unimodular row. We can therefore choose central coefficients alpha,beta,gamma,lambda_j with

    alpha*x^2+beta*y^2+gamma*c^2+sum_j lambda_j z_j=1.         (2)

There is no hidden existence algorithm here: from a specified original Bezout identity, (2) can be computed by expanding its fourth power. Modulo the ideal of the middle z_j, every degree-four monomial in the three remaining summands has a square factor. The difference between the fourth power and 1 is again in that middle ideal. This uses integer polynomial identities and no division.

## 3. The noncommuting two-entry repair

Put

    b_1=x+ct,       b_2=y+cp,
    W=alpha*t^2+beta*p^2+gamma,
    u_1=alpha*(x-ct)-b_2 W,
    u_2=beta*(y-cp)+b_1 W,
    b_j=z_j,       u_j=lambda_j       (3<=j<n).

The Weyl relation gives

    b_2 b_1-b_1 b_2=c^2,
    b_1(x-ct)=x^2-c^2 t^2,
    b_2(y-cp)=y^2-c^2 p^2.

Keeping W on the RIGHT, these identities and (2) yield

    sum_(i<n) b_i u_i=1.                                   (3)

Thus adding ct and cp to only TWO entries absorbs the last central entry c. This is precisely the step unavailable with two commuting auxiliary variables.

The order bounds are ord(b_1)=0, ord(b_2)<=1, ord(u_1)<=3, ord(u_2)<=2; all other b_i,u_i have order zero.

## 4. Three shears give the actual inverse matrices

Write e_ij for matrix units, and define

    S_1=I+e_(n,1)t+e_(n,2)p,
    S_2=I+sum_(i<n) e_(i,n) u_i(1-c),
    S_3=I-sum_(i<n) e_(n,i) b_i.

Each off-diagonal correction has square zero. Consequently its inverse is obtained by changing its sign, and

    E=S_1 S_2 S_3,       F=S_3^(-1) S_2^(-1) S_1^(-1).       (4)

Direct row multiplication gives

    aS_1=(b_1,...,b_(n-1),c),
    aS_1S_2=(b_1,...,b_(n-1),1),
    aE=(0,...,0,1).

This proves every identity in (1). It is not merely a stable-class calculation.

Here is the slightly sharper bound four rather than the crude sum five. Put v=(t,p,0,...,0). In S_1S_2 the first n-1 rows have order at most three; its bottom-right entry is 1+sum v_i u_i(1-c), also of order at most three because p multiplies u_2, whose order is at most two. Multiplication by S_3 adds at most the one order of b_2. Thus ord(E)<=4. The first n-1 rows of F have entries delta_ij+u_i(1-c)v_j and -u_i(1-c), of order at most four. Its last row is exactly a, since aE is the last coordinate row. Hence ord(F)<=4 as well.

## 5. Uniform differential frames on every sphere

For the sphere S^m, m>=2, take n=m+1 and a its ambient coordinate row, so sum a_i^2=1. One can use

    alpha=beta=gamma=1,       lambda_j=z_j.

No coefficient Bezout computation is then needed. Equations (3)-(4) give, in every dimension m>=2, an auxiliary-variable differential frame for the tangent bundle with both maps of order at most four.

Precisely, put Pi=I-a^T a, take A to be the first m columns of E, and take B to be the first m rows of F multiplied by Pi. Then

    aA=0,       BA=I_m,       AB=Pi.                         (5)

The coefficients are polynomial in the sphere coordinates and t, and differentiation is ONLY in t. The identities are over the algebraic sphere coordinate ring and therefore also hold for smooth sections on S^m times the auxiliary real line.

This is different from the older tangent-S^2 certificate using derivatives in the sphere directions. It is a dimension-independent auxiliary-variable construction. It does not give an ordinary pointwise tangent frame on S^m.

The exact checker `research/verify_short_completion.py` replays the m=2 formulas by normal-ordering over rational polynomials modulo x^2+y^2+z^2=1. The proof above, rather than that finite check, establishes all dimensions and arbitrary C.

## 6. Two rigorous boundaries

**Order zero.** For ordinary bundles E,F over a commutative coefficient ring, mutually inverse order-zero matrices over C[t] give an ordinary bundle isomorphism by evaluation at t=0. Conversely an ordinary bundle isomorphism is already order zero. Thus genuinely nonisomorphic bundles cannot be differentially identified with BOTH maps of order zero. This does not assert that four is the optimal bound in (1).

**No finite-order unitary shortcut.** On smooth real or complex bundles with positive definite metrics, a differential operator P in t satisfying P^*P=1 must have order zero. If its order were m>0, the coefficient of the highest derivative order in P^*P would be (-1)^m P_m^*P_m, which is nonzero wherever the leading coefficient P_m is nonzero. It cannot equal the order-zero identity. Hence a finite-order differential trivialization of a nontrivial bundle cannot at the same time be a unitary change of variables with its formal adjoint as inverse.

These boundaries make the tradeoff explicit: one commutator permits local differential algebra to bypass a pointwise frame obstruction, but not while preserving a positive Hilbert norm in that manner. No numerical advantage or bound on conditioning is asserted.

## 7. What is and is not finished

The one-line-stabilization theorem and its order-four construction are complete elementary derivations. They are independent of the newest conditional coefficient theorems. The full equivalence between arbitrary stable equivalence and finite-order differential equivalence for all rank-at-least-two bundles still uses the repository's broader cancellation theorem. We have NOT proved an order-four bound in that larger setting.

Likewise this is not a unitary stabilization theorem, a rank-one cancellation theorem, a result on arbitrary noncentral rows, or a general theorem about D(Y). It only adjoins one commuting-coefficient Weyl pair.

The field-case stable-range and row-completion lineage is classical Stafford theory; see Bellamy, https://doi.org/10.1112/jlms.70373, and the constructive Stafford work of Quadrat--Robertz, https://chercheurs.lille.inria.fr/aquadrat/Stafford.html. The exact central-row formulation and displayed low-order formulas need historical comparison. Their shortness is not itself evidence of novelty. No new Lean or independent human verification is claimed.