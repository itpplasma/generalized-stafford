# A fixed-anchor Stafford theorem for simple rings

The [direct-quotient proof](direct-quotient-descent-2026-10-31.md) now proves
the same theorem more briefly. It uses the auxiliary quotient directly and
ordinary scalar pencils, removing the colon comparison and activated-pencil
lemma. This earlier complete proof is retained for its explicit interfaces
and consequences; its theorem has not been withdrawn.

31 October 2026. This is a written proof, not a Lean verification or a
historical-priority claim. All modules are right modules. An element is
regular if multiplication on either side is injective. Krull dimension means
right Gabriel--Rentschler dimension; for finite bounds we assign zero modules
dimension -1.

**Theorem.** Let R be a nonzero simple right Noetherian ring containing an
infinite central field k. Fix a regular nonunit d with
N=Kdim(R/dR) a finite integer. For every nonzero a in R and every B in R
there exist H,U,V in R such that

    1=dU+(B+Ha)dV.                                        (1)

The affine tail a may be singular. The proof also preserves any finite
list of the tests defined below in strata 0,...,N. If d is a unit, (1)
is immediate, and finite tests can first be satisfied independently.

## 1. Finite strata and epic germs

Goldie's theorem makes the regular elements S a right Ore set. Let T be
the category of S-torsion modules. It is a hereditary localizing
subcategory of Mod-R. Finite subsets of its modules have common right
annihilators in S.

For each integer e>=0, take the exact Gabriel quotient F_e of T by modules
locally of Krull dimension less than e, and its fully faithful right
adjoint G_e, whose values lie in T. We use the standard finite-stratum facts:
for Noetherian X in T of dimension at most e,

    F_e(X)=0 iff Kdim X<e;       length(F_e(X))<infinity.   (2)

The localizing property follows from Noetherian intersections, finite lifts
and the exact-sequence maximum formula for dimension. Finite critical
filtrations give the finite-length assertion. Subobjects in the quotient
lift through the adjunction unit. These standard inputs and their proofs
are recorded in [the intrinsic dimension note](intrinsic-finite-krull.md),
Sections 1-3, restricted here to T. In particular we never apply F_e to R.

An element w of G_e(V) is an *epic germ* if the image of F_e(wR) is V.
For finite-length V, this is equivalent to injectivity of every evaluation

    Hom(V,Q) -> G_e(Q),       h -> G_e(h)(w),              (3)

where Q ranges over its simple composition types. Indeed a proper image
has a simple quotient. Conversely a nonzero map to a simple object cannot
kill an epic image. A section object has no nonzero subobject in the
localizing kernel, so vanishing of the localized image is equivalent to
vanishing of the actual evaluation. Hom(V,Q) is a finite-dimensional left
vector space over E=End(Q), of dimension at most length(V).

A test is (e,V,q,z,b), with V finite length, q epic, z in G_e(V), and b
regular. A source f satisfies it if z+qfb is epic. The regularity of b
ensures ab is nonzero even when a is singular.

## 2. Escape and simultaneous affine sources

First let W be any S-torsion module with a commuting left division-ring
action E. If g is nonzero and t in R is nonzero, then gRt is not contained
in any finite-dimensional E-subspace. Otherwise a finite E-basis of its
span has a common regular right annihilator s. Hence (gR)ts=0. The
nonzero R-module gR is faithful because R is simple, so ts=0, contradicting
regularity of s. This proves escape, including for singular t.

We will use the elementary finite-pencil lemma: if P:D->W is an injective
E-linear map with dim_E D finite, then P+lambda Q and Q+lambda P are
injective outside finitely many lambda in k. Choose a left inverse pi of P.
A kernel vector of the first pencil, for lambda nonzero, is an eigenvector
of pi Q with central eigenvalue -1/lambda; for the second it has eigenvalue
-lambda. Distinct central eigenvalues have linearly independent eigenvectors,
so there are only finitely many exceptions. The k-action commutes with E.

Given such an injective P and nonzero t, some H makes

    P_H(h)=P(h)Ht

injective. Choose H_0 maximizing its rank, and suppose h_0 is a nonzero
kernel vector. Escape supplies H_1 with w=P(h_0)H_1t outside
Y=im(P_H0). Choose a section j:Y->D. On j(Y)+E h_0, the map for
H_0+lambda H_1, after rescaling h_0 by lambda^(-1), becomes

    (y,c) -> y+cw+lambda P(j(y))H_1t.

Its constant part is injective. The pencil lemma therefore increases the
maximal rank for a suitable nonzero lambda, a contradiction.

Apply this argument to the injective evaluations at q in (3), with
t=ab. There are finitely many simple types and tests. Combine their
individual witnesses along H_old+lambda H_new: ordinary pencils preserve
earlier injectivity, and reversed pencils establish the new condition.
Thus one H_0 makes every q_i H_0 a b_i epic. A final reversed pencil

    z_i+q_i B b_i+lambda q_i H_0 a b_i

simultaneously incorporates all offsets. A common scalar outside the finite
exceptional union gives f=B+(lambda H_0)a satisfying every test. This proves
finite affine source selection before any dimension induction.

Ordinary epic pencils also follow immediately from (3): if w is epic,
then w+lambda u remains epic outside finitely many scalars.

## 3. The activated pencil

Suppose germs v,u in a finite-length V satisfy vL=0, and v together with
uL has localized image V. The multiplier L may be singular. For each
simple type Q write

    P_0(h)=G_e(h)(v),       Q_0(h)=G_e(h)(u),

and let T_L denote right multiplication by L on G_e(Q). Then T_L P_0=0
and (P_0,T_L Q_0) is injective by joint generation. Put K=ker(P_0) and
choose a complement D_0 in Hom(V,Q). The map

    A:D_0 direct_sum K -> G_e(Q),
    A(h,k)=P_0(h)+Q_0(k)

