# Core audit and a shorter theorem without domain symbols

31 October 2026. Base inspected: `282566d12e83685b9791113a4a36c84242ad6c4e`.
This is a separate model audit and a written mathematical deduction. It is not
human review, a Lean proof, a proof of priority, or a replacement live plan.
The live research status remains in [PLAN](../PLAN.md).

## 1. Result of the audit

The inspected chain is

    filtered lifting / full Ore denominators
      -> finite-length source selection
      -> fixed-anchor colon descent
      -> original-ring affine identity
      -> tensor-content generation and finite-model descent.

No unsupported implication was found in the specifically checked arguments
listed in Section 6. This statement does not certify every application or
historical note in the repository. The cancellation proof is outside the
scope of this note's audit.

There is a useful simplification and extension: the unmarked affine identity
does not need the symbol-prime localization construction. The existing
[relative full-Ore theorem](relative-full-ore-2026-10-30.md), together with the
elementary filtered dimension comparison below, gives it directly. In this
route neither the ring nor its symbol algebra has to be a domain. This direct
full-Ore route takes `d,a` to be **regular elements**. Regularity of the anchor
`d` is indispensable. The separate prime intrinsic theorem permits a nonzero,
possibly singular affine tail `a`; the strengthening and its additional
dependency are stated below.

The domain-free statement covers all simple quotients of finite-dimensional
enveloping algebras and simple filtered rings with centrally finite symbols,
including symbols that are nonreduced. It does not prove that a specified
primitive quotient or quantization is simple.

## 2. An elementary filtered dimension comparison

Let R have an exhaustive increasing nonnegative multiplicative filtration,
with 1 in degree zero. Suppose its actual associated graded ring G is a
finite module over a commutative Noetherian central subring Z of finite
Krull dimension. Here Z is not required to be graded, and G is not required
to be a domain.

For right ideals I contained in J, give both their induced filtrations and
write

    D(I,J)=dim_Z(gr J / gr I),

with the dimension of the zero module equal to minus infinity.

**Lemma.** R is left and right Noetherian, and

    Kdim_R(J/I) <= D(I,J) <= dim Z.                       (2.1)

The corresponding left-module assertion also holds.

**Proof.** G is left and right Noetherian: any chain of one-sided ideals is
a chain of Z-submodules of the finite Noetherian Z-module G. Every
homogeneous right ideal of G therefore has finitely many homogeneous
right-G generators. Lifting these and descending through the nonnegative
filtration gives generators of every right ideal of R, with controlled
degrees. This is the lifting proof in [the filtered
engine](proof-filtered.md), Lemma 2; it does not use that G is a domain.
Apply the same argument on the left.

The assignment K -> gr K preserves inclusions and preserves strictness of
comparable ideals. Indeed, if I is contained in J and gr I=gr J, then for
x in J one lifts its leading symbol to y in I and applies induction to
x-y of smaller degree. The degree-zero remainder is zero because the
filtration is nonnegative. Thus x belongs to I.

Prove (2.1) for every interval I contained in J by induction on the finite
integer D(I,J). Dimension minus infinity was just handled. For dimension
zero, the finite Z-module gr J/gr I is Artinian. Every strictly descending
chain in J/I maps to a strictly descending chain of its Z-submodules, so
J/I is Artinian and has right Krull dimension zero when nonzero.

Now set D(I,J)=n>0 and consider any descending chain

    J >= K_0 >= K_1 >= K_2 >= ... >= I.

Its associated graded subquotients form a descending chain in the finite
Z-module gr J/gr I. All but finitely many consecutive quotients
gr K_j/gr K_(j+1) have Z-dimension less than n. Here is the finite-support
reason. A quotient of dimension n has a minimal support prime p with
dim(Z/p)=n; such a prime is one of the finitely many minimal support
primes of gr J/gr I of dimension n. At each such p the localization of
gr J/gr I has finite length, so only finitely many consecutive quotients
can remain nonzero there. Taking the union of these finite sets of indices
proves the assertion.

By induction, all but finitely many K_j/K_(j+1) have right Krull dimension
less than n. The defining deviation condition gives Kdim_R(J/I)<=n.
The argument is unchanged for left ideals. QED.

