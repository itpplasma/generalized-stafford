# Generalized Stafford

Private research dossier on scalar compression, module generation, splitting and cancellation. [PLAN.md](PLAN.md) is the sole live status authority.

**Goal ladder (see [PLAN.md](PLAN.md#1-goal-ladder)).** G0, Theorem A, is
written: the affine identity, cyclic torsion modules and two-generated right
ideals for simple right Noetherian rings with infinite centre and
`Kdim R <= omega`. Open: G1, two-generation of right ideals in every simple
right Noetherian ring; G2, universal cyclicity of torsion modules; G3, the
unrestricted affine identity S. The [core proof](PLAN.md#2-the-core-proof-and-where-each-hypothesis-enters)
uses infinite centre and finite dimension at exactly one point each; every
mechanism tried against them is in the [idea ledger](docs/idea-ledger.md), and
the next lanes are in the [task record](docs/frontier-tasks.yaml). The research
workflow is math-frontier, wired in [AGENTS.md](AGENTS.md). The previous plans
and dated audits are preserved verbatim as evidence.

**18 November research update.** A new written proof gives the full affine
identity, including singular nonzero tails, for simple right Noetherian
rings with cofinal finite central stages and uniformly bounded Noetherian
maximal support at each anchor. It uses amplified fullness and a
prescribed-family selection theorem of Baidya. The crossed-product
corollary permits arbitrary unit cocycles when the degree-zero ring is finite over a preserved commutative domain and each nonzero nonunit coefficient has a finite-dimensional maximal vanishing locus. A finite multiplication table supplies the central subrings. Independent
model proof-audits passed.

A rereading of Stafford's original argument also supplies an exact recovery
lemma and a finite-length transfer to the rank-one row module. The
unrestricted G1–G3 conjectures remain open: the finite-central-stage
hypothesis already fails in the first rational Weyl algebra. The concurrent
fixed-tail, constant-rank and finite-extension results are preserved.
[Finite central selection](docs/lane-W40-L-singular-selection.md) ·
[Crossed products without finite invariant extensions](docs/lane-W41-C-invariant-subrings.md) ·
[Direct sums and scalar failure](docs/lane-W41-M-prescribed-copies.md) ·
[Stafford source and transfer](docs/lane-W40-S-stafford-source.md) ·
[Applied strategy from Stafford, Tao and Gowers](docs/lane-W40-M-strategy.md)

## Generator counts and 1 November 2026 status

The object matters: Stafford (1978) proved **at most two generators for Weyl right ideals** and **at most two for finitely generated torsion modules**. In the supported all-anchor same-divisor classes, finitely generated Goldie-torsion modules are instead **cyclic (one generator)**; right ideals remain **at most two-generated**, and explicit nonprincipal ideals show this is sharp. The original 1978 Theorem 3.1 is itself a more precise three-to-two reduction with two prescribed right tails, not the later same-divisor conjecture. See [the exact historical statement, assumption matrix and corollaries](docs/generator-boundary-status-2026-11-01.md) and [the primary-source ledger](literature/SOURCES.md).

**Verification and scope:** the unrestricted affine identity for every simple right Noetherian ring is neither proved nor disproved in this dossier. The abstract written proof now covers prescribed generation on any finitely generated Goldie-torsion module of finite integer dimension over a simple right Noetherian ring with infinite centre. The fixed-anchor scalar identity follows when its quotient has finite integer dimension; other positive classes retain their own hypotheses. Core filtered endpoints have Lean counterparts, but all broader written claims and human review remain separately scoped in [PLAN.md](PLAN.md).

## Main theorem packages

**Generation from finite central stages.** Let \(R\) be a nonzero simple
right Noetherian ring. At every regular nonunit
\(d\in R\), suppose there is a cofinal family of unital subrings \(A\subseteq R\)
containing \(d\),
each finite over a commutative central subring \(Z_A\). Require
\(\operatorname{Max}(Z_A)\cap\operatorname{Supp}_{Z_A}(A/dA)\)
to be Noetherian with a finite dimension bound independent of \(A\)
(the bound may depend on \(d\)). Then every nonzero \(t\), including
singular elements, and every \(f\) admit
\[
                         1=dU+(f+Ht)V.
\]
Thus G3 and its torsion-module, right-ideal and simultaneous-input
consequences hold in this class. The central rings need not themselves
be Noetherian or domains. No field or grading is required.
[Theorem, proof and precise crossed-product corollary](docs/lane-W40-L-singular-selection.md)

**Strongly graded simple rings.** Let \(R=\bigoplus_{i\in\mathbb Z}R_i\)
be simple right Noetherian, with \(R_iR_j=R_{i+j}\). If \(R_0\) is
commutative, the affine identity holds in every characteristic and
Krull dimension. Every finitely generated Goldie-torsion module is
cyclic and every right ideal has at most two generators. The theorem
also covers noncommutative \(R_0\) when every essential right ideal
contains a nonzero two-sided ideal. Simple skew Laurent rings over
commutative Noetherian domains are one case.
[Strong grading theorem](docs/lane-W35-Z-strong-grading.md) · [Skew Laurent proof](docs/lane-W34-L-skew-laurent.md)

There is a simple right Noetherian domain with centre \(\mathbb F_5\)
and exactly four units where the full identity holds. At the displayed
nonunit anchor every multiplier from a division subring fails. Explicit
certificates work in each nonzero degree.
[Construction and formulas (6)–(7)](docs/lane-W35-U-central-units.md)

**One prescribed rank-one element.** In every nonzero simple right Goldie ring,
fix an element \(z\) of the ring having rank one in its classical quotient.
The full conjecture is equivalent to solving \(1=vU+XzvV\) for every
regular \(v\) in a set meeting every regular principal right ideal.
A solution at a single suitable \(v\) handles an entire prescribed
finite list, with one common multiplier and second cofactors of rank at
most one. In a domain take \(z=1\).
[Theorem and reconstruction](docs/lane-W38-T-fixed-tail.md)

**A single-element test for the unrestricted identity.** Let \(R\) be any
simple right Noetherian ring. In its classical quotient \(M_n(D)\), choose
one rank-one element \(uv\in R\), with \(u\) a column and \(v\) a row.
Put \(A=vRu\subset D\). The unrestricted identity for \(R\) is equivalent
to finding, for each \(0\ne s\in A\), an \(h\in A\) with
\(A=sA+hsA\). This remains open. A solution gives a multiplier of rank
at most one for every original offset and nonzero tail.
[Two transfers and one-element criterion](docs/lane-W32-R-rank-one-domain.md)

**A sufficient condition for two-generated right ideals.** It suffices to
express \(1\) as \(f_1sv_1+f_2sv_2\) for every regular \(s\), with all four
coefficients free. A regular element requiring three terms would refute the
unrestricted affine identity. [Module and right-ideal bounds](docs/lane-W32-G-ordinary-fullness.md)

**Locally finite groups of degrees.** Consider a simple right Noetherian
crossed product whose coefficients are finite over a preserved central
domain. Suppose the group units normalize a finite-dimensional algebra
over a central scalar field and their twists lie in its units. The
affine identity holds at all tails of rank at least the least nonzero
rank in the resulting algebra of homogeneous constants. A rank-one
constant gives the full conjecture. There are rank-two rings in which
every choice of constants for the given grading consists of zero and
units. [Singular-tail theorem](docs/lane-W38-S-singular-constant-tails.md) ·
[Rank-two example](docs/lane-W39-C-circle-grading.md) ·
[Regular tails with scalar multipliers](docs/lane-W37-L-locally-finite-degrees.md)

**A simple domain requiring three terms.** A countable simple two-sided Ore domain contains a nonzero element \(d\) for which \(1\) needs exactly three two-sided multiples of \(d\). Its right ideals contain an explicit infinite ascending chain. The amplified lower bound also excludes every unital simple right Noetherian subring containing \(d\). [Construction and bounds](docs/lane-W37-D-simple-ore-domain.md)

**A Noetherian domain requiring three terms.** Over the rational Hamilton
quaternions, let \(u,v,w\) be central variables. The identity is a sum
of exactly three two-sided multiples of \(1+ui+vj+wk\). This polynomial
ring has a proper central ideal. In a positive-characteristic Ore domain
the same obstruction persists even though every nonzero scalar polynomial
in the chosen element generates the unit ideal. A simple right Noetherian
subdomain containing that element would settle the unrestricted identity
negatively. Two division-ring specializations exclude a prospective
subdomain whose distinguished element commutes with a noncentral
conjugate of a homogeneous element in a commutative skew Laurent
fraction presentation. [Fraction tests](docs/lane-W36-Q-division-specializations.md) · [Quaternion example](docs/lane-W33-D-domain-fullness.md#a-polynomial-example-over-the-rational-quaternions) · [Positive-characteristic construction](docs/lane-W33-P-polynomial-fullness.md)

Every simple right Noetherian quotient of a nonprincipal ultraproduct
indexed by the positive integers is simple Artinian. In such a quotient
every regular element is invertible. [Quotient theorem](docs/lane-W33-Q-simple-quotients.md)

**Two-sided multiples in the first Weyl algebra.** Stafford's 1978
Corollary 3.2(b) already gives the two-term bound in every characteristic-zero
Weyl algebra, settling the example Cohn discussed in 2005. A direct proof
in the first Weyl algebra gives \(1=dU+HdV\) for each nonzero nonunit \(d\),
with first left coefficient \(1\). For any simple right Noetherian ring satisfying the unrestricted
identity, the corresponding sharp uniform bound is its Goldie rank in the
Artinian case and its Goldie rank plus one otherwise.
[Proof and rank-dependent bounds](docs/lane-W32-F-fullness-rank.md) · [Stafford, p. 435](https://doi.org/10.1112/jlms/s2-18.3.429) · [Cohn, p. 303](https://link.springer.com/content/pdf/10.1007/s00012-005-1908-2.pdf#page=3)

**Generation on the actual quotient.** [The fixed-ideal proof](docs/fixed-ideal-finite-dimension-2026-11-01.md) keeps an arbitrary regular-containing right ideal I fixed through the descent. With infinite centre and finite integer `Kdim(R/I)`, every nonzero t and offset x admit `I+(x+Ht)R=R`, without bounding a principal presentation. Finite critical-factor assembly gives `M=(x+ht)R` for every finite-dimensional finitely generated Goldie-torsion M. A hypothetical infinite-centre failure of the unrestricted target therefore has a countable critical witness of nonfinite dimension. Both structural restrictions remain in the supported proof.

**A shorter abstract theorem.** [The complete direct-quotient proof](docs/direct-quotient-descent-2026-10-31.md) gives the same-divisor identity for simple right Noetherian rings over an infinite central field, with regular anchor, any nonzero affine tail, and finite integer dimension of the anchor quotient. Its descent needs only ordinary pencils and the auxiliary quotient; no colon comparison is required. No filtration is needed in this abstract statement. [Centrally finite actual symbols of finite dimension](docs/core-audit-2026-10-31.md) verify the hypotheses even with nilpotents or zero divisors, covering simple quotients of enveloping algebras of finite-dimensional Lie algebras over an infinite field. If R/dR has finite integer dimension for EVERY regular nonunit d, the sharp generation consumer gives `ceil(rho(M)) <= mu(M) <= floor(rho(M))+1` for finitely generated M, in normalized Goldie rank. Anchor regularity remains necessary.

**A common Stafford identity.** For the simple filtered class in [the core proof](docs/proof.md),

    1 = d u + (B + H a) d v

for all nonzero d,a and arbitrary B. The actual symbol algebra is a commutative Noetherian domain of finite dimension. [Structural applications](docs/applications.md) include the principal Stafford38, Global Stafford and Symplectic Stafford identities. The original Weyl fixed-source power strengthening retains its own theorem and quantifiers.

**Arbitrary-coefficient geometric families.** If A!=k is simple with centre k, char(k)=0, and actual affine commutative geometrically integral symbols, [geometric family compression](docs/geometric-family-compression-2026-10-31.md) treats A tensor_k C for ANY nonzero commutative k-algebra C. Closed-fibre rank plus one bounds generation; primitive denominators give affine torsion compression; projectives of fibre rank at least two cancel; and both algebraic Bass stable ranges are exactly two. The new composition needs no honest grading or Noetherianity of the final coefficient algebra, but consumes the named finite-type producer theorems.

**Matrix residues and Azumaya coefficients.** [Artinian cancellation](docs/artinian-cancellation-2026-10-31.md) extends the cancellation argument to varying normalized matrix-residue ranks. In particular it gives cancellation at normalized fibre rank at least two and exact stable range two for A_n(B), n>=1, with B Azumaya over any nonzero commutative Q-algebra. Finite-family rank preservation and opposite-side torsion compression are explicit inputs.

**Prime-spectrum generation.** [Stratified generation](docs/stratified-generation.md) globalizes local torsion absorption over relevant prime factors. It is conditional on that local property. Unrestricted TA/C1 and transfinite intrinsic descent are NOT proved.

**All operators in the finite-centre ring \(R_P\).** This simple Noetherian
domain has centre \(\mathbb F_p\) and contains the field
\(K=\mathbb F_p(\mu_1,\mu_2)\). For every
\(d,t\ne0\) and every \(f\), polynomials \(h_u\in K[u_1]\) and
\(h_z\in K[z]\) give \(dR_P+(f+(h_u+h_z)t)R_P=R_P\). The degree bound for
\(h_u\) depends only on \(d,t\). Every finitely generated Goldie-torsion
right module is cyclic, and every right ideal has at most two generators.
[Ring definition and proof](docs/lane-W27-R-mixed-ends.md)

**Multipliers fixed before the offset.** Fix a two-sided regular nonunit \(d\)
and \(a\ne0\) in a simple ring. Let \(s\) be the supremum of the lengths of
finite semisimple quotients of \(R/dR\). If \(s\) is finite, exactly \(s+1\)
choices of \(H\) suffice to cover all offsets \(B\) in the Stafford identity.
If \(s\) is infinite, every finite list fails at some offset, even with
unrestricted \(U,V\). The latter case occurs at \(w-1\) in \(R_P\).
[Proof and examples](docs/lane-W28-F-fixed-multipliers.md)

**Simple quotients shared by two ideals.** Let \(I,J\) be nonzero right
ideals in a simple non-Artinian ring with a nontrivial idempotent, or in
a simple non-Artinian two-sided matrix order of size at least two.
For each simple quotient type shared by \(R/I\) and \(R/J\), take its
smaller multiplicity in the two modules. If their sum is finite, one
unit \(H=1+X\), with \(X^2=0\), gives \(I+HJ=R\). Both modules can have
semisimple quotients of arbitrarily large length.
[Proof, affine consequence and example](docs/lane-W29-U-common-simple-quotients.md)

**All operators in two trace domains of infinite Krull dimension.** In
the shifted-block domains of centres \(\mathbb Q\) and \(\mathbb F_p\),
the quotient by \((z-1)R\) is \(\omega\)-critical and a trace is nonzero
at \(1\). Every nonzero \(d,t\) and arbitrary \(f\) admit
\(dR+(f+Ht)R=R\). Both domains therefore have cyclic finitely generated
torsion modules and two-generated right ideals.
[Construction](docs/lane-W30-T-shifted-blocks.md) · [Finite-centre proof](docs/lane-W30-F-trace-operators.md)

**One coefficient for several right ideals.** In an amenable crossed
product of a division ring \(D\) by a group acting faithfully on its
centre, a single central coefficient \(H\) gives \(dR+(f+Ht)R=R\)
for any finite list of left regular \(d\), nonzero \(t\) and arbitrary
\(f\). For an action faithful modulo inner automorphisms, \(H\in D\)
suffices if the centre of \(D\) is infinite or if \(D\) has positive
characteristic and a nontrivial real valuation. A simple Noetherian
example with finite centre has a \(1\)-critical quotient at which
every central \(H\) fails and one noncentral coefficient succeeds.
In the simple right Noetherian case, locally finite kernels on the
coefficient centre also give the affine identity by passing to a corner.
[Central selection](docs/lane-W31-D-division-coefficients.md) · [Outer actions](docs/lane-W31-O-outer-automorphisms.md) · [Valued example](docs/lane-W31-V-valued-division-rings.md) · [Locally finite kernels](docs/lane-W31-K-locally-finite-kernels.md)

**Exclusion of the Frobenius counterexample.** For each \(h\ge1\), the
covering domain over an algebraically closed field of characteristic
\(p\) contains no simple right Ore subring containing \(u^h-z\).
This rules out both proposed counterexamples obtained by restriction
to a simple right Noetherian subring.
[Subring theorem](docs/lane-W30-C-frobenius-division-subrings.md)

**Transverse coefficients in differential operator rings.** For a simple
right Noetherian differential Ore extension \(R=C[y;\partial]\) in
characteristic zero, let \(d\) be central in \(C\). If \(C/dC\) is left
Noetherian and \(\partial(d)\) is invertible modulo \(dC\), then every
\(f\) and \(t\ne0\) admit \(dR+(f+Ht)R=R\) in any quotient dimension.
[Theorem and polynomial corollary](docs/lane-W28-D-transverse-coefficients.md)

**All operators in the Nagata differential ring.** Let T be the simple
Noetherian differential operator ring over the Nagata block localization,
with centre Q. Every nonzero d, t and every f admit H with
`dT + (f+Ht)T = T`, even though `T/xT` has Krull dimension omega.
Consequently every finitely generated torsion right T-module is cyclic,
and every right ideal of T has at most two generators.
[Proof](docs/lane-W25-T-differential-jets.md) · [Dimension at x](docs/lane-W5-T-transfinite-testbed.md)

For the operators \(x+\beta\) with \(\beta\) of positive degree in the
second operator, the quotient has finite integer dimension. When the
coefficients of \(\beta\) are rational in \(z_1\) and regular at zero, its
dimension is exactly one. [Arbitrary coefficients](docs/lane-W17-T-fixed-localization.md) · [Linear case](docs/lane-W17-T-linear-coefficients.md) · [Exact dimension](docs/lane-W17-T-polynomial-residues.md)

**Tails of higher Goldie rank.** The [rank theorems](docs/lane-W21-B-offset-freedom.md) prove the fixed-ideal
identity for every tail of Goldie rank at least `k` when the quotient dimension is below `omega·k` (infinite
centre), and for every tail of rank at least `n+1` at dimension at most `n` (any centre). When the Goldie rank
of the ring is at least its Krull dimension, finite torsion modules are cyclic and right ideals are
two-generated. The theorems say nothing in a domain. A [non-simple model](docs/lane-W21-D-independence.md)
shows that the lemmas of the dimension-one theory, used for full tails only, cannot prove the open claim.
Both notes have independent model audits.

**A finite-length chart module.** At the anchor `w^2 + w(u1-3-z) + 1 + z` of the class-N ring R_P, for every
prime, the [chart module has length two](docs/lane-W21-C-cf42-quotients.md), so the affine identity holds
there by the finite-length transfer, at that transfer's review level. Two independent model audits passed.

**Infinite-centre intrinsic compression.** [The intrinsic extension](docs/universal-frontier-audit-2026-10-31.md) removes the embedded-field hypothesis: an infinite centre and finite intrinsic anchor dimension suffice, even when ordinary dimensions are infinite. Central localization preserves the entire intrinsic quotient category.

**Beyond global dimension bounds.** [Finite-data compression](docs/finite-data-compression-2026-10-31.md) passes the scalar identity through eligible simple stages, further Ore-domain localizations, and ultraproducts. It proves ALL anchors in the existing simple Noetherian Nagata differential example, whose coordinate anchor has intrinsic dimension at least omega. It also covers arbitrary-index Weyl algebras and unbounded-dimension Weyl ultraproducts; no global Noetherianity is assumed for these applications.

**Exact marked width.** [The independent Picard theorem](docs/marked-picard-obstruction-2026-10-31.md) gives width two exactly when a coefficient line has trivial square, and otherwise three. [The higher-rank theorem](docs/marked-width-k0-classification-2026-10-31.md) classifies every coefficient idempotent over smooth integral finite-type characteristic-zero bases by rank and one K0 equality. Explicit surface and Bott examples have local width two and global width three: unconditional gluing at the local minimum is false.

## Corollaries, sharp boundaries and explicit geometry

- [Independent primitive-polynomial compression](docs/primitive-polynomial-compression-2026-10-31.md) and [one-shot splitting of induced bundles](docs/one-shot-induced-bundle-splitting-2026-10-31.md), without universal Stafford or rank-preservation inputs.
- [Universal three-shear central-row completion](docs/commutator-completion-2026-10-31.md): explicit inverse differential matrices of order at most four over every commutative coefficient ring; [functoriality and classical-limit obstruction](docs/semiclassical-frame-boundary-2026-10-31.md).
- [Sharp Azumaya polynomial criterion and geometric extensions](docs/geometric-audit-2026-10-31.md): primitive reduced norm exactly characterizes bounded generator counts of direct powers; one central line cancels independently; ordinary induced lines remain rigid over every commutative base.
- [Compact structural corollaries](docs/compact-corollaries-2026-10-31.md): small presentations, rank bounds, splitting, cancellation and K-theory consequences with their exact hypotheses.
- [Relative Serre splitting](docs/relative-serre-splitting-2026-10-31.md) and [one-variable differential stabilization](docs/relative-cancellation-2026-10-31.md).
- [Affine PBW twisted differential operators](docs/twisted-differential-corollaries-2026-10-31.md).
- [Explicit Bott operator ideal](docs/explicit-bott-ideal-2026-10-31.md), with [full expanded verifier](research/verify_bott_full_certificate.py) and [exact C++ multiplication](research/bott_full_square.cpp).
- [Two displayed Bott generators](docs/two-bott-generators-2026-10-31.md), of operator orders zero and 46, with [exact anchor and packing verification](research/verify_bott_two_generators.py).
- [Sharp rank-one boundary](docs/sharp-rank-one-boundary-2026-10-31.md): I+R is free while I is not; rank-one cancellation is false in general.
- [Exact marked gluing certificate](research/verify_marked_picard_gluing.py): chart identities, primitive polynomial pairing and correction sources of orders zero and sixteen, with negative controls.
- [Sphere differential-frame certificate](research/verify_sphere_frame.py).

The main new notes contain written proofs from explicit upstream inputs and separate scoped model cross-reviews. No independent human review, new Lean verification, or historical priority is claimed. Exact symbolic verification of the Bott/sphere and polynomial-matrix certificates is separate from verification of the universal statements. The field case of many Stafford corollaries is classical. [Bellamy's printed Question 7.3 endpoint](docs/bellamy-endpoint-correction-2026-10-31.md) is excluded by a short classical dimension argument; the intended remaining existence problem is still open here.

## Proof sources and status

[Scalar criterion](docs/scalar-compression.md) · [tensor rank preservation](docs/tensor-rank-preservation.md) · [Artinian rank exchange](docs/artinian-rank-exchange.md) · [finite-coefficient descent](docs/finite-coefficient-descent.md) · [graded Azumaya theorem](docs/graded-azumaya-generation.md) · [finite-coalgebra compression](docs/finite-coalgebra-compression.md) · [full divided-power theorem](docs/full-divided-power-compression.md) · [core graph](docs/proof-graph.yaml) · [completion graph](docs/completion-proof-graph-2026-10-31.yaml) · [source ledger](literature/SOURCES.md) · [Lean counterpart](https://github.com/itpplasma/generalized-stafford-formal).

The preceding [full plan](PLAN.history-through-2026-10-31-corollary-planning.md) and [README](docs/README.history-through-2026-10-31-execution.md) are preserved byte-for-byte. Their unfinished matrix-residue/constant-rank restrictions are superseded only by the precise new notes, not by an unqualified universal claim. No original proof source or companion manuscript was replaced.

Apache-2.0; see [LICENSE](LICENSE) and [NOTICE](NOTICE).

