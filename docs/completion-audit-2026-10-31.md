# Completion audit: cancellation, geometric families and exact certificates

31 October 2026. Execution baseline: `23a24b558e82988229e94507261de64016e43a09`. This report records concrete work in response to the instruction to finish the previous research execution. PLAN.md remains the sole frontier authority.

**Later-pass update.** Sections 1-6 below retain the earlier execution record.
Their statements that two explicit Bott generators and model cross-review
were absent have since been superseded by the precise results in Section 7.
Section 8 records the subsequent direct-quotient simplification, closure of
the nonfinite example, and exact marked-width classification.
The unrestricted universal problems and human/formal verification gates
remain open at the scopes stated in PLAN.md.

## 1. What was actually closed

### Matrix-residue cancellation

[Artinian cancellation](artinian-cancellation-2026-10-31.md), introduced in `4990de3ea6de59b031f09ebba557e20da5a40625`, replaces the earlier division-residue and constant-rank hypotheses by the exact capacity inequality length(P_x)>=2g_x. The new proof uses the already written strict exchange lemma with its FINITE-FAMILY premise; it never inverts an arbitrary nonzero matrix. It obtains a full column, a saturated denominator-valued dual, and one transverse full column. The transverse complement is projective but need not be free. Left torsion compression supplies the final integral correction; explicit shears give cancellation.

The Azumaya Weyl application retains the complete graded rank-preservation and torsion hypotheses and uses the opposite algebra for the left side. A finite coefficient model is forced into the OPEN normalized-rank inequality. This establishes the written arbitrary-base, varying-capacity application without assuming that coefficient specializations are flat or that an Azumaya algebra is globally a matrix algebra.

The free rank-two specialization and an elementary lower-bound argument give exact left/right algebraic Bass stable range two for A_n(B), n>=1, over any Azumaya algebra B on a nonzero commutative Q-algebra. Stable range one passing to quotients/corners is proved directly in the note. This result remains a new proof composition conditional on the repository's upstream producers, not an independent verification of those producers.

### Geometric operator families without an honest grading

[Geometric family compression](geometric-family-compression-2026-10-31.md), introduced in `91610414b541ad70346bc20439a79cfe3dbb1f37`, gives the arbitrary-coefficient package for a fixed simple central algebra A whose actual filtered symbols are commutative affine and geometrically integral over a characteristic-zero field. The final coefficient algebra C is arbitrary.

The proof checks every finite-type model using the actual tensor filtration, supplies a transcendental positive-degree element, and invokes tensor rank preservation on A and A^op. All-prime Gaussian rank openness and finite good-open forcing perform the descent. Merely finitely generated modules are handled by finitely presented covers with the same MAXIMUM fibre rank; their relation kernels need not be finitely generated. Projective ideal embeddings after base change use retained localized inverse identities, not a false general preservation of ideal inclusions under nonflat base change.

Consequences are fibre-rank-plus-one generation, prescribed primitive-tail torsion cyclicity, splitting, cancellation above rank one, and exact stable range two. Examples include supported fixed D(X), affine PBW twisted-operator, simple conic quantization and Laurent-Euler families. The proof does not extend to arbitrary deformation parameters or arbitrary Azumaya twists of A.

### A false frontier was removed

[The rank-one boundary](sharp-rank-one-boundary-2026-10-31.md) gives the explicit right ideal

    I=x^2 R+(x*p-1)R,       p*x-x*p=1.

The column j=(p,-x)^T and row l=(-x,-p) satisfy l*j=1; the kernel of (x^2,x*p-1) is exactly jR. Thus I+R is free of rank two. A polynomial-module vector proves I proper, and a Bernstein-symbol gcd calculation proves I nonprincipal. This is a classical phenomenon with an elementary certificate, valid over arbitrary nonzero commutative Q-coefficients by a projector base-change argument. Therefore unrestricted rank-one cancellation is FALSE. Classification inside a stable class is the remaining problem.

