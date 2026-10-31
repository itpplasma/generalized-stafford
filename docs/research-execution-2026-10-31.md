# Research execution report: corollaries, cancellation, stable range and topology

31 October 2026. Baseline `5430cce6b3c20d749cfe505317a1bbcfb216ea0a`.

This is execution evidence for the Bellamy/corollary workstreams in PLAN.md, not a competing frontier authority. The user authorized mathematical work and repository commits. No publication, external contact, release, new Lean build, independent audit or priority claim was performed. The new proof compositions below require review before the corresponding completion gates in PLAN are promoted. PLAN itself was not rewritten in this execution.

## 1. Results and exact dependencies

### A. Compact structural corollaries

[Compact corollaries](compact-corollaries-2026-10-31.md) gives complete deductions from explicitly stated S1/Ore hypotheses. They include prescribed-tail torsion cyclicity, two-generated ideals retaining a specified element, the exact free-or-rank-plus-one generator dichotomy, and the free-by-cyclic-torsion exact sequence.

A stronger corollary than originally planned is

    R^2 -> R^(r+1) -> M -> 0

for EVERY finitely presented rank-r module M, not merely torsion modules. The kernel of an r+1-generator presentation is finitely generated of rank one, so the same rank bound gives two generators for it. Under coherence the construction iterates to a free resolution with width two after the initial term; no bound on its length is claimed.

The note also supplies free-plus-rank-one splitting, two-by-two idempotent models, rank-at-least-two K0 classification under opposite-S1, and elementary reduction of GL_n to a GL_2 block, hence GL_2 -> stable K1 surjective. It includes the D(X), simple conic quantization and line-bundle operator adapters, together with exact scalar-system interpretations.

These close the planned written deductions, not the independent review/formal correspondence gates. Many of the Weyl-field consequences are classical, and no independent novelty is claimed merely for restating them.

### B. Relative splitting beyond simple domains

[Relative Serre splitting](relative-serre-splitting-2026-10-31.md) proves an abstract result from bilateral regular Ore localization, division-residue detection, exact localized generator counts, and scalar compression at denominators. A finite projective of constant residue rank r has

    P = R^(r-1) direct_sum I,

where I is a two-generated projective right ideal containing a denominator. The Weyl specialization covers A_n(C), n>=1, over every nonzero commutative Q-algebra C, including non-Noetherian, singular and nonreduced bases, conditional on the existing finite-coefficient theorem.

Only primitive full denominators receive the scalar compression law; this is not an application of simple-domain S1 to every nonzero element of a nonsimple ring.

### C. Relative cancellation

[Relative cancellation](relative-cancellation-2026-10-31.md) adds rank preservation on a Noetherian residue test space and LEFT prescribed torsion compression. It proves an integral unimodular correction a+ut for every unimodular (a,t) in P+R, with arbitrary t and constant residue rank(P)>=2.

First, right rank-preserving corrections make a+u_0t nonzero in every residue and provide an integral dual value s in the denominator set. A transverse localized free direction and left torsion compression modulo Rs then make the vector integrally unimodular. Explicit shears cancel a free summand, hence any common finite projective summand.

Finite coefficient descent preserves a CHOSEN localized free frame and its primitive-denominator witnesses. This closes the constant-rank descent gap and extends the supported Weyl result from finite-type bases to arbitrary commutative Q-algebras. Thus constant-rank projectives of rank at least two over A_n(C) cancel. General nonsimple cancellation, matrix-residue/Azumaya cases with varying capacities, and rank-one cancellation are not asserted.

### D. Exact Bass stable range two

[The stable-range corollary](weyl-stable-range-2026-10-31.md) specializes the preceding unimodular correction to the FREE module P=R^2. It gives

    bsr(A_n(C))=2

for n>=1 and every nonzero commutative Q-algebra C, on both sides. The upper bound consumes the same concrete RP/torsion producers. Finite descent is particularly short here because the rank-two module is already free. The lower bound is independent and explicit: the unimodular row (x_1,partial_1*x_1) cannot be shortened to one generator, as reduction to any coefficient residue field and Bernstein degree show.

This is algebraic Bass stable range, not topological stable rank of a completion. The characteristic-zero FIELD case is classical Stafford theory. The exact arbitrary-base statement must be compared with the full Stafford/Warfield literature before a novelty claim. It does not imply two-generation of every ideal over a nonsimple coefficient ring.

### E. An independent explicit Bott certificate

[The Bott ideal construction](explicit-bott-ideal-2026-10-31.md) does NOT depend on a universal Stafford producer. For

    d=1-b+ct+bt^2,

