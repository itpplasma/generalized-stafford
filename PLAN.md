# Generalized Stafford: live research state

Updated: 31 October 2026. Private research; work on `main`.

This is the sole live status authority. The preceding full plan is preserved byte-for-byte in [the 31 October archive](PLAN.history-through-2026-10-31-corollary-planning.md), original blob `44d9024b17dc649cf71636553f1a0d3e8bbe2566`. The earlier [21 October archive](PLAN.history-through-2026-10-21.md) is also retained. Archives and dated execution reports are evidence, not alternative live frontiers. No proof source, original Stafford repository, formal repository, or publication artifact was replaced by this consolidation.

## 1. Present result and evidence boundaries

The programme has a common scalar-compression mechanism, a filtered same-divisor theorem, conditional prime-spectrum generation, and several concrete relative-localization producers. It now also has complete written corollary deductions, matrix-residue cancellation, arbitrary-coefficient geometric families, and exact finite topological certificates.

**Written proof is not the same as independent verification.** The latest cancellation/family arguments are complete deductions from named upstream lemmas. They have been checked in this execution for factor order, rank capacity, nonflat descent, and the displayed algebraic implications, but have no new independent mathematical audit or Lean proof. Earlier recorded model audits retain their original scopes; they do not certify these new compositions. No historical priority or publication claim follows.

**Unrestricted torsion absorption (TA), unrestricted C1, and arbitrary-ordinal intrinsic descent are NOT proved.** Rank-one cancellation is FALSE in general, not a remaining universal conjecture: see Section 5.

The current completion record is [completion audit](docs/completion-audit-2026-10-31.md). The new dependency inventory is [completion proof graph](docs/completion-proof-graph-2026-10-31.yaml); the original [core graph](docs/proof-graph.yaml) retains its own scope.

## 2. The compact unifying theorem package

### 2.1 Filtered same-divisor theorem and its original specializations

[The core theorem](docs/proof.md) proves

    1 = d u + (B + H a) d v

for nonzero d,a and arbitrary B in a simple algebra over an infinite central field, with exhaustive unital nonnegative filtration whose ACTUAL symbols are a commutative Noetherian domain of finite Krull dimension. Its [structural adapters](docs/applications.md) include the main Stafford38, Global Stafford and Symplectic Stafford identities. The original Weyl fixed-source power theorem is an additional, more specific statement; it is not an arbitrary prescribed-coordinate consequence of existential H.

[Compact corollaries](docs/compact-corollaries-2026-10-31.md) now gives the written module deductions with their separate Ore, opposite-S1, finiteness and coherence hypotheses. These include cyclic torsion modules, two-generated ideals, rank-plus-one generation, presentations R^2 -> R^(r+1) -> M -> 0 for finitely presented rank-r modules, free-plus-rank-one splitting, rank-at-least-two cancellation/K0 classification, and size-two representatives in stable K1. None asserts short resolutions, rank-one cancellation, K1 injectivity, or bounded operator order.

The Bellamy corollary workstream now has written deductions: Björk's two-generator question at the supported smooth affine D(X) scope; Stafford structure for SIMPLE conic symplectic quantizations; and [affine PBW twisted differential operators](docs/twisted-differential-corollaries-2026-10-31.md). Simplicity is assumed or structurally proved where appropriate; Losev's general canonical-simplicity conjecture is not thereby solved. Classical consequences and new scope must be attributed separately.

### 2.2 Arbitrary commutative coefficient families without a grading

[Geometric family compression](docs/geometric-family-compression-2026-10-31.md) gives one package for R=A tensor_k C, where:

* k has characteristic zero; A != k is simple with Z(A)=k;
* A has an exhaustive nonnegative unital multiplicative filtration whose actual symbols are a finitely generated commutative geometrically integral k-algebra;
* C is ANY nonzero commutative k-algebra, with no Noetherianity, reducedness or dimension requirement.

With q(M) the maximum closed-fibre division-ring rank, finite modules satisfy q(M)<=mu_R(M)<=q(M)+1, with prescribed offsets and primitive right tails. Primitive denominators are full bilateral regular Ore. Constant-rank projectives split free-plus-a-two-generated ideal. Projectives of rank AT LEAST TWO in every coefficient fibre cancel common finite projective summands, without a constant-rank assumption. Left and right algebraic Bass stable range are exactly two.

The new point of the written composition is finite-model descent without an honest Z-grading. It consumes the existing finite-type filtered dimension, tensor rank-preservation, localization and opposite torsion proofs. It covers fixed smooth affine differential-operator, affine TDO, simple filtered quantization and Laurent-Euler families satisfying these checks. It does NOT cover arbitrary parameter-varying commutation relations or arbitrary Azumaya twists of A.

### 2.3 Matrix residues, Azumaya coefficients and varying ranks

[Artinian cancellation](docs/artinian-cancellation-2026-10-31.md) removes the division-residue and constant-rank restrictions from the preceding cancellation argument. Its hypotheses are bilateral regular Ore localization; bounded weighted Artinian residue ranks with open tests; FINITE-FAMILY rank preservation; saturated denominators; and LEFT prescribed torsion compression. Its rank assumption is length(P_x)>=2 length(A_x) at every residue.

