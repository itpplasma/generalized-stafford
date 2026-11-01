# Generalized Stafford: live research state

Updated: 1 November 2026 (generator-count audit). Private research; work on `main`.

This is the sole live status authority. The preceding full plan is preserved byte-for-byte in [the 31 October archive](PLAN.history-through-2026-10-31-corollary-planning.md), original blob `44d9024b17dc649cf71636553f1a0d3e8bbe2566`. The earlier [21 October archive](PLAN.history-through-2026-10-21.md) is also retained. Archives and dated execution reports are evidence, not alternative live frontiers. No proof source, original Stafford repository, formal repository, or publication artifact was replaced by this consolidation.

## 1. Present result and evidence boundaries

The programme has a common scalar-compression mechanism, a simple-ring same-divisor theorem without a domain-symbol assumption, conditional prime-spectrum generation, and concrete relative-localization producers. It also has complete written corollary deductions, matrix-residue cancellation, arbitrary-coefficient geometric families, sharp polynomial-matrix compression, finite-data producers beyond global dimension bounds, an exact K0 classification of marked coefficient-idempotent width, and exact finite topological certificates.

**Written proof is not the same as independent verification.** The current pass added separate model audits and cross-reviews of the core, intrinsic, and elementary geometric arguments. Their exact scopes are in [core audit](docs/core-audit-2026-10-31.md), [intrinsic extension](docs/universal-frontier-audit-2026-10-31.md), and [geometric audit](docs/geometric-audit-2026-10-31.md). The matrix-residue cancellation proof and its Artinian exchange interface were also reread in this pass. These checks are not human review or a new Lean proof. No historical priority or publication claim follows.

**Unrestricted torsion absorption (TA), unrestricted C1, and exact compression at arbitrary ordinal dimension are NOT proved.** All anchors in the explicit intrinsically nonfinite Nagata differential example are now covered by a separate finite-stage theorem. Rank-one cancellation and unconditional gluing at locally minimal marked width are FALSE in general: see Section 5.

The current completion record is [completion audit](docs/completion-audit-2026-10-31.md). The new dependency inventory is [completion proof graph](docs/completion-proof-graph-2026-10-31.yaml); the original [core graph](docs/proof-graph.yaml) retains its own scope.

## 2. The compact unifying theorem package

### 2.1 Compact simple-ring theorem and filtered specializations

The [direct-quotient proof](docs/direct-quotient-descent-2026-10-31.md) treats a
simple right Noetherian ring R over an infinite central field. For a regular
anchor d with finite integer Kdim(R/dR), every nonzero affine tail a and
every offset B admit

    1 = d U + (B + H a) d V.

The proof establishes the singular-tail case internally, using a prime-ring
separator while retaining the regular anchor. The auxiliary quotient itself
supplies the next dimension bound; ordinary pencils suffice. The colon
comparison and activated-pencil lemma of the [previous compact proof](docs/compact-simple-ring-proof-2026-10-31.md)
are unnecessary. The complete argument, including its infinite-centre
intrinsic extension, is approximately 1,150 words, with named standard
categorical inputs. The [core audit](docs/core-audit-2026-10-31.md) gives the separate
filtered adapter and details the older full-Ore/intrinsic interfaces.
If every regular principal quotient has finite integer dimension, every
finite Goldie-torsion module is cyclic and every right ideal is two-generated.
The [prime affine consumer](docs/prime-affine-generation.md), whose rank
construction was checked in this pass, sharpens the generator bound to

    ceil(rho(M)) <= mu_R(M) <= floor(rho(M)) + 1,

where rho is normalized Goldie rank. In particular nonzero ideals with
rho<1 are principal. Kdim(R)<=omega suffices for the principal-quotient
condition. Left conclusions have their corresponding left hypotheses.

A self-contained filtered dimension comparison verifies this interface when
the ACTUAL symbols are finite over any central commutative Noetherian ring
of finite dimension; that central subring need not be graded. Symbols may
have zero divisors or nilpotents. In particular all SIMPLE quotients
U(g)/J of finite-dimensional Lie-algebra enveloping algebras are covered,
without complete primality. Primitive quotients are not automatically simple.
Anchor regularity is necessary: a rank-one d in M_3(k) cannot produce 1 as
dU+FdV. No symbol condition is imposed on the abstract theorem itself.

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