it gives displayed polynomial differential operators U,V of orders four and two with

    1=dU+partial^2*dV

over Z[1/6,b,c].

Applied to the classical rank-two Bott projector e on the smooth affine four-quadric, this constructs an order-at-most-six idempotent f with

    eR^4 = R direct_sum fR^4,       R=A_1(O(quadric)).

A displayed row identifies fR^4 with a projective right ideal I generated by four explicit operators. Through the classical K0 comparison its class is [E]-[1], with second Chern number one on the real S^4. It is therefore nonprincipal and cannot be an ordinary line-bundle class.

The algebraic splitting and ideal construction have finite exact certificates. The Chern statement uses the inverse K0 isomorphism followed by restriction to S^4, NOT a nonexistent ring map setting t and partial to zero. This is not a new instanton or a self-dual connection. Two explicit ideal generators have not been constructed; their existence is a separate consequence of the programme's coefficient theorem.

### F. Arbitrary affine PBW twisted differential operators

[The TDO adapter](twisted-differential-corollaries-2026-10-31.md) verifies simplicity and the actual symbol hypotheses for algebraic PBW TDOs on smooth integral affine characteristic-zero varieties, including twists not arising from line bundles. The simplicity proof uses symbol contraction, not an unavailable action of an arbitrary twist on O(X).

The common filtered theorem and compact corollaries then apply. An explicit curvature family on the algebraic two-torus, [p,q]=lambda, illustrates nontrivial twists. No nonaffine flag-variety, moduli-stack or geometric Langlands theorem is inferred.

## 2. Applications beyond module-generator bounds

### Homological algebra and exact PDE presentations

For left torsion modules, a cyclic presentation with two relations gives one scalar unknown satisfying two operator equations. For rank r there are at most r+1 unknowns and two equations. These are exact module and solution-functor statements. Differential order, boundary conditions and conditioning may worsen, and no numerical speedup is established. Width-two resolutions do not imply small global dimension or finite-dimensional Ext groups.

### Unstable algebraic K-theory

Splitting/cancellation turns stable K0 equality into actual isomorphism above rank one, and the stable-range consequence gives size-two representatives in K1. It does not prove injectivity at size two or higher K-theory stability. The relative results extend these deductions into supported nonsimple coefficient families.

### Stable bundles on general compact manifolds

If E,F are stably equivalent smooth vector bundles of the same constant rank at least two on a compact manifold Y, the Weyl cancellation corollary yields mutually inverse finite-order differential matrices after adding one auxiliary variable t. Coefficients are smooth on Y and polynomial in t; derivatives act ONLY in t. In particular stably trivial rank-at-least-two bundles become differentially trivial after this extension.

For smooth affine algebraic bases, Quillen's classical K0 comparison gives the converse: stable equivalence is exactly differential equivalence after one Weyl pair. For arbitrary smooth/continuous coefficient rings only the proved forward implication is asserted. This does not trivialize the original bundle pointwise, contradict the hairy-ball theorem, or eliminate the need to transport auxiliary-variable constraints in an original physical problem.

### Algebraic cycles: a short rational consequence

Let X=Spec C be smooth integral affine in characteristic zero, and let

    beta in direct_sum_(i>0) CH^i(X) tensor Q.

The classical rational Chern-character isomorphism gives alpha in K0(X) tensor Q of rank zero with ch(alpha)=beta. Choose N>0 so gamma=N alpha is represented by an integral K0 class. Rank-one realization applied to [O_X]+gamma gives a projective right ideal I of A_1(C) with

    ch(iota^{-1}[I]) = 1+N beta,

where iota:K0(C) -> K0(A_1(C)) is Quillen's isomorphism. The classical rational comparison is Stacks Project Proposition 42.57.1, Tag 0FEW, specialized to the regular scheme itself: https://stacks.math.columbia.edu/tag/0FEW.

Thus arbitrary rational higher algebraic-cycle data, after clearing denominators, can be carried by a single noncommutative rank-one projective ideal. This does NOT compute Chow groups, decide rational equivalence, solve the Hodge conjecture, or produce an ordinary line bundle. The statement is a short consequence of the conditional realization theorem and classical Riemann-Roch.

### Noncommutative topology and gauge geometry

The Bott ideal shows explicitly that higher Chern information survives operator-rank reduction. Bott/ADHM projectors and noncommutative U(1) instantons are classical. The specific construction here adds ONE auxiliary Weyl pair over a central classical quadric; it is not a Moyal deformation of all base coordinates. Its current practical value is an exactly reproducible test object, not a new gauge-field solution or physical prediction.