This proves the finite dimension bound needed here without any assumption
F_0R=k, finite-dimensional filtration pieces, a domain symbol ring, or a
claim about an auxiliary graded algebra. It also avoids needing a separate
Zariskian-filtration hypothesis in this deduction. The classical filtered
dimension inequality is recorded, for comparison, in Ardakov's thesis,
Theorem 2.2.8(i), citing the standard filtered-ring sources:
https://people.maths.ox.ac.uk/ardakov/thesis.pdf.

## 3. The compact domain-free theorem

**Theorem A.** Let R be a nonzero simple right Noetherian ring containing
an infinite central field. Suppose that every quotient R/dR by a regular
nonunit d has finite integer right Krull dimension. Let S be the set of
regular elements of R. Then:

1. For all d,a in S and B in R, there exist H,U,V in R with

       1=dU+(B+Ha)dV.                                   (3.1)

2. Every finitely generated right module killed by regular Ore
   localization is cyclic. It admits the prescribed-tail compression

       xR+yR=(x+yHt)R,          t in S,

   for any two torsion elements x,y.

3. If Q is the classical right quotient ring and M is finitely generated,
   then

       mu_Q(M tensor_R Q) <= mu_R(M)
                          <= mu_Q(M tensor_R Q)+1.       (3.2)

4. Every right ideal is generated by at most two elements. If a prescribed
   a in I satisfies aQ=IQ, it has a generating pair a,b retaining that a.
   In particular this applies whenever I contains the prescribed regular a.

The left-hand conclusions follow under the corresponding left hypotheses.
Finite integer Kdim R is sufficient. More generally Kdim R<=omega is
sufficient for the principal-quotient condition in Theorem A.

