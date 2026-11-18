# Generalized Stafford: live plan

Updated: 19 November 2026. Mode: **INTEGRATE** (research only; paper and formal repository frozen).
Baseline: `e0190db97a0461eacf6693745e52cbf24dd6d609` (actual GitHub main synchronized before RC4). Private research; work on `main`.
Workflow: [math-frontier](https://github.com/krystophny/prompts/blob/e85297df6ffcb6e1051a136a4f8dcee27a6629a3/skills/math-frontier/SKILL.md)
and [proof-audit](https://github.com/krystophny/prompts/blob/e85297df6ffcb6e1051a136a4f8dcee27a6629a3/skills/proof-audit/SKILL.md),
wired as described in [AGENTS.md](AGENTS.md).

This file is the only live status and frontier authority. Its state files are:

| File | Role |
| --- | --- |
| `PLAN.md` | Dashboard: goals, established scope, frontier packets, active lanes, gates |
| [docs/idea-ledger.md](docs/idea-ledger.md) | Every mechanism tried or proposed, with status, obstruction and reopen condition |
| [docs/frontier-tasks.yaml](docs/frontier-tasks.yaml) | Machine task record: one entry per lane, its mode, packet, budget and acceptance |
| [docs/frontier-graph.yaml](docs/frontier-graph.yaml) | Small load-bearing claim graph for the ladder |
| `research/check_frontier_state.py` | Integration check of these four files (links, ids, status vocabulary) |

The wave-by-wave plan is archived byte-for-byte as
[PLAN.history-through-2026-11-02-wave-appendices.md](PLAN.history-through-2026-11-02-wave-appendices.md);
the ladder rewrite as [PLAN.history-through-2026-11-01-ladder-rewrite.md](PLAN.history-through-2026-11-01-ladder-rewrite.md). Older archives and dated
audits are evidence, not alternative plans. The pre-sync consolidated snapshot
is also archived byte-for-byte as
[PLAN.history-through-2026-11-02-git-sync.md](PLAN.history-through-2026-11-02-git-sync.md)
(blob `c77a72f90bd82b962f392d4b7e03e5473c1e4392`). This synchronization retains concurrent results and
the independent finite-T producer from `79c2340`; universal G1--G3 remain open.

The plan before the invariant-ideal integration is preserved verbatim in
[PLAN.history-through-2026-11-02-invariant-ideals.md](PLAN.history-through-2026-11-02-invariant-ideals.md).
The plan before the polynomial-residue integration is preserved in
[PLAN.history-through-2026-11-02-polynomial-residues.md](PLAN.history-through-2026-11-02-polynomial-residues.md).

The plan before the all-operator Nagata theorem is preserved in
[the 12 November snapshot](PLAN.history-through-2026-11-17-nagata-operators.md).

The plan before the coefficient-shift results is preserved in the
[17 November snapshot](PLAN.history-through-2026-11-17-coefficient-shifts.md).

The plan before simultaneous field-chart selection is preserved in the
[coefficient-denominator snapshot](PLAN.history-through-2026-11-17-field-chart.md).

The plan before the all-operator theorem for the finite-centre ring is preserved in the
[17 November snapshot](PLAN.history-through-2026-11-17-rp-operators.md).

The [plan before the multiplier bounds](PLAN.history-through-2026-11-18-coefficient-windows.md) contains the two all-operator theorems.
The [plan before separation of common simple quotients](PLAN.history-through-2026-11-18-common-quotients.md) contains the sharp finite multiplier bound.
The [plan before the trace-domain theorems](PLAN.history-through-2026-11-18-trace-domains.md) records the earlier Frobenius coefficient obstruction.
The [plan before division-ring coefficient selection](PLAN.history-through-2026-11-18-division-coefficients.md) records the critical-quotient kernel obstruction.
The [plan before the rank-one reduction](PLAN.history-through-2026-11-18-rank-one-domain.md) records the sharp order bound for right factors.
The [plan before the three-term examples](PLAN.history-through-2026-11-18-amplified-fullness.md) records the one-element reduction and its generator consequence.
The [plan before the Laurent theorem](PLAN.history-through-2026-11-18-laurent-generation.md) records the obstruction from simple Noetherian quotients.

The [plan before the strong grading theorem](PLAN.history-through-2026-11-18-strong-grading.md) records the skew Laurent result and the reduction of finite lists.

The [plan before the division-ring tests](PLAN.history-through-2026-11-18-division-specializations.md) records the strong grading theorem and the domain with four units.

The [plan before the simple Ore example](PLAN.history-through-2026-11-18-simple-ore-domain.md) records the division-ring tests for the earlier ultraproduct.

The [plan before the source obstructions](PLAN.history-through-2026-11-18-source-obstructions.md) records the locally finite regular-tail theorem and the simple Ore example.

The [plan before the fixed-tail theorem](PLAN.history-through-2026-11-18-singular-ranks.md) records the scalar-multiplier obstruction.

The [plan before finite central selection](PLAN.history-through-2026-11-18-finite-central-selection.md) preserves the concurrent fixed-tail, singular-constant and finite-extension results.

The [plan before the finite coefficient construction](PLAN.history-through-2026-11-18-invariant-subrings.md) records the finite-central selection theorem and Stafford recovery.

The [plan before the one-multiplier test](PLAN.history-through-2026-11-18-multiplier-powers.md) records the first uniform prescribed-column obstruction.

The [plan before the Ore denominator test](PLAN.history-through-2026-11-18-ore-denominators.md) records the three-power example and its scalar rank estimates.

The [plan before the generic-divisor coefficient bound](PLAN.history-through-2026-11-18-generic-divisor.md) records the first-order kernel and Ore denominator tests.

The [plan before the generalized Weyl algebra and order transfer theorems](PLAN.history-through-2026-11-18-generalized-weyl.md) records the generic-divisor coefficient tests.

The [plan before common Weyl directions and generic-input tests](PLAN.history-through-2026-11-18-weyl-directions.md) records the generalized Weyl and order transfer theorems.

The [plan before the coefficient contact theorem](PLAN.history-through-2026-11-18-coefficient-contact.md) records the generic-input criterion.

The [plan before the finite-length tensor theorem](PLAN.history-through-2026-11-18-tensor-tails.md) records the coefficient and vector-field criteria.

The [plan before the mixed differential divisors](PLAN.history-through-2026-11-18-mixed-divisors.md) records the finite-length tensor theorem.

The [plan before the differential Euler theorem](PLAN.history-through-2026-11-18-euler-slice.md) records the one-parameter Weyl residue argument.

The [plan before the transverse-degree estimate](PLAN.history-through-2026-11-18-triangular-weyl.md) records the differential Euler theorem.

The [plan before the ordinary-point estimate](PLAN.history-through-2026-11-18-ordinary-point.md) records the triangular divisor theorem and its Hermite degree obstruction.

The [plan before the double-derivation theorem](PLAN.history-through-2026-11-18-double-derivation.md) records the ordinary-point multiplicity criterion.

The [plan before the singular-tail theorem](PLAN.history-through-2026-11-18-goldie-double-derivation.md) records the right Ore domain result.

The [plan before the translated centralizer test](PLAN.history-through-2026-11-18-centralizer-translates.md) records the right Goldie double-derivation theorem.

The [plan before rational double derivations](PLAN.history-through-2026-11-18-rational-derivations.md) records the translated centralizer obstruction.

The [plan before relative coefficient division rings](PLAN.history-through-2026-11-18-relative-coefficients.md) records the rational double-derivation criteria.

The [plan before the two-direction theorem](PLAN.history-through-2026-11-18-two-laurent-directions.md) records the relative division-coefficient results.

The [plan before the coefficient surface theorem](PLAN.history-through-2026-11-18-stabilizer-slopes.md) records the two-direction curve theorem.

The [plan before the three-dimensional example](PLAN.history-through-2026-11-18-coefficient-surfaces.md) records the general coefficient surface theorem.

The [plan before the arbitrary-rank coefficient theorem](PLAN.history-through-2026-11-18-threefold-returns.md) records the three-dimensional return examples.

The [plan before the critical recovery tests](PLAN.history-through-2026-11-18-recovery-tests.md) preserves the concurrent homogeneous-divisor and transverse-rank results.

The [plan before the abelian grading theorem](PLAN.history-through-2026-11-18-coefficient-rank.md) records the critical recovery and projective fullness results.

The [plan before the maximal-idealizer test](PLAN.history-through-2026-11-18-maximal-idealizer.md) preserves the concurrent all-divisor abelian-grading theorem.

The [plan before the full-fibre and full-idealizer obstructions](PLAN.history-through-2026-11-18-fixed-retention.md) preserves the concurrent abelian-grading theorem and the maximal-idealizer and one-sided positive tests.

The [plan before the projective-multiple theorem and independent Ore-domain audits](PLAN.history-through-2026-11-18-projective-multiples-audit.md) preserves the concurrent W64 chart-patching result and active tasks.

The [latest concurrent plan](PLAN.history-through-2026-11-18-chart-concurrency.md) preserves the minimal-colength criterion, finite-centre chart examples and their next tasks before this audit integration.

The [subsequent colength-refinement plan](PLAN.history-through-2026-11-18-colength-concurrency.md) preserves the exact formula and the next W64-F3 task before final integration.

The [concurrent vanishing-route plan](PLAN.history-through-2026-11-18-vanishing-concurrency.md) preserves its monic-input scope, obstructions and W64-X2 task before final integration.

The [plan before the reviewed source and four-chart results](PLAN.history-through-2026-11-18-rc4-sources-and-charts.md) preserves the incoming main plan byte-for-byte. RC4 proves the full affine identity for the exact two-copy ring and adds an abstract source theorem, while universal G1--G3 remain open.

## 1. Goal ladder

All rings are nonzero, associative, unital, simple and right Noetherian unless
stated. Modules are right modules; finite means finitely generated; regular
means two-sided regular; dimension is right Gabriel--Rentschler dimension;
delta = Kdim(R/dR). Every product keeps its displayed order.

| Rung | Statement | Status |
| --- | --- | --- |
| **G0. Theorem A** | Infinite centre and finite integer delta give, at that d, for all a != 0 and B, some H,U,V with `1 = dU + (B+Ha)dV`. If Kdim R <= omega, every regular d qualifies; then every finite Goldie-torsion module is cyclic with prescribed affine source, and right ideals are at most two-generated | WRITTEN, model-reviewed; core and listed applications formalized, zero divisors allowed |
| **G1. Two generators** | Every right ideal of every simple right Noetherian ring is two-generated (the conjecture recorded by Caro--Levcovitz 2010) | OPEN |
| **G2. Universal Conjecture 3.4** | Every finite Goldie-torsion module over every simple right Noetherian ring is cyclic (Bellamy 2026, Conj. 3.4, lifted from A_n) | OPEN |
| **G3. Terminal claim S** | G0's identity with no centre or dimension hypothesis | OPEN |

G3 implies G2 (finite-generator merge, [proof ledger](docs/proof-ledger-generators-2026-11-01.md)).
There is a second route to G1. If each regular \(s\) admits
\(1=f_1sv_1+f_2sv_2\), then every right ideal has two generators,
with no other hypothesis on the centre or dimension.
[Two-term reduction](docs/lane-W32-G-ordinary-fullness.md)
G2 implies G1 in every simple right Noetherian ring (complement device,
[unmarked cyclicity](docs/unmarked-cyclicity-2026-11-01.md), audited, likely folklore).
G2 already holds in 'rank room' cells such as M_n(S) with n >= Kdim S, any
centre, and whenever the Goldie rank of R is at least Kdim R (UM-13); there G3
is as open as for tails of Goldie rank one. **A counterexample to G3 does not refute G1
or G2.** A counterexample to G2 refutes G3. Rungs G1--G3 are each groundbreaking
at universal scope; G0 is the publishable theorem now in hand.

Already answered at their own scopes (see [Bellamy consequences](docs/bellamy-consequences.md)):
[Stafford38](https://github.com/itpplasma/stafford38-formal) proves Stafford's
Conjecture 3.8 and torsion cyclicity for characteristic-zero Weyl algebras.
[Global Stafford](https://github.com/itpplasma/global-stafford-formal) proves
the same-divisor identity on smooth integral affine D(X), giving the ideal
bound of Björk's Problem 2.10. [Symplectic Stafford, Target A](https://github.com/itpplasma/symplectic-stafford-formal)
proves the affine identity for simple filtered algebras under its characteristic-zero,
commutative graded-domain and finite-dimension hypotheses, including the stated
simple quantizations in Bellamy's §7.1. Bellamy's printed Q7.3 top
endpoint is impossible ([note](docs/bellamy-endpoint-correction-2026-10-31.md)).
Bellamy Q7.1, 7.2, 7.4, 7.6 and Conjecture 7.5 are outside this programme.

## 2. The core proof and where each hypothesis enters

The canonical write-up is [core theorem](docs/core-theorem.md): independent
proof-audits PASS for Sections 0-5 and 6-8 (wave 1), presentation fixes applied. Theorem A is the special case
I = dR, x = Bd, t = ad of the fixed-ideal Theorem A', so there is ONE induction.
It consolidates [direct quotient descent](docs/direct-quotient-descent-2026-10-31.md)
and the fixed-ideal note, with three ingredients:

1. **Strata.** Goldie torsion category T and its Gabriel quotients F_e by
   dimension < e; for dim X <= e, F_e X has finite length and vanishes iff dim X < e.
2. **Source selection.** Escape (`gRt` leaves every finite-dimensional E-space,
   by faithfulness) plus scalar pencils make finitely many epic-germ tests hold
   for some f = B+Ha.
3. **Two-call descent.** With I = dR+fdR and the second call producing g, the
   inclusion `lambda gdL = (f+lambda g)dL - fdL` gives Q inside I_lambda; an epic
   pencil kills the top stratum, so dim drops.

The hypotheses enter at exactly two points:

- **E1, infinite centre:** a NONZERO good lambda must exist in a pencil with
  finitely many bad values, and lambda must be CENTRAL for the inclusion in (3).
  A noncentral c only gives `c gdL in I_c`; the kernel of R/I_c -> R/(Q+I_c)
  is then not killed. Source selection (2) alone is already field-free in
  several forms (additive rank, semilocal head, field-free width with N+1 slots).
- **E2, finite delta:** the count h = 0,...,N+1 must terminate. At a limit
  ordinal the second call's residual dimension is finite but not uniformly
  bounded over the recursive inputs ([source-minimum control](docs/ordinal-source-minima-2026-11-01.md)).

**Elegance rule.** Every extension must enter as "Lemma X' replaces Lemma X" at
E1 or E2, leaving the rest of the core verbatim. Applications with finite
delta verify that hypothesis in the applications table. For the Nagata ring T,
PR-64 replaces the initial dimension bound in (3). The same two-call step
then terminates for every nonzero d, including d = x with delta = omega.

## 3. Established scope

All rows below are written proofs with independent model proof-audits (PASS or
applied REPAIR) unless marked; ledger ids in parentheses; no human review,
novelty or priority is claimed.

| Area | Result | Evidence |
| --- | --- | --- |
| Finite central stages | For each regular nonunit anchor, suppose every finite subset of R lies in a unital subring finite over a commutative central ring, and the maximal support of its anchor quotient is Noetherian of uniformly bounded finite dimension. Then every nonzero tail, including singular tails, admits the full affine identity. No field, grading, centre-size, or dimension bound on R is needed. G3, G2 and G1 hold under these structural hypotheses (PR-88). | [Selection theorem, Section 1](docs/lane-W40-L-singular-selection.md) |
| Locally finite crossed products | Let the degree-zero ring be module-finite over a preserved commutative domain C. A nonzero coefficient in dR whose principal maximal vanishing locus has finite dimension gives the full affine identity at that anchor, for arbitrary unit cocycles. The bound may depend on the divisor. A finite table of coefficients constructs the required central stages (PR-90). | [Subring construction](docs/lane-W41-C-invariant-subrings.md) |
| Stafford's exact source recovery | The original Sublemma 2.4 uses an explicit recovery equation. It transfers to the rank-one row module L=vR when L/sL has finite length, giving L=sL+hsL with h in A=vRu. A positive-dimensional critical quotient has no simple submodule to support that step (PR-89). | [Original-source audit and transfer](docs/lane-W40-S-stafford-source.md) |
| Boundary of finite central selection | No unital subring of A_1(Q) containing both Weyl generators is finite over a commutative central subring. Thus the stage hypothesis is not universal, even in a known positive G3 example. Extending this method universally requires a different selector or a new coverage argument (DI-61). | [Weyl centralizer proof, Section 3](docs/lane-W40-L-singular-selection.md) |
| Prescribed columns after direct sums | For each fixed regular d and nonzero t the minimum number of prescribed columns generating j copies of R/dR is o(j). In a two-sided Ore domain outside the hypotheses the minimum is exactly two for every j, including j=1 (PR-91, DI-62). | [Bounds and exact example](docs/lane-W41-M-prescribed-copies.md) |
| One multiplier over a right ideal | In a non-Artinian simple ring the orbit of I under h spans the ring precisely when the ring is finite on the left over the algebra generated by the centre, I and h. If at most one independent vector in each simple right module is killed by I, then I+hI is already the ring. | [Generation theorem and sharp index](docs/lane-W42-H-one-multiplier.md) |
| Kernels in matrix representations | Over every simple right Noetherian ring, a finite complex exact in the middle over the classical right quotient ring has middle homology of dimension less than εn in every n-dimensional representation of every subring containing a suitable finite witness set. For the actual right kernel, the images of its generators lift along every representation lift (PR-93). | [Theorem and proof](docs/lane-W43-E-kernel-lifting.md) |
| Recovery of a generic divisor | Let d have n² independent central coordinates in a degree-n division algebra. At q<2r a size-r identity factorization through q copies of d recovers d by one ordered right quotient after Gaussian elimination over the coefficient division ring. This recovers all its central coordinates. An ordinary certificate of m terms requires transcendence degree at least ⌈n²/m⌉ over the original centre. A quaternion example attains the bound at m=2. | [Coordinate theorem](docs/lane-W44-C-generic-anchor-witnesses.md) |
| Simple rank-one generalized Weyl algebras | Every finite list of regular anchors, arbitrary offsets and nonzero tails has an integral solution with a common multiplier if every essential right ideal of the coefficient ring contains a nonzero two-sided ideal. This includes every commutative coefficient ring. Torsion cyclicity and two-generated right ideals follow (PR-94). | [Two Laurent rings and the height formula](docs/lane-W45-G-generalized-weyl.md) |
| Transfer between orders | If A satisfies G3, its elements supply all witnesses even for fractional inputs. For simple right Noetherian S, a single nonzero set of rectangular products pAq in S with reverse products qSp in the classical quotient of A transfers G3 to S (PR-95). | [Order transfer and precise dimensions](docs/lane-W45-F-fractional-inputs.md) |
| One Weyl coordinate for a finite list | For triples (d,f,t) of Bernstein degree at most D in a characteristic-zero Weyl algebra of rank n≥1 with D≥1, any exponent N≥8nD admits one linear coordinate ℓ with H=ℓ^N for the entire list. The least size of a predetermined set of coordinates grows linearly with list length at fixed n,D,N (PR-96). | [Degree and direction bounds](docs/lane-W46-W-common-weyl-direction.md) |
| Function-field counterexample criterion | If all certificates escape every finite-dimensional witness space on one fixed finite-dimensional input slice of a simple right Noetherian ring, a finitely generated extension of its centre gives a counterexample in a simple right Noetherian ring. Stafford38, Global and Symplectic Stafford each rule out that escape in their geometric class (PR-97). | [Specialization theorem](docs/lane-W46-P-parametrized-inputs.md) |
| Least derivative power at a coefficient | In every commutative rational differential algebra C, the right ideal generated by c and X^N c in C[X;δ] is the unit ideal precisely when c through δ^N c generate C. In the characteristic-p Weyl algebra the least number of translates of z^m is ⌈p/(p−m)⌉ for 1≤m<p (PR-98, FA-35). | [Jet criterion and modular minimum](docs/lane-W47-J-coefficient-jets.md) |
| Common vector field on a smooth affine variety | On a smooth geometrically integral characteristic-zero affine variety of dimension n, any finite list of nonzero functions of vanishing multiplicity at most M admits one vector-field power of exponent nM. The field may be Hamiltonian for a symplectic form. A single degeneracy line defeats every Hamiltonian for a generically symplectic Poisson bracket (PR-99). | [Global contact theorem](docs/lane-W47-G-global-vector-fields.md) |
| Full tails on tensor products | For a nonzero finite-length cyclic module of a simple non-Artinian ring W, scalar extension to W⊗B by any algebra over the centre permits one prescribed correction for every offset exactly when the tensor tail is full. The Nagata ring over every field extension has the affine identity at each divisor in the first Weyl algebra, with arbitrary operator tails (PR-100). | [Tensor theorem](docs/lane-W48-T-tensor-tails.md) |
| Integral selection on several localizations | One multiplier in the original simple right Noetherian ring with infinite centre works for any finite list of finite-dimensional principal or regular-ideal quotients in right Noetherian intermediate rings. The highest term of the multiplier can be prescribed up to a nonzero scalar at arbitrarily high indices (PR-101). Dimension here is finite integer Krull dimension. | [Integral selection, (1) and (5)](docs/lane-W49-O-integral-selection.md) |
| Mixed differential divisors | For a transverse coefficient, generation with each power is equivalent to invertible integer residues (PR-102). In the scalar-extended Nagata ring, simultaneous generation with a prescribed Weyl direction allows nonunit residues. The mixed divisor (zᵢ−s)bx+z₁ admits every offset and nonzero tail over every algebraic extension of ℚ(s), although every single shift fails over ℚ(s). Divisors (2) and (11) have the same generation property (PR-103). | [Integer test](docs/lane-W49-E-mixed-euler-divisors.md) · [Weyl residues](docs/lane-W49-W-mixed-weyl-boundary.md) |
| Polynomial Euler divisors | In the Weyl extension of a simple differential operator ring D[b;∂] over a commutative Noetherian domain in characteristic zero, every offset and nonzero tail works at P−Φ(w,cb) if c and ∂c generate D. This includes (zᵢ−s)bx+z₁ in the Nagata ring over every field extension of ℚ(s). Replacing the transverse variable by a square can give unbounded residue degrees in one simple module (PR-104, DI-66). | [Divisor theorem and double-zero example](docs/lane-W50-D-differential-euler-divisors.md) |
| First-order Weyl divisors with arbitrary leading power | In the same Weyl extension, let P−F be first-order in P. Suppose F has b-order m≥1, leading coefficient v cⁿp(w) for n≥0, v a unit and p a nonzero scalar polynomial, and lower coefficients of bˡ divisible by cˡ. Every offset and nonzero tail works. The proof bounds polynomial degree by distance from the highest transverse coefficient (PR-105). Dropping one lower-coefficient divisibility permits unbounded degree at the very top of one fixed divisor (DI-67). | [Theorem (1)–(2) and example (9)–(11)](docs/lane-W51-J-triangular-weyl-divisors.md) |
| Vanishing at an ordinary point | In every differential quotient of a polynomial system of rank h and matrix degree L, a nonzero polynomial lift of degree G has order at most h−1+hG+Lh(h−1)/2. This gives the affine identity for first-order divisors (2) at bounded transverse degree, including the second-order family (6) beyond triangular lower coefficients. A fixed neighbouring divisor admits every positive transverse degree (PR-106, DI-68). | [Multiplicity estimate and divisors](docs/lane-W52-V-ordinary-point-bound.md) |
| Right Goldie algebras with a double derivation | Over any central field, a double derivation taking one value 1⊗1 implies that the algebra is a localization of a univariate polynomial ring or is noncommutative simple with simultaneous affine generation for all nonzero tails, including zero divisors (PR-107, PR-108). A fresh indeterminate supplies the multiplier in Cohn’s rational-hull domains. The first Weyl algebra lacks a double slice over its base field (DI-69). Ordinary derivations with slices coexist with three-term divisors (DI-70). | [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Cohn and Weyl](docs/lane-W53-D-double-derivation.md) · [Ordinary slices](docs/lane-W54-F-ordinary-slices.md) |
| Rational double derivations | For a simple right Goldie algebra, a nonzero regular diagonal polynomial value of an integral double derivation suffices (PR-109). For a simple right Noetherian algebra finitely generated over a central field, a double derivation of the classical fraction ring sending an integral coordinate x to 1⊗1 suffices when all nonzero polynomials in x are regular (PR-110). A reducible irreducible-polynomial value forces a factor in the diagonal ideal, and the Weyl division ring has no rational slice over any central field (DI-71). | [Goldie proof](docs/lane-W56-D-polynomial-denominators.md) · [Noetherian proof](docs/lane-W56-N-noetherian-denominators.md) · [Sharp examples](docs/lane-W56-F-reducible-fibres.md) |
| Relative derivations and noncentral coefficients | A right Goldie ring with an integral twisted relative double slice at an Ore coordinate is prime. The affine identity holds exactly when it is simple, with one multiplier for any finite list (PR-111). Every nonsimple example lies between its coefficient Ore polynomial ring and the fraction division ring (PR-112). All matrix corners of a specified four-unit order admit only finite coefficient division rings, and the entire Morita class satisfies the identity without admitting a relative slice (DI-72). | [Generation](docs/lane-W57-R-relative-coefficients.md) · [Classification](docs/lane-W57-I-ore-overrings.md) · [Matrix obstruction](docs/lane-W57-M-division-subrings-in-corners.md) |
| Two independent Laurent directions | The simultaneous affine identity holds in every simple strongly ℤ²-graded ring with coefficient ring Morita equivalent to a commutative Noetherian ring of dimension at most one (PR-118). A finite-centre example realizes every stabilizer line with only four units. Every list of directions fixed in advance can miss a proper ideal in the crossed-product example, while a finite list read from the divisor suffices (DI-73). | [Divisor-dependent directions](docs/lane-W58-D-two-shifts.md) · [Strong grading](docs/lane-W58-Z-two-strong-gradings.md) |
| Two Laurent directions over surfaces | Every simple strongly ℤ²-graded ring whose coefficient ring is Morita equivalent to a commutative Noetherian ring of dimension at most two satisfies the simultaneous affine identity (PR-124, PR-125). One fixed coefficient can realize every stabilizer line and unbounded transverse returns (DI-74, DI-75). | [Two shifts](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Strong grading](docs/lane-W59-Z-strongly-graded-surfaces.md) · [Unbounded returns](docs/lane-W59-D-unbounded-returns.md) |
| Two Laurent directions in coefficient dimension three | One fixed prime coefficient meets each nonzero translate at primes of all but finitely many stabilizer lines (DI-76). Opposite extrema give the full identity in this ring. A linear bound on orbit widths in the two-set criterion suffices, and for every prescribed function there is a positive order whose widths exceed it infinitely often (PR-126, PR-127, DI-77). | [Pair intersections](docs/lane-W60-F-all-pair-contacts.md) · [Simultaneous generation](docs/lane-W60-P-three-coefficient-dimensions.md) · [Growth bounds](docs/lane-W60-C-linear-and-arbitrary-widths.md) |
| Strong lattice gradings in every finite rank | Over a neutral ring Morita equivalent to a commutative Noetherian domain of finite dimension, every finite list of regular homogeneous divisors admits a common affine multiplier of rank at most one, including singular tails. Finite torsion modules over the coefficient domain admit prescribed generators, as do all modules of finite generic coefficient rank if the domain is normal (PR-128, PR-129, PR-132). | [Theorem and full corners](docs/lane-W61-S-strong-coefficient-divisors.md) · [Height-one argument](docs/lane-W61-L-finite-generic-rank.md) |
| Critical quotients and their coefficient ranks | In a lattice-graded domain, finite generic rank is equivalent to integral relations in all basis directions. In lattice rank at least two a mixed principal quotient has countably infinite coefficient rank, but is generically free over the transverse algebra with rank its directional width (PR-133). Critical examples realize every positive finite critical dimension at infinite rank (DI-78, DI-79). | [Rank calculation](docs/lane-W61-T-coordinate-relations.md) · [Critical examples](docs/lane-W61-E-critical-infinite-rank.md) |
| All divisors in strong abelian gradings | Every simple ring strongly graded by a finitely generated abelian group, with degree zero finite over its Noetherian centre, satisfies the full affine identity. One multiplier of rank at most one works across each finite list, for arbitrary regular divisors and nonzero tails. Every finitely generated Goldie-torsion right module is cyclic and every right ideal has at most two generators. Faithful lattice actions also allow a degree-zero order with arbitrary simple Artinian scalar localization (PR-135–140). | [Finite central coefficients](docs/lane-W62-A-finite-central-neutral.md) · [Faithful lattice case](docs/lane-W62-F-lattice-flag.md) · [Commutative reduction](docs/lane-W62-K-commutative-neutral.md) |
| Direct coverage by gradings and filtrations | A simple right Noetherian nondivision domain generated by two rational function fields admits neither a nontrivial lattice grading nor a filtration with commutative associated graded domain. The full identity transfers from its quantum torus (DI-82). | [Localization and nonunit](docs/lane-W62-O-division-subring-obstruction.md) |
| Scalar order transfer to the first Weyl algebra | Even up to scalar denominators in a shared division ring, a simple graded domain with finite-central neutral ring inside the rational first Weyl algebra can supply only rational scalars. The Weyl algebra itself satisfies the full affine identity (DI-83). | [Degree and coefficient argument](docs/lane-W62-W-weyl-suborders.md) |
| Separation over a coefficient subring | Infinite orbits of simple coefficient types of finite-length cyclic restrictions or a grading that splits all submodules give prescribed generators. Over a commutative coefficient domain with the stated finite bimodule fibres, a failure on a locally finite-length restriction forces a quotient with finitely many weights and unbounded exponent at one of them (PR-130, PR-131). | [Separation by shifts](docs/lane-W61-G-separated-coefficient-modules.md) · [Weight support](docs/lane-W61-W-finite-weight-support.md) |
| Prescribed module generators | Finite coefficient heads give a common multiplier when the simple quotients have sufficient endomorphism dimension (PR-113). Infinite spectrum of a locally algebraic commutator or conjugation gives a common multiplier at polynomial divisors (PR-114). | [Coefficient heads](docs/lane-W58-C-coefficient-generators.md) · [Spectral proof](docs/lane-W58-S-spectral-generators.md) |
| Prescribed rank-one element | In every nonzero simple right Goldie ring, fix any rank-one \(z\in R\). Testing \(1=vU+XzvV\) on any set of regular anchors meeting every regular principal right ideal is equivalent to G3. Every finite list then admits a common multiplier and second cofactors of rank at most one. If the Goldie rank exceeds one, \(z\) can be square-zero (EQ-16). | [Fixed-tail transfer](docs/lane-W38-T-fixed-tail.md) |
| Finite extensions | Let \(R\) be finite as a right module over a unital simple right Noetherian subring \(S\), with its regular elements regular in \(R\). Cyclicity of finite torsion modules ascends. If \(S\) satisfies G3 and has Goldie rank \(m\), an \(S\)-invariant left space of rows of dimension \(j>0\) gives G3 at all tails of rank at least \(j/m\). An invariant row line needs only the regular-tail identity in \(S\) (PR-87). | [Finite-extension theorem](docs/lane-W39-E-finite-extensions.md) |
| Singular tails in crossed products | Allow twists in a normalized finite-dimensional coefficient algebra \(K\). Tails of rank at least the least nonzero rank in \(\bigoplus_g u_gK\) admit simultaneous certificates over any scalar field. In the matrix ring of DI-59 one can take \(K=M_2(k)\), which contains rank-one elements (PR-86). | [Constant separation](docs/lane-W38-S-singular-constant-tails.md) |
| Rank threshold for a fixed grading | A non-Artinian simple right Noetherian circle crossed product has Goldie rank two. Every permitted algebra of homogeneous constants contains only zero and units. Finite length of every regular-anchor quotient gives G3 separately (DI-60). | [Circle grading](docs/lane-W39-C-circle-grading.md) |
| Limits of geometric repairs | In a simple right Noetherian ring, every sufficiently late finite-stage representation sends a fixed regular element to normalized rank arbitrarily close to one. A cofinal rank/Chern obstruction with detecting degree at most C times its rank defect forces amplified width greater than (C+2)/(C+1) times the matrix size. A retained Chern obstruction from independent projector blocks of bounded size cannot yield the required counterexample (FA-27). | [Rank concentration and geometric obstruction](docs/lane-W38-F-rank-concentration.md) |
| Singular tails and scalar multipliers | Inside the exact PR-85 class, a matrix ring over a simple differential PID has a singular tail for which every multiplier in the scalar twisted algebra fails. An explicit matrix multiplier succeeds. Extending the regular-tail proof requires a larger multiplier space (DI-59). | [Construction and certificate](docs/lane-W38-S-singular-multipliers.md) |
| Locally finite group of degrees | In a scalar-twisted crossed product with coefficients finite over a preserved commutative domain, one multiplier works for a finite list of regular anchors and regular tails over any fixed scalar field. Thus G1 and G2 hold in that class, and G3 holds for domains over any scalar field (PR-85). | [Coefficient and matrix argument](docs/lane-W37-L-locally-finite-degrees.md) |
| Three terms in a simple domain | A countable simple two-sided Ore domain has a nonzero element of width exactly three. Its width on identity matrices of size \(r\) is at least \((16r+7)/9\), excluding every unital simple right Noetherian subring containing that element. The coefficient construction has an explicit infinite ascending chain of right ideals at every choice of copy numbers (FA-26). | [Domain, lower bound and right ideals](docs/lane-W37-D-simple-ore-domain.md) |
| Fraction ring of a prospective width-three subdomain | Two faithful specializations restrict every noncentral \(s\) in the centralizer of the distinguished element \(d\). Conjugates of each noncommuting \(y\) by the powers of \(s\) are independent on both sides over this centralizer, and \(y\) cannot commute with \(sys^{-1}\). In a commutative skew Laurent fraction presentation, every expression \(d=AB^{-1}\) has a common exponent with noncentral coefficient ratio (FA-25). | [Two specializations and mixed fractions](docs/lane-W36-Q-division-specializations.md) |
| Coefficients and shifts at a three-term divisor | In both constructions at prime sizes, subtracting any element that commutes with b from a nonconstant prime-field rational function of the divisor cannot give an element conjugating b to a distinct commuting element (FA-36). An actual simple Noetherian domain with four units passes the older tensor, conjugation and coefficient-ratio tests in every commutative Laurent presentation and fails this stronger test (FA-37). | [Exclusion](docs/lane-W55-F-centralizer-translates.md) · [Comparison](docs/lane-W55-C-mixed-shift-centralizer.md) · [Valuation argument](docs/lane-W55-V-skew-field-valuations.md) |
| Strong integer gradings | Let \(R=\bigoplus R_i\) be simple right Noetherian, with \(R_iR_j=R_{i+j}\). G3, G2 and G1 hold if every essential right ideal of \(R_0\) contains a nonzero two-sided ideal, in particular if \(R_0\) is commutative. No homogeneous unit is required in \(R\). The finite-list rank and degree bounds hold (PR-84). | [Strong grading theorem](docs/lane-W35-Z-strong-grading.md) |
| Finite centre and only scalar units | A simple right Noetherian domain has centre \(\mathbb F_5\), has only the four scalar units, and is not finitely generated over \(\mathbb F_5\). It satisfies G3. At one regular anchor every multiplier in the degree zero ring fails, while the note gives integral cofactors in every nonzero degree (FA-24). | [Construction and certificate (7)](docs/lane-W35-U-central-units.md) |
| Simple skew Laurent rings | G3, G2 and G1 hold for \(C[z^{\pm1};\sigma]\) when \(C\) is semiprime right Noetherian and every essential right ideal of \(C\) contains a nonzero two-sided ideal. This includes every commutative Noetherian domain. For any finite list the common multiplier can have rank at most one and all its exponents beyond a prescribed bound on either chosen side (PR-83). | [Laurent theorem and faithful torsion example](docs/lane-W34-L-skew-laurent.md) |
| Simultaneous inputs | For every ring in G3, a finite list reduces to a single zero-offset input with regular anchor and rank-one tail, except that finite rings are solved by inversion. Every solution of that one input gives a shared multiplier and individual second right cofactors of rank at most one (EQ-15). | [Common test and ordered formula (3)](docs/lane-W34-S-simultaneous-inputs.md) |
| Three-term obstruction | In the polynomial ring over the rational Hamilton quaternions, \(1\) needs exactly three two-sided multiples of \(1+ui+vj+wk\). The ring is a two-sided Noetherian domain with a proper central ideal. In a positive-characteristic Ore domain all nonzero scalar polynomials in \(d\) generate the unit ideal, yet \(d\) still needs three terms (DI-57, FA-22). | [Quaternion identity (5)](docs/lane-W33-D-domain-fullness.md#a-polynomial-example-over-the-rational-quaternions) · [Ore domain](docs/lane-W33-P-polynomial-fullness.md) |
| Rank-one reduction | For every ring in G3 choose one rank-one factorization \(uv\in R\) in the classical quotient ring. G3 for \(R\) is equivalent to \(A=sA+hsA\) for every nonzero \(s\) in the fixed domain \(A=vRu\) and some \(h\in A\). The reverse construction gives a multiplier of rank at most one for arbitrary offsets and singular tails (EQ-14). | [Domain construction, Theorem 1 and (9)](docs/lane-W32-R-rank-one-domain.md) |
| Projective formulation of ordinary fullness | For any full element d with injective left multiplication, put A=dR. For every unital intermediate ring between A and its left idealizer, A is a faithful finitely generated projective module with trace A and endomorphism ring R; its j-fold direct sum needs exactly w_d(j) generators (PR-134). The bound at j=1 remains open for the universal simple Noetherian case. | [Exact reconstruction](docs/lane-RC1-N-projective-fullness.md) |
| Positive multiples of projective classes | For every nonzero simple right Noetherian R, every positive-rank x in K_0(R) has nx in the projective cone for all sufficiently large n. Every real-valued additive invariant nonnegative on projectives is a nonnegative multiple of normalized Goldie rank. This restricts UM-15 to an actual cone hole before large multiples; it supplies no cancellation or generator bound. Independent proof audit PASS (RC3-RK). | [Propositions 1 and 2](docs/lane-RC3-K-projective-positive-multiples.md) |
| Prescribed sources with annihilator preimages | For a Noetherian module M and additive A, if a family kills each element of M and A is contained in Ab for every family member b, then every c admits a in A with (c+a)R=cR+AR. The actual strict ascent retains the source. Local s-torsion, Ms=M and cofinal intertwining powers supply the hypothesis without a critical-dimension bound (PR-149). Independent audit PASS. | [Source theorem and applications](docs/lane-RC4-L-divisible-nilpotent-source.md) |
| Explicit colength bound outside PR-145 | In N=R_P/((u_1-1)R_P+(u_2-1)R_P), ordered component interpolation constructs (x+ha)V=1+I for every nonzero a. Thus c(a)=0, including along a genuine cofinal Ore family whose nonzero nonunit members fail both PR-145 conditions at t=z+1. N is 1-critical and not finite over T; the ambient ring was already positive (PR-150). Independent audit PASS after the nonzero-qualifier repair. | [Construction and Ore family](docs/lane-RC4-C-colength-bound.md) |
| All monic degrees in the two-copy ring | For every d=Y_1^N+sum_(j<N) Y_1^j a_j with a_j in S[X_1;sigma_1], R=dR+X_1^N dR without a transverse degree bound. A finite B-module with M=MX_1 vanishes, using finite-data periodic specialization and a finite-length window (PR-151). Independent audit PASS; this fixed-multiplier result is separate from the all-input theorem below. | [Monic theorem](docs/lane-RC4-X-monic-reduction.md) |
| Orthant selection and all inputs in R^(2) | The faithful lattice selector retains simultaneous bounds in every flag coordinate (PR-152). Two opposite-chart height patches then prove one common integral multiplier for every finite list of arbitrary offsets and nonzero anchors and tails in R^(2), over every prime field. G3, G2 and G1 hold for this exact ring (PR-153, FA-39). Independent audit PASS; neither a monic normal form nor RC4-X is used. | [Orthant theorem and full affine proof](docs/lane-RC4-P-orthant-patching.md) |
| Whole-source preimages are not universal | At the cyclic 1-critical Euler quotient of A_2(Q), every nonzero f in Mt and annihilator b of f satisfy Mt not contained in (Mt)b. A finite-band index and source-codimension formula over a left division-ring vector space prove this for every nonzero tail. G0 still gives affine generation at the same anchor (DI-98). Independent audit PASS. | [Index theorem and method boundary](docs/lane-RC4-E-source-preimage-boundary.md) |
| Critical recovery and finite correction menus | The equation K=gR+ybR with gb=0 does not force g+y to generate, even when all three source residuals are simple (DI-80). With radical zero, any finite menu in Kt can fail while this fixed spanning equation holds; an explicit centre-F_2 example defeats the entire central pencil (DI-81). | [Critical example](docs/lane-RC1-R-critical-recovery.md) · [Finite-menu theorem](docs/lane-RC1-M-finite-recovery-menus.md) |
| Entire fibres of recovery equations | In an eligible simple two-sided Noetherian domain with centre F_p, every nonzero tail admits a critical spanning pair for which the whole fibre zb=yb consists of nongenerators. Every nonzero operator has finite kernel, and any finite list of annihilators fixed before y can fail simultaneously (DI-86). Any two distinct members of the bad fibre jointly generate K. | [Kernel theorem, obstruction and changing-annihilator criterion](docs/lane-RC2-A-adaptive-recovery.md) |
| Full idealizers and their submodules | For R=A_3(C), d=x_1^3+x_2^3+x_3^3 and the full idealizer T, dR is faithful projective with simple Noetherian endomorphism ring, needs exactly two generators and has asymptotic ratio one. Yet T is neither right nor left Noetherian, and submodules X_q have the same core X_q(dR)=d^2R while q<=mu(X_q)<=q+2 (DI-87). | [Saturation criterion and cubic-cone construction](docs/lane-RC2-P-projective-extraction.md) |
| One-sided idealizer extensions | A proper right ideal containing a regular element in a simple ring is a simple nonunital idempotent ring and the unique minimal nonzero ideal of its idealizer. The stated Ore extensions and arbitrary finite differential towers retain a proper ideal. A simple integral intermediate ring containing that ideal equals the ambient ring; an eligible fractional enlargement of a positive order inherits G3 (DI-88). | [Preservation and conductor arguments](docs/lane-RC2-F-one-sided-orders.md) |
| Ordinary two-term condition | If every regular \(s\) admits \(1=f_1sv_1+f_2sv_2\), every right ideal has at most two generators. Every finitely generated torsion module is a quotient of a projective module \(P\) with \(P\oplus R\cong R^2\). A module whose localization needs \(m>0\) generators needs at most \(m+1\) over \(R\) (UM-14). | [Two-generator theorem and three-to-two reduction](docs/lane-W32-G-ordinary-fullness.md) |
| Two-sided multiples | Write \(n\) for the Goldie rank of \(R\) and \(r\) for the rank of \(a\ne0\). Under G3 the identity is a sum of at most \(\lfloor n/r\rfloor+1\) two-sided multiples of \(a\). The lower bound is \(\lceil n/r\rceil\), with an exact equality criterion when \(r\) divides \(n\). Stafford’s Corollary 3.2(b) gives the ordinary bound two in every characteristic-zero Weyl algebra. A finite-length proof fixes the first left factor in the first Weyl algebra (PR-82). | [Bounds and Weyl proof](docs/lane-W32-F-fullness-rank.md) |
| **G0 core (Lean)** | Theorem A', Theorem A, Corollary B (Kdim R <= omega), C.1, C.2 for simple right Noetherian rings with regular anchors, zero divisors allowed, plus Goldie's theorem; Palomar-ready formal repository at `f0eb5a8` (verified Lean sources `2feca23`): Mathlib-only challenge for A', A, B, C.1-C.3 (14 theorems) proved, statement audit PASS ([audit](docs/lane-palomar-statement-audit.md)), local Palomar comparator replay PASS; Goldie theory and Goldie rank in AlgebraicAnalysis (dd37590); old development on branch `archive/pre-palomar-2026-11-02` | [core theorem](docs/core-theorem.md); formal repo |
| G0 written | Canonical core note (all scopes PASS); two-generated right ideals without domain hypothesis; applications table (Weyl, D(X), quantizations, U(g) quotients, S_lambda) | [core theorem](docs/core-theorem.md) |
| Generator bounds | Infinite centre: torsion modules of dim < omega·k are k-generated; Kdim R <= omega·k gives (k+1)-generated right ideals (UM-9); G2 => G1 in prime rings (UM-2); rank room (UM-4, UM-10) | [W3-D](docs/lane-W3-D-two-slot-absorption.md), [unmarked](docs/unmarked-cyclicity-2026-11-01.md) |
| Transfinite (infinite centre) | One descent step at every ordinal; k slots below omega·k; bilateral merge, colon transversality, stratified reduction (DI-20..31); Kdim R = sup_c(Kdim R/cR + 1) (DI-35); testbed T outside finite-stage transfer (FA-15) with S at its omega-anchor via one-anchor localization transfer (PR-33) and noncentral Euler windows (PR-38) | [transfinite descent](docs/transfinite-descent-2026-11-01.md), [bilateral merge](docs/bilateral-merge-2026-11-01.md), [colon transversality](docs/colon-transversality-2026-11-01.md), [W4-C](docs/lane-W4-C-transfinite-testbed.md), [W5-T](docs/lane-W5-T-transfinite-testbed.md), [W6-T](docs/lane-W6-T-localization-transfer.md), [W8-T](docs/lane-W8-T-euler-window.md) |
| Finite centre: interface | S at delta = 1 equals one step FS; reduction to 1-critical subquotients; base change and Galois descent equal S (CF-21..35) | [interface](docs/finite-centre-interface-2026-11-01.md), [L1b](docs/lane-L1b-fs-delta1.md), [W4-B](docs/lane-W4-B-galois-descent.md) |
| All operators in the finite-centre ring R_P | Every nonzero d,t and arbitrary f admit dR_P + (f + (h_u + h_z)t)R_P = R_P with h_u in K[u_1] and h_z in K[z]. The degree bound for h_u depends only on d and t. G3, G2 and G1 hold for R_P, including every mixed-end operator (PR-71). | [Two-rectangle proof](docs/lane-W27-R-mixed-ends.md) |
| Multipliers chosen before the offset | Fix a regular nonunit d and a nonzero a in a simple ring. Let s be the supremum of the lengths of the finite semisimple quotients of R/dR. The least number of H covering every B is s+1 if s is finite. If s is infinite, every finite list fails at some B even when U,V are unrestricted (PR-74). Fixing finite-dimensional spaces over the centre for both H and V always fails at some B (DI-54). | [Exact number of multipliers](docs/lane-W28-F-fixed-multipliers.md), [two fixed spaces](docs/lane-W28-S-coefficient-windows.md) |
| Transverse differential coefficients | In a characteristic-zero differential Ore extension, suppose d is central in the coefficient ring C, its derivative is invertible modulo dC, C/dC is left Noetherian and R/dR is right Noetherian as a module. Then every tail generating R as a two-sided ideal gives prescribed generation at d, in every quotient dimension. Regular polynomials in a central x with derivative one qualify when C is left Noetherian and R is simple right Noetherian (PR-73). | [Transverse coefficients](docs/lane-W28-D-transverse-coefficients.md) |
| Shared simple quotients | For nonzero right ideals I,J in a simple non-Artinian ring with a nontrivial idempotent, or in a simple non-Artinian two-sided matrix order of size at least two, a unit 1+X with X²=0 gives I+(1+X)J=R if the sum of the smaller multiplicities over common simple quotient types is finite (PR-75). Both quotients can have unbounded semisimple quotient lengths. | [Separation theorem and affine consequence](docs/lane-W29-U-common-simple-quotients.md) |
| Frobenius covering model | For every algebraically closed coefficient field of characteristic p and every h ≥ 1, a unital right Ore subdomain containing t=u^h−z and embedding under evaluation at z=1 lies in F_(p^h)[t]. No simple right Noetherian subring contains t (BD-23). This rules out the proposed counterexample FA-19. | [Right Ore subring theorem](docs/lane-W30-C-frobenius-division-subrings.md) |
| Transfinite trace domains | The shifted-block domains of centres Q and F_p have a trace nonzero at 1 and an omega-critical quotient at z−1. Every nonzero d,t and arbitrary f admit dR+(f+Ht)R=R in each domain (DI-46, PR-76, PR-77). In finite centre a uniform bound on orbit kernels and independent coefficient shifts supply a common source on all simple quotients. | [Trace and dimension](docs/lane-W30-T-shifted-blocks.md), [all operators in finite centre](docs/lane-W30-F-trace-operators.md) |
| Finite centre: independent finite-T producer | Every R_P-module finitely generated over T has prescribed affine cyclicity; integral S at every regular anchor with finite-T quotient, all nonzero a and all B. Includes w-1 and unit extreme coefficients in T, e.g. w^2+(u1+u2+z)w+1 (PR-49). Exact delta(w-1)=1 is separate structural evidence (FA-16) | [difference source](docs/lane-L4c-difference-generic-source.md), [critical anchor](docs/lane-L4b-rp-critical-anchor.md); independent component and integration audits PASS |
| Finite centre: group-algebra anchors | For every nonzero non-unit d in F_p[z^±,w^±], every p, S holds (reducible d by factorization and extension closure, [W20-G2](docs/lane-W20-G2-reducible.md)). For irreducible d of positive w-length: after inverting C every submodule of R/dR is b (x) Frac(C) for an ideal b of O = F_p[z^±,w^±]/(d); R/dR is 1-critical; S holds, by Theorem E with Lambda = O and independently by the window theorem (PR-57). Named anchor (1+z)(w^2+1)+w, with no other verified producer. The descent fails at horizontal anchors (CF-52) | [group-algebra anchors](docs/lane-W20-G-group-algebra-anchors.md); two independent proof-audits, repairs applied |
| Division-ring coefficients | In an amenable crossed product D*G with faithful action on Z(D), a single H in Z(D) works for every finite list of left regular d, nonzero t and arbitrary f. If G acts faithfully modulo inner automorphisms, one H in D works when Z(D) is infinite or D has a nontrivial real valuation in positive characteristic. No central degree bound is needed (PR-78–80). | [Central multipliers](docs/lane-W31-D-division-coefficients.md), [outer automorphisms](docs/lane-W31-O-outer-automorphisms.md), [valued coefficients](docs/lane-W31-V-valued-division-rings.md) |
| Wave 12 (new paradigms) | Window presentations need 1 in [R,R], so trace rings admit none (DI-44, DI-45); End_T(T/dT) = Q[theta'] at x + theta'/(z_1-1) with a one-way reduction to one Euler/Fuchs anchor (FA-15); genericity/closedness of generators in Mt fails (SJ-13, SJ-14, SJ-16); W-local Neumann criterion, sharp over F_q (SJ-15, CF-43); CF-42 instance unconditional, Hom(K_0, N0) = 0 (CF-44). No new S cell, no counterexample | [W12-A](docs/lane-W12-A-weyl-presentation.md), [W12-B](docs/lane-W12-B-generic-Mt.md), [W12-C](docs/lane-W12-C-designed-counterexample.md) |
| Wave 13 (finite centre and limit levels) | Natural pencil: infinite centre replaceable by infinite category-centre Schur characters (CF-45, conditional; collapses to F_p at R_P w-1); limit levels: avoidance form (DI-47), finite tests cannot force the bound (DI-48), graded counting criterion sharp at the top level (DI-49), tail-local least level (DI-50), endomorphism pencils at the T anchor (FA-17). E1, E2 not removed; no counterexample | [W13-E1](docs/lane-W13-E1-natural-pencil.md), [W13-E2](docs/lane-W13-E2-limit-compactness.md) |
| Invariant ideals in T | For d=x+r(z_1)theta'+s(z_1), r nonzero and r,s rational regular at zero, the entire submodule lattice of T/dT is Q[theta']'s ideal lattice; the quotient is 1-critical and S holds at every such anchor (PR-50). This corrects the former omega-critical reading at x+theta'/(z_1-1). The polynomial monic-element criterion is now produced in every positive degree by PR-52 (DI-51) | [W15-T](docs/lane-W15-T-invariant-ideals.md), independent proof-audit PASS |
| Positive-degree residues in T | Every d=x+beta, beta in C[theta';eta] of positive theta'-degree with arbitrary coefficient variables, has finite integer quotient dimension and satisfies S for every nonzero tail and offset. Degree >=2 uses one fixed coefficient localization (PR-53); degree one uses a uniform bound on the exceptional coefficient blocks (PR-54). For beta with coefficients rational in z_1 and regular at zero, the full submodule lattice is Q[theta']'s ideal lattice and the dimension is exactly one, in every positive degree (PR-52) | [fixed localization](docs/lane-W17-T-fixed-localization.md), [linear coefficients](docs/lane-W17-T-linear-coefficients.md), [polynomial classification](docs/lane-W17-T-polynomial-residues.md); component proof-audits PASS |
| Theta'-monic anchors in T | Every T0-module finitely generated over C0[x;epsilon] (C0 = Q[z_1]_(z_1) C'', C'' the tail Nagata ring) is torsion-free over the eta-simple ring C'' and has Kdim <= 1; so every d monic in theta' with such coefficients, in every x-degree, has Kdim(T/dT) <= 1 and satisfies S; Kdim(T/(x^2+theta')T) = 1 (PR-55). With leading theta'-coefficient c in C0 \\ 0 instead of 1, Kdim(T/dT) <= Kdim(C/cC)+4 and S, e.g. x^2 + z_2 theta' ([W18-T5](docs/lane-W18-T5-b-leading.md)) | [b-monic anchors](docs/lane-W18-T-b-monic.md); proof-audit REPAIR applied |
| Theta'-free anchors in T | For d in C[x;epsilon] of positive x-degree with unit leading coefficient, Kdim(T/dT) >= omega: epsilon-stable coefficient ideals embed in the submodule lattice (FA-18). Every x+gamma is outside Theorem A | [theta'-free anchors](docs/lane-W18-T2-b-free.md); proof-audit REPAIR (wording) applied |
| All operators in the Nagata ring T | For every nonzero d, t and every f, some H gives dT + (f+Ht)T = T. Thus G3, G2 and G1 hold for T. If h is the greatest height of a block where the leading coefficient of d vanishes (zero if there is none), one can meet every finite list of integer-level tests with residual dimension at most h+5 (PR-64) | [Differential jets and degree reduction](docs/lane-W25-T-differential-jets.md) |
| Wave 21 (rank of the tail; a covering model) | Tails of Goldie rank >= k: fixed-ideal theorem for Kdim R/I < omega·k (infinite centre) and for rank >= n+1, Kdim <= n (any centre); G2, G1 and S for regular a when the Goldie rank is at least Kdim R (UM-13); nothing in a domain. A non-simple, non-Noetherian Ore domain with a 1-critical module, scalar F_p places and a full tail where the analogue of C fails while the dimension-one lemmas hold for full tails (BD-20); the proposed simple right Noetherian subring for that tail is excluded by BD-23. Offset freedom reduced to an exact criterion (DI-52); scalar-place criterion for C' (CF-53); one-sided avoidance abandoned (CF-54). A ladder of statements implied by the open claim at a 1-critical module, down to Winf (the zero-divisors on N lie in no maximal right ideal), every rung open and each automatic in the catalogue rings (EQ-12, SJ-17). A first-moment window criterion, whose existence form is C itself; exact at R_P, w - 1, with positive generator density for windows of width >= 2 (SJ-18). No universal proof, no counterexample | [W21-B](docs/lane-W21-B-offset-freedom.md), [W21-D](docs/lane-W21-D-independence.md), [W21-E](docs/lane-W21-E-window-sieve.md), [W21-F](docs/lane-W21-F-weakest-toy.md); independent proof-audits, repairs applied |
| Wave 23 (structure versus randomness in Cell F) | C(N, t) holds iff N is cyclic over the idealizer P_t of tR; over P_t every failure would be a 2-generated, locally cyclic, finite-type, non-cyclic module, a global obstruction (EQ-13). Window covers by pencils of places exist iff N has a quotient S^2 and carry no information about C (SJ-23). At R_P, w - 1, windows built from the module action of z meet finitely many places with density of generators tending to 1; the Euler product and exact covers occur only along the quotient-category endomorphisms, so the endomorphism-free regime must be stated with End_Q (SJ-24). Bounded colength never occurs, finite D_N = End_Q(N) occurs with C true, and the quotient pencil adds nothing to CF-22 (CF-55); rigid testbed R' = T[w^±; alpha'] with D_X' = F_p where C holds (FA-20). No universal proof, no counterexample | [W23-A](docs/lane-W23-A-inverse-theorem.md), [W23-B](docs/lane-W23-B-endomorphism-free-windows.md), [W23-C](docs/lane-W23-C-function-field-dichotomy.md); independent proof-audits, repairs applied |
| Locally finite kernels in crossed products | A simple right Noetherian D*G satisfies G3 if every finitely generated subgroup of the kernel on Z(D) is finite, or if Z(D) is infinite and the outer kernel has that property. The kernel algebra is semisimple Artinian. In the polycyclic-by-finite field case a nontrivial Frobenius action forces a finite kernel. For infinite cyclic image, modules finite over the kernel algebra have prescribed generators (PR-63, PR-81, FA-21). | [Locally finite kernels](docs/lane-W31-K-locally-finite-kernels.md), [Frobenius kernel](docs/lane-W23-F-falsifier.md), [orbit identities](docs/lane-W24-A-difference-generic.md) |
| Finite-centre coefficient shifts | In R_P every anchor with a unit w-end in the original coefficient algebra satisfies G3 at that anchor, in particular all w+s. Two complementary localizations cover additional anchors with two nonunit ends, including (1+u1 z)+w(1+u2) (PR-66, PR-67). The field-chart argument also covers every anchor with a unit end in the larger chart coefficient algebra (PR-70) | [One-sided shifts](docs/lane-W26-L-one-sided-shifts.md), [complementary denominators](docs/lane-W26-B-complementary-denominators.md), [field-chart selection](docs/lane-W27-G-field-chart-source.md) |
| Coefficient annihilators and simultaneous ranks | A common annihilator commuting with an infinite coefficient field gives prescribed generation on 1-critical modules with finitely many maximal submodules in each nonzero proper quotient, and a finite-dimensional descent under the stratum hypotheses of PR-65. In prime characteristic a uniform finite window gives arbitrarily high evaluation ranks simultaneously at all places (SJ-26) | [Coefficient annihilators](docs/lane-W26-I-coefficient-annihilators.md), [uniform rank](docs/lane-W26-U-uniform-evaluation-rank.md) |
| Closed-point counts and ordinal bounds | A three-range density theorem requires finite-block independence and both tail estimates (SJ-25). Finite forcing controls every realization of an avoidance type. A uniform finite bound over all required datum classes suffices in arbitrary dimension (DI-53). The two-pole coordinate calculation is a separate Nagata application (PR-69) | [Sieve](docs/lane-W23-D-closed-point-sieve.md), [finite forcing](docs/lane-W23-G-limit-compactness.md), [two-pole coordinates](docs/lane-W24-E-two-poles.md) |
| Method obstructions | Bounded central pencils, linear/norm/Galois descent, additive invariants, numerical states, (Alg), uncountable counting, base change, merges, finite-length routes in R_P | [idea ledger](docs/idea-ledger.md), Part B |
| Sharp boundaries | Prime instead of simple; singular d; a = 0; infinite generation; rank-one cancellation | [structural boundaries](docs/sharp-affine-structural-boundary-2026-10-31.md) |
| Manuscript | The paper lives in `generalized-stafford-paper` (formal freeze e633219; reviewed draft); the earlier writer draft is deleted, see git history at 540bc57 | [paper repository](https://github.com/itpplasma/generalized-stafford-paper) |

**Formalization decision (approved by Chris, 1 November 2026).** The Theorem A
core is `formalize: required` (route stable); its Lean port, including Goldie's
theorem and zero divisors, is merged in the formal repository.

## 4. Frozen frontier packets

**P-S (terminal).** TERMINAL CLAIM: G3. FIRST GAP C: for proper right I containing
a regular element with R/I critical and every t != 0, some H has I + HtR = R
(equivalent to G3, not a premise). FALSIFIER: R, I, t with I + HtR proper for
every H. FORBIDDEN INFERENCES: [ledger Part D](docs/idea-ledger.md#part-d-forbidden-inferences).
Equivalently, choose one rank-one element \(uv\in R\) and put \(A=vRu\) in
the quotient division ring of the coefficients. The open step is
\[
             \forall\,0\ne s\in A\quad \exists\,h\in A
                        \qquad A=sA+hsA .
\]
Simplicity gives \(AsA=A\) as a finite sum. The required two summands
prescribe the first left factor and the same right ideal \(sA\).
Alternatively fix any rank-one \(z\in R\), square-zero if the Goldie rank
exceeds one. On any right-cofinal set of regular \(v\), the exact test is
\[
                             1=vU+XzvV .
\]
A bad anchor stays bad at every regular right multiple. In a domain one
may take \(z=1\), and a bad anchor then fails for every original offset
and every nonzero tail. [Fixed-tail theorem](docs/lane-W38-T-fixed-tail.md)
For a simple right Goldie algebra with a double derivation sending one element to 1⊗1, differentiation twice gives a simultaneous certificate even at a square-zero tail. The simple three-term Ore counterexample has arbitrarily many ordinary commuting slices over its centre. A noncommutative right Goldie algebra with a double slice can never give such a counterexample. [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Ordinary slices](docs/lane-W54-F-ordinary-slices.md)

For simple right Noetherian orders the field-of-fractions criterion also works with noncentral denominators. If the algebra is finitely generated over its central field, a counterexample must lack a quotient-ring double derivation taking an integral polynomially regular coordinate to 1⊗1. Without finite generation, it must lack every such derivation whose tensor factors lie in fixed finite one-sided modules. The Weyl division ring shows that looking for this derivation alone cannot settle the universal claim. [Right Noetherian proof](docs/lane-W56-N-noetherian-denominators.md) · [Weyl obstruction](docs/lane-W56-F-reducible-fibres.md)

A relative derivative permits coefficients in a noncentral division ring. Its residual ideal at a divisor has finite-length quotient, and one can put the later corrections in that ideal without losing the first generator. Simplicity and the right Goldie conditions then suffice. A four-unit positive order admits no such coefficient choice even after passing to an arbitrary Morita equivalent ring. [Retention](docs/lane-W57-R-relative-coefficients.md) · [Obstruction](docs/lane-W57-M-division-subrings-in-corners.md)

In two Laurent directions, one coefficient can vanish at primes with every stabilizer line. In coefficient dimension at most two, two translates without a common height-one prime meet in finitely many primes. A tie between two extreme terms forces periodicity on a finite set of input primes. These facts suffice for an integral multiplier even with unbounded transverse returns. Above dimension two the same intersections can contain infinitely many primes. [Surface proof](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Uniform witness lists](docs/lane-W59-K-compact-witnesses.md)

An element of quotient-matrix rank \(r\) requiring more than
\(\lfloor n/r\rfloor+1\) two-sided multiples to obtain \(1\) refutes G3,
where \(n\) is the Goldie rank of \(R\).
[Equivalence](docs/lane-W32-R-rank-one-domain.md) · [Rank bound](docs/lane-W32-F-fullness-rank.md)

One way to supply the missing generator is to construct an order A already satisfying G3 and rectangular matrices p,q with nonzero pAq contained in the target and qRp contained in the quotient of A. Opposite Laurent localizations give the identity directly for simple rank-one generalized Weyl algebras under PR-94. Taking A to be the full coefficient division ring in the transfer forces the target to be Artinian. No construction of such a positive order for every remaining target is known. [Rectangular products](docs/lane-W45-F-fractional-inputs.md)

Write \(w_d(j)\) for the fewest copies of \(d\) through which the identity
matrix of size \(j\) factors. Every ring in G3 satisfies
\(\lim_j w_d(j)/j=1\) for regular \(d\). A positive-characteristic Ore
domain has \(w_d(j)=j+2\) even though every nonzero scalar polynomial
in \(d\) is full. The domain has proper central ideals. A unital simple
right Noetherian subdomain containing \(d\) would refute G3,
and it would have to lack a finite presentation over the prime field.
Along prime matrix sizes, every unit in such a subdomain is a scalar.
[Limit and exact widths](docs/lane-W33-F-amplified-fullness.md) · [Subdomain criterion](docs/lane-W33-P-polynomial-fullness.md)

In the corank-one width-three ultraproduct, even all the powers of a single left multiplier fail at the distinguished element. A different Ore domain has a full three-term orbit and at most three prescribed columns at every matrix size, yet the scalar equation fails. Its anchor and multiplier generate a free algebra over the prime field, and every nonzero word polynomial there has amplified width at most the size plus a constant. This second domain has a proper central ideal and an infinite ascending chain of right ideals. [Orbit and column construction](docs/lane-W42-F-three-powers.md)

In the three-power example let A be the subring generated by d and the field of rational functions in h over the prime field k. The fraction division ring of any simple right Ore subdomain containing d intersects A exactly in k[d] (FA-29). In particular even hd is excluded. Every fixed complex over k[d] exact over k(d) has bounded middle homology at all sufficiently large stages. A subdomain containing d alone is still possible on these tests. [Intersection theorem](docs/lane-W43-O-ore-denominators.md) · [Comparison of the two systems](docs/lane-W43-E-kernel-lifting.md)

For the same example, allow arbitrary central rational functions and every element of the division algebra over the divisor-independent stage coordinates. In the algebra they generate with d, even ordinary fullness of d fails. The fraction ring of any simple right Ore subdomain T containing d meets the word algebra over the companion coordinates exactly in Z(T)[d], where Z(T) is its centre. Every unit of T is central. An eligible T must have fixed matrix witnesses whose coordinates recover all n² independent divisor coordinates (FA-31, FA-32). [Generic divisor](docs/lane-W44-C-generic-anchor-witnesses.md) · [Fraction intersection and units](docs/lane-W44-O-divisor-independent-fractions.md)

In both generic-divisor candidates, write C for the centralizer of d in a prospective fraction ring F, with centre Z. For every b outside C, the map from C⊗_Z C to F/C sending a⊗c to abc+C is injective. Along prime sizes d acts trivially on every commutative field that its conjugation preserves (FA-33). Moreover, in every integral fullness identity for d some coefficient has reduced norm transcendental over the joint field of the divisor and companion coordinates, even without degree bounds (FA-34). [Spectral obstruction](docs/lane-W46-C-generic-centralizer.md) · [Auxiliary norm](docs/lane-W46-H-auxiliary-coordinates.md)

The obstruction also applies to adjoining common multiples while keeping the fixed cyclic matrix and both projector families. On one fibre every common multiple has rank at most k+1 in size 2k+1, where k is the block size. A simple right Noetherian domain supplies a common multiple of rank greater than three quarters of the size in every representation containing its finite witnesses (FA-30). [Projector theorem](docs/lane-W43-G-projector-intersections.md)

A separate construction makes a width-three domain simple by forcing the translates of every nonzero coefficient to generate the unit ideal. Infinitely many independent coefficient variables give a strict ascending chain of right ideals. In the right Noetherian case, a scalar-twisted locally finite group of degrees with coefficients finite over a preserved commutative domain instead gives G3 for domains.
[Simple Ore construction](docs/lane-W37-D-simple-ore-domain.md) · [Locally finite degrees](docs/lane-W37-L-locally-finite-degrees.md)

A repair retaining a cofinal width-two obstruction detected by independent
projector blocks of uniformly bounded size still has a positive asymptotic
width gap, even if the displayed ascending
chain is removed. A detector of the displayed rank/Chern form in an admissible ring must have
rank defect divided by matrix size tending to zero and detecting degree
divided by rank defect tending to infinity (FA-27). For the locally finite
positive theorem, retaining its scalar multiplier algebra at singular tails
is false, even in a matrix ring where an explicit unrestricted multiplier
succeeds (DI-59). [Geometric restriction](docs/lane-W38-F-rank-concentration.md) · [Scalar-source obstruction](docs/lane-W38-S-singular-multipliers.md)

The scalar restriction is repaired under a different structural input by PR-88.
A finite central stage turns amplified fullness into local surjections in a
prescribed multiplier family; Baidya's theorem selects one global member.
This handles all nonzero tail ranks when the stage and support hypotheses
hold. The concurrent PR-86 constant-separation theorem retains its own
scope without those support assumptions. Neither is claimed to subsume
the other. In the circle grading, PR-88 applies below the minimum constant
rank, with support dimension zero. No such finite central stage can contain
both generators of the first rational Weyl algebra (DI-61).
[Finite central selection](docs/lane-W40-L-singular-selection.md)

The two restrictions on a candidate subdomain, central units and no
finite presentation, occur together in a simple right Noetherian
domain where G3 holds. In this example every unit is a prime-field
scalar, and the successful multipliers at \(d=s_0^2,\ a=1,\ B=0\)
must leave even the commutative degree zero ring.
[Example and certificates](docs/lane-W35-U-central-units.md)

If a simple right Noetherian subdomain contains the width-three
element \(d\), every noncentral member of its fraction-ring
centralizer passes both conjugation tests. In a commutative skew
Laurent fraction field this excludes even a noncentral conjugate of
a homogeneous element anywhere in that centralizer. A mixed Laurent
polynomial candidate must have a nonzero noncentral constant coefficient. Even with such a coefficient, a single additional nonzero shift term is excluded for every nonconstant prime-field rational function of the divisor, and for all conjugates. [Translated centralizer obstruction](docs/lane-W55-F-centralizer-translates.md)
[Division-ring tests (1)–(4)](docs/lane-W36-Q-division-specializations.md)

Taking a simple right Noetherian quotient of this ultraproduct cannot
give the counterexample. Every right Noetherian quotient of a
nonprincipal ultraproduct over the positive integers is semiperfect.
Consequently every simple right Noetherian quotient is simple
Artinian, where a regular element is invertible.
[Quotient theorem](docs/lane-W33-Q-simple-quotients.md)

For rings with a nontrivial idempotent and for two-sided matrix orders
of size at least two, each failure requires the common simple types of
R/I and R/tR to have infinite total smaller multiplicity (PR-75).
This may come from infinitely many distinct types or a type of infinite
multiplicity on both sides. The Frobenius covering domain cannot supply the
required simple right Noetherian subring at either proposed tail (BD-23).
For division-coefficient crossed products, PR-78–80 give one source
without counting simple quotients. A general critical quotient need not
come from any such presentation. In the Nagata quotient at \(x\), with
\(d=t=x,\ f=0,\ H=z_1^m\), the minimum \(x\)-order of a right factor
is \(m-1\) for every \(m\ge1\) (DI-56).
[Right factor theorem](docs/lane-W31-I-right-factor-windows.md)

**P-C1 (finite centre).** General first gap: G on 1-critical cyclic subquotients of
R/dR with zero socle and infinite heads (CF-26). The finite-centre test ring R_P satisfies the affine identity
for every operator, tail and offset (PR-71). The proof chooses one polynomial
in each of two commutative coefficient subrings, with a degree bound in the
first independent of the second. All R_P anchors are controls.
[All-operator theorem](docs/lane-W27-R-mixed-ends.md)
The shifted-block trace domain of centre F_p also satisfies the identity at
every operator, including the omega-critical quotient at z−1 (PR-77).
[All-operator proof](docs/lane-W30-F-trace-operators.md)
Tails of Goldie rank at least two are settled in the one-dimensional
finite-centre cell (UM-13). Equivalently, C(N, t) says that N is
cyclic over the idealizer P_t of tR, over which N is always 2-generated and
locally cyclic (EQ-13). The endomorphism-free regime is the one with
quotient-category endomorphism ring D_N = End_Q(N) finite (SJ-24, CF-55); there
the first gap is C at cyclic 1-critical twin-rigid modules (every Hom(xR, N) is
Z(R)), with calibration testbed FA-20, where C holds.

**P-Dω (transfinite, infinite centre).** First gap: colon transversality with the
corrected quantifier (DI-27): for gamma-critical R/I and every source with residual
e >= 0, a good second source whose induced top-stratum endomorphism has small
cokernel for infinitely many lambda. Dynamic cancellation alone does not
retain the old bilateral closure, even in a 2-critical module (DI-43,
[exact cycle](docs/lane-L2d-dynamic-merge.md)); a successful third correction
exists in the same fibre. In the Nagata ring T the prescribed identity now holds
at every nonzero operator, including all shifts x+gamma and all mixed
operators (PR-64). The quotient T/xT is omega-critical (FA-15), and a
positive-order operator in x alone with unit leading coefficient has
quotient dimension at least omega (FA-18). Derivatives of rational
polynomial multipliers reduce the degree in the second operator away from
finitely many blocks fixed by d. Their heights bound the residual uniformly
for both calls of the finite descent. The open step beyond T is to obtain
such a starting bound at an arbitrary critical quotient of limit dimension.
[Differential jets, §§3–5](docs/lane-W25-T-differential-jets.md)

There are also simple trace domains of dimension at least omega+1 in
characteristic zero and in characteristic p. A trace nonzero at 1 excludes
the Weyl, Euler and Fuchs window presentations. Prescribed generation
holds in both domains, for every operator (PR-76, PR-77).
[Construction and trace](docs/lane-W30-T-shifted-blocks.md)

Tails of Goldie rank >= k are settled below omega·k (UM-13). At a rank-one tail a failure of C at an
omega-critical module forces every nonzero submodule to have zero radical, and
the exact missing statement is a submodule fixed before the source (DI-52).

**P-G2 (unmarked).** G2 iff R/dR ⊕ R/J cyclic for regular d, critical R/J; exact
gaps (O1) finite centre with 2-critical K and (O2) infinite centre with
dim K >= omega·2, the same crux as P-C1 and P-Dω. Every finitely generated Goldie-torsion module over R_P and either shifted-block trace domain is cyclic by PR-71, PR-76 and PR-77. G2 and G1
hold when the Goldie rank is at least Kdim R (finite, any centre) or at least k
with Kdim R <= omega·k (infinite centre) (UM-13).

## 5. Next work

RC4 closes W64-F4 by an explicit source construction and W64-X3 by all-monic rigidity plus a separate all-input four-chart proof. The highest-information universal tasks remain the stable-deviation closing lemma W64-V and construction of a source outside the verified structural classes. DI-98 rules out supplying whole-source annihilator preimages universally; it does not rule out retaining only the selected vector. No coverage theorem for arbitrary simple right Noetherian rings is inferred.

| Lane | Mode | Target |
| --- | --- | --- |
| Paper, formal | FROZEN | Chris, 10 November 2026: the paper and the formal repository stay pinned at their current freezes until new research results exist; no paper or formal development until then |
| K_0 filter (W64-K0) | FALSIFY | In cell E1 or E2, a simple right Noetherian ring with a projective right ideal P such that 2[R]-[P] is not projective refutes G1--G3 (UM-15). The witness must be an actual positive-rank cone hole although all its sufficiently large multiples are projective; nonnegative real-valued additive invariants are only multiples of rank (RC3-K). [Filter](docs/lane-W64-K-k0-filter.md#1-necessary-conditions-on-k_0) |
| Stable deviation at limit levels (W64-V) | DISCOVER | The merge residual Y is zero or satisfies Kdim_R(Y)+1 <= dev_phi(X), with ordinal successor (DI-91). Prove the closing lemma DI-92, a good second source with small phi-stable deviation, or refute it. Extracting a uniform fibre family from its failure is also unproved. [Bound and lemma](docs/lane-W64-K-k0-filter.md#2-a-bound-by-the-deviation-of-varphi-stable-submodules) |
| Chart patching at finite centre (W64-S-T) | DISCOVER | Finite-centre charts exist (FA-38) but keep centre and dimension (CF-58, DI-93), and every known instance is already covered. Find a ring whose charts fall under PR-139 or PR-140 while the ring does not, or retire PR-142 for E1. [Construction and limits](docs/lane-W64-S-F-adnilpotent-charts.md) |
| Two translates in a fixed domain | DISCOVER | For A=vRu and nonzero s, construct h with A=sA+hsA. At a positive-dimensional critical quotient, a method required to repair an arbitrary preassigned spanning pair cannot always remain in its fixed fibre (DI-86). Jointly choosing the initial source and annihilator remains open. For b'=br, preserving the quotient class requires ann(cb)+ann(yb+gR)=R; no general selection of c and r that also makes y+c generate is supplied. [Exact criterion](docs/lane-RC2-A-adaptive-recovery.md) |
| Extraction from a projective trace ideal | DISCOVER | For A=dR over its full left idealizer T, use the simple right Noetherian endomorphism ring directly to prove mu_T(A)<=2, or exhibit a counterexample with that endomorphism ring. The basic full-idealizer failure is also recorded in DI-84; a selector requiring Noetherianity of T needs a separate proof in its proposed class. Noetherianity cannot be transferred to T or A_T: even inside a two-generated A, one fibre XA=U has unbounded finite generator numbers (DI-87). A continuation may select directly on the right R-ideals XA or add control of Hom_R(R/A,R/U); ACC on the cores alone does not control their fibres. [Exact obstruction](docs/lane-RC2-P-projective-extraction.md) |
| Simple rings beyond idealizer extensions | FALSIFY | A new one-sided construction must destroy the proper inherited ideal by a mechanism outside the Ore-preservation hypotheses of DI-88. Adding differential variables cannot do this. A simple fractional enlargement containing the tested positive order's right ideal inherits G3; a counterexample must avoid those inclusions. [Preservation theorem](docs/lane-RC2-F-one-sided-orders.md) |
| Comparison with a known positive order | DISCOVER | At a non-Artinian target outside the known classes, construct one positive order and rectangular matrices satisfying both inclusions of [the order transfer theorem](docs/lane-W45-F-fractional-inputs.md). Fractional-input factorization detects only the division ring, even in the four-unit examples (DI-64). |
| Integral recovery outside graded orders | DISCOVER | Find a right-cofinal family of regular anchors in a general simple right Noetherian ring for which one prescribed rank-one tail produces the unit. The graded construction uses a faithful action on integral coefficients. DI-82 excludes that presentation in a positive ungraded example, where a specific order supplies cofinality. DI-83 excludes all scalar transfers from finite-central graded domain sources to the rational first Weyl algebra. |
| Singular tails in locally finite gradings | DISCOVER | PR-90 removes the finite invariant extension hypothesis. Beyond the inputwise finite principal maximal-support bound, produce a selector at a fixed rank-one tail that does not depend on either a low-rank constant (PR-86) or finite central support dimension (PR-88). The circle grading is now a control for both mechanisms. |
| Regular element requiring three terms | FALSIFY | Construct a unital simple right Noetherian subdomain containing \(d\) in the domain of FA-22, or exclude one using an additional property of such rings. A finite presentation over the prime field is excluded. Along prime sizes, every unit of the subdomain must be central. All nonzero scalar polynomials in the chosen element are full. The separate simple Ore construction FA-26 excludes every such subdomain by its amplified lower bound. For the independent-projector geometric route, FA-27 also excludes every bounded-block repair: detecting degree divided by rank defect must become unbounded. |
| The distinguished element without its companion | FALSIFY | In the three-power example, construct or exclude a simple right Noetherian subdomain containing d whose witnesses recover every central coordinate of d. Every unit of the subdomain is central. Test auxiliary-dependent coefficients whose reduced norms have poles of order at least the matrix size in the radial valuations. Every noncommuting fraction must also satisfy the centralizer tensor test. In a commutative skew Laurent presentation the next unresolved polynomial case has a noncentral constant coefficient and at least two nonzero shift degrees. |
| Unbounded witnesses on a fixed input space | FALSIFY | In an infinite-centre ring outside the three geometric classes, vary all inputs within a fixed finite-dimensional space and exclude all certificates in successively larger witness spaces. In the Nagata differential ring both the anchor and tail cannot be restricted to coefficients: one fixed derivative power covers those inputs after every field extension, with bounded cofactors on fixed rational slices. Divisors in the first Weyl algebra also admit bounded witnesses for every fixed input space and arbitrary operator tails. The genuinely mixed divisor (zᵢ−s)bx+z₁ and the families (2) and (11) now work over algebraic extensions of ℚ(s). At polynomial Euler divisors the affine identity now holds over arbitrary field extensions. All powers (zᵢ−s)ⁿbᵐx+z₁ and the lower terms allowed in (1) now admit every tail. The Hermite example with a missing lower coefficient factor rules out any uniform bound on the polynomial degree at the top. An ordinary-point estimate handles the fixed-height Hermite family even over arbitrary Nagata scalar fields. The divisor (7) has unbounded height in one ring. Extending this method requires control independent of that height or a different decomposition. [Ordinary-point estimate](docs/lane-W52-V-ordinary-point-bound.md) [Degree bound and obstruction](docs/lane-W51-J-triangular-weyl-divisors.md) [Polynomial Euler divisors](docs/lane-W50-D-differential-euler-divisors.md) [Mixed divisors](docs/lane-W49-W-mixed-weyl-boundary.md) [Finite-length tensor theorem](docs/lane-W48-T-tensor-tails.md) [Coefficient theorem](docs/lane-W47-J-coefficient-jets.md) A successful exclusion gives an eligible counterexample by [function-field specialization](docs/lane-W46-P-parametrized-inputs.md). |
| Extraction from powers | DISCOVER | In a simple right Noetherian domain, test whether a full finite orbit of dR gives a single prescribed column, allowing arbitrary integral multipliers. It does at simple-module kernel dimension at most one. Polynomial extraction already fails in a simple Noetherian matrix ring. The simple Ore example admits common full orbits at every finite list but fails right Noetherianity. |
| Common source on a critical quotient | DISCOVER | In a domain or at infinite total smaller multiplicity, construct one H such that I+HtR=R. In dimension one, a fixed nongenerator may have finite-length cokernel even though the two annihilator spaces needed for the next correction are infinite. A new mechanism must control the quotients on which the previous choice already succeeded. |
| Counterexample outside the Frobenius model | FALSIFY | Supply a simple right Noetherian ring and a critical quotient whose nongenerators contain the entire image of a nonzero tail. The evaluations in the Frobenius covering model exclude every right Ore candidate containing its specified tail (BD-23). |
| Bottom rung | DISCOVER | Winf at a cyclic 1-critical module (EQ-12). A failure at m means no product of elements outside m kills a nonzero element of N, forces unbounded multiplicities of R/m in the tops of cyclic submodules, and makes every annihilator maximal among right ideals avoiding those products (SJ-19); bounded tops cannot give the contradiction (SJ-20). The one-sided prime ideal principle adds nothing (SJ-21); a simple non-division subring with a simple submodule in N gives the rung (SJ-22). Next: in prime characteristic with finite centre, decide whether every 1-critical Goldie-torsion R/I has a simple non-Artinian subring A with A/(I ∩ A) of finite length, or find a ring where it fails |
| Lang descent at finite endomorphism rings | DISCOVER | Compute the window groups (CF-32) at a 1-critical module whose endomorphism ring is F_p (CF-16 testbed, or a 1-critical subquotient at the CF-42 instance, End = F_p by CF-51): an open orbit meeting the geometric generators gives the generator over F_q by Lang's theorem |
| Window count without endomorphisms | FALSIFY | First moment (SJ-18) and Lang window descent (CF-32) on windows of a 1-critical module with End_Q = F_p (SJ-24): first on the rigid testbed FA-20, where C is known, then on the maximal submodules of R/dR at the CF-42 instance that meet right windows |
| Idealizer class | DISCOVER | An invariant of P_t-modules, analogous to an ideal class, whose vanishing is the cyclicity of R/I over P_t (EQ-13); test it on the model of BD-20 (where it must be nonzero) and on FA-20 (where it must vanish) |
| Twin-rigid modules | DISCOVER | C at cyclic 1-critical twin-rigid modules (CF-55 first gap), using an input that twin-rigidity supplies and the model of BD-20 lacks; calibrate at FA-20 |
| Crossed-product falsifier | FALSIFY | By FA-21 and PR-68, the only polycyclic-by-finite field crossed products that can still hold a counterexample have infinite kernel and no Frobenius element (class N), outside R_P and the other proved cases |
| Multiplicative input | DISCOVER | An argument at a scalar-place 1-critical module that uses an input BD-20 does not cover (a non-full difference of tails, or ACC on right ideals of the ring), for instance a multiplicative covering lemma for the products Ra (CF-54) |
| Transfinite descent beyond T | DISCOVER | At a cyclic omega-critical module without a differential slice, construct a finite starting bound valid for every tail, offset and finite integer-level test list. Finite tests alone cannot force the bound (DI-48). PR-64 supplies it for T |
| Common source beyond crossed products | DISCOVER | At an ungraded critical quotient, construct H together with its right factor, allowing its order to depend on H. Bounding individual simple-image kernels fails (DI-55), and no fixed right-factor space certifies all successful H at zero offset (DI-56). The Nagata quotient has no homogeneous-unit presentation and its exact orders are known. |
| Optional | DISCOVER | Residues of R_P (Riccati irreducibility, rate-mismatch finite length, rank-r orbit ideals); a transfinite testbed escaping all declared producers |

The source comparison and the resulting strategy decision are recorded in
[Stafford, Tao and Gowers: applied strategy](docs/lane-W40-M-strategy.md).
The new proof uses the algebraic selection theorem as an actual input;
methodological analogies supply no additional ring-theoretic premises.

Candidate filter for falsification: prove simplicity, right Noetherianity,
regularity and the target cell first; rings covered by any audited producer are
controls. Quantum tori and twisted group algebras over finite fields are never
simple; skew polynomial rings over division rings are covered (FA-13).
For simple right Noetherian division-coefficient crossed products, the
locally finite kernel cases above are controls. So are outer-faithful actions
on division rings of positive characteristic with a nontrivial real
valuation, including finite coefficient centre and moved valuations.

**Unrestricted critical source.** For a fixed offset, a single multiplier must
generate in all simple quotients simultaneously. Every finite family of simple
quotients admits a common choice. At unbounded semisimple quotient lengths,
even at zero offset and for each nonzero tail, a nongenerator can pass any
specified finite family of tests. Every finite list of multipliers fixed
before the offset can fail, even at
\(w-1\) in \(R_P\), where the identity holds (PR-74). Finite tests alone do
not supply the required common choice. Over an infinite centre, two
data-dependent coefficient spaces suffice under the separation and dimension
conditions in PR-72. Simplicity supplies separation for a given right space.
The simultaneous dimension bound on a general critical quotient is open.
The differential argument supplies a different construction when corrections
away from any prescribed finite set of degrees still generate (PR-73).
[Multiplier bounds](docs/lane-W28-F-fixed-multipliers.md) ·
[Coefficient spaces](docs/lane-W28-S-coefficient-windows.md) ·
[Degree projections](docs/lane-W28-D-transverse-coefficients.md)

For nonzero right ideals \(I,J\), a unit \(1+X\) as in PR-75 suffices
even when both semisimple quotient lengths are unbounded. Its inverse
\(1-X\) lets one impose the interpolation conditions on the side of
smaller multiplicity for each shared simple type. In a domain the only
square-zero element is zero. In a matrix ring over a domain, padding the
tail by zero preserves the single coefficient after projection, but
introduces a whole simple module in the tail annihilator. The finite
multiplicity condition then requires bounded semisimple quotients of
\(R/I\) again. Padding with a second copy of the tail allows two
coefficients after projection. [Separation proof](docs/lane-W29-U-common-simple-quotients.md) ·
[Corner transfer, §§1, 4](docs/corner-transfer-torsion-absorption-2026-10-31.md)

Simplicity, right Noetherianity and a trace do not supply the finite kernel
bound used for the shifted-block trace domain. In a domain of centre F₅,
a single simple image of a 1-critical module already has an infinite kernel
over its endomorphism field, and all division subrings are algebraic over F₅.
The affine identity holds in that domain by the faithful crossed-product
theorem. [Critical quotient with infinite kernel](docs/lane-W30-I-infinite-kernel.md)

The Nagata test ring T satisfies the
full identity despite its infinite-dimensional principal quotient. Its
project-specific inputs are the differential slice, simultaneous choice
of rational parameters over the blocks, and a dimension bound for modules
finite over the one-operator subring. The general transfinite problem
(P-Dω) and the finite-centre problem (P-C1) remain open.

**Recovery and extraction tests (RC1--RC2).** The finite-menu obstruction now extends to the entire fibre of a fixed recovery equation in an eligible critical module. Allowing adaptive choices or infinitely many cofactors inside that fibre cannot repair it. The prescribed generator exists elsewhere in the same module, so this is a method obstruction, not a counterexample to G3. Even accumulating failed cyclic submodules loses the selection problem: two distinct members already span K. Source preservation still requires `tq in Rt`, whereas annihilator preservation requires `qb in bR`. A changing-annihilator argument has the precise comaximality test above, but no universal successful selector. In the projective formulation the full idealizer itself can fail Noetherianity, with unbounded submodule generator numbers over a fixed core; the example nevertheless has mu_T(A)=2. The tested one-sided idealizer extensions remain nonsimple or inherit a positive order's G3 theorem. G1--G3 remain open.

**Maximal idealizer test (RC2).** The largest idealizer of d=x_1^3+x_2^3+x_3^3 in A_3(C) is neither right nor left Noetherian. Smith--Stafford Proposition 1.6 identifies its quotient by dR with the differential-operator ring of the cubic cone; the original Bernstein--Gelfand--Gelfand proof gives an ascending chain of two-sided ideals there. The chain lifts to the idealizer. This refutes automatic transfer of Noetherianity from the ambient ring; the projective formulation and the Weyl positive theorem remain valid. [Proof and primary sources](docs/lane-RC2-N-maximal-idealizer.md)

**Ore-domain reformulation (W63, W64-K).** G3 is equivalent to ordinary cyclicity of finitely generated torsion modules M with MJ=M over the auxiliary right Ore domains T with trace ideal J (EQ-17), and in a fixed R to prescribed pairs J=fT+cT for its trace ideals (EQ-18). The asymptotic generator number over those T is max(r, γ_{T/J}(M/MJ)) without assuming G3 (PR-141); the exact finite formula retains its G3 hypothesis. No right Noetherian ring lies between dR and the idealizer of dR in one length-two example (DI-89), and finite-central abelian-graded rings admit no order transfer to A_1(Q) (DI-90). A model literature pass found no published result settling G1--G3 in an open cell. It supplied the K_0 filter UM-15, the deviation bound DI-91 and four E1 discards (CF-56). The complete W63-C/D equivalences passed independent proof audit RC3-RCD at e3e7b59; W63-F/G, including their conditional finite counts and unconditional asymptotic count, passed RC3-RFG at the same freeze. W63-I/M retain their prior review status. W64-K Section 1 and the repaired ordinal-safe Lemma 3 passed RC3-RK at 7bf4d94; its historical discards and proposed closing lemma were not promoted. The previously asserted uniform fibre extraction is now explicitly unproved. The concurrent W64-S chart-patching note retains its separate prior review status.

**W64 wave (18 November 2026).** Seven lanes ran, each by one model worker with controller checks of the load-bearing steps and no independent audit. New positive tools: the colength criterion EQ-19 (C at a 1-critical module iff the least colength is bounded along regular right multiples), its first proof of C under a two-sided unit condition (PR-145), transfer of the affine identity to finite extension domains (PR-146, covering simple K*G with G virtually free abelian), and a pencil-free Euler step from Stafford38 for generalized Weyl algebras (PR-143, PR-144). New limits: finite-centre charts exist but keep centre and dimension (FA-38, CF-58, DI-93); the Stafford38 route needs a monic normal form that automorphisms cannot supply at finite centre (CF-59, DI-95, DI-96); ACC on the natural chains does not bound the colength (SJ-27). Every finite-centre candidate built in this wave is a control or remains open (FA-39, FA-40). Among the crossed-product families examined in W64-F3, the remaining candidates are K*G with G not virtually abelian and division-coefficient crossed products outside the controls. This is not a classification of all finite-centre simple right Noetherian domains. Those W64 priorities are now resolved at their stated scopes by RC4-C, RC4-X and RC4-P. The original W64 proofs retain their prior review status except for the specific dependencies checked in the RC4 audits. Universal G1--G3 remain OPEN.

**Projective classes and the remaining construction (RC3).** The new positive-multiple theorem and the rank-only real additive invariants passed independent proof audit at 7bf4d94. The K_0 counterexample route therefore needs a cone hole at the original class, despite positivity of every sufficiently large multiple. The three constructive tests of joint source/annihilator selection, extraction using saturated-ideal ACC, and ordinal source descent supplied no new selector: the missing step remains an actual single generator with the prescribed recovery. No new failed-route note was persisted for those tests. G1--G3 remain OPEN.

A separate explicit simple right Euclidean domain satisfies the full affine identity but is neither left Ore nor left Noetherian, over any base field. Its principal right quotients have finite dimension over the coefficient division ring, so the finite-length argument applies. Thus left Ore and left Noetherianity cannot be inferred from G3 to produce a counterexample (DI-85). [Construction and ordered proof](docs/lane-RC2-C-one-sided-positive.md)

The concurrent W62 theorem supplies all divisors in the finite-central abelian-graded class, superseding the earlier homogeneous-divisor boundary there. It does not supply a grading or a suitable order transfer for every simple right Noetherian ring. Finite critical filtration still consumes the prescribed-source condition in equation (E2). The adaptive annihilator attempt still requires a permitted correction w with q ann_R(wb)=Q and a suitable regular lift, where Q=K/gR and q=yb+gR. No general construction is established. G1--G3 remain open; the tested routes do not supply a terminal proof or refutation.

**Reviewed universal boundary.** The finite-central-stage theorem is proved under its
stated hypotheses, and Stafford's finite-length recovery transfers to the
rank-one row module. The unrestricted input remains a construction of
\(h\in A\) with \(A=sA+hsA\), or equivalently a source at a prescribed
rank-one tail on a right-cofinal set of regular anchors (EQ-16). The
finite-stage route cannot be universal as stated: its structural premise
already fails for the fullness witnesses of a single Weyl generator (DI-61). All sufficiently large diagonal amplifications succeed universally, but a bounded column count of two at every size still permits scalar failure in a two-sided Ore domain (DI-62). A universal continuation
therefore needs a replacement global selector or a new coverage theorem.
For the Stafford route, equation (7) requires both spanning and
\(\operatorname{ann}_R(y)+bR=R\); replacing the finite-length simple
submodule by a positive-dimensional critical one does not supply it.

Right Noetherianity and simplicity together are still needed to test unrestricted extraction from a full orbit in a domain. A single element covers any finite list in the simple Ore model, while the separate rank-two defect construction also passes the bounded-column and word-polynomial width tests. [Positive criterion and simple Ore obstruction](docs/lane-W42-H-one-multiplier.md) · [Combined tests](docs/lane-W42-F-three-powers.md)

These are checked limits of the investigated mechanisms, not a refutation
of G3. The backlog still contains discovery problems; no remaining step
in this wave is merely verification of a supplied universal construction.
G1–G3 remain open. The new results have written proofs and scoped independent
model audits, with no new Lean formalization, human review or manuscript
promotion. The concurrent W39 results are retained without scope changes.

## 6. Gates

**PROVED:** full quantified statement at its rung, complete written proof, actual
reconstruction of H,U,V (or the generator), separate proof-audits of distinct
load-bearing steps plus one integration audit, exact formal status. Formalize
the actual producer in the formal repository, never the equivalent condition as
a premise.

**REFUTED:** explicit ring and inputs, proofs of every retained hypothesis, an
all-H (or all-generator) obstruction, independent verification. Record the exact
cell; claim no larger boundary than proved.

**Promotion and release:** human review and prior-art audit precede any claim of
novelty or any public release; neither is authorized. **Manuscript authorized
(Chris, 2 November 2026):** the paper for Theorem A in `generalized-stafford-paper`,
scoped to the formalized results (core, Corollaries B and C, applications)
plus a short open-problems section on G1--G3, E1 and E2; the
extensions draft (beyond omega, the finite-centre testbed R_P) stays out. Steps:
formal freeze, prior-art and citation audit, statement map, writing, blind
audits, human review (rewrite inputs now in the paper repository, `docs/rewrite-inputs.md`).

## 7. Navigation

[README](README.md) (results index) · [idea ledger](docs/idea-ledger.md) ·
[task record](docs/frontier-tasks.yaml) · [frontier graph](docs/frontier-graph.yaml) ·
[core graph](docs/proof-graph.yaml) · [completion graph](docs/completion-proof-graph-2026-10-31.yaml) ·
[generator status](docs/generator-boundary-status-2026-11-01.md) ·
[completion audit](docs/completion-audit-2026-10-31.md) ·
[proof-search audit](docs/proof-search-audit-2026-11-01.md) ·
[source ledger](literature/SOURCES.md) · [formal repository](https://github.com/itpplasma/generalized-stafford-formal).

**Reviewed source and chart wave (RC4, 19 November 2026).** Main was synchronized to the actual GitHub commit e0190db before work. Independent frozen audits passed for the source theorem (RC4-RL), the explicit colength construction after a nonzero-qualifier repair (RC4-RC), all-monic rigidity with the primary right-Groebner premise checked (RC4-RX), the full four-chart affine theorem after notation clarification (RC4-RP), and the Euler source-preimage obstruction (RC4-RE). PR-149 removes criticality and colength from the divisibility mechanism; PR-150 constructs an actual source and cofactor outside the PR-145 conditions; PR-151 retains an explicit fixed multiplier at all monic degrees; PR-152--153 close FA-39 at every input. CF-59 and the stronger product obstruction CF-60 remain true but are bypassed for this ring. DI-98 proves that the new abstract preimage hypothesis cannot be supplied universally, even in a known positive ring. RC4-V produced no new stable-deviation selector or route-changing obstruction, so no duplicate gap note was added. Universal G1--G3 remain OPEN: the missing construction is still I+HtR=R for an arbitrary cyclic critical Goldie-torsion quotient and nonzero tail. Paper and formal repositories remain frozen; none of these class results is promoted to a universal premise.
