# Stafford identities with a fixed principal anchor

Let `Kdim` denote right Gabriel–Rentschler Krull dimension, defined by ordinal
deviation, with `Kdim(0)=-infinity`. Finite dimension means a nonnegative integer. All
modules and ideals are right-sided.

**Theorem (fixed-anchor affine S1).** Let R be a simple right Noetherian domain
containing an infinite central field k. Fix d!=0 with `N=Kdim(R/dR)` a finite integer.
For every a!=0, every B in R and every finite admissible test list Omega in the
intrinsic strata 0,...,N, there are H,U,V in R such that f=B+Ha satisfies Omega and

    1=dU+(B+Ha)dV.

The strata are the exact Gabriel quotients F_e killing modules locally of dimension
below e. An admissible test is a finite-length object W=F_e(M), where M is ordinary
torsion, an epimorphism q:F_e(R)->W, a nonzero tail b and a map z:F_e(R)->W.
Satisfaction means that z+q(fb) is epic, with multiplication interpreted by
precomposition with left multiplication on R. These are the conventions of the
[categorical theorem](categorical-localization.md#1-quotients-scalars-and-local-tests).

**Corollary.** If `Kdim R<=omega`, the affine S1 identity holds for every d,a!=0 and B
in R. For nonunit d it also carries every finite admissible test list in strata
0,...,Kdim(R/dR). Units satisfy the identity directly; any separately specified finite
admissible tests can first be satisfied by finite affine source selection.

The proof extends the [intrinsic producer](intrinsic-finite-krull.md) to ordinal strata
and replaces the changed-divisor recursion of the [weighted
theorem](categorical-localization.md#6-the-weighted-categorical-theorem) by an induction
which fixes d. No global finite integer bound on R is used. Here N is
Kdim(R/dR), not the global N=Kdim R of the intrinsic finite-Krull note.
The theorem is per d; universal S1 and its module and projective consequences
require the identity for every nonzero scalar input. The corollary supplies
that quantifier. Units lie outside the finite-integer quotient hypothesis,
since their quotient is zero of dimension -infinity; they are handled
directly, after any required finite affine source selection.

## 1. Ordinal strata and finite top length

For ordinal-dimensional Noetherian modules, an exact sequence gives

    0->A->B->C->0,       Kdim B=max(Kdim A,Kdim C).

To prove the upper bound, use transfinite induction on the maximum alpha of the endpoint
dimensions. Intersect a descending chain B_i with A and project it to C, obtaining A_i
and C_i. There are exact sequences

    0->A_i/A_(i+1)->B_i/B_(i+1)->C_i/C_(i+1)->0.

Eventually the endpoint factors have dimensions beta_i,gamma_i<alpha. The inductive
formula at max(beta_i,gamma_i) bounds the middle factor below alpha. At alpha=0 both
endpoint chains eventually stabilize. Monotonicity gives the reverse bound. At a limit
alpha no single smaller bound on all the factors is required.

Thus Noetherian modules of dimension below alpha form a Serre class. Its localizing
extension consists of modules every finitely generated submodule of which has dimension
below alpha. Finite lifts prove quotient closure, Noetherian intersections prove
extension closure, and finite support proves closure under direct sums. The construction
and subobject lifting in the [intrinsic
proof](intrinsic-finite-krull.md#2-the-localizing-kernel-on-all-modules) give exact
Gabriel quotients F_alpha with the same properties; their sections need only be left
exact.
These ordinal kernels C_alpha are classical (Robson 1976, p.162;
Theorem 4.3, p.166, using Gordon–Robson 1974).

Every nonzero ordinal-dimensional Noetherian M has a critical submodule. Choose the
least dimension beta of a nonzero submodule C. If C is not beta-critical, choose C'!=0
with `Kdim(C/C')=beta`; minimality also gives `Kdim C'=beta`. Repeating forever
contradicts deviation beta for C. Repeating the critical-submodule construction in
successive quotients of M gives a strictly ascending filtration. Noetherianity makes
this filtration finite, even when its critical dimensions are infinite ordinals.

If `Kdim M<=alpha`, factors below alpha vanish under F_alpha. Each alpha-critical factor
becomes simple: every nonzero submodule has quotient of dimension below alpha, and
subobject lifting accounts for all subobjects in the quotient category. Consequently

    length F_alpha(M)<infinity,       F_alpha(M)=0 iff Kdim M<alpha.

The vanishing equivalence holds for every finitely generated ordinal-dimensional M. This
extends the [finite critical-filtration
argument](intrinsic-finite-krull.md#3-subobjects-finite-critical-filtrations-and-top-length).
Finite top length is already used by Robson (1976, Theorem 4.3, p.166,
citing Gordon–Robson 1974), with cyclic-top lifting in Propositions 4.1–4.2
(pp.165–166).

For a right Noetherian domain with `Kdim R=alpha` and nonzero nonunit d,

    Kdim(R/dR)<alpha.

Indeed `R strictly contains dR strictly contains d^2R strictly contains ...`.
Cancellation identifies each factor with R/dR. Equality of successive ideals would give
a right inverse of d, hence an inverse in a domain. Monotonicity bounds the factor
dimension by alpha, and deviation along this chain forces strict inequality. For
alpha<=omega each nonzero principal quotient therefore has finite integer dimension,
proving the corollary once the theorem is established.
When R/dR has finite length, S1 is already deducible from Stafford (1977,
Theorem 2.2, p.249), hence is prior in Krull dimension one.

## 2. The mixed-anchor colon lemma

Let d,L!=0 and suppose fdL=dC. Define

    I=dR+fdR,       Q=dR+gdLR,
    K={s in R : gd s belongs to dR},       J=dR+fdK.

**Lemma.** For every exact Gabriel quotient F, `F(R/I)=F(R/Q)=0` implies `F(R/J)=0`.

**Proof.** Put A=F(R), B_0=im F(ell_d), v=F(ell_(fd)), w=F(ell_(gd)), and L_0=im
F(ell_L). Exactness identifies F(K), as a subobject of A, with ker(A --w--> A/B_0). The
second vanishing says `A=B_0+im(wL)`, so w(L_0) maps epically onto A/B_0. The
kernel-image theorem gives `A=F(K)+L_0`. The first vanishing says `A=B_0+vA`. Since
fdL=dC gives vL_0 contained in B_0, we obtain

    A=B_0+vF(K)=im F(J->R).

Thus F(R/J)=0. No projectivity or exact section functor is needed. QED.

Also J is contained in I and in I_lambda=dR+(f+lambda g)dR for every central lambda. If
gd s=dc, the latter inclusion follows from

    dy+fd s=d(y-lambda c)+(f+lambda g)d s.

For the finite intrinsic family F_0,...,F_N, put `delta(X)=max {e : F_e(R/X)!=0}`, with
empty maximum -infinity. Applying the lemma separately in each quotient gives

    delta(J)<=max(delta(I),delta(Q)).

This is the [colon support
argument](categorical-localization.md#5-colon-support-union-by-exactness) with Q
anchored at d, rather than dL.

## 3. Induction with the anchor fixed

Keeping a regular principal generator fixed during shortening is prior
(Stafford 1977, Theorem 2.6, p.251), with dimension-many residual slots.

Every X containing dR has `Kdim(R/X)<=N`, so delta(X)=Kdim(R/X). In particular
delta(X)=-infinity exactly when X=R, since F_0 is the identity. At the largest surviving
e, F_e(R/X) has finite length by Section 1.

Let P_h(d) assert, uniformly for every a!=0, B and finite admissible Omega, that some
f=B+Ha satisfies Omega and `delta(dR+fdR)<=N-h`. [Finite affine source
selection](categorical-localization.md#3-linear-pencils-and-a-source-with-prescribed-tail)
proves P_0(d). Right Noetherian domains are right Ore, as proved in the [intrinsic
construction](intrinsic-finite-krull.md#4-the-localized-regular-object-and-the-categorical-theorem).

Assume P_h(d), with e=N-h>=0. Its first call gives f and I=dR+fdR. If delta(I)<e, the
integer bound already proves the next assertion. Otherwise choose T!=0,C_0 with fdT=dC_0
by right Ore; if f=0 take T=1,C_0=0. Make the exact choices

    L=Tad,       C=C_0ad,       a'=adTa.

Then fdL=dC, and L,a' are nonzero. Add the canonical test q_I:A_e=F_e(R)->F_e(R/I), with
tail d and offset zero. This test is admissible: its target has finite length, and R/I
is ordinary torsion. Indeed right Ore supplies rs=dt!=0 for r!=0, so (r+I)s=0.

Apply P_h(d) a second time, with affine tail a', offset zero and this added test list.
No original test is required in the second call. Write its output

    F_2=H_2a',       g=H_2a,       F_2d=H_2adTad=gdL.

Thus its bounded ideal is exactly Q=dR+gdLR, with delta(Q)<=e. The added test says that
gdL generates F_e(R/I). Section 2 now gives `delta(J)<=e`. If delta(J)<e, J contained in
I makes the first f sufficient.

Otherwise put W=F_e(R/J), a finite-length object, and let v=q_J(fd), u=q_J(gd):A_e->W.
We have vL=0 as a morphism, and exactness identifies coker(v) with F_e(R/I). If that
cokernel vanishes, v is epic. Otherwise the second-call test makes uL epic onto
coker(v), so `[v,uL]:A_e direct_sum A_e->W` is epic.

The [ordinary and activated
pencils](categorical-localization.md#4-ordinary-and-activated-generating-pencils) make
v+lambda u epic outside finitely many scalars. The activated pencil uses exactly vL=0
and [v,uL] epic, with no splitting or lift of a generator. For each simple composition
type of W, applying Hom(-,S) reduces the claim to an injective pencil on a
finite-dimensional End(S)-space. A linear retraction reduces bad scalars to distinct
central eigenvalues, so only finitely many occur. The union over simple types is finite;
zero may be exceptional.

Each old test at f+lambda g is its epic map at f plus lambda times another map, so the
ordinary pencil preserves Omega outside finitely many scalars. Choose lambda in the
infinite field k avoiding all exceptions. Then

    f'=f+lambda g=B+(H+lambda H_2)a

satisfies Omega. Since J is contained in I_lambda, no higher weight can survive; epicity
into F_e(R/J) kills F_e(R/I_lambda). Thus delta(I_lambda)<e, proving P_(h+1)(d). After
N+1 steps detection gives `dR+f'dR=R`, and membership of 1 supplies actual U,V in R.
QED.

## 4. Obstructions to simpler repairs

Take R=A_2(Q), with [partial_i,x_j]=delta_ij, d=x_1 and f=x_2 partial_1. Then fd=df+x_2
and I=dR+fdR=x_1R+x_2R. The allowed denominators satisfy

    {L : fdL belongs to dR}=x_1R.

In PBW order x_1,x_2,partial_1,partial_2, reduction modulo x_1R gives fdL=x_2L.
Multiplication by x_2 is injective on the remaining PBW basis, proving the equality for
all L. The quotient R/I is the simple polynomial right module Q[partial_1,partial_2]:
x_i acts by differentiation and partial_i by multiplication. Thus the current
top is e=0. But R/x_1R has the strictly descending chain (x_1R+x_2^jR)/x_1R. Every
nonzero allowed L gives a surjection R/LR->R/x_1R, so `Kdim(R/LR)>=1>e`. Even
denominator dimension at most e is impossible here.

For any domain and d,L!=0, cancellation gives an exact sequence

    0->R/LR --(r |-> dr)-> R/dLR -> R/dR ->0.

The maximum formula therefore gives `Kdim(R/dLR)=max(Kdim(R/LR),Kdim(R/dR))`. With
d=L=x_1 above, the endpoint modules coincide. Their top alpha is finite, since [Kdim
A_2(Q)=2](intrinsic-finite-krull.md#6-application-boundary), and exactness gives `length
F_alpha(R/x_1^2R)=2 length F_alpha(R/x_1R)>0`. The pair (principal-quotient dimension,
top length) increases. These obstructions concern arbitrary current f and this proposed
measure; they do not exclude choosing a better f or refute S1. Here already
`1=x_1(-partial_1)+partial_1 x_1`.

## 5. Status and ordinal boundary

This proof is written and independently model-audited in a separate context. It is not
human-reviewed or formally verified. No originality claim is made. Relative to Robson
(1976) and Stafford (1976, 1977), the proposed additional content is affine
one-slot descent with a fixed d and carried tests under a finite
principal-quotient bound. [PLAN.md](../PLAN.md) records the reported
Stafford (1978, 1982) inspections and remaining source gaps; the comparison
is not exhaustive and priority remains open. These documentary attributions
do not supply exact archival theorem statements sufficient to decide priority.
The arbitrary-ordinal
assertion remains open. For fixed d with infinite Kdim(R/dR), finite top length supplies
no uniform smaller ceiling for the second affine input adTa with its added tests.
Different inputs may descend cofinally below a limit; neither N-h nor N+1 termination
has a justified replacement. Minimizing the attainable weight for one input does not
bound the second input. The [proof dossier](proof.md) and [live plan](../PLAN.md) retain
their separate proof, application, formal and human-review gates.