### 2.4 Infinite-centre intrinsic descent

[Central localization preserves the entire intrinsic torsion category](docs/universal-frontier-audit-2026-10-31.md).
The finite-intrinsic-dimension producer therefore works over prime right
Noetherian rings with INFINITE CENTRE, even without an embedded field or
finite ordinary dimension. Every nonzero central element is invertible on
quotient sections, while the chosen pencil parameters remain integral in
the centre. The note supplies the full proof and a Noetherian mixed-integer
Nagata/Weyl example needing both relaxations. This covers singular nonzero
tails but does not close finite-centre activation or limit-dimensional descent.

### 2.5 Finite-data producers beyond global dimension bounds

The [finite-data theorem](docs/finite-data-compression-2026-10-31.md) proves
the full regular-anchor identity whenever every finite subset of a nonzero
ring lies in a simple right Noetherian stage satisfying Section 2.1's
all-anchor condition. The whole ring need not be Noetherian or have a
dimension bound, and the affine tail may be singular. Regularity only needs
to reflect from the whole ring into a stage; transition maps need not
preserve it. Unital filtered colimits of these stages are covered.

Domain stages also make the whole ring Ore, giving finite torsion cyclicity
and rank-plus-one generation. The domain identity passes to further regular
Ore localizations and to ultraproducts of Ore domains satisfying it.
Ultraproduct simplicity follows from the uniform scalar certificate,
not from a general preservation theorem for simplicity.

