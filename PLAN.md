# Generalized Stafford: live research state

Updated: 21 October 2026. Private repository; work on `main`.

## Objective and scope

Develop one structural proof of Stafford identities that contains the main
Weyl, Global and Symplectic results and reaches further classes. Preserve
Stafford38 as a separate first paper. Its controlled Weyl source is stronger
than the qualitative identity and remains an additional theorem.

Explicit computability is a central objective. The eventual construction must
return witnesses in the original algebra, exact reconstruction maps and
independently checkable certificates. Seek degree, coefficient, sparsity and
presentation bounds. Qualitative existence or exhaustive witness enumeration
does not meet this objective. Minimum generator count can increase every
other cost; useful algorithms must measure the whole presentation.

The intrinsic horizon is the affine identity for every simple bilateral
Noetherian domain over an infinite central field. It remains conjectural.
The cocycle-twisted-symbol target is also broader than the currently proved
structural hypotheses. Neither is an established culmination of the programme.

This file owns research status. The written dossier starts at
[docs/proof.md](docs/proof.md), with dependencies in
[docs/proof-graph.yaml](docs/proof-graph.yaml). Model audits, human review,
formal verification, correspondence and originality are separate obligations.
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
shifts is exactly n. This is a proved sparsity tradeoff, not a full quantum
structural theorem or a practical-performance claim.

[Effective reductions](docs/effective-construction.md) include the existing
Aschenbrenner–Leykin Weyl degree baseline, explicit height bounds, bounded
rank-one feasibility, generic specialization, reconstruction and relation
transfer. The power-coordinate family d=x^m has a sharp source-order lower
bound and linear-degree explicit witnesses. The full effective target is open.

## Gates

| Gate | State | Evidence or remaining obligation |
| --- | --- | --- |
| Exact commutative-symbol target | WRITTEN; MODEL-REVIEWED | Theorem 1 and complete two-part proof; actual symbol-map interface checked. |
| Complete abstract written proof | WRITTEN; MODEL-REVIEWED | Localization, survival, finite tests, source selection, colon identities, both recursive calls and extraction are explicit. |
| Stronger central-finite symbols | WRITTEN; MODEL-REVIEWED | Theorem 6 and actual central-support producer; formalization and prior-art comparison pending. |
| Independent mathematical audit | MODEL COMPLETE; HUMAN OPEN | Separate scopes and integration reviewed; no human review is claimed. |
| Concrete structural applications | WRITTEN; MODEL-REVIEWED | Application proofs; geometric Lean adapters remain absent; broad PBW source boundary retained. |
| Rank and cancellation suffix | WRITTEN; MODEL-REVIEWED | Explicit functionals and shears; no Noetherianity needed here; opposite S1 retained where used. |
| Full quantum/crossed-product theorem | CANDIDATE UNDER INTEGRATION | New finite coordinate-chart descent and self-contained top-chart producer are being checked; see active frontier below. |
| Effective construction and bounds | OPEN | Proved suffix and baseline bounds do not yet compute controlled sources in the full structural classes. |
| Literature and contribution comparison | OPEN | Exact classical finite-length and dimension-one predecessors identified; no novelty conclusion for the stronger results. |
| Renamed commutative Lean replay | PASSED | Native full verifier passed at d6a0eaba9dbef273a324fed8e0018728f92296db; subsequent affine-left patch also passed. Formal repository owns exact revision evidence. |
| Written-to-Lean correspondence | PARTIAL | Existing commutative theorem replayed; pinned current dossier map and new formal changes need integration. No central-finite, quantum or effective formal theorem claimed. |
| Publication/Palomar | DEFERRED | Stable theorem scope, completed correspondence and human release decisions first; no submission performed. |

## Active mathematical frontier

A new route may close the full simple quantum-torus theorem, including
arbitrary divisors and tails. Localize at all nonzero elements of coordinate
subgroup algebras for one fixed lattice basis. Define dimension directly as
the maximum rank of a surviving coordinate chart. The chart family is finite.
At top rank, vanishing of one-coordinate enlargements makes complementary
monomial orbits finite over the subgroup division ring. This can produce the
finite-length tests without a GK-dimension identification.

The two recursive calls are synchronized at the same chart rank. The existing
colon certificate controls their union at every actual localization; ordinary
and activated pencils then kill all top-rank charts. The conditional induction
has passed its separate proof audit. The source-free producer, general
crossed-product coefficient scope and final composition remain under integration.
Do not promote this candidate until those proofs are frozen and checked.

Seek one weighted-localization theorem containing this finite-chart argument
and the already proved central-support argument. Its conditions must be
independently constructed localization/dimension properties, never a disguised
assumption of cyclicity or of the Stafford identity.

Ordinary coefficient-point complements are not Ore even in one quantum pair;
the explicit obstruction is in the central-finite note. This defeats that
specific localization route, not quantum geometry. Division-localized
certificates alone give a nonzero coefficient after denominator clearing,
which cannot be silently promoted to 1. The finite-chart route instead aims
to construct integral certificates through descent.

After the structural proof is stable, identify effective primitives for the
actual local tests and source choices. The abstract filtered proof's first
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

Stafford's finite-length prescribed-tail methods and dimension-one results
are prior inputs. Generic Weyl membership bounds, constructive generation
algorithms and reconstruction methods also exist. Compare the exact strongest
statements before attributing any extension to this programme.

Keep one research repository and one formal repository. Select eventual paper
and Palomar entry boundaries from the actual proved contributions. There is no
publication/Overleaf repository yet. Preserve historical research notes as
evidence; this PLAN remains the only live status authority.
