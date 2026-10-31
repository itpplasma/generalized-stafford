# Generalized Stafford

**31 October corollary execution:** [research report and remaining gaps](docs/research-execution-2026-10-31.md). New written deductions include two-column presentations, relative Serre splitting and cancellation over supported Weyl coefficient rings, an affine twisted-differential-operator adapter, and an explicit rank-one operator ideal carrying the Bott class. The abstract deductions retain their stated upstream hypotheses; the Bott construction has its own finite exact certificate. No new Lean verification, independent review or historical priority is claimed. `PLAN.md` remains the live frontier authority.

Private research dossier on Stafford compression and module generation.
The main theorem bounds generators by normalized Goldie rank and prime-chain
height for right Noetherian rings with an infinite central field. One may
select any patch-closed prime spectrum containing all right primitive
ideals and of finite chain height. Only selected factors that are not
right fully bounded Noetherian require finite integer module Krull dimension
of their nonzero regular principal quotients. The local count is a ceiling
at fully bounded factors or when finite module dimension equals remaining
chain height, and the least integer strictly above rank elsewhere.
The all-prime and right Jacobson spectra give canonical specializations.
Finite integer right module Krull dimension of the ring is sufficient.
Applications include enveloping algebras of all finite-dimensional Lie
algebras in characteristic zero; simplicity is unnecessary.

A content-localization theorem gives global generator bounds
and a strict two-sided-spectrum bound for a class of scalar extensions of
simple algebras. Jacobson density extracts coefficients, and one
transcendental element separates supports; Weyl or quantum coordinates are
unnecessary. Applications include Weyl algebras, scalar quantum tori,
differential operators on smooth geometrically integral affine varieties,
and suitable simple filtered quantizations over nonsimple coefficient
rings. The notes state the exact structural and field hypotheses.

For these scalar extensions, maximum closed-fiber Goldie rank plus one
bounds generation globally, with no central-dimension term. Left and
right polynomial-coordinate separations give a primitive matrix pivot
that removes excess generators after localization. Relative compression
supplies the one reconstruction generator. The abstract theorem needs
only right Noetherianity and the stated finite principal-quotient
dimensions. Sharp examples include the Weyl and quantum families over
nonlocal, singular and nonreduced coefficients.

The content localization also has Bass stable range one: a pair generating
the unit right ideal admits a linear combination that is a unit.

An abstract affine theorem explains why the same bound can preserve
arbitrary offsets and regular right factors. Integral scalar corrections
make a localized generator matrix invertible; one final prescribed slot
absorbs its torsion quotient. The abstract consumer requires only these
two properties, without its own Noetherian, field or dimension hypothesis.
The scalar extensions above supply both properties under their stated
principal-quotient hypotheses. An alternative proof uses left and right
torsion compression over a bilateral Ore localization. A left torsion
generator gives a split integral matrix; a null row preserves the chosen
generators while right torsion compression fills the last slot. This
also covers bilateral Noetherian full-Ore rings with an infinite central
field and finite left and right principal-quotient dimensions, without
tensor or division-fiber assumptions.
Unit approximation remains an additional property: the bilateral proof
covers an explicit Weyl localization where it fails. The affine conclusion
from right torsion compression alone remains open.

A separate affine comparison theorem gives floor(n/r)+1 terms for every
nonzero endomorphism of a finite projective module of quotient length n
whose image has quotient length r. It preserves an injective affine tail
and arbitrary offsets over simple bilateral Noetherian rings with an
infinite central field and finite integer dimensions of regular principal
quotients. The image may be nonprojective and nonsplit; Morita equivalence
to a domain is unnecessary. Nonintegral rank ratios attain the rank lower
bound. At integral ratios, marked complements and affine extension classes
decide whether the additional term is needed.

One comparison theorem over a matrix ring with local coefficients now
contains the simple Goldie and nonsimple local-Ore arguments. Its bound
separates the anchor rank from the rank retained by the affine correction;
the affine map need not be injective. Weyl algebras over Noetherian local
coefficient rings give concrete applications. The notes distinguish
residue ranks from Goldie quotient lengths; their integer equality
criteria differ.

For a semilocal localization, one common projective column gives
simultaneous comparison at the maximum of the local rank bounds.
Its cost is its composition length in each matrix residue component;
primitive columns cost one. The identity column is always available
when its larger capacity requirements are met. A finite-order example
shows that a common primitive column need not exist. The required
torsion absorption remains explicit. Weyl algebras over arbitrary
Noetherian semilocal coefficient Q-algebras and their matrix rings
supply columns of cost one. Rings already semilocal admit a stronger
direct bound without a column or torsion hypothesis.

The scalar-extension class also admits global marked comparison when
its primitive denominators are left Ore; left Noetherianity is sufficient.
For a finite projective module P and its endomorphisms d,a, let kappa be
the maximum closed-fiber rank of P/dP and t the minimum positive rank of
ad. Then ceil((kappa+1)/t) affine blocks suffice, together with the
original d block. Exact global dual columns pack several prescribed
generator choices into each block. Neither the ordinary nor the marked
bound has a central-dimension term. Weyl, quantum and filtered tensor
applications retain their exact structural and finiteness hypotheses.
A sharp formula for every varying rank profile remains open.

For prime right Noetherian rings with an infinite central field, regular
affine tails give compression to a quotient with nonzero ordinary
annihilator when the fixed regular principal quotient has finite integer
Krull dimension. Full denominators are unnecessary. A separate
enveloping-algebra obstruction shows why full Ore localization cannot
universally supply the classical generic regularity hypothesis. Prime affine
generation now supplies finite-prime compatibility in full module cosets,
and patch continuity closes the global bound under the main theorem's
hypotheses. Unrestricted C1 remains open.