This proves ALL anchors for the simple bilateral Noetherian rings S and
A_1(S) in the [intrinsically nonfinite example](docs/integral-coefficient-compression.md#appendix-an-intrinsic-anchor-of-nonfinite-ordinal-dimension).
The actual finite stages are localized Laurent coefficient rings with
diagonal derivation, followed by differential Ore and Weyl extensions.
Their symbols are commutative Noetherian domains of finite dimension.
The global quotient R/xR still has intrinsic dimension at least omega;
the new argument bypasses that dimension by finite data. All one-sided
ideals of these global Noetherian rings are consequently two-generated.

Arbitrary-index Weyl algebras and ultraproducts of A_n(k), char(k)=0,
give genuinely non-Noetherian examples. For arbitrary-index Weyl algebras,
finite-data transfer additionally gives exact left/right stable range two,
freeness of finite projectives of rank at least two and K0=Z. Classical
finite-Weyl inputs retain their attribution. This does not prove that an
arbitrary Noetherian ring admits eligible stages.

### 2.6 Field-free affine extraction at arbitrary ordinal dimension

The [affine ordinal-length theorem](docs/affine-ordinal-length-2026-10-31.md)
proves a refinement, added in this pass, of Brookfield's classical maximal-length
cyclic-submodule argument. For every finitely generated Goldie-torsion module C
over ANY nonzero simple right Noetherian ring, every x in C and every nonzero a,
there is h in C such that

    ell((x+ha)R)=ell(C).

The induction is on the FINITE number of terms in the Cantor normal form of
ordinal length, so no finite Krull dimension or central-field hypothesis is
used. For a prime right Noetherian ring the same equality holds after the
ordinary-unfaithfulness Gabriel quotient F. The corrections are actual module
elements; no arbitrary section endomorphism is lifted. A correction can also
be constrained to any submodule having the full (ordinary or intrinsic)
ordinal length, preserving the original element modulo that submodule.

At the exact fixed anchor this gives

    ell((dR+(B+Ha)dR)/dR)=ell(R/dR),

and consequently a residual of strictly smaller ordinal dimension when the
original quotient is nonzero. The intrinsic prime analogue has the same
scope. This is ONE-STEP reduction, not unrestricted exact compression or TA.
The explicit A_2 example in the note has a proper cyclic submodule isomorphic
to the whole original quotient, so equal ordinal length cannot be promoted
to equality of modules. Nor does the result provide the uniform auxiliary
bound needed by the existing two-call descent.

The ordinary and prime proofs received independent adversarial model checking
of ordinal arithmetic, finite termination, multiplication order, faithful
sections and integral witness selection. The small PBW checker passes its
ordered identities and four negative controls. No Lean build, human review,
or historical-priority claim is supplied by this result.

### 2.7 Finite critical-factor reduction and countable counterexamples

The [critical-factor theorem](docs/cyclic-critical-reduction-2026-10-31.md)
gives an exact finite architecture for the unrestricted problem. For a fixed
nonzero simple right Noetherian ring R, the full scalar identity is equivalent
to the zero-offset test

    I contains a regular element, R/I is nonzero critical, t!=0
        ==> exists H: I+HtR=R.

The module R/I is ALREADY CYCLIC. This asks for a generator in a prescribed
source image, not ordinary cyclicity. Every finite Goldie-torsion module
has a finite filtration with cyclic critical factors, and the ordered
extension formula z=c+ka, zb=kab assembles these tests into full affine
compression. ACC makes this assembly finite even at arbitrary ordinal
dimension. There is no remaining independent transfinite-termination gate
in THIS architecture; the critical source test itself remains UNPROVED.

A separate theorem proves the prime TA analogue, replacing equality by
nonzero ideal containment and keeping the ordered annihilator product IJ.
Any actual failure of a critical source test gives an actual failure of
the original scalar target with B=0 and ANY regular d in I. The note also
proves an A_1 counterexample to requiring the successful source to come
from an idealizer endomorphism; that is not a target counterexample.

The [countable-reflection theorem](docs/countable-counterexample-reflection-2026-10-31.md)
shows that any simple-ring or prime-TA counterexample has a countable
counterexample subring with the same d,a,B, preserving right Noetherianity,
regularity, and the exact centre when it is finite. Its finitely generated modules have
countable ordinal dimension. The proof supplies right-ideal contraction
and additional witnesses for failure of TA; arbitrary subring restriction
would not suffice. Neither theorem supplies a finite integer dimension
bound, a critical source certificate, or an unrestricted counterexample.

### 2.8 Characteristic-free faithful field crossed products

The [multiaffine crossed-product theorem](docs/multiaffine-crossed-products-2026-10-31.md)
proves the exact affine identity for R=K*G, including K*-valued cocycle twists,
whenever K is a FIELD of any characteristic and the amenable group G acts
faithfully on K. For every regular d, nonzero possibly singular a, and B,
there are H in K and U,V in R with

    1=dU+(B+Ha)dV.

One H works for every finite list of inputs, with separate U,V. No
Noetherianity, dimension, domain, infinite-centre or full orbit-density
assumption is used. Simplicity and Z(R)=K^G are proved. Under right
Noetherianity, this gives prescribed-tail Goldie-torsion cyclicity, the
critical source test, and two-generated right ideals for this class.

The additional argument is restricted-degree Artin independence: distinct
field embeddings separate every nonzero MULTIAFFINE polynomial, even when
Frobenius relations obstruct full Zariski density. Generic affine-diagonal
mixing has a nonzero multiaffine determinant minor as its denominator.
Specializing this minor, rather than an arbitrary rational denominator,
constructs an actual coefficient H in the original field. For a finite
family, right-translated disjoint support frames keep the product of the
minors multiaffine. Arbitrary division coefficients are NOT covered by
this commutative-determinant argument.

The note constructs R_p over the perfection of F_p(X,Y), with two commuting
skew-Laurent generators acting by full and partial Frobenius. It is simple,
bilateral Noetherian, a domain, has centre F_p and right Krull dimension
two; its quotient by u-1 has dimension one. ALL anchors and affine inputs
are covered although the old full orbit-density hypothesis fails. At p=2,
d=1+u+v has an exact size-six adjugate certificate with H=X^4+Y^4.
This is not merely a finite-length base case or a certificate over an
extension of the original ring.

The written proof was self-audited. Exact tests passed in 11 finite fields,
all 3,600 specified size-two affine matrix cases over F_4, 1,000 seeded
size-three cases over F_8, and the displayed rational-function certificate.
108 F_4 cases reject every prime-field scalar while an orbit coefficient
works. Wrong automorphism and falsely-central-coefficient controls fail.
There is NO new independent model audit, human review, Lean build or
historical-priority claim. The unrestricted critical source test and
arbitrary-prime TA remain open.

### 2.9 Exact corner transfer for prime torsion absorption

The [corner-transfer theorem](docs/corner-transfer-torsion-absorption-2026-10-31.md),
committed at `fbddd25c4f46dfd11b6908976953723075141077`, proves for every
prime right Noetherian R and every NONZERO idempotent e that

    TA(R) if and only if TA(eRe).

The corner need not be full. Consequently TA is equivalent over R,
M_n(R), and End_R(P) for every nonzero finitely generated projective P,
not just progenerators. For simple rings this gives Morita invariance of
the exact regular-anchor, arbitrary-nonzero-tail identity. The simple
projective consequence already follows from the earlier projective
comparison; it is not claimed as a new historical result.

The forward proof uses the padded regular anchor d+(1-e) and an actual
corner-supported tail; these make factor-by-factor compression valid.
The reverse proof proves finite generation and torsion of Ce, then chooses
c=ertse!=0 and reconstructs z=x+yrt with zse=xse+yc. Its nonzero
annihilating ideal is RJR. No left Noetherianity, central field, ordinal
bound, or unproved section-endomorphism lift is used. A separate refinement
chooses the projective correction to factor through R and constructs the
actual nonzero ideal in the endomorphism ring.

This is transfer of a UNIVERSALLY QUANTIFIED PROPERTY, not descent of an
isolated diagonal-amplified certificate. The finite-centre extension
certificates do not yet supply the padded-anchor, singular-tail inputs
needed for that inference. Nor is every simple right Noetherian ring
known here to be a corner or Morita equivalent to a covered crossed product.
The unrestricted scalar identity and prime TA remain OPEN.

### 2.10 Concurrent source-selection and normalization results

The [Noetherian crossed-product corollary](docs/noetherian-field-crossed-products-2026-10-31.md)
removes a separate amenability hypothesis from Section 2.8 when the crossed
product is right Noetherian: finite uniform dimension gives the strong
rank condition, and the cited Kropholler--Lorensen theorem forces the
grading group to be amenable. Faithful action on a FIELD remains essential
to the supplied producer. This does not classify arbitrary simple rings.

The [additive Amitsur-source theorem](docs/additive-rank-source-selection-2026-10-31.md)
at `ce580a5f0cdd583b365736ff611654a8824f5c37` proves simultaneous affine
source selection in finite-length Gabriel quotient objects without a
central field. It also gives actual common-source certificates when the
principal quotient has a finite semisimple head. Its exact Weyl negative
control shows why arbitrary noncentral source selection does not replace
the containment-preserving final scalar step of the direct descent.
Its 495-check report belongs to that separate execution; no fresh replay
of its checker is asserted by the corner-transfer pass.

The [principal-square extension note](docs/principal-square-extension-route-2026-10-31.md)
separates ordinary cyclicity of (R/dR)^2 from a generator with first
coordinate 1+dR and the prescribed affine second coordinate. Its extension
calculation identifies the missing normalization, rather than assuming it.
The [ideal-exchange note](docs/ideal-exchange-2026-10-31.md) proves offset
recovery and finite avoidance, but no universal ascending exchange follows
from ACC alone. These independent notes retain their own proof scopes.

The first unsupported implication in the finite critical-factor route
remains I containing a regular element, R/I critical and t!=0 implying
I+HtR=R for some H. In the prime case the desired conclusion is nonzero
ideal containment. None of the new transfer, finite-source or normalization
results asserts that implication without additional hypotheses.

### 2.11 Finite-dimensional field-free width and the scalar-activation boundary

The [finite-centre dimension note](docs/finite-centre-dimension-width-2026-10-31.md)
proves a dimension-dependent affine theorem using the existing additive
source selection, without any centre or characteristic assumption. For
simple right Noetherian R and regular d with Kdim(R/dR)<=N<omega,
arbitrary prescribed offsets B_i and nonzero, possibly singular tails a_i
admit

    1=dU+sum_(i=1)^(N+1) (B_i+H_i a_i)dV_i.

For a finite family of anchors with the same dimension bound, the H_i
can be shared at each slot while all offsets, tails and cofactors differ.
If Kdim(R)=n>=1, n correction slots suffice. The proof uses genuinely
increasing right ideals and kills one dimension level per slot. This is
NOT the requested one-correction theorem; for quotient dimension one it
has three summands, not two. The numerical generator bound has classical
Stafford/Robson predecessors, and no historical novelty is asserted for
this prescribed-slot refinement.

The same note proves a scalar-budget bound by the sum of the head
multiplicities of the finite targets. Over F_q, a budget less than q-1
ensures a good nonzero scalar, but finite Krull dimension does not imply
that bound. For EVERY prime power q an explicit simple bilateral
Noetherian skew-Laurent DOMAIN of centre F_q and Krull dimension one
has valid regular-anchor auxiliary data f,g,T,L=Td for which EVERY
projective direction alpha*f+beta*g over F_q fails to generate, including
g itself. The same anchor has a displayed successful unrestricted source.
Thus this is a counterexample to fixed scalar-plane activation only,
not to the finite-dimensional or unrestricted Stafford target. The
construction does not exclude choosing a different source and its
activating operation together.

The written proof and self-audit are complete. The companion checker
passed 687 exact assertions and reconstructs the committed GF(2^24)
certificate. No independent review, Lean build, or new formal verification
is claimed. The one-correction finite-dimensional case with finite centre
remains OPEN outside the existing producers.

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

The [geometric extension](docs/geometric-audit-2026-10-31.md) also proves:

* cancellation of one initially CENTRAL stabilizing line for arbitrary
  induced projectives of fibre rank at least two, independently of the
  general cancellation package;
* rigidity of induced ordinary line bundles over EVERY commutative ring,
  including nonreduced and positive-characteristic rings;
* if m*1_C=0 and P+C is free, rank(P)>=2, then P^(direct sum m) is free,
  with matrices obtained from the universal completion;
* for a degree-s Azumaya C-algebra B over any nonzero commutative Q-algebra,
  and polynomial b(t), primitive reduced norm is equivalent to cyclicity of
  every finite power of A_1(B)/bA_1(B), and already to cyclicity of its
  (s+1)-st power. The source is explicitly p^D for D>=max(1,deg(Nrd(b))).
  Nonprimitive norm forces generator counts to grow at least as ceil(r/s)
  for r copies; the more general m-generator test uses ms+1 copies and is
  sharp. Mere right-unimodular noncommutative coefficient content fails.

### Exact marked width and the obstruction to local gluing

The [independent Picard theorem](docs/marked-picard-obstruction-2026-10-31.md)
treats any commutative Q-domain C, R=A_1(C), and coefficient rank-one
idempotent e in M_2(C). With L=eC^2, its anchored width is two exactly when
L tensor L is trivial, and otherwise exactly three. The first left
coefficient in the certificate is fixed. An explicit smooth affine surface
uv=z(1-z) has local width two on D(z), D(1-z), but global width three.
Its correction sources have orders zero and sixteen. This proof depends
only on primitive-polynomial compression and elementary line rigidity.

The [higher-rank classification](docs/marked-width-k0-classification-2026-10-31.md)
adds the existing global comparison/cancellation theorems and classical
Quillen filtered K-theory. For C smooth integral finite type in characteristic
zero and rank-r e in M_n(C), write L=eC^n. The width is ceil(n/r) when
r does not divide n. When n=qr, it is q precisely if q[L]=n[C] in K0(C),
and q+1 otherwise. The original rank-two coefficient Bott projector in
M_4(C) therefore has global width three and local width two, detected by
its nonzero second Chern class. No full K0 computation is needed.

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
- [x] Separate model audits and cross-reviews of the core, intrinsic extension, and elementary geometric branch, with explicit scopes.
- [x] Remove colon and activated-pencil machinery from the compact core by direct auxiliary-quotient descent.
- [x] Prove all anchors in the actual intrinsically nonfinite Nagata differential example, with explicit eligible finite stages.
- [x] Prove finite-data, Ore-localization and ultraproduct closure with their separate module hypotheses.
- [x] Classify marked coefficient-idempotent width through Picard/K0 obstructions; give exact local-two/global-three surface and Bott examples.
- [ ] Independent human review of the new proof compositions and their exact upstream interfaces.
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

**Open U1: arbitrary-prime TA and unrestricted C1.** The first unsupported
input in the new finite architecture is the cyclic-critical source test of
Section 2.7. For simple R it asks I+HtR=R; for prime R it asks for a nonzero
two-sided ideal inside I+HtR, whenever I contains a regular element and
R/I is critical. Existing field/intrinsic-dimension/coordinate producers do
not supply it in full generality. Its proved finite assembly is equivalent
to the original regular-anchor scalar criterion, including singular tails
and arbitrary offsets. No critical source assumption is silently asserted.

**Open U2: exact transfinite intrinsic descent and finite-centre activation.**
Section 2.6 now gives field-free affine extraction of full ordinal length
and one strict residual-dimension drop at arbitrary ordinal dimension. It
does not give the repeated single-generator compression required here.
Finite-dimensional descent cannot be promoted by well-foundedness alone
when auxiliary quotient dimensions are cofinal in a limit. An activating quotient-category projection must have an integral lift; the [projection-lifting criterion](docs/projection-lifting-descent.md) identifies, but does not automatically kill, its image and Ext obstructions. The finite-endomorphism and centroid-boundary examples remain counterexamples to shortcuts, not counterexamples to TA.

The current direct-quotient proof needs a good NONZERO ordinary-pencil
parameter. Over a finite field, finite linear algebra can leave only zero
good; this is not a ring counterexample. Replacing a finite-length stratum
by a whole Noetherian module also fails: the [explicit Weyl A_2 pencil](docs/finite-data-compression-2026-10-31.md#6-why-a-pencil-on-the-whole-module-does-not-finish-ordinal-descent)
has no globally generating parameter. Finite-stage descent now resolves
the explicit nonfinite Nagata example, but does not establish general
limit attainment.

The renewed closure attempt also checked two specific alternatives. The
existing [special-colon counterexample](docs/anchor-idealizer-boundary.md)
rules out repairing an already selected correction solely through
anchor-preserving endomorphisms. Finite-field extension plus matrix
amplification supplies diagonal coefficient data but not the singular corner
tails required to descend a cyclic generator. Neither route closes U2.

The multiaffine argument in Section 2.8 now resolves exact compression for
faithful amenable FIELD crossed products, including Frobenius actions and
finite centres, without dimension descent or scalar extension. This removes
the former orbit-density restriction in that field-coefficient class; it
does not prove field-free compression for arbitrary simple Noetherian rings,
for arbitrary division-coefficient actions, or for arbitrary prime factors.

**Finite-dimensional restriction still open.** Even imposing finite integer
Kdim(R) does not yet prove the one-correction law at arbitrary finite
centre. Section 2.11 gives the field-free multi-correction replacement
and an all-q counterexample to a fixed scalar-plane activation lemma.
It supplies neither a target counterexample nor a universal one-source
certificate. These new conclusions do not alter the earlier infinite-centre,
finite-length, crossed-product, or corner-transfer theorems.

**U3: coefficient-idempotent width CLOSED; arbitrary marked comparison OPEN.**
The Picard/K0 criteria in Section 3 completely determine the width in their
stated coefficient-idempotent classes. Unconditional gluing of the locally
minimal width is FALSE, with exact surface and Bott counterexamples.
Arbitrary singular images, affine extension obstructions and noncentral
marked comparison retain their separate hypotheses; these are not settled
by the coefficient-idempotent classification.

**FALSE target: unrestricted rank-one cancellation.** The [explicit ideal](docs/sharp-rank-one-boundary-2026-10-31.md) I=x^2R+(x partial-1)R satisfies I+R=R^2 but I is not free. This holds already over A_1(k), and its projector transports the example to all supported commutative-coefficient Weyl rings. The meaningful question is classification within rank-one stable classes, not a universal cancellation theorem.

**Open applications, not short corollaries:** Bellamy's support, leaf, simple-module existence and Ext questions, general canonical simplicity, and full QIso/PIso retain their independent research scopes. There is one precise correction: [the inclusive top endpoint printed in Question 7.3 is impossible already for Weyl algebras](docs/bellamy-endpoint-correction-2026-10-31.md), since a simple A_n-module has GK dimension at most 2n-1. This elementary endpoint obstruction does not solve the intended remaining existence problem. No Hodge, Jacobian, Dixmier, Langlands or physical-duality conclusion is asserted. Older C2/C3, pole-order, quantization-simplicity and projective-width lanes remain recorded in the archived plan and their own proof notes; none is silently certified here.

## 6. Verification and next gates

The finite-centre checker `python3 research/check_finite_centre_activation.py`
passed 687 exact assertions: a reconstructed skew-Laurent certificate over
GF(2^24), the actual Ore and second-call identities, rejection of every
F_2-projective pencil direction, a successful source outside that plane,
sharp scalar tests in eight finite fields, 480 seeded matrix-pencil checks,
125 skew associativity checks, and specified incorrect-order/cofactor controls.
The finite coefficient subring is NOT asserted simple; the infinite-ring
properties and all-q statements are proved in the note. The committed
certificate is replayed exactly. Only written proof and self-audit are
claimed; no independent review or Lean verification is inferred from these
finite computations.

The corner-transfer checker `python3 research/check_corner_transfer.py`
passed 43,742 exact assertions: 432 ordered Weyl matrix certificates,
20,489 finite prime-matrix sandwich/reconstruction cases, five polynomial
matrix-order ideal cases, and specified negative controls. Noncentral
idempotent conjugations were checked. The proof-note and checker Git blob
hashes matched the locally audited/tested sources after fetching the
committed files. These are finite identity tests, not universal verification.
The written corner theorem is self-audited only: no new independent model
review, human review, Lean build, axiom audit or historical-priority claim.

The multiaffine extension was checked with
`python3 research/check_multiaffine_crossed_products.py` (Python 3 and SymPy).
The finite-field rank tests, exhaustive and seeded matrix tests, exact
F_2(X,Y) determinant factorization, rational witness and cleared adjugate
identity passed. Negative controls were rejected. These tests validate
specified finite calculations, not the universal theorem; its evidence is
the complete written proof and self-audit in Section 2.8's note.
No independent model review or new formal verification was performed for
that extension. Earlier audit and build records below keep their original
scopes and must not be transferred to the new theorem.

The renewed unrestricted-target pass additionally ran
`python3 research/check_affine_ordinal_length.py`: exact A_2 PBW identities,
six defining relations, 64 generator-triple associativity controls and four
rejected incorrect-order/certificate controls passed. The proof of the
universal ordinal-length result is the written argument, independently
model-audited, not the finite checker.

The cyclic-critical equivalences and countable-reflection construction
also received separate model audits of their actual arguments. They are
written results, not new Lean endpoints. The scalar target and prime TA
remain open; no universal proof or target counterexample was committed.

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
The new standard-library checker `research/verify_azumaya_polynomial.py`
also passed: it checks ordered matrix-adjugate certificates, the
noncommutative-content counterexample, sharp corner-module capacity maps,
and finite-characteristic Weyl matrices, with incorrect-order and
characteristic-zero negative controls.
The new SymPy checker `research/verify_marked_picard_gluing.py` also passed:
both chart diagonalizations and local certificates, the primitive degree-eight
pairing, all three polynomial anchor identities, both integral correction
maps and their orders zero/sixteen. Corrupted projector, pairing and
correction identities were rejected. The Picard and K0 obstructions are
written arguments, not consequences of finite sampling.

It uses Python 3.10+, SymPy, and a GCC/Clang-compatible C++17 compiler. The committed Python and C++ blob hashes were matched to the locally replayed sources. All 208 coefficients in f^2-f vanished exactly; 12,653 coefficient monomials were expanded and denominators cleared by 48. The intentionally corrupted projector was rejected. Arithmetic overflow is an ERROR, not a successful verification. The original scalar/Chern and sphere checkers were also replayed successfully. This proves finite identities, not universal theorem statements.

No new Lean build or repository-wide CI was run. The latest checked formal-repository head remains `5c92c4d014bbe4148e024e345ef73b5fc60767c5`; consult that repository for its independently scoped endpoints and correspondence records. Do not infer formal coverage of these new files from predecessor builds or Git signatures.

The direct-quotient proof is the main entry point for further expert review. The
geometric reduced-norm theorem and the integral order-four commutator formula
form a separate independent branch. The remaining human/formal checks should
follow the exact dependency edges, especially quotient-category section
objects, the finite-family exchange premise, opposite torsion input and
nonflat good-open descent. Historical comparison must include Robson's 1976
quotient-category work, Stafford's 1976/1977/1978 work, Warfield/Goodearl,
Bass/Serre, and the constructive Stafford literature. Classical corollaries
are not independent discoveries. No publication or public release is
authorized by this status update.



## 7. Generator-count comparison and evidence boundary (1 November 2026)

The consolidated explanation and exact assumption matrix is
[Generator bounds, hypotheses, and Stafford priority](docs/generator-boundary-status-2026-11-01.md).
The independently navigable [generator proof ledger](docs/proof-ledger-generators-2026-11-01.md)
traces the all-anchor S1 implication to cyclic Goldie-torsion modules (one generator),
ideals (at most two, genuinely sharp), rank-r generation/presentations, and the
extra bilateral and opposite-side hypotheses for projective/K-theory results.
It also retains Stafford 1978's **stronger relative three-to-two, two-prescribed-tail theorem**;
our bare two-generator conclusion must not be conflated with that full historical statement.
The [source ledger](literature/SOURCES.md) records the corresponding
Stafford 1978 / Bellamy 2026 / general-simple-Noetherian comparison, and
[the completion audit](docs/completion-audit-2026-10-31.md) has a dated
status addendum. This is a documentation-only clarification, not a new
producer, resolution or proof promotion.

**Keep the objects distinct.** Stafford 1978 proved at most two
generators for right ideals and finitely generated torsion modules over
Weyl algebras. Stafford's Conjecture 3.8 is the stronger same-divisor
identity. In our supported all-anchor classes, *nonzero finitely
generated Goldie-torsion right modules are cyclic (one generator)*,
whereas right ideals are *at most two-generated*, not generally principal.
Rank-r right Ore-domain modules obey r <= mu(M) <= r+1; the simple Goldie
non-domain statement instead uses normalized Goldie rank. Splitting,
cancellation, K0 and K1 corollaries require their separately stated
bilateral/left/opposite hypotheses.

**Do not remove extra assumptions implicitly.** The short abstract
fixed-anchor proof needs a simple right Noetherian ring over an infinite
central field and a regular d with finite integer dimension of R/dR.
The broader filtered, intrinsic, crossed-product, semilocal-head and
finite-stage producers have their own hypotheses and evidence. The
filtered domain-symbol core and certain finite-deviation endpoints have
formal counterparts, not all written variants. Unrestricted U1/C1, the
critical-source test and unrestricted torsion cyclicity remain unresolved.
The literature comparison does not treat the historical Weyl
two-generator corollaries as new discoveries. Specifically, Stafford 1978
Theorem 3.1 already gives a prescribed-two-tail three-to-two right-ideal
reduction, not just the numerical bound mu(I)<=2. This is distinct from
Stafford Conjecture 3.8's later one-source same-divisor property; the
one-generator improvement concerns finite torsion modules, not every ideal.
The exact statement, hypotheses and priority notes are cross-checked in
[the generator comparison](docs/generator-boundary-status-2026-11-01.md)
and [the literature ledger](literature/SOURCES.md).
