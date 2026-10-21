# Stafford identities from localizations of bounded weight

This theorem supplies a common argument for
[centrally finite domain symbols](central-finite-symbols.md) and
[coordinate localizations](coordinate-producer.md). Its hypotheses concern
actual Ore fraction rings and finite-length modules at the largest surviving
weight. They contain no generation or prescribed-source assumption.

## 1. Localization hypotheses

Let R be a simple right Ore domain containing an infinite central field k.
For each eta in an index set Lambda, let

    T_eta = R S_eta^(-1)

be an injective right Ore fraction ring, and assign it an integer weight
w_eta in {0,...,N}. The index set itself may be infinite. Each T_eta is a
simple domain: a nonzero ideal contains a nonzero fraction, hence its
nonzero numerator, and its contraction to R contains 1.

For a nonzero right ideal I of R define

    A(I) = {eta : I T_eta != T_eta},
    delta(I) = max {w_eta : eta in A(I)},

with delta(I)=-infinity when A(I) is empty. Assume:

1. **Faithfulness:** A(I) is empty exactly when I=R.
2. **Finite top:** if delta(I)=e>=0, the set
   A_e(I)={eta in A(I): w_eta=e} is finite, and each
   T_eta/I T_eta for eta in A_e(I) has finite length over T_eta.

Equivalently, when delta(I)<=e, its active weight-e localizations form a
finite family of finite-length quotients; this family is empty if delta(I)<e.
No finite-length assertion is required at lower weights. If I is contained
in K, then A(K) is contained in A(I), so delta(K)<=delta(I).

## 2. The algebraic source-selection input

An admissible test consists of a simple nondivision right fraction ring T of
R, a finite-length cyclic right T-module V with specified generator v, a
nonzero b in R, and z in V. A source F satisfies it when

    (z + v(Fb)) T = V.

