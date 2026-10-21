# Generalized Stafford: live research state

Updated: 21 October 2026. Private repository; work on `main`.

## The mathematical programme

Stafford's Conjecture 3.8 (1978; listed open in Bellamy's 2026 survey) is
formally proved in Lean by Stafford38. This programme aims at the most
general principle behind it. Everything below is a target, an instance,
proof machinery or a test of the summit; nothing new here is yet proved.

**Overarching vision: universal compression and reconstruction
(research objective, not a theorem).** Determine, for a broad intrinsically
characterized class of additive or exact categories, the minimal number of
copies of a morphism needed to represent another by compositions and sums,
including prescribed-source constraints; give a structural comparison-and-
obstruction criterion for optimality; and construct exact certificates
whenever effective data exist. For f:P->Q the framed width is the least m
with id_Q=f b_0+sum_(i=1)^(m-1) a_i f b_i (b_i:Q->P, a_i:Q->Q); P=Q=R_R
and f=left multiplication by d recover anchored width. The relative width
W(g|f)=min{m: g=sum_(i<=m) a_i f b_i} needs no simplicity. The marked
morphism is part of the data: unmarked Morita equivalence changes widths.
Defining width is not the discovery; the target is one principle that
computes or sharply bounds it across these settings. Omega and the
anchoring conjecture below are the current concrete candidates.

| Horizon | Target | Status and first test |
| --- | --- | --- |
| I | S1 for every simple right Ore domain, without Noetherianity, dimension, filtration or infinite centre | Conjecture. S1 passes to injective directed unions (A_infinity(k) is non-Noetherian and satisfies S1), so the question is an intrinsic mechanism. Test the infinite-field hypothesis on simple skew Laurent PIDs with finite centre, and non-Noetherian simple Ore domains that are not unions of known cases. |
| II | Rank-sensitive anchored width <= floor(s/r)+1 for simple bilateral Noetherian R, Q(R)=M_s(D) | [Matrix anchored width](docs/matrix-anchored-width.md) proves ceil(n/r)+1 for all nonzero d in M_n(A), A a simple Noetherian hereditary S1 domain, so for M_n(A_1); model audit only; floor form open when r does not divide n. |
| III | Universal framed comparison and lifting in additive/exact categories, recovering Cuntz comparison, Stafford compression, matrix rank, cancellation and prescribed sources | Programme. Compare with recent Cuntz-semigroup theory for rings (a 2025 Selecta paper and a 2026 Ara–Perera–Quingles preprint on stable-rank-one comparison and cancellation, both cited secondhand and not inspected). Derived settings add homotopy-coherent lifting obstructions. |
| IV | Constructive compression with optimality, cost controlled by intrinsic obstruction complexity | Runs in parallel and constrains I–III; universal existence must be separated from effective realizations, which need decidable equality and membership. |

New simplicity criteria remain a secondary goal: certificates for every
nonzero d imply simplicity, but any producer must not assume it in disguise.

**Summit, master principle Omega (conjecture).** Generation overhead is
paid in two-sided dimension; one-sided dimension costs nothing. For a
Noetherian ring R and finitely generated M,

    mu(M) <= max over primes P of [ g_P(M) + clKdim(R/P) ],

where g_P(M) is the strict rank-excess count of M in the Goldie quotient
Q(R/P) (the ceil/floor rank count with one unit of slack, normalized so
that over a simple ring torsion modules count 1 and rank-r torsion-free
modules count r+1), and clKdim is classical Krull dimension: length of
chains of two-sided primes. Fixing g_P exactly is part of the problem.
Omega has anchored element and categorical forms.

| Setting | Generation | Overhead |
| --- | --- | --- |
| Commutative Noetherian (Forster–Swan) | local + Kdim | dim Spec R |
| Simple Noetherian, e.g. A_n of Kdim n (Stafford; Conj. 3.8) | torsion cyclic, rank r needs r+1 | 1 in every dimension |
| M_n(k) | ceil(n/rank d) | 0 |
| Purely infinite simple rings | xdy=1 | at most 1 |
| Azumaya over Z (prediction) | matrix rank count | dim Z |