This corrects the previous reports' unqualified description of rank-one cancellation as merely open. It does not challenge the proved rank-at-least-two statement; it proves the threshold is sharp in the Weyl class.

## 2. Exact verification performed

The new full checker computes ALL coefficients of the 4-by-4 order-six differential idempotent f, then verifies f^2-f through differential order twelve. It uses exact Gaussian rational polynomials, reduces the monic sphere relation, clears the denominator 48, and multiplies over overflow-checked Gaussian integers in C++.

Verified source blobs:

* `research/verify_bott_full_certificate.py`: `56aff6b249a76abf67edb2b6d027bee904868b5d`;
* `research/bott_full_square.cpp`: `68a7c30119cff1c5622251b71c966cced16be7e1`.

The local files' Git blob hashes were compared to these connector-returned hashes BEFORE the final replay. The final exact committed-source replay passed: all 16 entries and all 13 derivative orders, hence 208 polynomial coefficients. The projector expansion contained 12,653 monomials. Deliberately replacing f[0,0] by f[0,0]+1 returned a failure and was checked as a negative control. An arithmetic overflow returns ERROR and cannot be counted as a successful check.

Commands:

    python3 research/verify_bott_full_certificate.py
    python3 research/verify_bott_stabilization.py
    python3 research/verify_sphere_frame.py

The original scalar/Chern checker and sphere checker were rerun locally and passed. The original checker verifies the quadratic scalar identity, Bott frame, Chern four-form, and finite-field scalar-activation controls. The sphere checker verifies both inverse differential-frame identities. Runtime environment included SymPy 1.14.0 and GCC 14.2.0. No floating-point sampling is used. Binaries, generated coefficient tables and scratch logs are not repository artifacts.

The explicit Bott note's earlier statement that its first checker does not expand the final projector square remains a description of THAT checker. The new full checker closes the expansion gap. No universal theorem follows from this finite computation.

## 3. Proof audit: checks made and checks not made

The new arguments were checked for the following failure modes:

| Risk | Resolution in the written argument |
|---|---|
| Treating a nonzero residue matrix as invertible | Full composition rank g_x is constructed; singular matrices use rank-one separators. |
| Assuming the transverse complement is free | Only one full column is extracted from its finite generating list. |
| Dropping the finite-family quantifier in matrix RP | Explicitly retained before selecting a separator. |
| Using right torsion compression to justify a left equation | Opposite-algebra producer and LEFT compression are required and written. |
| Inferring model rank from only original closed points | Good-open forcing includes finite unit-ideal witnesses. |
| Assuming arbitrary coefficient base change is flat | Only inverse identities/right exactness and regular-localization embeddings are used. |
| Conflating all projectives with free modules | Rank-one residuals and their actual K0 classes are retained. |
| Calling the Bott ideal an ordinary line bundle | Its charge is transported through the classical K0 comparison. |

The core filtered Ore argument was also reread: its actual denominator construction uses degree-controlled generators of cU+sU and iterated commutator remainders. The current extension does not substitute completed microlocalization for that stated algebraic Ore result. This is a scoped rereading, not a fresh independent audit of the entire research repository.

No new Lean theorem, independent agent/human audit, clean dependency rebuild, or repository-wide CI run was performed. The formal repository remains at `5c92c4d014bbe4148e024e345ef73b5fc60767c5`, checked through the connector. These new results must not be labelled Lean-verified.

## 4. Exact unresolved obligations

1. Universal local TA for arbitrary non-FBN prime right Noetherian factors, hence unrestricted C1: NOT solved. The first unsupported step is producing the scalar ideal-containment certificate in that generality.
2. Arbitrary-ordinal intrinsic descent and general finite-centre integral activation: NOT solved. Finiteness of carried tests does not remove an integral Ext obstruction or give an attained uniform ordinal bound.
3. Generic marked noncentral gluing: NOT solved by ordinary projective cancellation.
4. Efficient general certificate generation and uniform order/conditioning bounds: NOT supplied by existence or finite descent. The Bott ideal still has four displayed generators; two-generator existence and two explicit generators are distinct.
5. Historical novelty and independent verification of the broad new coefficient results: pending.

