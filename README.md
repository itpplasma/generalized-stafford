# Generalized Stafford

Private research dossier on relative Stafford compression and module
generation. Global generation bounds now cover Weyl algebras and scalar
quantum tori over commutative Noetherian coefficient rings of finite Krull
dimension, including nonsimple rings. Primitive denominators separate the
one-generator cost of recovering torsion from the classical geometric cost
of global generation. The notes below state the exact field and parameter
hypotheses.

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