Omega would contain Forster–Swan, Stafford's generation theorems,
Conjecture 3.8, the matrix-rank formula and Azumaya algebras, and predict
new bounds for U(g), quantum groups, polycyclic group algebras and
D-modules on singular varieties.

**Second summit: comparison and anchoring.** For any unital ring R and
d in R let mu(d)=min{m: 1=sum_(i<=m) a_i d b_i} and
mu_anch(d)=min{m: 1=d b_1+sum_(2<=i<=m) a_i d b_i}. Then R is simple iff
mu<infinity for all d!=0, and mu<=mu_anch<=mu+1. Also mu(d)<=m iff
1=X diag(d,...,d) Y, so mu(d)=min{m: 1 <~ m[d]} is algebraic Cuntz
comparison; that comparison theory is prior and must be cited from primary
sources. In A_n, mu(d)<=2 is Stafford's Theorem 3.1 with d_1=d_2=d, and
mu(d)=2 for nonunits (adb=1 forces a scalar). Hence the entire content of
Conjecture 3.8 is that anchoring is free: mu_anch=mu.

| Ring | mu | mu_anch | gap |
| --- | --- | --- | --- |
| M_n(k), rank r | ceil(n/r) | ceil(n/r) | 0 |
| A_n (Thm 3.1 + Conj. 3.8) | 2 | 2 | 0 |
| Purely infinite simple, d not right invertible | 1 | 2 | 1 |

*Anchoring conjecture (hypothesis).* In a stably finite simple ring
(XY=1 implies YX=1 for square matrices; e.g. Noetherian), anchoring is
free: mu_anch(d)=mu(d). The gap would detect infiniteness. The theory thus
splits into two layers: comparison (how many terms; rank, integral slack,
two-sided dimension as in Omega; Cuntz-semigroup theory) and anchoring
(whether the first multiplier can be 1; Stafford-specific, invisible to
ordinary comparison). Anchored comparison is generation of R/dR by the
image of Rd, i.e. relative comparison over R/dR, the setting of the
existing proof machinery. Omega concerns modules and mu elements; they meet
at M=R/dR and are stated as two layers, not merged. Check anchored or
relative comparison against Ara, Goodearl, Pardo and Perera (stable rank,
exchange and purely infinite rings) before claiming it.

**Proof template.** Noetherian induction on the two-sided spectrum. Inside
one prime stratum, the existing Gabriel-localization and dimension descent
in Q(R/P) nest all corrections into one slot through nonzero tails, because
every nonzero tail generates the unit two-sided ideal there. Each step up a
chain of two-sided primes loses that absorption and costs one new slot, as
in Forster–Swan.

**Three targets under the summit.**
1. *Structural classification:* rings and elements admitting compressed
   simplicity certificates, in checkable invariants. Candidate: anchored
   width w(d)<=floor(s/r)+1=min{m: mr>s} for d of reduced rank r in
   simple Goldie R with Q(R)=M_s(D) (strict rank excess, strict comparison).
2. *Universal mechanism:* a categorical, source-preserving generation
   theorem; the basic-element essence (nested corrections in one slot).
3. *Effective realization:* optimal certificates from computable
   presentations; oracle form, effective classes, deg H <= C_R delta.

Below these sit Theorem A (simple Noetherian, all dimensions), the finite-
Krull candidate, the structural classes, and Conjecture 3.8 as the sharp
Weyl instance with fixed source ell^(deg d).

**Outer horizons (speculative).** Simple bimodules (M=mB+hmB: Morita
contexts, D-module transfer bimodules, quantized Lagrangians, Hilbert
C*-bimodules); sheaves of algebras on schemes and stacks (D_X on projective
varieties, sheaf quantizations), with overhead the dimension of two-sided
ideal-sheaf supports; strict comparison in simple C*-algebras; triangulated
categories, where Rouquier generation time >= dim X in commutative geometry
suggests a derived Omega governed by the Balmer spectrum.

**Decisive next actions.** (1) Robson 1976 pp.153–172 and Stafford 1981
noncommutative Forster–Swan, Warfield stable range and Coutinho basic
elements, asking exactly whether overhead by two-sided rather than one-sided
dimension is known. (2) Falsification tests: U(sl_2) (clKdim 1, predicted
overhead 2), an Azumaya algebra over a surface, rank-one d in M_3(A_1).
(3) Human reading of the finite-Krull and categorical documents.
If Omega survives (1)–(2), it heads the paper programme.