## 3. Closed derivations versus open gaps

| Issue | Outcome |
| --- | --- |
| Corollary checklist without complete deductions | Written algebraic proofs supplied |
| Two-relation presentation advertised only for torsion modules | Extended to every finitely presented rank-r module |
| Noetherianity attached unnecessarily to finite projective ideal two-generation | Removed: the ideal is already finitely generated |
| Non-line-bundle affine TDO adapter absent | PBW/simplicity proof supplied |
| Relative splitting without cancellation | Constant-fibre-rank cancellation derived under RP and opposite torsion compression |
| Stable range over arbitrary coefficient algebras | Exact value two derived for A_n(C), n>=1, with the same conditional inputs |
| Only existential higher geometric examples | Independent finite-order Bott ideal certificate supplied |
| Loose claim allowing an arbitrary prescribed Weyl coordinate | Quantifier warning corrected: d=x,F=x^N is a counterexample to that paraphrase, not the actual fixed-source theorem |
| TA at arbitrary non-FBN prime factors and unrestricted C1 | NOT closed |
| Transfinite intrinsic descent / unattained uniform bounds | NOT closed |
| General finite-centre integral source activation | NOT closed |
| Arbitrary noncentral marked gluing / matrix-residue Azumaya cancellation | NOT closed |
| Rank-one ideal/bimodule classification | NOT closed |
| Bellamy support, Ext, canonical simplicity and full QIso/PIso questions | NOT closed by these corollaries |
| General efficient construction or order bounds | Only explicit examples have bounds here |
| New Lean verification or independent mathematical review | Not performed |

The relative cancellation theorem is not fixed-last-source deletion for arbitrary modules or prime strata. Its rank-preservation, division-residue, constant-rank and bilateral torsion inputs are substantive.

### Finite-field activation warning

For any prime p, over F_p let A=diag(-j), indexed by j in F_p, and let L project onto the j=0 coordinate. Then AL=0 and the joint map (A,L) is injective, but A+lambda*I is singular for EVERY lambda in F_p. In contrast A+L is invertible. Thus the infinite-scalar pencil step cannot simply be copied into finite fields. Nonscalar activation works linearly, but its integral-image and Ext lifting obstructions remain. This is not a TA counterexample.

## 4. Verification actually executed

The local exact checker `research/verify_bott_stabilization.py` was run successfully with SymPy rational polynomial arithmetic, including a final replay. It checks:

- every coefficient of 1=dU+partial^2*dV for symbolic b,c,t;
- e^2=e on the quadric, trace(e)=2, WeL=dI and eLWe=de;
- the Clifford identities and EVERY coefficient of tr(e(de)^4)=3 omega;
- the finite-field warning for p=2,3,5,7,11, supplementing the general proof above.

The final order-six projector identity f^2=f is derived in the note from these primitives, not expanded by the checker. No numerical sampling substitutes for the scalar or projector identities.

The existing `verify_sphere_frame.py` was also rerun successfully, with order three for frame and inverse. No repository-wide CI, Lean build, axiom audit or independent model review was run. Lean/lake were unavailable locally.

## 5. Highest-impact direction and attribution

The strongest coherent deduction is now

    relative unimodular correction
      -> arbitrary-base Weyl stable range two and cancellation
      -> one-pair differential equivalence of stable bundles
      -> rank-one realization of positive K0 and higher-cycle classes.

The explicit Bott ideal is an independently checkable example of the final geometric phenomenon. These are concrete statements to evaluate, not evidence that an 8-10/10 landmark has been achieved.

The next discriminating questions are the historical novelty of exact arbitrary-base scope, effective low-order constructions, and the remaining rank-one ideal/bimodule obstruction. Rank-at-least-two cancellation does not solve the latter. The unrestricted TA/C1 programme remains open.

Primary sources checked include Bellamy's survey, the author account of Quadrat-Robertz's constructive module theory, Quillen's filtered comparison as recalled by Patel (including a screenshot of its theorem page), Stanciu's TDO/Picard-algebroid framework, the Stacks K0/Chow comparison, Landi's Bott/instanton projectors, and Nekrasov-Schwarz/Nekrasov on noncommutative instantons. They establish substantial prior art. The search did not certify originality of the new formulations; compare the full Stafford/Warfield cancellation and stable-range literature before publication.

Each proof note states its exact inputs, classical references and evidence limits. The completed deductions should be treated as new written candidates until their compositions and source interfaces receive independent review.