The proof constructs a full free column, a denominator-valued dual, and one transverse column. It does NOT assume the whole localized complement is free. Explicit shears then prove cancellation. It also realizes K0 classes whose normalized residue ranks are >=1 and classifies actual projectives whose ranks are >=2, conditional on the stated residue-detection hypotheses.

For every nonzero commutative Q-algebra C, every Azumaya C-algebra B and n>=1, the existing graded/finite-coefficient producers verify this interface for A_n(B). Therefore projectives with normalized ranks >=2 cancel, including varying/fractional ranks, and both algebraic Bass stable ranges are EXACTLY TWO. The arbitrary-base proof forces an OPEN rank inequality on an entire finite coefficient model. No split Azumaya presentation or constant degree is assumed globally.

The upper bounds retain their upstream proof dependencies. The lower stable-range bound is elementary: pass to a coefficient residue and a matrix corner, then use the Weyl row (x_1,partial_1*x_1). This is not a topological stable-rank statement.

## 3. Completed corollaries and geometric certificates

### Independent constructive branch now incorporated

The commits after the previous consolidation supplied a separate short proof
route. [Primitive polynomial compression](docs/primitive-polynomial-compression-2026-10-31.md)
proves explicit exponent-separated cyclic generators over every commutative
Q-algebra. [One-shot induced-bundle splitting](docs/one-shot-induced-bundle-splitting-2026-10-31.md)
uses it to split an induced rank-r bundle as R^(r-1)+I and to give two
generators of the residual projective ideal. This route does not consume
the universal filtered theorem, arbitrary-prime TA, relative rank exchange,
or the arbitrary-coefficient generator theorem.

[Three-shear completion](docs/commutator-completion-2026-10-31.md) completes
every central unimodular row of length at least three over A_1(C), for any
commutative ring C, using inverse matrices of operator order at most four.
The formula is functorial in the row and its specified Bezout witness.
[The classical-limit note](docs/semiclassical-frame-boundary-2026-10-31.md)
proves that a genuinely nonclassical frame cannot extend regularly across
hbar=0; the displayed construction has poles of order at most four after
inverting hbar. Positive-metric finite-order unitary maps have order zero.
These conclusions have direct algebraic proofs; no claim of optimal frame
order or historical priority is made.

- [x] Write the compact Bellamy and module-theoretic deductions with exact hypotheses.
- [x] Supply relative splitting and cancellation in the division-residue case.
- [x] Extend cancellation to matrix residues and fibrewise lower bounds, including arbitrary Azumaya Weyl coefficients.
- [x] Remove honest grading from arbitrary-base UNTWiSTED geometric operator families.
- [x] Derive exact stable range two for those supported families.
- [x] Establish the general-manifold forward application: stably equivalent bundles of rank >=2 become equivalent by finite differential matrices after one auxiliary Weyl pair. Differentiation is in the auxiliary variable; no pointwise frame, unitary map, or PDE-order preservation is asserted.
- [x] Give an explicit rank-one operator ideal carrying the Bott second Chern class, independent of universal Stafford inputs.
- [x] Expand and verify the entire order-six Bott projector square, including a negative control.
- [x] Display two explicit Bott ideal generators, of orders zero and 46, with an exact polynomial-anchor certificate; see [two generators](docs/two-bott-generators-2026-10-31.md).
- [x] Give a universal order-four central-row completion, with explicit inverse and coefficient-base-change formulas.
- [x] Prove induced-bundle splitting and positive-rank K0 realization independently of the general cancellation/localization package.
- [x] Replace the impossible unrestricted rank-one cancellation target by an explicit counterexample.
- [ ] Independent review of the new proof compositions and of their exact upstream interfaces.
- [ ] Full historical comparison and paper-to-Lean correspondence for the new scope.
- [ ] Efficient general construction and useful order bounds beyond the completed central-row and explicit Bott cases.

[Relative Serre splitting](docs/relative-serre-splitting-2026-10-31.md), [division-residue cancellation](docs/relative-cancellation-2026-10-31.md), and [Weyl stable range](docs/weyl-stable-range-2026-10-31.md) remain valid scoped predecessors. Their statements withholding matrix-residue or varying-rank results describe those proofs, not an open gap after Section 2.3.

The [Bott note](docs/explicit-bott-ideal-2026-10-31.md) gives a nonprincipal rank-one ideal with NONZERO reduced K0 information. The [sphere certificate](research/verify_sphere_frame.py) and [differential stabilization note](docs/differential-stabilization-2026-10-30.md) retain their exact scopes. No instanton, self-duality, all-manifold D(Y) theorem, or computational speedup is claimed.

## 4. Existing general architecture retained

[Scalar compression](docs/scalar-compression.md) characterizes the appropriate scalar ideal-containment, affine-offset and finite torsion-absorption properties. The equivalence does not need a field or dimension hypothesis, but scalar certificates remain an input. [Stratified generation](docs/stratified-generation.md) globalizes local TA over selected non-FBN prime factors of a right Noetherian ring. No global central field or finite height is required; the numerical bound is useful when its support cost is finite. These facts do not prove TA for arbitrary selected prime factors.