## Objective and scope

Develop one structural proof of Stafford identities that contains the main
Weyl, Global and Symplectic results and reaches further classes. Preserve
Stafford38 as a separate first paper. Its controlled Weyl source is stronger
than the qualitative identity and remains an additional theorem.

Containment is exact at the level of the main identities. Stafford38 is
Stafford's Conjecture 3.8, 1=dR+FdS in A_n(k), char k=0. A_n(k) is both D(A^n)
and a filtered algebra with polynomial symbols, so Global and Symplectic
each contain it, and Theorem 1 contains both. Only the fixed-source
refinement F=ell^(deg d) is recovered by none of them; it is the Weyl
benchmark for the constructive layer, not a gap in the generalization.
Global's proof consumes Stafford38 on charts; the D(X) adapter here uses
PBW and simplicity only, so Theorem 1 gives an independent proof. Theorem 1
is Symplectic Target A without F_0=k and finite-dimensional pieces; novelty
relative to Symplectic lies beyond commutative affine symbols.

Explicit computability is a central objective. The eventual construction must
return witnesses in the original algebra, exact reconstruction maps and
independently checkable certificates. Seek degree, coefficient, sparsity and
presentation bounds. Qualitative existence or exhaustive witness enumeration
does not meet this objective. Minimum generator count can increase every
other cost; useful algorithms must measure the whole presentation.

The intrinsic horizon is the affine identity for every simple bilateral
Noetherian domain over an infinite central field. The finite right Krull
dimension case is now a written, model-audited candidate (below); the
general statement remains conjectural, and the candidate is not established.
The cocycle-twisted-symbol target is also broader than the currently proved
structural hypotheses. Neither is an established culmination of the programme.

This file owns research status. The written dossier starts at
[docs/proof.md](docs/proof.md), with dependencies in
[docs/proof-graph.yaml](docs/proof-graph.yaml). Model audits, human review,
formal verification, correspondence and originality are separate obligations.
Audits by forks of one controller share model and context; they are useful
bug finders but count as correlated, not independent, review.
No journal level or priority is established by a proof or an audit alone.

## Established written results

The complete commutative-symbol proof is in
[filtered localization](docs/proof-filtered.md) and
[source descent](docs/proof-source-descent.md). Separate mathematical scopes
were independently reconstructed and cross-audited, followed by an integration
audit. The exact result is Theorem 1 of the dossier: simple U over infinite
central k, exhaustive unital nonnegative filtration, actual commutative
Noetherian domain symbols of finite Krull dimension imply

    forall d,a != 0, forall B, exists H,u,v: 1=d u+(B+H a)d v.

No connectedness or finite-dimensional-piece hypothesis is used. The opposite
identity is proved with its full affine offset. Degree-zero extraction uses
injectivity of the symbol map, never invertibility of arbitrary F_0 elements.

The [central-finite extension](docs/central-finite-symbols.md), Theorem 6,
allows the actual symbol domain to be noncommutative but finite over a graded
commutative Noetherian central subring of finite Krull dimension. Its producer
has a complete written proof and independent model audit. Passing to the full
center repairs central-denominator closure; minimal central support supplies
finite-length tests. A_n(D) for finite-dimensional division D, including real
quaternions, gives a strict example beyond every commutative-symbol filtration.
This stronger theorem is not yet in Lean.

The [weighted-localization theorem](docs/localization-theorem.md) now gives
one proof for central-support charts and finite coordinate charts. Its
structural conditions are actual Ore fractions, detection of proper ideals,
and finite-length quotients at finitely many maximum-weight active charts.
No source-generating or cyclicity assumption is hidden in the interface.

The [crossed-product producer](docs/crossed-products.md) proves the full
affine identity and torsion cyclicity for every simple D*Z^N containing an
infinite central field. Its coordinate charts, nested denominators and top
finite-length argument have separate audits; the common induction has its
own audit. No GK-dimension identification is used. The
[ordered-coordinate producer](docs/coordinate-producer.md) also covers
A_n(D) for arbitrary characteristic-zero division D, without central
finiteness. All three are written results with agent audits; none of these
extensions is yet formalized.

