# Stable finiteness does not make anchoring free

This refutes the free-anchoring part of the programme's C2 conjecture.
The [strict-rank upper bound](affine-projective-comparison.md) holds under
the stated field and principal-quotient hypotheses; this example shows why
its additional term can be necessary.

## 1. The ring, marked element and exact answer

Let A=Q<x,p | px-xp=1>, and R=M_2(A). Put

    a=(x,p),       c=(-p,x)^T,       ac=1,
    e=ca=[[-px,-p^2],[x^2,xp]],      f=I_2-e.

Then e is a nonzero idempotent and

    mu(e)=2,                 mu_anch(e)=3.

A is the first Weyl algebra. Its Bernstein associated graded ring is
Q[x,xi], so A is a domain and is bilateral Noetherian by filtered lifting.
Simplicity also follows directly: commutators with x lower the p-degree
of a nonzero operator, so a nonzero two-sided ideal contains a nonzero
polynomial in x; successive commutators with p then give a nonzero scalar.
Hence R is simple bilateral Noetherian. Every right Noetherian ring is
stably finite: surjective endomorphisms of its finite free right modules
are injective (the ascending kernels of their powers stabilize). Thus XY=I
forces YX=I in every square matrix size over R. No finite-field genericity,
conjectural Weyl result or unpublished Stafford38 input is used.

## 2. Ordinary width is exactly two

Let t_i be the i-th standard column and t_i^T its transpose. Since ac=1,

    (t_i a) e (c t_i^T)=t_i t_i^T=E_ii.

Adding i=1,2 gives a two-term fullness certificate for e.
A one-term certificate A e B=I would make e=I: direct finiteness gives
B A e=I, and multiplication by e yields e=I because e is idempotent.
But e is not I, for example its lower-left entry is x^2!=0. Therefore
mu(e)=2. The general zero-anchor construction gives mu_anch(e)<=3.

## 3. A completely elementary noncyclic kernel

Consider the right A-module K=ker(a:A^2->A). Since ac=1,
A^2=cA direct-sum K and K=f A^2. The displayed generators are the columns

    w_1=(xp+2,-x^2)^T,       w_2=(p^2,1-xp)^T

of f. Both have Bernstein vector-degree two and belong to K.
They are Q-linearly independent, as their first components have distinct
leading monomials xp and p^2.

There is no nonzero member (u,v)^T of K of vector-degree <=1. Indeed write

    u=alpha x+beta p+gamma,    v=delta x+epsilon p+zeta.

PBW normal ordering gives

    xu+pv = alpha x^2+(beta+delta)xp+epsilon p^2
            +gamma x+zeta p+delta.

Its vanishing forces all six scalars to be zero.

If K=wA were cyclic, w!=0 would have vector-degree t>=2. For every
nonzero q in A, deg(wq)=deg(w)+deg(q): choose a nonzero component of w
of maximal degree and use the polynomial-domain associated graded ring.
Since w_1=wq_1 has degree two, t=2 and q_1 is a scalar. Likewise q_2 is
a scalar. This contradicts Q-linear independence of w_1,w_2. Thus K is
not cyclic. In particular it is a nonfree rank-one stably free module;
the noncyclicity proof does not require a classification of Weyl ideals.

## 4. Why anchoring at two is impossible

Suppose I_2=e V_0+H e V_1. For every z in K, multiplication by f gives

    z=f H e V_1 z=(f H c)(a V_1 z).

Here fHc belongs to K, and aV_1z is a scalar in A. Consequently K is
cyclic with generator fHc, contradicting Section 3. Therefore no anchored
two-term certificate exists, and mu_anch(e)=3 exactly.

This disproves the proposed equality even for a simple bilateral
Noetherian Q-algebra and an idempotent marked element. It is distinct
from the previously studied diagonal matrices diag(x I_r,0): the image
of e is free but its specified complementary summand is not cyclic.

## 5. The exact general comparison obstruction for idempotents

For any unital ring S and idempotent q, let P=qS and F=(1-q)S, and write
U <=_summand V when U is isomorphic to a direct summand of V. Then

    mu(q)=min{m>=1 : S <=_summand P^m},
    mu_anch(q)=1+min{n>=0 : F <=_summand P^n}.

An ordinary certificate is precisely a splitting S->P^m->S. An anchored
certificate, after multiplying by 1-q, splits F through P^(m-1).
Conversely a splitting of F through P^n, extended to S by projection,
gives 1=q+sum_i h_i q v_i. These implications require neither simplicity
nor stable finiteness; infinite minima are allowed.

Thus anchoring at the same width asks to cancel the SPECIFIED [P] from
[S]=[P]+[F] <=m[P] in the projective-module monoid. Stable finiteness
forbids infinite absorption but does not supply this cancellation.
If that monoid is cancellative, equality holds for all idempotents;
more generally it holds for all von Neumann regular elements in such a
ring, since dS=qS for an idempotent q and both widths depend only on that
principal right ideal. This includes the cancellative locally matricial
case, but is not a claim about all elements in arbitrary rings.

In the example, e is equivalent to E_11 (factor through the maps a,c),
yet E_11 has anchored width two by

    I_2=E_11+E_21 E_11 E_12.

So algebraic equivalence of idempotents, hence ordinary comparison data,
does not retain the anchored width. The marked embedding matters.

## 6. Checks and scope

The proof above was reconstructed in a separate model audit. An ignored
exact rational PBW oracle verifies the matrix identities and the two-term
ordinary certificate. Its independent Gaussian elimination gives kernel
nullities [0,0,2,5,9,14] in vector degrees 0,...,5. The arguments above,
rather than these finite tests, prove the universal lower bounds.

This makes no novelty claim for the nonfree Weyl module. It refutes neither
S1 for simple domains nor the strict-rank target: here s=2, r=1 and the
predicted upper bound is exactly three. Stable finiteness must be replaced
by an actual cancellation or relative-comparison condition if pursuing a
free-anchoring theorem. Ordinary comparison and the marked complement
must remain separate data.