The existing concrete producers remain available under their source hypotheses:

* [intrinsic obstruction dimension](docs/intrinsic-obstruction-dimension.md), [quotient-length absorption](docs/finite-length-prime-absorption.md), and [central localization](docs/central-localization-absorption.md);
* [mixed finite-coalgebra compression](docs/finite-coalgebra-compression.md), including its density/amenability qualifications and finite-centre examples;
* [integral coordinate compression](docs/integral-coefficient-compression.md), its [exact boundary](docs/coordinate-compression-boundaries.md), and [full divided-power compression](docs/full-divided-power-compression.md) in prime characteristic;
* [finite-coefficient descent](docs/finite-coefficient-descent.md), [graded Azumaya generation](docs/graded-azumaya-generation.md), and the quantum-torus applications;
* relative and marked comparison notes indexed in the archived plan and the core graph.

All-divided-power results in characteristic p are not statements about ordinary positive-characteristic Weyl algebras. Coordinate-parent conditions do not cover arbitrary anchors. Relative generator bounds over nonsimple rings do not imply that every ideal is two-generated. None of these historical scope distinctions has been erased.

## 5. Exact remaining frontier and false targets

**Open U1: arbitrary-prime TA and unrestricted C1.** The first missing implication is a scalar certificate dR+HadR containing a nonzero two-sided ideal for arbitrary non-FBN prime factors, with the required regular anchor and nonzero tail. Existing field/intrinsic-dimension/coordinate producers do not supply it in full generality. The completed global assembly is conditional on that local input.

**Open U2: transfinite intrinsic descent and finite-centre activation.** Finite-dimensional descent cannot be promoted by well-foundedness alone when auxiliary quotient dimensions are cofinal in a limit. An activating quotient-category projection must have an integral lift; the [projection-lifting criterion](docs/projection-lifting-descent.md) identifies, but does not automatically kill, its image and Ext obstructions. The finite-endomorphism and centroid-boundary examples remain counterexamples to shortcuts, not counterexamples to TA.

**Open U3: marked/global comparison beyond the explicit interfaces.** Cancellation of projectives does not solve arbitrary marked singular-image comparison or glue unrelated local choices. Matrix-residue cancellation is now written; generic marked noncentral gluing remains separate.

**FALSE target: unrestricted rank-one cancellation.** The [explicit ideal](docs/sharp-rank-one-boundary-2026-10-31.md) I=x^2R+(x partial-1)R satisfies I+R=R^2 but I is not free. This holds already over A_1(k), and its projector transports the example to all supported commutative-coefficient Weyl rings. The meaningful question is classification within rank-one stable classes, not a universal cancellation theorem.

**Open applications, not short corollaries:** Bellamy's geometric Questions 7.1-7.4, general canonical simplicity, and full QIso/PIso retain their independent research scopes. No Hodge, Jacobian, Dixmier, Langlands or physical-duality conclusion is asserted. Older C2/C3, pole-order, quantization-simplicity and projective-width lanes remain recorded in the archived plan and their own proof notes; none is silently certified here.

## 6. Verification and next gates

The new full certificate command is:

    python3 research/verify_bott_full_certificate.py

A fresh replay on 31 October also passed
`verify_short_completion.py`, `verify_bott_two_generators.py`,
`verify_bott_stabilization.py` and `check_relative_full_ore.py`.
The latter reports 1,052 exact assertions. The sphere completion checker
verifies both inverse products, tangency and projector reconstruction at
order four. The two-generator checker verifies the polynomial anchor,
annihilator divisibility, exponent stride and displayed orders; generation
still uses the written polynomial cyclic-column theorem. Relevant negative
controls were rejected. These are scoped finite checks, not universal proofs.

It uses Python 3.10+, SymPy, and a GCC/Clang-compatible C++17 compiler. The committed Python and C++ blob hashes were matched to the locally replayed sources. All 208 coefficients in f^2-f vanished exactly; 12,653 coefficient monomials were expanded and denominators cleared by 48. The intentionally corrupted projector was rejected. Arithmetic overflow is an ERROR, not a successful verification. The original scalar/Chern and sphere checkers were also replayed successfully. This proves finite identities, not universal theorem statements.

No new Lean build or repository-wide CI was run. The latest checked formal-repository head remains `5c92c4d014bbe4148e024e345ef73b5fc60767c5`; consult that repository for its independently scoped endpoints and correspondence records. Do not infer formal coverage of these new files from predecessor builds or Git signatures.

Next mathematical review should follow the dependency edges in the completion graph: the exact finite-family exchange premise, opposite torsion input, transverse-column construction, and nonflat good-open descent. Next novelty review should compare Stafford's 1977/1978/1981 work, Warfield/Goodearl, Bass/Serre, and constructive Stafford literature. Do not count classical corollaries as independent discoveries. No publication or public release is authorized by this status update.