[Applications](docs/applications.md) verify Weyl and old Symplectic structural
inputs, smooth integral finite-type differential operators, and Laurent–Euler
examples beyond both earlier structural classes. Essentially finite-type D(A)
uses Bavula's stated extension; its zero-dimensional fields need not be finite
algebraic. The Lie–Rinehart criterion is proved conditional on projective PBW;
the original PBW theorem's archival PDF inspection remains a source obligation,
not a refutation of that conditional argument.

[Projective transport](docs/applications.md) proves the identity in End_R(P)
for injective d,a when R is an S1 right Ore domain. The
[finite-top argument](docs/intrinsic-finite-top.md) gives a different local
version over any simple non-Artinian ring: ad!=0 and finite semisimple top of
P/dP suffice. The Weyl A2 example shows why finite top cannot be assumed for
all torsion cokernels. All rank, splitting and cancellation suffixes are
written in [rank consequences](docs/rank-consequences.md), with precise sides.

[Quantum finite-return certificates](docs/quantum-finite-return.md) give the
affine identity for coefficient inputs d,a and arbitrary B, with exact
integral witnesses. For d=product(x_i-1), the least possible number of source
shifts is exactly n. This is a proved sparsity tradeoff. The separate full
crossed-product
theorem supplies qualitative existence for arbitrary inputs; it does not
supply these controlled sources or establish practical performance.

The [categorical localization theorem](docs/categorical-localization.md)
replaces fraction rings by exact Gabriel quotients. Local tests need finite
length only at the largest surviving weight; source escape uses ordinary
torsion of the uniform section modules, not their simplicity or
projectivity of F(R). Its algebra passed an agent audit in the nonzero-tail
scope (b!=0 is required in the escape lemma).

The [finite-Krull candidate](docs/intrinsic-finite-krull.md) applies it to
every simple right Noetherian domain with an infinite central field and
finite integer right Krull dimension: S1, the full affine identity, torsion
cyclicity and the prescribed-element ideal conclusion. The dimension
producer kills the localizing class of modules whose finitely generated
submodules have dimension below e, not the literal dimension condition.
Dimension and categorical audits passed separately. The document proves the
finite-dimension bridge for the filtered and central-finite classes; no such
bridge has yet been checked here for general crossed products. If the
candidate is confirmed, the first two classes become corollaries. Not
promoted: all audits so far are forks of one
controller, no human has read it, and priority against Stafford, Robson and
McConnell–Robson is unresolved. Robson (1976) uses the same
dimension-quotient strategy with a dimension-dependent generator bound.
A regular-d, arbitrary nonzero-a Goldie extension and its audit exist only
as ignored scratch; d must be regular, as an M_3(k) example shows.

[Controlled chart sources](docs/controlled-chart-sources.md) give explicit
original-ring sources in a differential chart with localized module dimension
r over its coefficient division ring and tail order m. Each polynomial f_i
in H=sum_i w_i f_i(x) has degree at most m+r-1 and coefficients on the grid
{0,...,r}; the words w_i have length at most r-1. For Weyl coordinates of
Bernstein degree one, deg H<=m+2r-2. A quantum interpolation analogue is also
proved. The generic short-word lemma needs an explicit
scalar-moving hypothesis, supplied after a counterexample. General top
charts lack the separating coordinates these constructions use.

For ordinary Weyl algebras over computable characteristic-zero fields,
[polarized normalization](docs/effective-weyl-normalization.md) now supplies
those coordinates for every finite test family. One chart detects the top
Bernstein dimension of every subquotient of a normalized module. Its geometric
proof and finite-model implementation were audited in separate scopes.
[The effective Weyl algorithm](docs/effective-weyl-algorithm.md) composes this
with source grids and two-call descent, using only PBW/Groebner and division-ring
linear algebra. The composition audit supplied an explicit colon-dimension
argument and corrected joint versus individual rank-test counts. The recursion
has depth n and at most 2^(n+1)-1 nodes. This is a written algorithm and proof,
not an executable implementation or a practical runtime result.

