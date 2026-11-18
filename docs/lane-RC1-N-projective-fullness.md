# Fullness as the generator number of a projective trace ideal

Task RC1-N / DISCOVER. Written reduction, not a proof of width two.

Let R be a nonzero unital ring. Suppose d in R is full and left
multiplication by d is injective. Explicitly, these hypotheses mean

    RdR=R,                  dr=0 implies r=0.

The first equality denotes finite sums of products. In particular both
hypotheses hold for a nonzero element of a simple domain, without an Ore
or Noetherian hypothesis, and for a regular element of a simple ring.
Put A=dR and let

    P_d={x in R : xA is contained in A}

be its left idealizer. Choose any unital intermediate subring

    A is contained in T is contained in P_d.

All modules below are right modules. For j>=1 let w_d(j) be the least q
for which there are matrices over R satisfying

    I_j=U(d I_q)V,       U in M_{j,q}(R), V in M_{q,j}(R).

Let mu_T(M) denote the least number of generators of a right T-module M.

## Theorem

The module A_T is finitely generated, projective and faithful. Its trace
ideal is A, and

    End_T(A) is isomorphic to R,
    mu_T(A^j)=w_d(j) for every j>=1.                       (1)

Endomorphism multiplication means composition. The displayed isomorphism
sends a in R to the map dr |-> dar, not to left multiplication by a on
the embedded ideal A.

Projectivity, faithfulness and the endomorphism identification remain
true for any unital subring T of R containing A. The assumption T subset
P_d is needed for the trace statement and the generator-number identity.

## Proof

The product of dr and ds is d(rds), so A is a subring and a right ideal
of R. Its left idealizer P_d is a unital subring containing A. The
assumption T subset P_d makes A a two-sided ideal of T, and TA=A.

Fullness gives a finite expression

    1=sum_{ell=1}^m a_ell d b_ell.                         (2)

It follows that A^2=A: every dr is the sum of
(d a_ell)(d b_ell r), and the reverse inclusion follows from A being a
subring.

Define x_ell=d a_ell in A and define

    phi_ell:A -> T,    phi_ell(dr)=d b_ell r.

This is well-defined because injectivity of left multiplication by d
makes r unique. It is right T-linear and takes values in A subset T.
For every dr in A, equation (2) gives

    sum_ell x_ell phi_ell(dr)
      =d(sum_ell a_ell d b_ell)r=dr.

Thus (x_ell,phi_ell) is a finite dual basis, proving that A_T is finitely
generated projective. If At=0 for t in T, then dt=0, hence t=0; this
proves faithfulness. For any right T-linear phi:A->T, A^2=A gives
phi(A)=phi(A)A, which is contained in TA=A. The inclusion A->T is itself
such a map, so the sum of the images of all these maps, the trace ideal,
is exactly A.

Next, every T-linear f:A->A is automatically R-linear. Indeed, for
a in A express a=sum_i a_i b_i with a_i,b_i in A. For r in R, each
b_i r belongs to A, hence to T. Consequently

    f(ar)=sum_i f(a_i b_i r)
         =sum_i f(a_i)b_i r=f(a)r.                         (3)

Conversely every R-linear map is T-linear. Left multiplication by d is
an R-module isomorphism R_R -> A_R. Transporting End_R(R_R)=R through
this isomorphism gives End_T(A)=End_R(A) isomorphic to R with the stated
formula. This argument requires A subset T subset R, but not T subset
P_d, and uses no Ore condition.

Suppose q columns x_ell generate A^j over T. Write their entries as
x_{i,ell}=d u_{i,ell}, giving U=(u_{i,ell}). Since A^j A=A^j and TA=A,
these same columns generate A^j with coefficients in A, not merely T.
In particular each column d e_s is a sum of the x_ell with coefficients
d v_{ell,s}, giving V in M_{q,j}(R). Thus

    d I_j=(d I_j)U(d I_q)V.                               (4)

Injectivity of left multiplication by d, applied entrywise, gives
I_j=U(d I_q)V. Therefore w_d(j)<=mu_T(A^j).

Conversely suppose I_j=U(d I_q)V. For every column r in R^j,

    (d I_j)r=(d I_j)U(d I_q)Vr.

The q columns of (d I_j)U belong to A^j and the entries of (d I_q)Vr
belong to A, hence to T. These columns generate A^j, proving the reverse
inequality in (1). Finiteness follows also by applying (2) diagonally.
QED.

## Domain unitization

If R is a simple domain and k is a central subfield, T=k+dR satisfies
the theorem's hypotheses. If d is not a unit, A is the unique nonzero
proper two-sided ideal of T and T/A is isomorphic to k.

Indeed A is simple as a possibly nonunital ring: for every a!=0 in A,
the element ad is nonzero, so

    A a A=d R a d R=d(R(ad)R)=dR=A.

If J is a nonzero two-sided ideal of T, choose z!=0 in J. Then dz is
nonzero and belongs to J intersect A. Hence A subset J. If d is not a
unit, A is proper and A intersect k=0: a nonzero scalar in dR would
give d a right inverse, hence a two-sided inverse in a domain. Thus
T/A=k, proving the assertions. These structural assertions are already
in the [rank-one source note](lane-W32-R-rank-one-domain.md).

If in addition R is right Ore, its quotient division ring gives
w_d(j)>=j by matrix rank. In the unit case equality holds. No lower
rank bound is claimed for an arbitrary ring in the theorem.

## Scope and relation to the existing reduction

The scalar identity mu_T(A)=w_d(1) in the domain unitization already
occurs in the [rank-one source note](lane-W32-R-rank-one-domain.md). The theorem records the
all-j equality, explicit projective dual basis, automatic R-linearity,
and endomorphism identification under weaker hypotheses, also allowing
all intermediate idealizer subrings. No claim of literature novelty is
made.

For simple right Noetherian R and regular d, the existing
[asymptotic fullness theorem](lane-W33-F-amplified-fullness.md)
says mu_T(A^j)/j tends to one. It does not give
mu_T(A)<=2. Projectivity is automatic from finite fullness, so cannot
supply the missing extraction by itself. Although End_T(A) is
Noetherian in this case, T itself need not be Noetherian (the second
Weyl algebra example in the rank-one-domain note gives a counterexample).

The first missing inference for this route is an actual theorem forcing
mu_T(A)<=2 in the stated projective trace-ideal situation when R is
simple right Noetherian. This is ordinary two-sided fullness, with both
left coefficients free. Its universal validity suffices for G1 by
[ordinary two-term reduction](lane-W32-G-ordinary-fullness.md); it does not by itself provide the
prescribed first coefficient required by G3. No width-two theorem is
proved here.

The idealizer restriction in (1) is substantive. In R=A_1(Q), with
px-xp=1 and d=x, taking T=R gives mu_T(dR)=1. But w_x(1)=2:
the commutator identity gives two terms, whereas one term axb=1 is
impossible by additivity of Bernstein degree for nonzero products.
Here p does not belong to P_x. Thus the generator equality cannot be
extended to arbitrary intermediate subrings containing dR.