Selecting a source to meet finitely many tests in full-Ore torsion
quotients needs only finitely many ordered exact localizations whose
higher layers kill lower simple sections; this abstract statement requires
no field, dimension or Noetherianity. Right Noetherian ordinal Krull strata
supply that condition. Direct controlled lifting is also field-free when
the stated higher quotient has finite length. If the selected principal
quotients have finite length, relative compression needs no Noetherianity.
The higher-dimensional descent still requires an infinite central field;
the full theorem retains that hypothesis, and unrestricted ordinal
compression remains open.

The underlying Stafford identity, for prescribed nonzero elements d,a
and an arbitrary element B of a ring R, asks for H,u,v in R with

    1 = d u + (B + H a) d v,     d != 0, a != 0.

The earlier weighted-localization theorem gives one proof for two structural
classes:
simple crossed products D*Z^N over division rings, and simple algebras with
an exhaustive unital nonnegative filtration whose actual symbol domain is
finite over a graded commutative Noetherian central algebra of finite Krull
dimension. An infinite central field is assumed. Commutative symbols are a
special case. Connectedness and finite-dimensional filtration pieces are
unnecessary.

The written arguments have scoped mathematical model review. Human review,
originality, formal correspondence and the full constructive theorem remain
separate obligations. [PLAN.md](PLAN.md) gives exact status, including the
open constructive and intrinsic targets.

- [Execution report: completed derivations, applications and still-open gaps](docs/research-execution-2026-10-31.md)
- [Compact corollaries: two-column presentations, splitting, cancellation and K1](docs/compact-corollaries-2026-10-31.md)
- [Relative Serre splitting and rank-one K0 realization after one Weyl pair](docs/relative-serre-splitting-2026-10-31.md)
- [Relative cancellation and differential equivalence of stable bundles](docs/relative-cancellation-2026-10-31.md)
- [Explicit Bott ideal and finite-order quadratic certificate](docs/explicit-bott-ideal-2026-10-31.md) ([exact checker](research/verify_bott_stabilization.py))
- [Twisted differential operators: affine PBW and simplicity adapter](docs/twisted-differential-corollaries-2026-10-31.md)
- [Differential stabilization and exact sphere-frame certificate](docs/differential-stabilization-2026-10-30.md) (conditional geometric classification; originality not established)
- [Main theorem: generation on a primitive-detecting prime spectrum](docs/stratified-generation.md)
- [Affine projective comparison, singular images and exact marked criteria](docs/affine-projective-comparison.md)
- [Common matrix-local comparison and separate anchor and correction ranks](docs/relative-local-projective-comparison.md)
- [Simultaneous semilocal comparison through one retained correction](docs/semilocal-projective-comparison.md)
- [Relative generation with prescribed affine constraints](docs/relative-affine-generation.md)
- [Global affine projective comparison](docs/global-projective-comparison.md)
- [Prime affine generation and finite-prime fusion](docs/prime-affine-generation.md)
- [Common compression theorem for regular and singular source classes](docs/bounded-torsion-compression.md)
- [Content localization, scalar extension and the strict spectrum bound](docs/tensor-content-generation.md)
- [Filtered scalar extensions, differential operators and symplectic applications](docs/filtered-tensor-applications.md)
- [Singular source tails and strict simple-ring generation](docs/singular-tail-comparison.md)
- [Prime-boundary compression through ordinary unfaithful modules](docs/prime-boundary-compression.md)
- [The boundary of full Ore localization in noncentral rings](docs/noncentral-localization-boundary.md)
- [Relative compression through full Ore denominators](docs/relative-full-ore-2026-10-30.md)
- [Primitive Weyl localization and global generation](docs/primitive-ore-generation.md)
- [Global generation for quantum tori over a Noetherian centre](docs/quantum-centre-generation.md)
- [Direct controlled lifting and its finite-length boundary](docs/controlled-lifting-frontier.md)
- [Earlier filtered theorem and written proof](docs/proof.md)
- [Common S1 localization mechanism](docs/localization-theorem.md)
- [Coordinate producer and division-coefficient Weyl algebras](docs/coordinate-producer.md)
- [Simple crossed products and quantum tori](docs/crossed-products.md)
- [Centrally finite symbol extension](docs/central-finite-symbols.md)
- [Applications and projective transport](docs/applications.md)
- [Effective construction and quantitative limits](docs/effective-construction.md)
- [Constructive Weyl algorithm](docs/effective-weyl-algorithm.md)
- [Weyl normalization and quantitative bounds](docs/effective-weyl-bounds.md)
- [Predecessor-based affine Weyl degree baseline](docs/affine-weyl-baseline.md)
- [Finite-Krull intrinsic candidate](docs/intrinsic-finite-krull.md)
- [Quantum certificates and sharp sparsity](docs/quantum-finite-return.md)
- [Proof dependency graph](docs/proof-graph.yaml)
- [Source ledger](literature/SOURCES.md)
- [Lean counterpart](https://github.com/itpplasma/generalized-stafford-formal)

The programme compares [Stafford38](https://github.com/itpplasma/stafford38-formal),
[Global Stafford](https://github.com/itpplasma/global-stafford) and
[Symplectic Stafford](https://github.com/itpplasma/symplectic-stafford).
Stafford38's stronger prescribed-source result and its nearly finished
manuscript remain independent. A publication manuscript will follow later.

Apache-2.0; see [LICENSE](LICENSE) and [NOTICE](NOTICE).