[Quantitative normalization](docs/effective-weyl-bounds.md) identifies the
localized rank with Bernstein multiplicity and bounds the coordinate search
and rational coordinate heights. The search bound uses degrees of ALL reduced
support components, with a computable Fitting-ideal majorant; leading
multiplicity alone cannot control lower-dimensional components. Both numerical
refinements passed separate mathematical audits. They do not bound all later
Ore arithmetic or the final certificate's bit complexity.

[Effective reductions](docs/effective-construction.md) include the existing
Aschenbrenner–Leykin Weyl degree baseline, explicit height bounds, bounded
rank-one feasibility, generic specialization, reconstruction and relation
transfer. The power-coordinate family d=x^m has a sharp source-order lower
bound and linear-degree explicit witnesses. A separate
[affine Weyl baseline](docs/affine-weyl-baseline.md) derives explicit global
degree bounds and three bounded linear systems from our unpublished
Stafford38 prescribed-source theorem and published Aschenbrenner–Leykin bounds.
Thus mere Weyl computability or existence of a degree bound is not a new
contribution. The full effective target across the structural classes,
substantially better bounds and useful presentation costs remain open.

## Gates

| Gate | State | Evidence or remaining obligation |
| --- | --- | --- |
| Exact commutative-symbol target | WRITTEN; MODEL-REVIEWED | Theorem 1 and complete two-part proof; actual symbol-map interface checked. |
| Complete abstract written proof | WRITTEN; MODEL-REVIEWED | Localization, survival, finite tests, source selection, colon identities, both recursive calls and extraction are explicit. |
| Stronger central-finite symbols | WRITTEN; MODEL-REVIEWED | Theorem 6 and actual central-support producer; formalization and prior-art comparison pending. |
| Independent mathematical audit | MODEL COMPLETE; HUMAN OPEN | Separate scopes and integration reviewed; no human review is claimed. |
| Concrete structural applications | WRITTEN; MODEL-REVIEWED | Application proofs; geometric Lean adapters remain absent; broad PBW source boundary retained. |
| Rank and cancellation suffix | WRITTEN; MODEL-REVIEWED | Explicit functionals and shears; no Noetherianity needed here; opposite S1 retained where used. |
| Common weighted-localization theorem | WRITTEN; MODEL-REVIEWED | Independently audited common induction, central-support composition and ordered-coordinate producer. |
| Categorical localization theorem | WRITTEN; MODEL-REVIEWED | Gabriel-quotient form of the weighted theorem; nonzero-tail escape scope. |
| Finite-Krull intrinsic candidate | WRITTEN; FORK-AUDITED; PRIORITY OPEN | Dimension producer and categorical consumer audited by sibling forks; human review and primary-source priority check first. |
| Controlled differential/quantum chart sources | WRITTEN; MODEL-REVIEWED | Differential coefficient polynomials have degree <=m+r-1, with r the localized module dimension; Weyl source degree <=m+2r-2. Scalar-moving hypothesis retained; general top charts open. |
| Constructive Weyl descent | WRITTEN; MODEL-REVIEWED | Polarized all-subquotient normalization, effective finite models, corrected source grids and adaptive recursion; no executable implementation. |
| Weyl quantitative comparison | WRITTEN; MODEL-REVIEWED | Rank=multiplicity, bounded Cayley chart search/heights, and predecessor-plus-AL global degree baseline; improved bounds and practical usefulness open. |
| Full quantum/crossed-product theorem | WRITTEN; MODEL-REVIEWED | Source-free actual coordinate charts for all simple D*Z^N; opposite producer and torsion cyclicity included. |
| Effective construction across structural classes | OPEN | Weyl algorithms and bounds are written; the full filtered/crossed-product classes lack a comparable constructive producer. |
| Literature and contribution comparison | OPEN | Exact classical finite-length and dimension-one predecessors identified; no novelty conclusion for the stronger results. |
| Renamed commutative Lean replay | PASSED | Native full verifier passed at d6a0eaba9dbef273a324fed8e0018728f92296db; subsequent affine-left patch also passed. Formal repository owns exact revision evidence. |
| Written-to-Lean correspondence | CHECKED COMMUTATIVE BASELINE | Formal repository has 19 source-map cards, all 19 endpoints and checked declaration ownership. Broader written extensions are explicitly outside the map. |
| Publication/Palomar | DEFERRED | Stable theorem scope, completed correspondence and human release decisions first; no submission performed. |

