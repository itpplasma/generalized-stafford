# Direct quotient descent for the fixed-anchor theorem

31 October 2026. This complete written argument shortens the
[previous compact proof](compact-simple-ring-proof-2026-10-31.md): its descent
uses the auxiliary quotient directly. It needs neither a colon comparison
nor the activated-pencil lemma. Classical finite-stratum facts are the
categorical input. This is not a Lean verification or a priority claim.

All modules are right modules; finite modules are finitely generated.
Dimension means right Gabriel--Rentschler dimension, with dimension -1
assigned to zero when using finite bounds. An element is regular on both
sides.

**Theorem.** Let R be a nonzero simple right Noetherian ring containing an
infinite central field k. Fix a regular nonunit d with finite integer
N=Kdim(R/dR). For every nonzero a and every B there are H,U,V in R with

    1=dU+(B+Ha)dV.                                      (1)

The tail a may be singular. The construction also preserves every finite
list of the tests below in strata 0,...,N. For a unit d the identity is
immediate and tests can be satisfied separately by source selection.

## 1. The categorical input and the elementary source argument

Goldie's theorem makes the regular elements S a right Ore set. Its torsion
category T is hereditary localizing; finite sets of torsion elements have
a common right annihilator in S. For e>=0 let F_e be the exact Gabriel
quotient of T by locally dimension-less-than-e modules, and G_e its fully
faithful right adjoint, taking values in T. Standard finite critical
filtrations give, for Noetherian X in T with dim X<=e,

    length(F_e X)<infinity;       F_e X=0 iff dim X<e.     (2)

The localizing and finite-stratum details are in
[intrinsic finite Krull dimension](intrinsic-finite-krull.md), Sections 1--3,
restricted to T. No functor F_e is applied to R.

A germ w in G_e(V) is epic if F_e(wR) has image V. For finite-length V
this is equivalent, for every simple composition type Q, to injectivity of

    Hom(V,Q) -> G_e(Q),       h |-> G_e(h)(w).             (3)

A proper image has a simple quotient, and a section has no nonzero
subobject killed by F_e. These observations prove the equivalence.
The domain is finite-dimensional over the division ring E=End(Q).
A test (e,V,q,z,b) has finite-length V, epic q, arbitrary z, and regular b;
it asks that z+qfb be epic.

Two elementary facts supply simultaneous affine sources.

First, if W in T has a commuting left division-ring action E, g!=0 and
t!=0, then gRt escapes every finite-dimensional E-space. Otherwise its
finite-dimensional span has a common regular annihilator s, so (gR)ts=0.
Simplicity makes gR faithful, contradicting ts=0. Second, for an injective
E-linear map P from a finite-dimensional space, both P+lambda Q and
Q+lambda P are injective outside finitely many lambda in k. A retraction
of P turns bad nonzero scalars into distinct central eigenvalues of one
finite matrix, whose eigenvectors are linearly independent.

For such P and nonzero t, some H makes P_H(h)=P(h)Ht injective.
Indeed choose H_0 maximizing rank, let Y=im(P_H0), and suppose h_0 is a
nonzero kernel vector. Escape gives H_1 with w=P(h_0)H_1t outside Y.
Choose a section j:Y->dom(P) of P_H0. On j(Y)+E h_0, the map belonging
to H_0+lambda H_1, after rescaling h_0 by lambda^(-1), is

    (y,c) |-> y+cw+lambda P(j(y))H_1t.

Its constant part is injective, so the pencil fact contradicts maximality.

Apply this to the injective maps (3), with t=ab!=0. Ordinary and reversed
pencils combine the finitely many witnesses, preserving earlier injections
and adding the next one. A final reversed pencil incorporates all offsets
z+qBb. Thus some f=B+Ha satisfies every test. The same criterion shows
that every previously epic germ stays epic under an arbitrary ordinary
scalar pencil outside finitely many exceptions.

## 2. The two-call induction, with no colon ideal