No claim that all aspects of the original unrestricted research programme have been finished is justified. The concrete corollary, relative-cancellation and geometric-family work has advanced beyond the previous report with explicit proof files and replayable finite certificates.

## 5. Literature and impact boundaries

Bellamy's 2026 survey, https://doi.org/10.1112/jlms.70373, records the classical field-case splitting/cancellation and stable-range lineage. Stafford's 1977 *Stable structure of noncommutative Noetherian rings* (https://doi.org/10.1016/0021-8693(77)90224-1), the later noncommutative generator literature, and the 1985 *Stably free, projective right ideals* (https://www.numdam.org/item/CM_1985__54_1_63_0/) are direct precedents. Targeted searches located these but did not establish first discovery of our exact arbitrary-base and Azumaya formulations. A missing search hit is not evidence of priority.

The strongest concrete cross-field consequence is dimension-independent cancellation/differential stabilization over arbitrary coefficient spaces, including twisted coefficient systems. The explicit Bott ideal supplies nonzero higher topological data in a rank-one operator object. Neither a new physical field equation nor a numerical advantage is proved. These results should be evaluated by their exact statements and new scope, not speculative numerical impact scores.

## 6. Repository consolidation

The live plan and README have been condensed to match the actual written results and unresolved obligations. Their full previous blobs are archived byte-for-byte, and the original proof sources and old graphs remain intact. The supplemental completion graph records dependencies without upgrading upstream review statuses. This is a research checkpoint, not a publication or release.

## 7. Deeper pass: compact proof, new scope and cross-review

Baseline for this pass: `282566d12e83685b9791113a4a36c84242ad6c4e`.
The first connector checkpoint was `1862584d8c0855ed90c3ae7e50fc522e2c8cef1d`;
the mathematical extensions were synced in
`92487efd2b1cb8a0489afa3193c32408f3ea3ed4`. Further integration is recorded
in repository history and PLAN, not by claiming this note names its own
future commit.

### Completed mathematical additions

1. [Compact simple-ring proof](compact-simple-ring-proof-2026-10-31.md):
   regular anchor, any nonzero affine tail, finite principal-quotient
   dimension; a complete short proof with finite strata and fixed-anchor
   descent. The [filtered adapter](core-audit-2026-10-31.md) allows centrally
   finite symbols with zero divisors and nilpotents, hence simple enveloping
   algebra quotients without complete primality. The separate checked prime
   affine consumer supplies the stronger `floor(rho)+1` generator bound
   for finitely generated modules when R/dR has finite integer dimension
   for every regular nonunit d.
2. [Infinite-centre intrinsic compression](universal-frontier-audit-2026-10-31.md):
   exact intrinsic-category equivalence under central localization and
   integral pencil choices without an embedded field. A mixed-integer
   Noetherian example has infinite ordinary but finite positive intrinsic
   anchor dimension.
3. [Geometric additions](geometric-audit-2026-10-31.md): one central line
   cancellation independent of general rank preservation, ordinary-line
   rigidity over every commutative base, and a finite-characteristic matrix
   specialization of the integral row formula.
4. The same geometric note gives a sharp Azumaya polynomial criterion:
   primitive reduced norm is equivalent to bounded generator counts of
   direct powers, with explicit derivative-power generators and sharp
   `ms+1` tests for generation by m elements. It includes an exact
   noncommutative-content counterexample.
5. [Bellamy endpoint correction](bellamy-endpoint-correction-2026-10-31.md):
   the published Question 7.3 includes a full-dimensional endpoint already
   impossible for simple Weyl modules. This excludes a literal target; it
   does not solve the intended remaining existence problem.

### Review scope

Separate agents checked the core, intrinsic and elementary geometry sources;
each new branch received a second reading by another agent and the integrating
agent. The compact proof received a targeted additional review of escape,
singular multipliers, and preservation of old tests. No unsupported
implication was found in those inspected arguments. The Artinian exchange
and cancellation calculations were reread by the integrating agent,
including the finite-family choice, transverse column, opposite torsion
equation, and ordered shears. This is scoped model review, not independent
human review, a kernel-checked proof, or a full new literature audit.

The deeper universal attempt did not close finite-centre activation. The
existing special-colon obstruction defeats repairing a fixed correction
through anchor-preserving endomorphisms. Finite-field extension and matrix
amplification still lack the singular corner-tail control needed for descent.
The finite intrinsic recursion also still requires an attained finite bound;
no limit-ordinal termination claim is made.

### Actual verification

The existing short-completion, two-Bott-generator, full-Bott-square and
Bott-stabilization scripts all passed using Python and SymPy 1.14.0. The full
square check verified all 208 polynomial coefficients with overflow-checked
Gaussian-integer arithmetic and rejected its corrupted projector. The
relative-full-Ore script passed all 1,052 exact assertions. The new
`research/verify_azumaya_polynomial.py` passed with the standard library;
it checks the ordered adjugate certificate, sharp corner maps and truncated
polynomial Weyl matrices, including negative controls.

The proof of universal polynomial compression remains written mathematics;
the root-stride check is not presented as its formal proof. No Lean build
was run in this pass. These finite verifications do not certify the
categorical dimension argument, historical novelty, analytic usefulness,
or universal efficiency.

## 8. Renewed completion: direct descent, nonfinite anchors and exact marked width

Baseline for this pass: `876cdd816a2bffd1226d6b5a78ebc25a2ce03123`.
The shorter core proof was synced through the GitHub connector in
`368dba0e149306831b4593b7a9783000486d6429`. Later integration checkpoints
are recorded in Git history; PLAN remains the sole live frontier.

### Completed results

1. [Direct auxiliary-quotient descent](direct-quotient-descent-2026-10-31.md)
   removes the colon comparison and activated-pencil lemma from both the
   simple-ring and infinite-centre intrinsic proofs. The auxiliary test
   makes fd epic modulo Q=dR+gdLR. For a nonzero central field scalar,
   Q is contained in dR+(f+lambda g)dR. Ordinary pencils therefore supply
   the next strict dimension drop. For a nonunit integral central scalar,
   the intervening kernel is centrally annihilated and disappears in the
   intrinsic category. The new complete proof is approximately 1,150 words.
2. [Finite-data compression](finite-data-compression-2026-10-31.md) proves
   the scalar identity for rings locally containing eligible simple stages.
   It supplies ALL anchors in the pre-existing simple Noetherian Nagata
   differential example, even though R/xR has intrinsic dimension at least
   omega. The proof gives the actual localized Laurent coefficient stages,
   their differential simplicity, their operator embeddings and their
   finite-dimensional symbol rings. No arbitrary-ordinal theorem is used.
3. The same note proves Ore-domain localization and ultraproduct closure,
   with explicit witness orders, and treats arbitrary-index Weyl algebras.
   Module conclusions retain the Ore condition. Classical finite-Weyl
   projective and stable-range results transfer by their finite data.
4. [The direct Picard theorem](marked-picard-obstruction-2026-10-31.md)
   completely determines width for rank-one coefficient idempotents in
   M_2(A_1(C)), C any commutative Q-domain: two iff L tensor L is trivial,
   otherwise three. The explicit surface uv=z(1-z) has local width two and
   global width three. Its transition function has infinite Picard order.
   Two global correction sources are displayed, of orders zero and sixteen.
5. [The K0 classification](marked-width-k0-classification-2026-10-31.md)
   treats arbitrary-rank coefficient idempotents over smooth integral
   finite-type characteristic-zero C. The width is the rank lower bound
   away from integer equality. At n=qr it is q iff q[L]=n[C] in K0(C),
   otherwise q+1. Its extra dependencies are global affine comparison,
   Weyl cancellation and Quillen filtered K-theory. The original rank-two
   Bott projector has width three globally and two locally, detected by
   its second Chern class. No full K0 computation is asserted.

### Review and exact verification

The integrating agent and a second agent checked the direct quotient
inclusion, epic-cokernel argument, preservation of old tests and intrinsic
central-kernel replacement. The finite-data note received two scoped
cross-reviews, including the actual Nagata stage exhaustion, Ore fraction
orders, unbounded Weyl projectives, uniform-simplicity ultraproduct argument
and strict ideal chains. The Picard theorem received a separate model
reading and the integrating review of its chart units, split surjection,
Hom-module action and reconstruction order. The higher-rank composition was
checked against the stated comparison/cancellation interfaces and the
primary filtered K-theory statement. No unsupported implication was found
within those reviewed scopes.

The integrating agent replayed `research/verify_marked_picard_gluing.py`
using SymPy 1.14.0. It passed the idempotent, both chart inverse numerators,
both marked diagonalizations and local certificates, the primitive
coefficient witness, three polynomial pairing identities, both integral
correction maps and their exact orders. Its three corrupted identities
were rejected. The Picard nontriviality, universal generation and K0
classification remain written proofs; they are not inferred from these
finite calculations. Earlier successful certificate replays remain recorded
in Section 7; they were not all rerun merely for this integration.

### Remaining universal boundary

The finite-centre proof still needs a nonzero good pencil parameter.
Finite linear algebra alone does not guarantee one. An explicit cyclic
Noetherian Weyl module also shows that an ordinary pencil on the whole
module can have zero as its only generating parameter, so finite-length
strata cannot simply be omitted. These are limitations of proof routes,
not counterexamples to unrestricted torsion absorption.

The nonfinite Nagata example is now resolved for every anchor, and marked
coefficient-idempotent width is completely classified in the stated scopes.
Unrestricted non-FBN-prime TA, general limit attainment, and arbitrary
noncentral marked comparison remain open. Unconditional gluing at locally
minimal marked width is false. No new Lean build, human-review completion,
historical-priority claim or public release follows from this pass.



## 9. Generator-count and provenance clarification (1 November 2026)

This documentation-only addendum checks historical statements against
Stafford (1978) and Bellamy (2026), and cross-checks the current
README/PLAN scope of stafford38-formal and generalized-stafford-formal.
Detailed source and hypothesis matrices appear in
[generator boundary status](generator-boundary-status-2026-11-01.md)
and [the ledger](../literature/SOURCES.md).

- Historical Weyl theorems: at most two generators for one-sided ideals
  and for finite torsion modules. Stafford 3.8 itself was the *stronger
  conjecture*, not a theorem in 1978.
- Current supported all-anchor S1 classes: **one** generator for nonzero
  finite Goldie-torsion modules, **at most two** for right ideals. This
  is not a claim that every right ideal is principal. Other rank and
  K-theory consequences have additional explicit one-/two-sided Ore,
  opposite S1, projectivity and finite-presentation assumptions.
- Written abstract fixed-anchor theorem: infinite central field plus
  finite integer quotient dimension and regular d; full generation
  bounds need the all-regular-anchor condition. Formal filtered core
  and selected finite-deviation endpoints do not certify every
  written extension.
- Unrestricted arbitrary simple right Noetherian torsion cyclicity,
  affine same-divisor identity and prime TA remain **open within
  this programme**. Latest literature and monoform attempts are
  conditional/negative-control results, not a resolution. No new
  verification, priority or expert-review gate is promoted.