## Target architecture

The two goals, maximal generality and algebraic constructibility, are served
by one proof stated in three layers plus examples. This is a planning
proposal; none of its new claims is proved.

- **Star target (speculative): inner comparison with overhead one.**
  Let c(d)=min{m: R_R is a direct summand of (dR)^m}. A comparison uses
  arbitrary maps dR->R; S1-type theorems realize it by inner maps
  dx->h_j dx. Conjecture, for simple rings with a suitable comparison or
  dimension theory: w(d)<=c(d)+1, with no extra term in the Artinian case.
  Instances: division rings (w=1); regular d in simple Noetherian domains
  (c=1, w<=2, Stafford); M_n(k) (c=w=ceil(n/rank d)); purely infinite
  simple rings, where xdy=1 gives w<=2 at once (Ara–Goodearl–Pardo
  characterization, recalled, not inspected). So the boundary of S1 is
  comparison, not Noetherianity. The statement covers every nonzero d, is
  Morita invariant where S1 is not, and lives in the categorical layer.
  Commutative Forster–Swan pays overhead about Kdim; the claimed phenomenon
  is that simplicity reduces it to one in every dimension. First tests:
  rank-one d in M_3(A_1), the AGP characterization, and a simple ring that
  is neither Noetherian nor purely infinite. Stafford's 1981 module-level
  generation bounds must be compared; the candidate new content is the
  inner, anchored, dimension-free form and its effective realization.
- **Theorem A (general).** For simple right Noetherian R with large centre,
  every regular d, nonzero a and arbitrary B satisfy the affine identity,
  with the full module package. Three widenings of the finite-Krull
  candidate, in decreasing confidence: regular d in simple Noetherian rings
  (scratch Goldie extension; M_3(k) shows regularity is needed in the ring
  form); ordinal Krull dimension (maximum formula, critical filtrations and
  top finite length appear ordinal-valid and weights only descend, so first
  locate where the categorical theorem uses finitely many weights; if
  inessential, this is the full intrinsic conjecture); and a field-size
  bound |k| > local length instead of an infinite centre.
  Rank-graded width should replace "regular d". With anchored width
  w(d)=min{m: 1=dv_0+sum_(j<m) h_j d v_j}, simplicity is w<infinity and S1
  is w<=2. In M_n(k), w(d)=ceil(n/rank d) exactly, which is the M_3(k)
  failure. Conjecture: for simple Noetherian R with quotient M_n(D) and d of
  reduced rank r, w(d)<=floor(n/r)+1=min{m: mr>n} (strict rank excess;
  sharper than ceil(n/r)+1 when r does not divide n). The lower bound ceil(n/r) holds by
  subadditivity of reduced rank; r=n is S1. Test first in M_3(A_1).
- **Theorem B (oracle form).** Write the induction with named oracles:
  O1 active charts or quotient categories with finite-length data,
  O2 simple composition types and Hom-spaces, O3 finite exceptional
  lambda-sets for each escape, O4 lifting through colon and recursive calls.
  Given oracles, witnesses follow in finitely many calls, and if every
  source choice is "all lambda outside a finite set" then generic H works.
  The good-H set is constructible but not automatically open
  ((u,v)->(u,hu) hits (1,0) only at h=0), so genericity must come from O3,
  not from one good specialization.
  Candidate O3 construction: an effective two-sided certificate
  1=sum a_i d b_i gives h(t)=a_1+t a_2+...+t^(m-1) a_m. If R/dR (or the
  top-weight test object) had s maximal obstructions, at most s(m-1)
  scalars fail. At real tests the obstruction set is a finite union of
  Schur spaces Hom(V,Q) of dimension >1, where the certificate makes each
  functional nonzero for some t but not the evaluation injective at one t.
  The repair needs a determinant-degree argument and enough parameters;
  it bounds scalar trials, not deg u,v.