For h=0,...,N+1 prove uniformly in nonzero a, B and the finite test list
that some f=B+Ha meets the tests and

    dim(R/[dR+fdR])<=N-h.                                (4)

Source selection proves h=0. Suppose h is established, put e=N-h>=0,
and use it to choose f and I=dR+fdR. If dim(R/I)<e, there is nothing
to change. Otherwise right Ore supplies regular T with fdT=dC.
Primality supplies r with

    a'=adTra!=0,       L=Trad,       fdL=dCrad.

Apply the assertion at h again, with the SAME anchor d, offset zero,
tail a', and the sole new test

    (e,F_e(R/I),q_I,0,d),

where q_I is the section-unit image of 1+I. Write F_2=H_2a', g=H_2a.
The factor order gives

    F_2d=gdL,       Q=dR+gdLR,
    dim(R/Q)<=e,       q_IgdL epic.                      (5)

The last condition says F_e(R/(I+Q))=0. Consequently, in the finite-length
object V=F_e(R/Q), the germ v=q_Qfd is already epic. Put u=q_Qgd.
An ordinary pencil therefore makes v+lambda u epic outside finitely many
scalars. Ordinary pencils also preserve every original test at f+lambda g.

Choose one common good lambda!=0 and put I_lambda=dR+(f+lambda g)dR.
The decisive inclusion is immediate:

    lambda gdL=(f+lambda g)dL-fdL,       Q subset I_lambda. (6)

Here lambda is a central unit. Thus R/I_lambda is a quotient of R/Q,
has dimension at most e, and its F_e-image vanishes by the epic pencil.
Equation (2) lowers its dimension below e. Finally

    f+lambda g=B+(H+lambda H_2)a

retains the affine tail. The second recursive call did not need the old
tests; the final ordinary pencils preserve them. This proves h+1. At
h=N+1 the quotient vanishes, giving (1). QED.

The sole scalar obstruction in this descent is now explicit: an ordinary
pencil has only finitely many bad parameters, and one must choose a good
NONZERO parameter. In finite-field linear algebra, zero can be the only
good scalar; this observation is not a ring counterexample to compression.
The direct inclusion does not itself establish the field-free theorem.

## 3. The infinite-centre intrinsic version

Let R instead be prime right Noetherian with infinite centre C. Let
P:T->A be the intrinsic quotient by modules all of whose finite submodules
have nonzero ordinary two-sided annihilator. Suppose P(R/dR) has finite
intrinsic dimension N. Then the same proof gives, for every a!=0 and B,

    Ann_R(R/[dR+(B+Ha)dR])!=0,                           (7)

and preserves any finite compatible intrinsic test list. Compatibility
means that the product ab in a test is nonzero, or its constant germ is
already epic. No embedded field or finite ordinary dimension is required.

Here are the two changes, including the integral inclusion issue. The
[central-section lemma](universal-frontier-audit-2026-10-31.md#2-integral-scalars-are-enough-for-the-finite-descent)
makes Frac(C) act centrally on every section. Nonzero cyclic submodules
of sections are ordinarily faithful: a nonzero annihilator would place
them in the intrinsic kernel. Thus the same escape and pencil arguments
work, with actual coefficients lambda chosen in the infinite ring C.
All divisions by lambda occur only in the finite-dimensional linear
algebra; every constructed ring coefficient remains integral.

For a nonzero lambda in C, (6) now gives lambda Q subset I_lambda,
rather than necessarily Q subset I_lambda. The kernel of

    R/I_lambda -> R/(Q+I_lambda)

is Q/(Q intersect I_lambda), killed by the nonzero central element lambda.
It vanishes under P. Hence P(R/I_lambda) is isomorphic to
P(R/(Q+I_lambda)), a quotient of P(R/Q). The latter supplies the dimension
bound, and the epic ordinary pencil kills its top stratum exactly as above.
This proves each strict descent step and (7). A zero intrinsic anchor
image is immediate because every residual is its quotient.

Thus both completed finite-dimension theorems admit the direct-quotient
proof. Neither version proves finite-centre activation or descent through
unattained limit-ordinal bounds.