[Finite simultaneous source selection](proof-source-descent.md#4-one-test-finitely-many-tests-and-affine-sources)
proves that, for every finite list of these tests, every a!=0 and every B,
some F=B+Ha satisfies them all. It is a ring-theoretic theorem proved from
[Schur-space escape](proof-source-descent.md#2-no-finite-rank-traps-complete-algebraic-proof),
finite interpolation and
[central pencils](proof-source-descent.md#1-finite-pencils-including-quantitative-versions).
It does not assume the localization hypotheses or the Stafford identity.
Element-wise dimension reduction and prescribed-right-tail affine
unimodularity are prior (Stafford 1977, Proposition 2.1, pp.247–249,
and Theorem 4.1, pp.254–255), with their separate hypotheses.

We also use two consequences of the pencil argument. If v generates a
finite-length module, v+alpha u generates it outside finitely many alpha in k.
If e generates it, vL=0 and e=vB+uL, the same conclusion holds for
v+alpha u. The latter is the activated pencil; all displayed coefficients
act on the right.

## 3. Colon support union

Let d!=0 and F,G belong to R. Choose L!=0,C with FdL=dC by the right Ore
property; when F=0 take L=1,C=0. Set

    I   = dR + FdR,
    I_1 = dL R + GdL R,
    J   = {d y + Fd s : y,s in R and Gd s in dR}.

Then J is a right ideal and dR is contained in J, which is contained in I.
For every central alpha,

    J is contained in I' = dR + (F+alpha G)dR,

because Gd s=d c gives

    d y+Fd s = d(y-alpha c)+(F+alpha G)d s.

For any fraction ring T in the family, suppose IT=T and I_1T=T. Choose

    d a+Fd b=1,       d c+Gd L z=1.

Writing v=Fd and w=Gd, put

    beta    = b-L z w b,
    alpha_0 = a+C z w b,
    alpha_1 = -c w b.

Direct expansion, using vL=dC, gives

    d alpha_0+v beta=1,       d alpha_1+w beta=0.

Clear one common right denominator s from these three coefficients. The
resulting equations in R are

    s=d A_0+Fd S,       Gd S=-d A_1.

Thus s belongs to J and is a unit in T, proving JT=T. Consequently

    A(J) is contained in A(I) union A(I_1),
    delta(J) <= max(delta(I),delta(I_1)).

This calculation proves the needed union directly; it invokes no equality
between localization and an intersection. See also the
[original colon calculation](proof-source-descent.md#6-colon-support-union-with-exact-noncommutative-identities).

## 4. The theorem and synchronized induction

**Theorem (S1).** Under the localization hypotheses, for every d!=0 there
are H,U,V in R such that

    1 = dU + HdV.

By [Corollary 4 of the elementary module mechanism](proof.md#2-the-elementary-module-mechanism),
this is equivalent to the full affine statement: for all d,a!=0 and B in R,
there are H,U,V in R such that

    1 = dU + (B+Ha)dV.

**Proof.** We prove the affine statement with additional carried tests,
which in particular gives S1 by taking a=1 and B=0.
Carry an arbitrary finite admissible test list Omega. Let P_h
assert that every input (d,a,B,Omega) has F=B+Ha satisfying Omega and

    delta(dR+FdR) <= N-h.

P_0 follows from simultaneous source selection and the weight bound. Suppose
P_h holds and e=N-h>=0. Its first application gives F and I=dR+FdR with
delta(I)<=e. Choose FdL=dC, L!=0. For each eta in A_e(I), include the test

    (T_eta, T_eta/I T_eta, 1-bar, dL, 0).

This list is finite and its modules have finite length: if it is nonempty,
delta(I)=e. Its rings are nondivision, since the nonzero element d belongs
to the proper right ideal I T_eta and therefore is not a unit. Its tail dL
is nonzero.

A second application of P_h, now to (dL,a,0,new tests), gives G=H_2 a and
I_1=dL R+GdL R with delta(I_1)<=e. It need not carry Omega. Form J from
Section 3. Then delta(J)<=e. If delta(J)<e, the first F already suffices,
since J is contained in I and delta(I)<=delta(J).

Otherwise delta(J)=e. For each eta in the finite set A_e(J), consider

    M=T_eta/JT_eta,       v=Fd-bar,       u=Gd-bar.

This module has finite length, 1-bar generates it, and d-bar=0. If IT_eta=T_eta,
then v generates M, so its ordinary pencil v+alpha u generates outside a
finite set. If IT_eta is proper, eta belonged to A_e(I). Its test from the
second application supplies

    1=d beta_0+Fd beta_1+Gd L beta_2.

Hence in M,

    1-bar=v beta_1+u L beta_2,       v L beta_2=0,

the last equality following from FdL=dC. The activated pencil therefore
makes v+alpha u generating outside finitely many alpha.

The old tests Omega are preserved outside finitely many alpha by ordinary
pencils, since F already satisfies them. Choose one alpha avoiding the
finite union of all exceptional sets and put

    F'=F+alpha G=B+(H+alpha H_2)a.

It satisfies Omega. At every active weight-e localization of J, generation
in M gives I'T_eta=T_eta for I'=dR+F'dR. Every other weight-e localization
already has JT_eta=T_eta and therefore also I'T_eta=T_eta. Since J is
contained in I', delta(I')<=e; absence of surviving weight-e localizations
forces delta(I')<e. This proves P_(h+1).

After N+1 steps delta(I')=-infinity, so I'=R by faithfulness. Membership of
1 in this actual right ideal gives the stated U,V in R. QED.

The synchronized weight ensures that every old localization needed during
the second step was already included in its finite test list. No nesting
theorem for minimal primes is used. The opposite identity follows by
applying the theorem to the opposite ring when it has the corresponding
localization family.
Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is constrained affine source selection and synchronized one-slot
gluing across weighted fraction rings; later literature remains unchecked.

## 5. Centrally finite symbols supply the hypotheses

Suppose the actual associated graded domain G is finite over its graded
center Z, which is commutative Noetherian of finite Krull dimension N.
The [central-symbol construction](central-finite-symbols.md#2-good-filtrations-and-central-symbol-ore-denominators)
gives actual fraction rings T_p, indexed by p in Spec Z. Set

    w_p=dim(Z/p),       X(I)=Supp_Z(G/gr I).

[Exact detection](central-finite-symbols.md#4-concrete-central-support-and-exact-detection)
says IT_p is proper precisely when p belongs to X(I). Empty support forces
gr I=G and then I=R by lifting the degree-zero unit. Thus faithfulness holds,
and delta(I)=dim X(I).

If an active p has maximum weight e, it is minimal in X(I). Indeed, a
strict inclusion q contained in p gives

    dim(Z/q) >= dim(Z/p)+1

by adjoining q below a chain above p. Finite Krull dimension makes the
integer supremum attainable; no catenarity assumption is needed. Such a q
in X(I) would contradict maximality of e. There are only finitely many
minimal support primes, and the
[minimal-support producer](central-finite-symbols.md#5-minimal-central-support-gives-finite-length-producer-proof)
gives finite length at each. This proves the finite-top hypothesis.

The commutative-symbol theorem is the case G=Z. The coordinate alternative
below uses a finite family from the outset and does not require symbols or
a growth-dimension comparison.