- **Theorem C (effective classes).** In Groebner/normal-form classes with
  centre k (Weyl, D(X), A_n(D), quantum tori, Laurent-Euler, simple affine-gr
  quotients), O1-O4 are computable. For fixed H the identity is linear in
  (u,v); random H plus one linear solve is a Las Vegas algorithm whose output
  is checked by multiplication, with Schwartz-Zippel failure bounds.
  This needs a proved finite sampling space; A_n(D) is effective only for D
  with computable arithmetic and equality; a degree bound alone does not
  make a solver efficient, since coefficient growth and membership costs
  may dominate. Sketch,
  unverified: given Theorem B over all extensions K, Chevalley
  constructibility and Noetherian induction on the input space give
  computable uniform bounds D(delta), E(delta) for H and u,v.
- **Conjecture.** D(delta)=O(delta). The x^m and product(x_i-1) lower
  bounds, controlled charts m+r-1 and Stafford38's F=ell^(deg d) make it
  natural and sharp; E is governed by membership bounds (doubly
  exponential for AL Weyl).
- **Examples** run the meta-algorithm with exact integral witnesses,
  machine-checked identities and measured source count and degree:
  A_1/A_n, D(X) for a smooth affine curve, k_q[Z^N], A_n(H),
  Laurent-Euler, and M_n(A_1) or End(P) with regular d.

Exposition: introduce S1 by width and simultaneous avoidance. Since
dR+hdR=R iff hd lies in no maximal right ideal containing dR, simplicity
gives one correction per obstruction and S1 one correction for all. With
finitely many maximal obstructions, avoiding finitely many proper subspaces
over infinite k already proves S1. This explains the mechanism; the
finite-test escape lemma strictly generalizes it, and "finite-obstruction
compression" is the existing weighted-localization theorem, not a new
programme. Producing S1 without assuming simplicity would prove simplicity
first, so a new simplicity criterion is deprioritized.

Usefulness beyond unification: Theorem A would close the stable-structure
line for simple Noetherian rings if new; the constructive layer extends
effective Stafford, used for bases of free modules and flat outputs of
linear time-varying systems over Weyl algebras, to D(X), difference and
quantum settings.

## Abstract essence (working formulation)

This is an interpretive lens, not a theorem. Its value is measured only by
new statements, correct failure predictions and algorithms it yields.

1. **Base-point-free linear systems.** Put N=R/dR and W=image of Rd in N,
   a k-subspace. Then WR=N iff RdR=R, so simplicity at d says W has no base
   point: no maximal submodule contains W. S1 says W contains a single
   generator of N, since dR+hdR=R iff hd+dR generates N. Stafford is
   therefore a basic-element (Bertini-type) statement: a base-point-free
   linear system of corrections has one member avoiding every obstruction.
2. **Obstruction dimension.** A generic member avoids an obstruction stratum
   when that stratum is small relative to W. Over an infinite field,
   finitely many Schur spaces at the top weight are avoided by a
   determinant-degree argument. Commutative basic-element theory
   (Eisenbud–Evans, Forster–Swan) pays one generator per dimension layer.
3. **Nested corrections in one slot.** Stafford's dimension-free overhead
   comes from the prescribed-tail affine form: later layers correct
   H inside B+Ha, H=H_0+H_1a_1+H_2a_2a_1+..., with tails a_i chosen to
   annihilate earlier progress. Simplicity makes every nonzero tail
   nondegenerate, so layers compose without new terms. This is the step
   commutative rings lack, and it matches the nested denominators of the
   crossed-product producer.
4. **Categorical form.** For an object G with subobject U whose
   endomorphism translates sum to G, define translational width as the
   least number of translates, one of them the identity, summing to G.
   Rings are G=R, U=dR; projective transport is G=P. The inner-comparison
   conjecture reads width(U)<=c(U)+1, with c the comparison number of G
   against U. Inputs: an exact dimension filtration with finite length at
   the top layer, enough central scalars, and fullness for nonzero tails.

One-line form: **Stafford is a dimension-free basic-element theorem. In a
simple setting, obstructions filter by dimension, each layer is finite at
its top after localization, and simplicity nests every later correction into
one slot through nonzero tails.**

