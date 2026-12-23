# Generalized Stafford

Programme status across all branches: [symplectic-rigidity-programme](https://github.com/itpplasma/symplectic-rigidity-programme/blob/main/PLAN.md).

Research dossier on scalar compression, module generation, splitting and cancellation. Text and mathematics are licensed under [CC BY 4.0](LICENSE), code under [Apache-2.0](LICENSE-CODE). Cite as in [CITATION.cff](CITATION.cff). If any result, proof, method, test ring or counterexample from this repository contributes to your work, including a proof you write yourself, please cite this repository. [PLAN.md](PLAN.md) is the sole live status authority.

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

**19 November: universal proof work.** New work is restricted to the universal
theorems, as requested. An independently audited reduction shows that any
failure of G2 over a fixed simple right Noetherian ring has a noncyclic finite
Goldie-torsion module M of least counterexample dimension, with every proper
quotient cyclic, zero radical and socle, and exactly two generators for every
positive finite direct power M^r. The proof permits arbitrary ordinal dimension,
finite centre and zero divisors. Excluding this normal form remains open; the
reduction does not prove G2, G1 or G3. [Universal reduction](docs/lane-RC6-B-universal-cyclicity.md)

A second audited universal theorem rules out a proposed extraction step:
every nonzero Goldie-torsion module over a simple right Goldie ring has
infinite uniform dimension as a left module over its endomorphism ring.
No finite-generation assumption on the module is needed. Thus the direct-power
embeddings cannot be contradicted by finiteness of that dimension.
[Endomorphism theorem](docs/lane-RC6-D-endomorphism-dimension.md)

**Earlier 19 November reviewed research.** The full affine identity is now proved for every input in the finite-centre two-copy ring R^(2), over every prime field. The proof strengthens the faithful lattice selector to retain simultaneous bounds in all coordinates, then patches four Laurent charts in two stages. One common multiplier works for every finite list of nonzero anchors and tails and arbitrary offsets. This closes FA-39 and gives cyclicity of every finitely generated Goldie-torsion right module and two-generated right ideals in this exact ring. Independent proof and reader audits passed. [Full proof](docs/lane-RC4-P-orthant-patching.md)

A separate abstract theorem retains an additive source during a strict ascending chain of cyclic submodules. It proves prescribed affine generation from actual annihilator preimages, and removes critical-dimension and colength restrictions from the divisibility mechanism. Explicit interpolation also gives a new zero-colength construction in R_P outside both PR-145 conditions. The separate monic theorem in R^(2) retains the fixed multiplier X_1^N at every degree. [Source theorem](docs/lane-RC4-L-divisible-nilpotent-source.md) · [Explicit recovery](docs/lane-RC4-C-colength-bound.md) · [Monic rigidity](docs/lane-RC4-X-monic-reduction.md)

The preimage hypothesis is not universal: a cyclic 1-critical Euler quotient of A_2(Q) defeats whole-source preimages for every nonzero tail, although affine generation holds there. Its exact finite-band index proof prevents that sufficient condition from being promoted to a universal premise. All five RC4 packets received independent scoped audits; universal G1--G3 remain open. [Boundary proof](docs/lane-RC4-E-source-preimage-boundary.md)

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

**Powers of one multiplier.** Let I be a nonzero right ideal in a non-Artinian simple ring. If the ring is finite on the left over the algebra generated by its centre, I and h, finitely many powers of h applied to I generate the unit ideal. One power suffices if each simple right module has at most one independent vector killed by I, over its endomorphism division ring. An Ore domain outside the conjecture has a full orbit after two powers and bounded prescribed column counts at every matrix size, and still has scalar failure. [Proof and simple Ore comparison](docs/lane-W42-H-one-multiplier.md) · [Bounded-column example](docs/lane-W42-F-three-powers.md)

**Kernels in finite matrix representations.** Fix a matrix over a simple right Noetherian ring and choose generators for its right kernel. For every ε > 0, a finite set of ring elements suffices to ensure that in every n-dimensional representation of any subring containing the set, those generators span the evaluated kernel up to codimension less than εn. Their span lifts along every lift of the representation. In the three-power Ore example, the equation with coefficients d and hd loses at least n−2 dimensions under simultaneous first-order lifting. Every simple right Ore subdomain containing d must exclude hd even from its fraction division ring. [Kernel theorem](docs/lane-W43-E-kernel-lifting.md) · [Fraction-ring intersection](docs/lane-W43-O-ore-denominators.md)

**Coefficients of a possible counterexample.** If an identity of size r factors through fewer than 2r copies of an element in a division ring, Gaussian elimination recovers that element inside the division ring generated by the coefficients. In the proposed example, a simple right Noetherian subdomain would therefore supply fixed matrix witnesses recovering all n² independent central coordinates of the divisor at stage size n. Even allowing arbitrary central functions and divisor-independent division coefficients, bounded word expressions in the divisor cannot supply all witnesses for its ordinary fullness. Every unit of a prospective subdomain is central. [Coordinate recovery and word bound](docs/lane-W44-C-generic-anchor-witnesses.md) · [Right fractions and units](docs/lane-W44-O-divisor-independent-fractions.md)

**Critical recovery tests.** In an eligible simple two-sided Noetherian domain with finite centre, a cyclic critical module has spanning pairs for which every element preserving the chosen recovery equation is a nongenerator. This defeats the entire fibre, including adaptive cofactor choices. Any two distinct members of the fibre jointly generate the module, and prescribed generators exist elsewhere. A method that repairs an arbitrary preassigned spanning pair cannot always stay in its fixed fibre. Joint choice of a better initial source and annihilator remains open. [Whole-fibre theorem and exact change criterion](docs/lane-RC2-A-adaptive-recovery.md) · [Earlier finite-menu theorem](docs/lane-RC1-M-finite-recovery-menus.md)

**Projective extraction and idealizer extensions.** All amplified fullness widths equal generator numbers of a faithful projective trace ideal. Even for the full idealizer in a Weyl algebra, that projective module can have a simple Noetherian endomorphism ring while its coefficient ring is non-Noetherian on both sides. Its finitely generated submodules can require arbitrarily many generators over one fixed trace-generated core, although the projective module itself needs exactly two. A separate preservation theorem excludes the stated one-sided idealizer Ore extensions as simple counterexamples. These are obstructions to particular methods; G1--G3 remain open. [Projective formulation](docs/lane-RC1-N-projective-fullness.md) · [Full-idealizer example](docs/lane-RC2-P-projective-extraction.md) · [Extension obstruction](docs/lane-RC2-F-one-sided-orders.md)

**Audited Ore-domain reformulation.** The universal affine identity is equivalent to ordinary cyclicity of the specified trace-generated torsion modules over auxiliary right Ore domains. The two domain equivalences and the accompanying generator formulas have now passed independent proof audits. The exact finite counts still require the affine identity; the asymptotic count does not. [Equivalence](docs/lane-W63-C-unmarked-ore-domain-test.md) · [Intrinsic criterion](docs/lane-W63-D-intrinsic-domain-criterion.md) · [Counts](docs/lane-W63-F-two-generator-ranks.md) · [Prescribed ideal generators](docs/lane-W63-G-ideal-generator-bound.md)

**Positive projective multiples.** For every nonzero simple right Noetherian ring, every positive-rank class in K_0 has all sufficiently large positive multiples represented by projective modules. Every real-valued additive invariant nonnegative on projectives is a nonnegative multiple of Goldie rank. Thus a K_0 obstruction to two generators must be a failure of positivity at the original class that disappears after large multiples. These independently audited propositions establish neither cancellation nor the missing universal generator. [Proof](docs/lane-RC3-K-projective-positive-multiples.md)

**Maximal idealizers.** The largest idealizer of a regular element in a simple right Noetherian ring need not be right Noetherian. The cubic divisor in A_3(C) gives an example, by the original Smith--Stafford idealizer quotient and Bernstein--Gelfand--Gelfand ideal chain. This rules out automatic idealizer Noetherianity in the projective route; the unrestricted generator bounds remain open. [Proof and primary sources](docs/lane-RC2-N-maximal-idealizer.md)

**One-sided hypotheses.** An explicit simple right Euclidean domain satisfies the full affine identity while failing left Ore and left Noetherianity, in every characteristic. Every principal right quotient has finite dimension over its coefficient division ring. [Construction and proof](docs/lane-RC2-C-one-sided-positive.md)

## Generator counts and 1 November 2026 status

The object matters: Stafford (1978) proved **at most two generators for Weyl right ideals** and **at most two for finitely generated torsion modules**. In the supported all-anchor same-divisor classes, finitely generated Goldie-torsion modules are instead **cyclic (one generator)**; right ideals remain **at most two-generated**, and explicit nonprincipal ideals show this is sharp. The original 1978 Theorem 3.1 is itself a more precise three-to-two reduction with two prescribed right tails, not the later same-divisor conjecture. See [the exact historical statement, assumption matrix and corollaries](docs/generator-boundary-status-2026-11-01.md) and [the primary-source ledger](literature/SOURCES.md).

**Verification and scope:** the unrestricted affine identity for every simple right Noetherian ring is neither proved nor disproved in this dossier. The abstract written proof now covers prescribed generation on any finitely generated Goldie-torsion module of finite integer dimension over a simple right Noetherian ring with infinite centre. The fixed-anchor scalar identity follows when its quotient has finite integer dimension; other positive classes retain their own hypotheses. Core filtered endpoints have Lean counterparts, but all broader written claims and human review remain separately scoped in [PLAN.md](PLAN.md).

## Main theorem packages

**A common Weyl coordinate.** In a characteristic-zero Weyl algebra of rank n≥1, suppose d, f and t all have Bernstein degree at most D≥1, with d and t nonzero. For every finite list and every N≥8nD, one linear Weyl coordinate ℓ gives 1=dU+(f+ℓ^N t)V throughout the list. Choosing the coordinate from a predetermined set requires and suffices to allow a number of choices linear in the length of the list. [Degree bound and explicit set](docs/lane-W46-W-common-weyl-direction.md)

**Parametrized inputs.** Over each of the Weyl, smooth affine differential-operator and simple filtered algebras covered by Stafford38, Global and Symplectic Stafford respectively, finite-dimensional input families admit finitely many rational witness formulas on locally closed pieces. In an arbitrary simple right Noetherian ring, failure of any finite-dimensional witness bound on a fixed slice over its centre would give a counterexample over a finitely generated field extension. [Criterion and the three applications](docs/lane-W46-P-parametrized-inputs.md)

**Simple rank-one generalized Weyl algebras.** The full affine identity holds for all such algebras over a commutative coefficient ring, and also for noncommutative coefficients when every essential right ideal contains a nonzero two-sided ideal. The algebra is assumed right Noetherian. One multiplier works for any prescribed finite list, including nonzero tails that are zero divisors. Every finitely generated Goldie-torsion right module is cyclic and every right ideal has at most two generators. [Theorem and proof](docs/lane-W45-G-generalized-weyl.md)

**Transfer between orders.** If a simple right Noetherian ring satisfies the identity, all finite lists in its classical quotient ring admit integral witnesses, provided the anchors are invertible and the tails nonzero. This transfers the identity to overorders and, by a pair of rectangular matrices, to simple right Noetherian rings of different matrix sizes. [Transfer theorem and four-unit example](docs/lane-W45-F-fractional-inputs.md)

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

**Double derivations.** Let a right Goldie algebra over a central field admit a derivation into its outer tensor square sending one element to 1⊗1. Every noncommutative such algebra is simple and admits a common affine multiplier for any finite list, including nonzero singular tails. The commutative examples are exactly the localizations of a polynomial ring in the distinguished element. In Cohn’s rational-hull right principal Bézout domains of arbitrary Krull dimension, a fresh variable gives the multiplier. Ordinary derivations with slices admit three-term counterexamples. [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Cohn application](docs/lane-W53-D-double-derivation.md) · [Counterexamples](docs/lane-W54-F-ordinary-slices.md)

For a simple right Noetherian algebra finitely generated over a central field, it suffices that the classical quotient ring has a double derivation taking an element of the algebra to 1⊗1, with all nonzero polynomials in that element regular. For simple right Goldie algebras a fixed polynomial denominator suffices. A simple principal ideal domain requires a nonunit denominator at the specified coordinate, and the first Weyl division ring in characteristic zero has no such derivation over any central field. [Noetherian theorem](docs/lane-W56-N-noetherian-denominators.md) · [Goldie theorem](docs/lane-W56-D-polynomial-denominators.md) · [Examples](docs/lane-W56-F-reducible-fibres.md)

A coefficient division ring may also be noncentral. If a right Goldie ring has a relative double derivation taking an Ore coordinate to 1⊗1 with the coefficient automorphism in its tensor action, the affine identity holds exactly when the ring is simple. Every nonsimple example is an intermediate ring of the one-variable Ore fraction field. In a simple four-unit order even passage to Morita equivalent rings cannot supply such a derivative. [Generation](docs/lane-W57-R-relative-coefficients.md) · [Classification](docs/lane-W57-I-ore-overrings.md) · [Matrix corners](docs/lane-W57-M-division-subrings-in-corners.md)

For simple rings strongly graded by ℤ² the simultaneous affine identity holds whenever the degree-zero ring is Morita equivalent to a commutative Noetherian ring of Krull dimension at most two. A single coefficient can lie in primes with every lattice stabilizer line, even with unbounded transverse returns. [Strong grading theorem](docs/lane-W59-Z-strongly-graded-surfaces.md) · [Surface proof](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Finite-centre example](docs/lane-W59-D-unbounded-returns.md)

In one three-dimensional coefficient domain a single prime element meets every nonzero translate at primes whose stabilizers span all but finitely many rational lines. Every divisor in the resulting simple ring still satisfies the simultaneous identity. [Construction](docs/lane-W60-F-all-pair-contacts.md) · [Proof](docs/lane-W60-P-three-coefficient-dimensions.md)

In every positive finite lattice rank, a simple strongly graded ring over a neutral ring Morita equivalent to a commutative Noetherian domain of finite dimension admits one common rank-one-or-zero multiplier at each finite list of regular homogeneous divisors, including singular tails. Over a normal coefficient domain the same holds when the principal quotients have finite generic coefficient rank. In a graded domain with at least two lattice directions every mixed principal quotient has countably infinite coefficient rank. [Generation theorem](docs/lane-W61-S-strong-coefficient-divisors.md) · [Rank calculation](docs/lane-W61-T-coordinate-relations.md) · [Critical examples](docs/lane-W61-E-critical-infinite-rank.md)

Every simple ring strongly graded by a finitely generated abelian group, with degree zero finite over its Noetherian centre, satisfies the full affine identity. One multiplier of rank at most one works across each finite list, for arbitrary regular divisors and nonzero tails. Every finitely generated Goldie-torsion right module is cyclic and every right ideal has at most two generators. The proof allows arbitrary centre cardinality and coefficient dimension. A quantum torus localization excludes direct grading and filtration arguments. The rational first Weyl algebra excludes all scalar order transfers from these graded domain sources. [Abelian grading theorem](docs/lane-W62-A-finite-central-neutral.md) · [Flag of lattice subgroups](docs/lane-W62-F-lattice-flag.md) · [Ungraded example](docs/lane-W62-O-division-subring-obstruction.md) · [Weyl obstruction](docs/lane-W62-W-weyl-suborders.md)

**Vanishing at one point.** In a polynomial differential system of rank h and matrix degree L, every nonzero image of a lift of degree G in a differential quotient vanishes at an ordinary point to order at most h−1+hG+Lh(h−1)/2. This proves affine generation at the bounded-height mixed divisors (2), including the second-order family (6) over all Nagata scalar extensions. A neighbouring fixed divisor realizes all transverse heights. [Estimate and examples](docs/lane-W52-V-ordinary-point-bound.md)

**Near the highest transverse degree.** In the Nagata ring over every extension of ℚ(s), every offset and nonzero tail works at (zᵢ−s)ⁿbᵐx+z₁ for all n≥0 and m≥1. The general theorem permits lower coefficients divisible by the corresponding powers of the transverse variable. If just the first-order lower coefficient misses its factor, the polynomial degree used in the proof can be unbounded even at the top. A fixed divisor realizes all the monic Hermite polynomials there. [Theorem and example](docs/lane-W51-J-triangular-weyl-divisors.md)

**Polynomial Euler divisors.** In a Weyl extension of a simple differential operator ring, every offset and nonzero tail works at P−Φ(w,cb) when c and its derivative generate the commutative Noetherian coefficient ring in characteristic zero. For (zᵢ−s)bx+z₁ this gives every scalar field extension of ℚ(s). At a double zero, the polynomial degree used in the proof can grow without bound in one simple module. [Theorem and example](docs/lane-W50-D-differential-euler-divisors.md)

**Mixed differential divisors.** Over ℚ(s), every integer shift fails the test that uses only zᵢ−s at (zᵢ−s)bx+z₁. A joint Weyl residue argument gives the two further families (2) and (11) over algebraic extensions of ℚ(s). [Mixed-divisor theorem](docs/lane-W49-W-mixed-weyl-boundary.md) · [Shift obstruction](docs/lane-W49-E-mixed-euler-divisors.md) · [Integral selection](docs/lane-W49-O-integral-selection.md)

**Tensor products.** A full tensor tail generates with one prescribed correction after extending a finite-length cyclic module of a simple non-Artinian ring by any algebra over its centre. On the Nagata differential ring this gives bounded witnesses on each finite-dimensional input space with divisor in its first Weyl algebra, allowing arbitrary operator tails. [Tensor tails and scalar extension](docs/lane-W48-T-tensor-tails.md)

**Coefficient divisors.** The least derivative power that works at a coefficient in a rational differential algebra is the first order at which its derivatives generate the unit ideal. On a smooth affine variety, one vector field works for any finite list of bounded-multiplicity functions, and it can be Hamiltonian for a symplectic form. In the Weyl algebra over characteristic three, the full regular element z² requires three translates. This domain has a proper central ideal. [Coefficient criterion](docs/lane-W47-J-coefficient-jets.md) · [Global vector fields](docs/lane-W47-G-global-vector-fields.md)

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

In the fraction field of a prospective simple right Ore subdomain of either construction at prime matrix sizes, no nonconstant prime-field rational function of the divisor is the sum of a coefficient and one element inducing a nontrivial shift on its commutative coefficient field. A simple Noetherian domain with four units passes the earlier tests in every commutative skew Laurent presentation and fails this one. [Obstruction](docs/lane-W55-F-centralizer-translates.md) · [Comparison](docs/lane-W55-C-mixed-shift-centralizer.md)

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

The preceding [full plan](https://github.com/itpplasma/generalized-stafford/blob/6a427fe5a6ffdca780be6e0f4ea9336d76eefd72/PLAN.history-through-2026-10-31-corollary-planning.md) and [README](docs/README.history-through-2026-10-31-execution.md) are preserved byte-for-byte. Their unfinished matrix-residue/constant-rank restrictions are superseded only by the precise new notes, not by an unqualified universal claim. No original proof source or companion manuscript was replaced.

Apache-2.0; see [LICENSE](LICENSE) and [NOTICE](NOTICE).