**Proof.** A simple right Noetherian ring is semiprime right Goldie. Its
regular elements form a right Ore set, Q is simple Artinian, and each
regular element is full because every nonzero element generates R as a
two-sided ideal. All the hypotheses of [relative full-Ore compression,
Theorem A](relative-full-ore-2026-10-30.md#1-statements) therefore hold,
with a fixed d and N=Kdim(R/dR). This gives (3.1); a unit d is immediate.
No domain inference is used.

For completeness, the recovery and generator arguments are short. Given
x,y,t as in part 2, choose b in S with xb=ytb=0 and use (3.1) at e=tb
to write 1=tbu+Htbv. For z=x+yHt one then has

    zbv=y,              z(1-bvHt)=x.

Iteration compresses a finite list to one generator. Choose a minimal
generating list after Ore localization and clear its right denominators
to actual elements of M. Their R-span has a finitely generated torsion
cokernel, which needs one generator. This proves (3.2), and tensoring
a generating surjection proves its lower bound.

A right ideal is finitely generated. Its localization is a right ideal
of the simple Artinian Q and is therefore generated by one idempotent,
or is zero. Equation (3.2) gives two generators over R. If a in I
satisfies aQ=IQ, the finitely generated module I/aR localizes to zero
and is cyclic. Lift its generator to b. A regular a in I automatically
satisfies aQ=IQ=Q. Thus the ideal-generation assertion can retain a
singular element when it already spans the whole localized ideal; it
does not change the regular-input restriction in the scalar identity.

Finally let alpha=Kdim R<=omega and let d be a regular nonunit. The
chain

    R > dR > d^2R > ...

is strictly descending, and multiplication by d^j identifies every
successive quotient with R/dR. Regularity supplies cancellation; equality
of two consecutive ideals would give a right inverse of d, and a regular
element with a right inverse is a unit. Deviation along this chain forces
Kdim(R/dR)<alpha. This is a finite integer when alpha<=omega. QED.

**Theorem B (filtered adapter).** Suppose R is a simple algebra over an
infinite central field and has the filtration of Section 2. Then all the
conclusions of Theorem A hold on both sides. In particular,

    1=dU+(B+Ha)dV

holds for arbitrary B and regular d,a even if the actual symbols are
noncommutative, nonreduced, or have zero divisors, provided they are finite
over the stated central Noetherian finite-dimensional Z.

**Proof.** Section 2 gives bilateral Noetherianity and finite integer
Krull dimension on both sides. Apply Theorem A and its opposite. QED.

If the symbols are a domain, R is a domain and every nonzero d,a is
regular. Thus this recovers the principal unmarked endpoints of
[the common theorem](proof.md) and [the central-finite
theorem](central-finite-symbols.md). The older symbol-chart construction
is still useful when those particular carried chart tests, local witness
data, or effectiveness interfaces are required. This deduction does not
identify such tests with arbitrary intrinsic tests or replace their
constructive certificates.

### Nonzero affine tails, through the prime intrinsic theorem

Under the hypotheses of Theorem A one can strengthen (3.1) to

    d regular,       a nonzero but possibly singular,       B arbitrary.

This stronger tail quantifier uses [intrinsic obstruction
dimension](intrinsic-obstruction-dimension.md), Sections 1-4, rather than
silently replacing the full-Ore theorem's denominator tail by a singular one.
In a simple ring every nonzero module is ordinarily faithful. Consequently
the category of locally unfaithful torsion modules in that theorem is zero,
its intrinsic quotient is the ordinary torsion category, and the intrinsic
dimension of R/dR is its ordinary module Krull dimension. The finite bound
in Theorem A therefore verifies its hypothesis. The intrinsic conclusion
says that dR+(B+Ha)dR contains a nonzero two-sided ideal; simplicity makes
that ideal all of R. This proves the strengthened identity.

The extra input in that proof is the prime-ring separator: after an Ore
equation fdT=dC with T regular, primality chooses r with adTra nonzero.
The new tail a'=adTra and multiplier L=Trad then satisfy exactly
F_2d=gdL in the fixed-anchor recursion. L need not be regular because the
activated pencil multiplies by L without cancelling it. Thus singular
tails are handled by an actual additional argument.

The same strengthening applies to Theorem B. It also gives prescribed-tail
torsion compression for **every nonzero t**, even when t is singular.
Choose a common regular b with xb=yb=0 and apply the strengthened identity
at anchor b and tail t:

    1=bU+HtbV.

Then z=x+yHt obeys zbV=y and z(1-bVHt)=x. This argument never inverts t
or treats tb as a regular anchor.

### Goldie-rank normalization

Write Q=M_t(D), where D is a division ring. For a finitely generated M put

    rho(M)=length_Q(M tensor_R Q)/t.

The exact Artinian generator count is mu_Q(M tensor_R Q)=ceil(rho(M)).
Consequently

    ceil(rho(M)) <= mu_R(M) <= ceil(rho(M))+1.             (3.3)

For torsion modules rho=0, and they are cyclic. For a nonzero right ideal
one has 0<rho<=1, giving two generators. Nonintegral normalized ranks are
allowed; they must not be silently rounded down or treated as domain ranks.

With the nonzero singular-tail strengthening below, the already written
[prime affine consumer](prime-affine-generation.md), Sections 2-4, gives
the sharper upper bound floor(rho(M))+1. Its right-denominator orthogonal
pairs, unused primitive component and matrix transfer were checked in this
pass. This is an additional consumer of singular-tail compression; it is
not an inference from (3.2) alone. In particular every nonzero right ideal
with normalized rank below one is principal.

### Why a regular anchor cannot be replaced by a nonzero anchor

In M_3(k), take the rank-one idempotent d=diag(1,0,0). For any U,F,V,
both dU and FdV have rank at most one, so dU+FdV has rank at most two.
It cannot be 1. Thus even a simple ring with zero-dimensional commutative
central support does not satisfy (3.1) for arbitrary nonzero d.

The strengthened theorem uses a nonzero affine tail without making it a
denominator. It is also not an assertion that all modules are cyclic,
that every ideal is projective, or that arbitrary rank-one projectives
cancel.

## 4. Representation-theoretic application with exact scope

Let g be a finite-dimensional Lie algebra over an infinite field k, and
let J be a proper two-sided ideal such that R=U(g)/J is simple. The PBW
filtration descends to an exhaustive nonnegative filtration with actual

    gr R = Sym_k(g) / gr J.

This is a commutative Noetherian algebra of finite Krull dimension, whether
or not gr J is radical or prime. Theorem B gives the following statements
for this simple quotient:

- both one-sided ideals are two-generated;
- every finitely generated Goldie-torsion module is cyclic;
- arbitrary affine offsets and nonzero right tails satisfy (3.1), with a
  regular anchor, using the separately named intrinsic theorem above;
- every finite module obeys the rounded Goldie-rank estimate (3.3).

No complete-primality condition on J or domain condition on gr R is needed.
The conclusion applies to **simple quotients**, not to every primitive
quotient: primitive does not imply simple. The finite-dimensional matrix
quotients are included but supply only elementary instances.

The same adapter applies to any simple quotient of an almost-commutative
filtered algebra whose induced associated graded algebra satisfies the
Section 2 hypotheses. It supplies module structure after simplicity has
been established; it does not settle Bellamy/Losev's canonical-simplicity
question.

This broad corollary is a deduction from the relative full-Ore proof, not
a claim of historical novelty. Bellamy's survey, Section 2, records the
classical dimension-dependent simple-ring generation and stable-structure
theorems, while Section 7 distinguishes simplicity and geometry questions:
https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70373.
The original comparison includes Stafford, *Stable structure of
noncommutative Noetherian rings* (1977):
https://doi.org/10.1016/0021-8693(77)90224-1.

## 5. An optional weakening of global Noetherianity

The relative full-Ore argument only uses right Noetherianity on finitely
generated S-torsion modules. Accordingly its global hypothesis can be
replaced by

    R/sR is a Noetherian right R-module for every s in S.   (5.1)

Keep all its other hypotheses, in particular a regular full right Ore set,
an infinite central field, and finite integer Kdim(R/dR) for the selected
anchor d.

Indeed every cyclic S-torsion module is a quotient of some R/sR and is
Noetherian. A finitely generated S-torsion module is a quotient of a finite
sum of these, hence is Noetherian as well. The S-torsion category is
Grothendieck and is generated by the set of these Noetherian cyclic
objects. Inside it the classes of modules locally of dimension less than e
are localizing: in an extension, the intersection with a finitely generated
torsion submodule is now finitely generated by (5.1), which is the only
point where the old proof used Noetherianity of R. Finite critical
filtrations, section-module escape, epic-germ source selection, and the
fixed-anchor colon induction therefore run unchanged.

This is an exact weakening of an upstream assumption, not a demonstrated
new non-Noetherian application family. It does not replace the separate
finite-coefficient descent for arbitrary C: the modules R/sR in those
families need not satisfy (5.1).

## 6. Interfaces checked in this audit

| Source | Specific check | Outcome |
| --- | --- | --- |
| `proof-filtered.md`, Lemma 3 | Degree-controlled decomposition of repeated commutators; symbol of the actual Ore denominator; degree-zero case | The exponent choice gives w in F_(N deg(s)-1); the original-ring Ore equation is valid. |
| `proof-filtered.md`, Lemmas 4-9 | Ordered fraction products; finite negative-degree elimination; saturated pullback; strictness into finite local support | No completion or equality of graded localizations is needed in these arguments. |
| `proof-source-descent.md`, Sections 2-4 | Density over Schur division rings; nondivision escape; affine finite test selection | The density and maximal-rank argument retain the prescribed right factors. |
| `proof-source-descent.md`, Sections 6-7 | Local colon certificate, changed divisor and old-minimal-prime case | The displayed products and support-union implication check out. |
| `relative-full-ore-2026-10-30.md`, Sections 2-5 | Restricted torsion category; section objects; epic-germ criterion; fixed anchor and a'=adTa | The proof does not apply the restricted quotient functor to R; the second source gives exactly gdL. |
| `intrinsic-obstruction-dimension.md`, Sections 1-4 | Simple-ring specialization; faithful-section escape; prime separator a'=adTra; possibly singular L | Ordinary unfaithfulness is zero in the simple case; the argument retains a regular anchor and genuinely allows a singular nonzero affine tail. |
| `tensor-content-generation.md`, Sections 2-3.2 | Finite polynomial-coordinate packing; central-ideal Artin-Rees Ore proof; free matrix pivot | Packing uses a finitely generated torsion-free k[t]-module, not the false assertion that all of A is free over k[t]. |
| `tensor-rank-preservation.md`, Sections 2-4 | Relative denominator set, finite Gaussian certificates, ordered rank-one inverse | The coefficient witnesses and both inverse products are retained. |
| `geometric-family-compression-2026-10-31.md`, Sections 2-7 | Absolute simplicity input; all-prime rank opens; good-open forcing; finite-presentation covers; nonflat base change; stable-range lower row | The stated finite-model procedure preserves the relevant identities without assuming flatness. Cancellation itself remains an imported dependency. |

The main simplifying observation of Sections 2-4 is mathematically
independent of the symbol-prime localization engine, but it shares the
relative fixed-anchor source-and-colon proof. The two routes must not be
counted as independent verification of that shared proof. The finite
symbolic regression scripts do not verify the categorical arguments.

The unrestricted non-FBN prime TA/C1 problem, arbitrary-ordinal descent,
and marked noncentral gluing remain separate. Neither the absence of a gap
in this scoped audit nor the domain-free adapter closes those problems.
