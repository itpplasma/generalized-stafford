# Completion audit: cancellation, geometric families and exact certificates

31 October 2026. Execution baseline: `23a24b558e82988229e94507261de64016e43a09`. This report records concrete work in response to the instruction to finish the previous research execution. PLAN.md remains the sole frontier authority.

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