Further horizons, each needing its own test, not promoted: other dimension
theories (Gabriel dimension, poset deviation) beyond Noetherian rings;
sheaves of simple algebras on non-affine bases (local S1 plus gluing);
C*-algebraic comparison (Cuntz semigroup), where openness of invertibles
makes density arguments exact. Purely set-theoretic covering analogues lose
linear genericity and give width equal to the covering number, as in the
Artinian case. Priority must be checked against Eisenbud–Evans, Stafford
(1981) and Coutinho's noncommutative basic-element theorem.

## Active mathematical frontier

The structural core is S1: for every nonzero d, some H,u,v satisfy
1=du+Hdv. Over right Ore domains, prescribed-tail compression gives the full
affine identity, torsion cyclicity and the generic module consequences.
Stafford38's controlled source belongs to a stronger layer. The weighted
localization theorem supplies a noncircular S1 producer; the filtered and
coordinate classes instantiate its actual localization hypotheses.

The constructive Weyl gap now has a written solution through polarized charts
and finite rank tests. For the broader structural classes, a finite chart index
set alone still does not compute active charts, simple quotients, Schur-space
escape witnesses or bounded original-ring sources. Seek a comparable effective
producer, accounting for input tail complexity and whole-presentation costs.
Compare any proposed improvement with the shorter predecessor-plus-AL Weyl
baseline, rather than treating mere computability as the breakthrough.

First settle the finite-Krull candidate: check the primary Stafford
(1976–1983), Robson (1976) and McConnell–Robson stable-structure sources for
the d-independent S1 statement or its two-generation consequence, then
obtain human reading of the categorical and dimension documents. Until then
the special-class producers keep their own status and are not reframed.
The additional Salem (1994) and Bellamy comparisons retain dimension-dependent
bounds. Robson's full pp.153–172 and the original stable-structure texts remain
uninspected; the bounded search settles neither priority nor a counterexample.

In parallel, compare exact fixed-divisor and cyclicity conclusions against
the full crossed-product literature. Jaikin-Zapirain already proves controlled
stable TWO-generation throughout the simple D*Z^N class, and affine corrections
chosen in the original ring for localized targets. Neither two-generation nor
localization-based lifting is a new contribution of this programme. The
precise stronger output and proof comparison remain open.

The intrinsic conjecture beyond finite Krull dimension and the arbitrary
twisted-symbol producer remain open. Ordinary coefficient-point complements are not Ore even
in one quantum pair; the explicit obstruction defeats that localization route,
not quantum geometry. Clearing a division-localized certificate cannot turn
a nonzero coefficient into 1. The established coordinate descent avoids that
invalid inference and constructs original-ring qualitative witnesses.

Identify effective primitives for the actual local tests and source choices. The abstract filtered proof's first
algorithmic gap is computing homogeneous ideal generators with lifts,
representations and bounded decompositions. Later Schur-space and module
operations need separate effective contracts. No generic-source argument may
infer generic membership merely from one good specialization.

## Literature and repository boundaries

Use the [literature workflow](literature/README.md) and
[source ledger](literature/SOURCES.md). The ignored corpus contains 64 PDFs
(61 distinct hashes), including the existing mailuefterl collection. PDF
bytes, extracted text and the local manifest remain ignored. Zotero yielded
no matching local items; no account reconfiguration was performed.

For the constructive layer, Leykin (2004), Hillebrand–Schmale (2001),
Quadrat–Robertz (2007, 2014; Stafford/OreModules), Stafford's 1981
Forster–Swan theory and Coutinho's basic-element papers are already in the
ledger but not yet compared. Compare Leykin's algorithm and primitives first,
before any constructive novelty claim.

Stafford's finite-length prescribed-tail methods and dimension-one results
are prior inputs. Generic Weyl membership bounds, constructive generation
algorithms and reconstruction methods also exist. Compare the exact strongest
statements before attributing any extension to this programme.

Keep one research repository and one formal repository. Select eventual paper
and Palomar entry boundaries from the actual proved contributions. There is no
publication/Overleaf repository yet. Preserve historical research notes as
evidence; this PLAN remains the only live status authority.