is injective: apply T_L to a zero value to obtain k=0, then use
injectivity of P_0 on D_0. For lambda nonzero,

    (P_0+lambda Q_0)(h+lambda^(-1)k)
       =A(h,k)+lambda Q_0(h).

The finite-pencil lemma and (3) show that v+lambda u is epic outside a
finite set. No cancellation of L, projectivity in the quotient category,
or lifting of a generator through an epimorphism is used.

## 4. The colon comparison

Suppose fdL belongs to dR, and define right ideals

    I=dR+fdR,             Q=dR+gdLR,
    K={s in R:gds in dR}, J=dR+fdK.

The map r -> gdr+Q identifies R/(K+LR) with the submodule
(dR+gdR)/Q of R/Q. The map r -> fdr+J maps this module onto I/J:
it kills K by definition and LR because fdL belongs to dR. Thus I/J
is a quotient of a submodule of R/Q. The exact sequence with terms
I/J, R/J and R/I gives

    Kdim(R/J) <= max{Kdim(R/I),Kdim(R/Q)}.                 (4)

All these modules are torsion quotients or subquotients of R/dR. Moreover,
for every central lambda,

    J is contained in I_lambda=dR+(f+lambda g)dR.         (5)

Indeed, if gds=dc, then

    dy+fds=d(y-lambda c)+(f+lambda g)ds.

Neither (4) nor (5) requires L to be regular.

## 5. Two recursive calls with the anchor fixed

For h=0,...,N+1 assert, uniformly in a nonzero, B and any finite test
list in strata 0,...,N, that a source f=B+Ha satisfies the tests and

    Kdim(R/[dR+fdR]) <= N-h.                              (6)

The case h=0 is source selection. Suppose the assertion holds at h and
put e=N-h>=0. Its first use gives f and I=dR+fdR. If dim(R/I)<e,
the next assertion already holds.

Otherwise choose a regular T with fdT=dC by right Ore. Since adT is
nonzero and R is prime, choose r in R with

    a'=adTra nonzero,       L=Trad.

Then fdL=dCrad. Apply the assertion at h again, with the SAME anchor d,
offset zero, affine tail a', and the single additional test

    (e,F_e(R/I),q_I,0,d),

where q_I is the image of 1+I under the section unit. Its target has
finite length by (2), q_I is epic, and its right tail d is regular.
Write the resulting source F_2=H_2a' and set g=H_2a. Exact factor order gives

    F_2d=gdL,       Kdim(R/[dR+gdLR])<=e,
    q_IgdL epic.                                         (7)

Form J as in Section 4. Equation (4) gives dim(R/J)<=e. If this
inequality is strict, then dim(R/I)<e because J is contained in I.
Otherwise set V=F_e(R/J), q_J its unit germ, and

    v=q_Jfd,       u=q_Jgd.

Here vL=0. The localized image of v is F_e(I/J), whose cokernel is
F_e(R/I). By naturality, (7) says uL generates that cokernel. Hence v
and uL jointly generate V. The activated pencil makes v+lambda u epic
outside finitely many scalars. Ordinary pencils simultaneously preserve
every original test at f+lambda g; the second recursive call did not
need to carry them.

Choose a common good lambda. By (5), dim(R/I_lambda)<=e. Epicity kills
F_e(R/I_lambda), so (2) improves this bound to less than e. Finally

    f+lambda g=B+(H+lambda H_2)a,

which preserves the original affine tail. This proves the next assertion.
At h=N+1 the quotient is zero. Membership of 1 in dR+fdR supplies U,V
and proves (1). QED.

## 6. Three short consequences

**Torsion compression.** If the principal-quotient hypothesis holds for
every regular nonunit d, then for torsion x,y and every nonzero t choose
a common regular b with xb=yb=0. The theorem gives 1=bU+HtbV. Thus

    z=x+yHt,       zbV=y,       z(1-bVHt)=x.

Every finitely generated torsion module is cyclic. For finitely generated
M, clearing denominators of localized generators gives
mu_R(M)<=mu_Q(M tensor Q)+1. The stronger consumer in
[prime affine generation](prime-affine-generation.md), Sections 2-4, uses
the theorem's singular-tail freedom and matrix transfer to improve this to

    ceil(rho(M)) <= mu_R(M) <= floor(rho(M))+1,

where rho is length over the simple Artinian quotient Q divided by
length_Q(Q). That additional consumer is not reproved here. In particular
nonzero ideals of normalized rank less than one are principal; all ideals
are at most two-generated.

**Dimension at most omega.** If Kdim R<=omega, every regular nonunit d
has finite-dimensional R/dR. The strict chain R>dR>d^2R>... has every
successive factor isomorphic to R/dR, so deviation forces its dimension
strictly below Kdim R. The preceding consequences therefore apply.

**Filtered adapter.** Suppose R is simple over an infinite central field,
with an exhaustive nonnegative multiplicative filtration whose actual
symbols are finite over a central commutative Noetherian finite-dimensional
ring. The [elementary filtered lattice comparison](core-audit-2026-10-31.md#2-an-elementary-filtered-dimension-comparison)
gives bilateral Noetherianity and finite Krull dimension. The theorem and
its opposite apply, even for nonreduced or nondomain symbols. This includes
simple quotients of finite-dimensional enveloping algebras. Simplicity
remains a hypothesis; arbitrary primitive quotients are not thereby simple.

Regularity of the anchor cannot be removed: in M_3(k), a rank-one d makes
every sum dU+FdV have rank at most two. No unrestricted non-FBN-prime TA,
transfinite descent, or canonical-simplicity result is asserted here.
