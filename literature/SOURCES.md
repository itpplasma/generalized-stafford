# Initial sources and reading queue

Acquisition recorded on 21 October 2026. This is a selective entry point into
the ignored local corpus, not a completed literature survey. Paths below are
relative to `literature/pdfs/`. `Imported` means an existing PDF was copied;
its exact edition and mathematical applicability still require inspection.

| Source | Local copy / canonical identifier | Current evidence and next question |
| --- | --- | --- |
| Stafford, *Module structure of Weyl algebras* (1978) | `mailuefterl/nextcloud/stafford1978.pdf`; DOI [10.1112/jlms/s2-18.3.429](https://doi.org/10.1112/jlms/s2-18.3.429) | Imported. Compare exact original conclusions and Conjecture 3.8 with the three predecessor projects. |
| Stafford, *Generating Modules Efficiently: Algebraic K-Theory for Noncommutative Noetherian Rings* / *On the Stable Range of Right Noetherian Rings* (1981) | `mailuefterl/nextcloud/stafford1981-generating-modules.pdf`, `stafford1981-stable-range.pdf` | Imported. Theorem 3.1 of *Generating modules efficiently* and Corollary 3.7 inspected: stable and ordinary generator bounds retain right module Krull dimension and an extra module-dimension term. The exact comparison and 1983 corrigendum scope are recorded below. |
| Coutinho, basic-element methods | `mailuefterl/nextcloud/coutinho1991-basic-element.pdf`, `coutinho1995.pdf`, `coutinho1998.pdf` | Imported. Identify the exact dimension and locality hypotheses in each result. |
| Hillebrand--Schmale, *Towards an effective version of a theorem of Stafford* (2001) | `mailuefterl/nextcloud/hillebrand2001.pdf`; DOI [10.1006/jsco.2001.0491](https://doi.org/10.1006/jsco.2001.0491) | Imported; title page and DOI inspected. Audit the algorithm and its source restrictions before claiming an improvement. |
| Leykin, *Algorithmic proofs of two theorems of Stafford* | `mailuefterl/open-web/leykin-2004-algorithmic-proofs-stafford.pdf`; [arXiv:math/0204303](https://arxiv.org/abs/math/0204303) | Imported. Compare the PDF version with the published algorithm and identify required primitives. |
| Quadrat--Robertz, constructive module structure | `mailuefterl/prior-search/RR-8225.pdf`, `mailuefterl/nextcloud/quadrat2014.pdf`; [author's source page](https://who.rocq.inria.fr/Alban.Quadrat/OreModules/acta14.html) | Imported. Compare report and journal versions; audit very-simple-domain hypotheses and exact reconstruction. |
| Quadrat--Robertz, computation of free-module bases (2007) | `mailuefterl/open-web/quadrat-robertz-2007-bases-free-modules.pdf`; DOI [10.1016/j.jsc.2007.06.005](https://doi.org/10.1016/j.jsc.2007.06.005) | Imported. Identify what structural splitting and basis computation already provide beyond generator counting. |
| Quadrat--Robertz, worked generator reduction | `mailuefterl/prior-search/Example4.pdf`; [author's worksheet](https://who.rocq.inria.fr/Alban.Quadrat/OreModules/Stafford/Example4.pdf) | Imported. The public worksheet reports difficult elimination and input-sensitive computation times; compare total presentation cost. |
| Aschenbrenner--Leykin, *Degree bounds for Groebner bases in algebras of solvable type* | `open-web/aschenbrenner-leykin-0710.4945v5.pdf`; [arXiv:0710.4945v5](https://arxiv.org/abs/0710.4945v5) | Corollary 0.3 and Proposition 5.11 inspected in the primary text. They bound coefficients of a solvable left ideal-membership equation by deg(f) + D(N,d). Right Weyl certificates follow via the opposite algebra. This is a conditional quantitative baseline, not a proof of our membership claim. |
| Caro--Levcovitz, *On a theorem of Stafford* | `mailuefterl/open-web/caro-levcovitz-2010-on-a-theorem-of-stafford.pdf`; [arXiv:1005.4427](https://arxiv.org/abs/1005.4427) | Imported. Check coefficient fields and compare the general two-generator question with our stronger domain identity. |
| Bellamy, *Module structure of Weyl algebras* | `mailuefterl/open-web/bellamy-2026-module-structure-weyl-algebras.pdf`; [arXiv:2510.19344](https://arxiv.org/abs/2510.19344) | Imported. Verify the exact local version; use its references to orient the survey, and check primary sources for load-bearing claims. |
| Gupta, *Representations of the n-dimensional quantum torus* | `open-web/gupta-1505.00363.pdf`; [arXiv:1505.00363v1](https://arxiv.org/abs/1505.00363v1) | Acquired; title and version checked. Check finite-length versus all-torsion scope and subgroup-localization inputs. |

## Version-level theorem comparison

For each result we use, add a short comparison containing: exact source version
and theorem/page, ring and field hypotheses, multiplication side, quantifiers,
conclusion, effective inputs, bounds, and the precise implication to our claim.
Record residual obligations explicitly. A downloaded PDF or a citation in a
survey does not discharge them.

## Exact comparisons inspected on 21 October 2026

- **Finite-length and dimension-one predecessors.** Stafford's 1982 chapter,
  *Generating modules efficiently over noncommutative rings*, Proposition 1.3,
  already gives prescribed-tail finite-length generation over simple
  Noetherian non-Artinian rings. Proposition 2.4 and Theorem 2.6 use critical
  modules and Krull dimension for general generation bounds. These bounds do
  not by themselves give cyclicity of every finitely generated torsion module
  in arbitrary dimension. The field-free finite-top proof in this dossier
  minimizes the finite-length mechanism; its priority is not established.
- **Constructive comparison.** The locally inspected Leykin text is
  arXiv:math/0204303v2 (12 May 2002), with a later generated cover. Its finite-
  length and Weyl algorithms and expression-swell examples are genuine prior
  constructive work. Hillebrand–Schmale concerns rational-function coefficient
  differential operators; do not silently extend its algorithm to polynomial
  coefficients. Quadrat–Robertz Definition 3/Eq. (7) and Corollary 1/Eq. (11)
  provide controlled reductions and a two-source quadratic certificate, which
  does not prescribe the first left coefficient to be 1. Its abstract's
  two-generator torsion conclusion is not cyclicity. Details and exact bounds
  are in [the effective note](../docs/effective-construction.md).
- **Gupta version discrepancy.** arXiv:1505.00363v1 introduction lists a fourth
  cyclicity clause for Theorem 4.1; the body's theorem states and proves only
  dimension, torsion-freeness and finite length. It supplies no full S1 claim
  for arbitrary divisors. Section 3, PDF p.5, explicitly discusses coordinate
  subgroups for each fixed lattice basis. The new finite-chart argument is
  being reconstructed independently rather than relying on the unproved
  fourth clause.
- **Differential operators.** Bavula arXiv:math/0504475v2, Theorems 3.4 and 3.7
  and Section 4 supply structural normal forms, simplicity and the essentially
  finite-type extension. His standing nonmaximal-prime convention does not
  cover the finite-type zero-dimensional field case; that case is proved
  separately. Essentially finite-type fields such as k(x) are different.
- **Lie–Rinehart PBW.** Rinehart, *Differential forms on general commutative
  algebras*, Theorem 3.1, DOI
  [10.1090/S0002-9947-1963-0154906-3](https://doi.org/10.1090/S0002-9947-1963-0154906-3),
  states PBW for a projective Lie–Rinehart module. An extracted reproduction
  of the original theorem text was inspected; the publisher PDF was refused.
  Muller arXiv:0908.3662, Section 2, was checked in its stated smooth locally
  free setting. The broad application is explicitly conditional on projective
  PBW; archival verification remains separate from its self-contained
  simplicity argument.

- **Entire crossed-product class already has controlled two-generation.**
  Jaikin-Zapirain, *Modules over Crossed Products*, J. Algebra 215 (1999),
  114–134, DOI [10.1006/jabr.1998.7733](https://doi.org/10.1006/jabr.1998.7733).
  The inspected [author DVI](https://matematicas.uam.es/~andrei.jaikin/preprints/crprod.dvi)
  bears 19 March 2000; numbering has not been checked against the publisher
  typesetting. Theorem 2.1 treats simple domain crossed products T*G with G
  supersolvable and T either a division ring or an appropriate dimension-one
  simple Ore ring. It gives prescribed corrections to both retained ideal
  generators. Corollary 2.19 includes stable two-generation of finitely
  generated torsion modules. Thus it includes every simple D*Z^N in our
  crossed-product theorem and has broader group scope. Proposition 2.2 already
  chooses original-ring affine corrections for localized targets. Our
  fixed-first-divisor identity and cyclicity of all finitely generated torsion
  modules are stronger displayed outputs; their novelty is not established.
  Proposition 2.2 already implies the exact affine identity for simple
  Krull-dimension-one domains (apply it to the opposite ring for right
  ideals). The unresolved comparison therefore concerns nonhereditary
  higher-dimensional cases, not that classical specialization.
- **Special quantum cyclicity is prior.** Gupta,
  [*Modules over quantum Laurent polynomials*, arXiv:1105.0596v2](https://arxiv.org/abs/1105.0596v2),
  Proposition 4.4, proves finite length and cyclicity for strongly holonomic
  modules. Generic hereditary quantum tori also lie within classical
  finite-length cyclic compression. These do not by their stated hypotheses
  cover all torsion modules. The full Brookes–Groves I/II texts and the
  published Jaikin comparison remain outstanding source checks.
- **Stafford 1976 and 1977 acquired 21 October 2026** (local, ignored):
  `literature/pdfs/nextcloud/stafford1976.pdf`, *Completely faithful modules
  and ideals of simple Noetherian rings*, BLMS 8 (1976) 168–173, DOI
  10.1112/blms/8.2.168 (6 pp.); `literature/pdfs/nextcloud/stafford1977.pdf`,
  *Stable structure of noncommutative Noetherian rings*, J. Algebra 47
  (1977) 244–267, DOI 10.1016/0021-8693(77)90224-1. Full comparison in
  `.lake/research/active/wave3-stafford7677.md`. S76 Thm 1.3 (completely
  faithful Noetherian modules of Kdim n < Kdim R need n+1 generators),
  Cor 1.5 (right ideals: n+1 with any essential prescribed generator).
  S77 Prop 2.1 element-wise dimension reduction; Thm 2.2 shortening for
  modules of Kdim n-1 (gives S1 when R/dR has finite length); Thms 2.4–2.6
  ideal and unimodular shortening, sr<=Kdim+1 under ideal invariance;
  Thm 4.1 prescribed-tail affine unimodularity; Thms 4.3, 4.5 splitting and
  cancellation; Thm 6.5, Cor 6.6 five generators in A_n(D). Neither paper
  states S1 in Kdim >=2.
- **Robson 1976, full text inspected 21 October 2026** (local
  `literature/pdfs/nextcloud/robson1976.pdf`, ignored). Theorem 4.3 (p.166):
  simple Noetherian R of finite Kdim n; Noetherian modules of Kdim m<n have
  m+1 generators; right ideals n+1 (credited to Stafford [13] = BLMS 8
  (1976) 168–173). Theorem 4.4: finite-length modules cyclic iff no Artinian
  factor ring. Theorem 5.4: Noetherian Asano rings, n+1 generators. The
  ideal proof keeps an essential prescribed first generator, giving
  prescribed-first two-generation for domains of Kdim 1. No S1 statement.
  Quotient kernels C_alpha, finite top length and cyclic-top lifting must be
  credited to Robson and Gordon–Robson. The exact constrained affine
  comparison is recorded below; these inspected statements alone do not
  establish priority for our fixed-anchor conclusion.
  Report: `.lake/research/active/wave3-robson-full.md`.
- **Categorical dimension descent is prior.** J. C. Robson,
  *Cyclic and faithful objects in quotient categories with applications to
  Noetherian simple or Asano rings*, LNM 545 (1976), 151–172, DOI
  [10.1007/BFb0080310](https://doi.org/10.1007/BFb0080310).
  The complete supplied chapter has been inspected, superseding the earlier
  two-page-preview boundary. It uses lower-dimensional quotients and cyclic
  objects to obtain dimension-dependent generator bounds. The exact
  ordinary-annihilator distinction and affine comparison are recorded below.
  Publisher metadata misidentifies the author as R. C. Robson; the paper
  heading reads J. C. Robson. Originality remains unresolved.
- **Further ordinary-generator comparison.** R. M. Salem,
  [*Skew Polynomial Rings Satisfying R-Bnd Property*](https://www.emis.de/ft/52793),
  Portugaliae Mathematica 51 (1994), 63–69, defines ordinary torsion-generator
  bounds on p.63. Preliminary results on p.64 and Proposition 3 on pp.66–67
  retain dimension-dependent bounds for simple right Noetherian rings and
  their Ore extensions; they do not state torsion cyclicity. Bellamy,
  [arXiv:2510.19344v1, Section 2](https://arxiv.org/html/2510.19344v1#S2),
  explicitly reproduces Stafford's 1976–77 dimension-dependent reductions.
  This verifies that later author's account, not acquisition of the original
  1976–77 texts. Neither comparison settles the candidate's priority.
- **Weyl quantitative inputs.** Aschenbrenner–Leykin v5 Corollary 0.3 and
  Proposition 5.13 bound every component of homogeneous syzygy generators by
  3D(N,d). Together with this programme's unpublished Stafford38 fixed-source
  theorem, two such Ore matches give the explicit
  [affine degree baseline](../docs/affine-weyl-baseline.md). This is not a
  separately verified published solution of the affine identity.
  Dalbec–Sturmfels, [*Introduction to Chow Forms*](https://math.berkeley.edu/~bernd/chowforms.pdf),
  Theorem 1.1 on p.38 and Corollary 2.1 on p.42, provide incidence and degree
  properties used in [bounded normalization](../docs/effective-weyl-bounds.md).
  These pages were inspected in the author-hosted scanned text. Applying the
  Chow form to hyperplane rows gives degree deg(Y) in each row. The
  characteristic-zero field extension and symplectic restriction are proved
  in our argument rather than assumed from that source.

These comparisons establish premises and limits. They do not establish
originality of the central-finite, quantum or unified localization results.

## Ordinal boundary

Yekutieli–Zhang, *Dualizing Complexes and Tilting Complexes over Simple Rings*,
[Example 6.1, printed p.8](https://arxiv.org/pdf/math/0110008), explicitly
describes Goodearl–Warfield's simple Noetherian domain of infinite Krull
dimension over an infinite extension of Q. The example rules out deriving
finite integer dimension from the intrinsic candidate's other hypotheses.
The cited original Goodearl–Warfield construction (1989, Section 4.6) and
Shamsuddin (1977) have not been reconstructed here. This is no counterexample
to S1. The ordinal extension still lacks a descending invariant for its
second recursive divisor.

## Constructive comparison: inspected scope

Leykin's [arXiv:math/0204303v2](https://arxiv.org/abs/math/0204303v2)
(2002, 13 PDF pages) is the inspected version of the work published in
JSC 38 (2004), 1535–1550. Theorem 3/Lemma 4/Remark 5, pp.4–5, give a
constructive finite-length cyclic-vector procedure avoiding irreducible
submodule computation. Theorem 6, pp.6–11, proves controlled polynomial-Weyl
two-generation; Gröbner syzygies, Ore matching, elimination and length descent
are already explicit primitives. These statements do not give S1's fixed
first coefficient and repeated divisor. The support-adapted finite-rank grids
and affine same-divisor output in the dossier require this exact comparison,
not a general claim that Stafford generation has only now become constructive.
The full 2004 journal PDF has not been compared line by line.

Hillebrand–Schmale, published pp.707–715, supplies rational-coefficient
source enumeration and coordinate descent; its inner enumeration has no
supplied source-degree bound. Quadrat–Robertz's inspected 2014 published-format
PDF, Lemma 4/Corollary 1 and Algorithms 1, 3 and 6, already supplies controlled
reduction, explicit presentation isomorphisms and cancellation maps. Its two
variable left coefficients do not fix the first coefficient at 1 in S1.
These are prior constructive achievements, with implementation and measured
presentation cost still separate from the dossier's written algorithms.

## Two-sided dimension: existing bounded branch

Goodearl, [*Patch-continuity of normalized ranks of modules over one-sided
Noetherian rings*](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf),
Section 3(a), pp.92–93, states Warfield's local-ceiling-plus-J-dimension
module-generator bound for right fully bounded right Noetherian rings.
Section 3(b)'s alternative hypotheses must also be retained. Warfield's
[*Cancellation of modules and groups and stable range of endomorphism
rings*](https://msp.org/pjm/1980/91-2/pjm-v91-n2-p20-s.pdf), p.472 and
Theorem 3.10, gives a distinct stable-range theorem. These inspected primary
sources establish that two-sided spectral overhead is already classical
on that branch. The [precise comparison](../docs/two-sided-dimension-frontier.md)
separates it from the still-open simple non-Artinian torsion-absorption step.
Warfield's 1980 *The number of generators of a module over a fully bounded
ring* was subsequently supplied and inspected as recorded below; that
reading supersedes its earlier acquisition boundary and is distinct from
the cited cancellation paper.

## Global-centre generation: exact inputs inspected 30 October 2026

- **Polycentral localization.** Ardakov--Brown, *Primeness, semiprimeness
  and localisation in Iwasawa algebras*,
  [arXiv:math/0412401v1](https://arxiv.org/pdf/math/0412401v1), Section 3.6,
  Proposition, pp.11--12, lifts classical right localizability across a
  polycentral ideal I contained in a semiprime ideal P. For the Weyl
  adapter over C_m take I=P=mA_n(C_m); the quotient is a Noetherian Weyl
  domain, whose regular set is Ore by Goldie. The zero localized ideal's
  Artin--Rees property is trivial. The authors credit the I=P case to
  McConnell and cite Smith's Theorem 2.2. This is the classical input to
  the primitive-denominator proof, independent of relative compression.
- **Generation after primitive localization.** Goodearl's primary paper
  linked above, Section 3(a)--(b), pp.92--93, explicitly gives both Warfield
  estimates for right Noetherian rings whose right primitive factors are
  Artinian and whose J-Spec satisfies generic regularity. The primewise
  estimate uses Goldie generator count plus quotient J-dimension, with
  contribution zero when the local count is zero; the uniform estimate
  uses the largest primitive count plus J-dimension. Section 2, pp.90--91,
  supplies generic regularity for a set of completely prime ideals.
  The primitive Weyl localization has division-ring primitive factors and
  completely prime J-primes, so these exact hypotheses, rather than fully
  boundedness, are verified in
  [the global-centre proof](../docs/primitive-ore-generation.md#5-global-generation).
- **Original Warfield checked.** R. B. Warfield Jr., *The number of
  generators of a module over a fully bounded ring*, J. Algebra 66 (1980),
  425--447, DOI
  [10.1016/0021-8693(80)90096-4](https://doi.org/10.1016/0021-8693(80)90096-4).
  User-supplied publisher PDF acquired from Nextcloud;
  `literature/pdfs/nextcloud/warfield1980-generators.pdf` and searchable
  text are local and ignored. Its standing condition (*) on p.428 includes
  right J-fully-boundedness, and Theorem 5, p.439, also assumes left Goldie
  prime factors. These stronger assumptions are not silently dropped:
  Goodearl's explicit extension is the applicability source for our
  localized ring. Acquisition and these theorem checks imply neither
  novelty nor formal verification of the resulting composition.
- **Swan's alternative has a real boundary.** Swan, *The number of
  generators of a module*, Math. Z. 102 (1967), 318--322, DOI
  [10.1007/BF01110912](https://doi.org/10.1007/BF01110912), original pages
  visually inspected. Theorem 1 permits replacing module-finiteness over
  C by semilocality of the central localizations A_p and containment
  pA_p in their Jacobson radicals for p in J-Spec(C). Weyl algebras and
  their primitive localization cannot simply be assumed to satisfy that
  condition. The global proof instead uses Goodearl's verified hypotheses.


## Quantum-torus transport: additional input inspected 30 October 2026

Goodearl--Lenagan, [*Krull dimension of skew-Laurent extensions*, Pacific
J. Math. 114 (1984)](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf),
pp.109--110 (Introduction and opening of Part A) and preliminaries on p.112, supplies the
needed dimension step. If A is right Noetherian of finite integer right
Krull dimension n, then A[theta^(+-1);alpha], for an automorphism alpha,
has right Krull dimension n or n+1. Iterating this statement for the
scalar quantum torus over a commutative Noetherian coefficient algebra C of finite Krull dimension
gives Kdim(C^sigma[Z^d])<=dim C+d. This verifies finite dimension of the
principal denominator quotients required by relative compression.

The [quantum-centre proof](../docs/quantum-centre-generation.md) supplies
coefficient extraction, simple domain fibres, support separation and the
global primitive denominator set directly. It uses Ardakov--Brown's
polycentral localization and the precise Warfield--Goodearl generator
estimate recorded above. Gupta's special finite-length/cyclicity classes
are not an imported all-module cyclicity theorem for this argument.
The scalar cocycle is fixed over the base field and its commutator
bicharacter has zero radical; parameter specializations into roots of
unity and degenerate fibres are outside the claim. These source checks
and the independent adapter audit imply no historical originality or
formal verification claim.

## Tensor-content and singular-tail inputs inspected 30 October 2026

- **Density extracts content.** Putman,
  [*The Jacobson density theorem*, Theorem A](https://academicweb.nd.edu/~andyp/notes/JacobsonDensity.pdf),
  supplies interpolation on finitely many vectors independent over the
  endomorphism division ring. For A acting on itself as an A-bimodule,
  that endomorphism ring is Z(A)=k, so finite elementary operators
  x |-> sum_j u_j x v_j extract the coefficients of a tensor in A tensor C.
  This is a classical density input, also traced to
  [Jacobson's original paper](https://doi.org/10.1090/S0002-9947-1945-0011680-8),
  not a new coefficient-extraction theorem. The polynomial support
  separation and the exact tensor-localization consumers are proved in
  [the tensor-content note](../docs/tensor-content-generation.md).
- **Finite-length singular tails are prior.** Stafford,
  [*Generating modules efficiently over noncommutative rings*, Proposition
  1.3, printed p.74 (1982)](https://doi.org/10.1007/BFb0092926),
  gives prescribed nonzero-tail generation for finite-length modules over
  simple Noetherian non-Artinian rings. The
  [singular-tail note](../docs/singular-tail-comparison.md) retains this
  predecessor explicitly. Its extension to the stated finite
  regular-principal-quotient hypotheses and strict fractional-rank
  comparison requires its written separator, colon and reconstruction
  arguments; it is not imported from the finite-length proposition.
- **Non-Morita test source acquired.** M. Lorenz,
  [*K_0 of skew group rings and simple Noetherian rings without
  idempotents*, J. London Math. Soc. (2) 32 (1985), 41--50](https://doi.org/10.1112/jlms/s2-32.1.41).
  The supplied publisher PDF is local and ignored at
  `literature/pdfs/nextcloud/lorenz1985-skew-group-k0.pdf`; its title page
  and abstract identify characteristic-p simple Noetherian examples not
  Morita equivalent to domains. The characteristic-two quantum-torus
  example is checked below against the comparison theorem's hypotheses;
  no assertion about every example in the paper follows from acquisition.

## Prime-boundary and noncentral localization comparisons inspected 30 October 2026

- **Robson's quotient annihilator is different.** In the complete supplied
  chapter [Robson, LNM 545 (1976), pp.151--172](https://doi.org/10.1007/BFb0080310),
  Definition 2.1, p.158, defines ann(FX) as the **sum** of the ordinary
  annihilators Ann_R(Y) over representatives Y with FY isomorphic to FX;
  F is the quotient functor. It need not equal Ann_R(X). Faithfulness
  means ann(FX)=R_C, the largest kernel submodule of R (p.159), rather
  than universally ann(FX)=0. Lemmas 2.5--2.6 require ideal invariance;
  Example 2.7, pp.160--161, prevents dropping that hypothesis.
- **Finite-top cyclicity is classical; the constrained endpoint needs its
  own argument.** For the joined kernels in
  [prime-boundary compression](../docs/prime-boundary-compression.md),
  regard the kernels as localizing subcategories of all right R-modules.
  Their section representatives have faithful nonzero submodules and R_C=0.
  Robson Lemma 2.2(ii), p.158, therefore gives quotient faithfulness.
  When a torsion object survives, the quotient image of R cannot have
  finite length, since multiplication by each regular denominator gives
  an isomorphic subobject and would otherwise kill every cyclic torsion
  quotient. Proposition 4.2, pp.165--166, and Proposition 1.5, p.154,
  then give finite-length torsion cyclicity in this quotient. This is a
  classical consequence of the proved joined-category properties.
  Definitions 1.2 and 1.4, pp.153--154, provide a cyclic representative
  modulo the kernel; they do not specify an affine source or simultaneous
  retained tests. Theorem 4.3, p.166, adds generators to remove successive
  lower-dimensional remainders, giving m+1 for module dimension m below
  the ring dimension and n+1 for ideals of simple rings of dimension n.
  Theorem 5.4, p.171, retains n+1 under Noetherian Asano hypotheses.
  These statements do not by themselves supply a quotient
  R/[dR+(B+Ha)dR] with nonzero ordinary annihilator for specified regular
  d,a and arbitrary B by choosing H. No complete classical
  derivation of that constrained conclusion has been obtained here;
  this does not establish originality or exclude such a derivation.
- **Generic regularity has a quantified obstruction.**
  [Goodearl, Section 2, p.89](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf#page=8),
  defines it for a subset X of the two-sided prime spectrum: for every
  prime Q, whether or not Q belongs to X, and every element x regular
  modulo Q, there must be an ideal I strictly containing Q such that
  x is regular modulo every P in X with Q contained in P and I not
  contained in P. In the
  [enveloping-algebra boundary](../docs/noncentral-localization-boundary.md),
  take X to be the localized J-spectrum, Q=0 and x=h. The singular
  even-highest-weight matrix factors survive all full right Ore
  localizations and their kernels have zero intersection, contradicting
  the required I. This excludes that route to Goodearl's generation
  hypotheses; it refutes neither C1 nor patch continuity of normalized
  ranks in Theorem 1.4, p.88. No novelty, human-review or formal gate is
  closed by these comparisons.

## Stratified generation: classical inputs inspected 30 October 2026

[Goodearl, *Patch-continuity of normalized ranks of modules over one-sided
Noetherian rings*](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf)
supplies the spectral ingredients in
[stratified generation](../docs/stratified-generation.md). The patch
topology and compactness are described on pp.84--85; Theorem 1.4, p.88,
gives continuity of normalized ranks for finitely generated modules over
right Noetherian rings. These ranks need not be locally constant on an
arbitrary prime spectrum. For the strict count, their continuity and the
positive margin between rank and the next strictly larger integer suffice.

Goodearl's fully bounded generic-regularity assertion on p.90 and
Theorem 2.3, p.91, give local constancy on the prime spectrum of a right
fully bounded Noetherian (FBN) ring. The FBN ceiling branch applies these results
to the factor R/P itself, whose further prime factors remain fully
bounded. It does not infer generic regularity of the ambient spectrum,
or infer fully boundedness from equality of module and classical
dimensions. Section 3(a), pp.92--93, describes Warfield's classical
finite-cover generator argument; neither that mechanism nor its
two-sided-spectrum organization is claimed as new.

The written theorem combines these imported inputs with
[ordinary-annihilator prime affine generation and full-coset finite
fusion](../docs/prime-affine-generation.md). Its local count uses the
ceiling at fully bounded factors or when finite module dimension equals
remaining selected-spectrum chain height. The equality branch uses a
separate finite top-rank support argument, not unrestricted ceiling
continuity. Elsewhere it uses the strict normalized count.
[Bounded Ore-torsion compression](../docs/bounded-torsion-compression.md)
retains the Robson--Gordon dimension quotients and the preceding germ,
pencil and colon arguments; its finite extremal formulation still uses
a second uniform optimization. These compositions and their scoped model
audits establish no historical originality, human-review approval, formal
verification or correspondence with Stafford38's prescribed-power result.

## Exact dimension and stable-generation comparison inspected 30 October 2026

Stafford, *Generating modules efficiently* (1981), Theorem 3.1,
pp.320,325--327, bounds stable generation using J-prime local counts
plus right module Krull dimension and an additional module-dimension
term; Corollary 3.7, p.327, gives the ordinary-generator consequence.
The 1983 corrigendum, pp.294--296, repairs Proposition 4.2 and Theorem 4.5;
it does not replace Theorem 3.1 by a classical-dimension theorem.
[Stafford (1982), Theorem 1.6, p.76](https://doi.org/10.1007/BFb0092926),
states the useful all-prime stable-generator form with local cost
ceil(rho_P)+Kdim(R/P), where rho_P is normalized Goldie rank at the
prime P, including the dimension term at rank zero.
Theorem 2.6, pp.83--84, proves a version under weak ideal invariance;
that extra hypothesis is not attached to Theorem 1.6's general attribution.

When R has finite integer right module dimension, put m_P=Kdim(R/P)
and d_P=cldim(R/P). For the numerical-equality-or-strict count, the old
local cost minus the new one is zero if m_P=d_P. If m_P>d_P, it is
m_P-d_P-1 at integral normalized rank and m_P-d_P at nonintegral rank.
The FBN ceiling can improve this further. These comparisons do not
authorize replacing module dimension by classical dimension in Stafford's
theorem, or passing from an ordinary-generator bound to stable generation.
Restriction to faithful fibres and the right Jacobson patch closure
requires the new theorem's own quotient-stability and terminal arguments.
Warfield's *The number of generators of a module over a fully bounded
ring*, Theorem C and Theorem 2, pp.427,435, already supplies ceiling
counts with J-dimension on its fully bounded branch; its standing
condition (*) on p.428 retains right J-full boundedness, Artinian
primitive factors and right Goldie J-prime factors. No unrestricted
application of that theorem is made here.

The stronger affine input has a separate stable-generation consequence.
[Stafford (1978), p.435 and Conjecture 3.8, p.438](https://doi.org/10.1112/jlms/s2-18.3.429),
defines stable cyclicity through deletion from every generating tuple
with at least two entries.
For torsion elements c,u in a simple ring under the affine theorem's
field and principal-quotient hypotheses, the audited pair relation
cR+uR=(c+uHe)R, for every prescribed nonzero e and a suitable H, gives
exactly that deletion. Applied to two copies of R/dR it yields
R=dR+HdR for nonzero d in a Weyl algebra, the original conjecture's
affine form. This follows
from the pair relation, not merely from the numerical generator bound.
[Bellamy, arXiv:2510.19344v2, Section 3, p.6](https://arxiv.org/abs/2510.19344v2),
records ordinary torsion cyclicity as open to his knowledge and distinguishes
it from the original stronger form. This source comparison supplies no
bound on H, no selection rule for a prescribed power, and no identification
with Stafford38's separate quantified result. Historical novelty, human
review and formal verification remain unresolved.

## Affine projective comparison inspected 30 October 2026

[Affine projective comparison](../docs/affine-projective-comparison.md)
uses the prescribed-offset torsion statement C=(b+ye)R for every finitely
generated Goldie-torsion C and nonzero, possibly singular e. The prime
affine theorem supplies exactly this statement on simple rings: its
ordinary-unfaithful residual must vanish. Integral uniform-column
reconstruction then uses bilateral Goldie localization to clear the
dual maps on the left. This does not follow from a generator-count bound
alone, nor require Morita equivalence to a domain. The earlier scalar-S1
domain theorem retains its independent hypotheses. Uniform columns,
projective lifting and finite-length prescribed-tail arguments remain
classical methods; their assembly with the new torsion input does not
establish historical priority.

Lorenz's supplied paper, Example 1.8, p.46, Theorem 2.4, pp.47--48, and
Example 2.5, p.48, give the characteristic-two two-generator quantum-torus
crossed product, simplicity, Noetherianity, Goldie rank two and even
projective Goldie lengths. The theorem's trace hypothesis is explicitly
checked in Example 2.5. The base field F_2(lambda), with transcendental
lambda, is infinite. For d=1+g the exact sequence
0 -> dS -> S -> dS -> 0 gives quotient length one for dS; the even-length
result excludes projectivity. Hence two ordinary terms are impossible.
The comparison note gives a three-term certificate with the right
multiplication order intact.

[Gupta, arXiv:1409.6434v2, introduction and Theorem 5.1](https://arxiv.org/abs/1409.6434v2),
records the Brookes commuting-subgroup criterion for the quantum torus's
module Krull dimension. For xy=lambda yx with lambda of infinite order,
commuting exponent subgroups have maximal rank one, so Kdim A=1.
The original Brookes paper was not re-inspected. Since S is free of rank
two as a right A-module, restriction gives Kdim(S_S)<=1. Thus this named
example meets the comparison theorem's finite principal-quotient
hypotheses, and every prescribed regular affine tail and offsets have
anchored width exactly three. This is a source-checked example under the
stated theorem, not a claim about every Lorenz construction. Human review,
formal verification and novelty remain unresolved.

## Common source classes and matrix-local comparison inspected 30 October 2026

[Source-class compression](../docs/bounded-torsion-compression.md) needs
two explicit product conditions: R(as)R meets the denominator set S,
and some separator r returns asra to the source class. They recover
regular Ore sources and nonzero sources in prime rings in one proof.
The separator itself need not be regular: primality supplies a suitable
r in the prime case, and the intermediate multiplier is never inverted.
The regular-separator lemma retained in the singular-tail note is valid
but stronger than the compression proof requires. The new formulation
retains the same dimension quotients, finite scalar pencils, module-level
colon comparison and second uniform optimization; it does not supply
independent controlled lifting or an arbitrary-ordinal theorem.

[Matrix-local comparison](../docs/relative-local-projective-comparison.md)
uses the same integral reconstruction over an Ore localization
T=M_s(L) with L local. The image of R in T/Jac(T) is first shown to
have that simple Artinian ring as its classical quotient. Goodearl,
*Ring Theory: Nonsingular Rings and Modules* (1976), Corollary 3.36,
printed p.100, and its converse proof were inspected for the equivalence
with a prime Goldie order; Theorem 3.34 supplies the regular-element
criterion for essential right ideals. The equivalent classical-quotient
statement is also explicitly attributed before Theorem 4.10 in
[*Indecomposable decomposition and couniserial dimension*](https://doi.org/10.1007/s13373-014-0062-6).
This imported structure theorem is not inferred merely from an embedding
into a simple Artinian ring.

Supported primitive projective columns and separated integral duals give
exact annihilator relations before and after residue reduction. These
relations control one unit of residue capacity per column; finite
Nakayama is used only over T. The prescribed-offset torsion hypothesis
is needed only for integral elements c f s with c,s in S and f a fixed
primitive matrix idempotent of T. For scalar-local T this is exactly S;
for a simple Goldie quotient the earlier singular-tail torsion input
supplies it. Thus the two comparison arguments are specializations of
one consumer, rather than consequences of numerical rank bounds alone.
When the localization radical is nonzero, the residue functor need not
be exact and the Goldie marked-image equality criteria do not transfer.
The note gives an exact dual-number counterexample. Historical priority,
human review and formal verification remain separate.

## Simultaneous semilocal marked comparison inspected 30 October 2026

[Semilocal projective comparison](../docs/semilocal-projective-comparison.md)
uses one reserved projective column and its exact dual kernel. The residue
may be a finite product of simple Artinian rings. An actual idempotent f
in the localization must be nonzero in every residue component, but need
not be primitive. Its component composition lengths c_i are the costs
of reserving this column. Provided the adjustable image lengths t_i are
at least c_i, the number of affine blocks is the maximum of
ceil((n_i-r_i+c_i)/t_i), where n_i and r_i are the component lengths
of the projective module and the anchor image. Primitive columns have
c_i=1 and recover the earlier bound. A projective lift of a residue
retraction gives the dual before clearing a left denominator; its
normalization takes place in a full corner whose residue factors may
be matrix rings.
The resulting projection establishes the required kernel image after
residue reduction; exactness of the residue tensor functor is not assumed.
A maximum of finitely many residue ranks and central scalar pencils then
select the integral endomorphisms simultaneously. The final torsion
correction preserves the previously generated integral submodule exactly.
The resulting integral pairing may be singular and is never inverted.
For matrix residue components, the image of R is a prime Goldie order
in the component by the classical-quotient converse of Goldie's theorem
(Goodearl 1976, Corollary 3.36, printed p.100). Every nonzero submodule
of a module over that quotient is faithful over the order: a nonzero
annihilator ideal would contain a regular element. This supplies an
integral frame perturbation even for a singular matrix coordinate.
Morita corner functors then give the division-ring pencil argument.
The proof does not claim that successful full corrections form an open
parameter set, nor that arbitrary residue idempotents lift. Projective lifting,
Nakayama and finite-dimensional central-pencil arguments remain classical
inputs. Priority for this composition and its precise affine conclusion
has not been established.

The Weyl application uses the same full primitive denominator set as
the earlier semilocal generator theorem. For finitely many maximal
coefficient ideals m_i, the ideal (intersection_i m_i)R is polycentral
and semiprime, and the quotient is a product of Weyl domains. The
polycentral semiprime localization result in
[Ardakov--Brown, Section 3.6, pp.11--12](https://arxiv.org/abs/math/0412401v1),
supplies right Ore localization; the Weyl anti-isomorphism supplies left
Ore. Coefficient extraction proves fullness and separated radical layers
prove regularity. The finitely many Noetherian maximal ideals have finite
heights, so the coefficient ring has finite Krull dimension; the filtered
bound supplies principal-quotient finiteness. These checks allow singular
and nonreduced coefficient rings. For matrix rings use scalar primitive
denominators and the common matrix idempotent E_11. Aggregate coefficient
extraction proves fullness outside all residue-kernel primes. Finite
central pencils verify source-class closure for that complement, and
prescribed-coset compression supplies the required singular torsion tails.

The consumer retains the infinite central field for simultaneous
rank selection. The earlier single-local abstract consumer did not need
that field once its torsion hypothesis was supplied. The maximum of the
local profile bounds is an existence bound; optimality for every profile
and unrestricted noncentral matrix comparison are not asserted. Human
review and formal verification remain separate.

The choice f=1 always exists, at costs equal to the residue matrix sizes,
and then only the ordinary prescribed regular-tail torsion property is
needed. A smaller common primitive choice is not automatic. The explicit
finite order of two-by-two matrices over the two-point localization of
Q[z], with off-diagonal entries divisible by z, has radical
z(z-1)M_2(B) and residue Q times Q times M_2(Q), where B is that
localization. Primitiveness in the two scalar factors forces an actual
idempotent to be 1, which is not primitive in the matrix factor.
This exact calculation obstructs that choice of column, not the
comparison identity. When the original ring is already semilocal,
residue endomorphism lifting, Nakayama and projectivity give the stronger
maximum ceil((n_i-r_i)/t_i) affine blocks for positive t_i, with no field,
common idempotent or torsion hypothesis. Proper Ore subrings still
require integral torsion absorption. No historical priority is claimed
for the weighted composition or its explicit boundary.

## Primitive matrix pivots and global Weyl generation inspected 30 October 2026

[Primitive Weyl localization](../docs/primitive-ore-generation.md#21-primitive-matrix-pivots)
now admits an explicit free pivot in any matrix image nonzero at every
closed division fiber. Two support shifts retain all PBW coefficients;
the pairing row has first entry 1, giving a free complement directly.
A right-exact presentation then removes excess generators without a
Warfield dimension estimate. Relative full-Ore compression gives maximum
closed-fiber Goldie rank plus one over Noetherian coefficient Q-algebras
of finite Krull dimension, including nonlocal coefficients. The localization
generator equality itself needs no finite central dimension. No
commutative local-global theorem is applied to a noncommutative ring.

The commutative support-separation ancestor is explicit in
Gabber--Liu--Lorenzini, *Hypersurfaces in projective schemes and a moving
lemma*, Duke Math. J. 164 (2015), Example 8.14, printed p.1263,
DOI [10.1215/00127094-2877293](https://doi.org/10.1215/00127094-2877293).
The [author PDF](https://www.math.u-bordeaux.fr/~qliu/articles/GLL2-Duke.pdf)
was inspected. Proposition 8.13 attributes constant-rank projective
freeness in that commutative setting to McDonald--Waterhouse, *Projective
modules over rings with many units*, Proc. Amer. Math. Soc. 83 (1981),
455--458, DOI [10.2307/2044095](https://doi.org/10.2307/2044095).
These sources do not establish the stated Weyl matrix conclusion.
The complete user-supplied texts of Estes--Guralnick, DOI
[10.1016/0021-8693(82)90282-4](https://doi.org/10.1016/0021-8693(82)90282-4),
and Ferrand, DOI
[10.1016/0022-4049(82)90043-3](https://doi.org/10.1016/0022-4049(82)90043-3),
were subsequently inspected. Ferrand, Theorem 3.1, pp.262--263, is the
direct commutative antecedent: Kronecker-separated powers give an element
and a dual with primitive pairing, then split a free summand. The Weyl
construction should be attributed as an analogue of that method.
Estes--Guralnick, Corollary 2.7, p.142, already proves generator equality
and extension of prescribed generators over a commutative local-global
(LG) base, for algebras that are direct limits of module-finite algebras
over that base. Their Proposition 2.2 and Theorem 2.6 retain those
hypotheses even for noncommuting polynomial variables. An arbitrary C
is not assumed LG, and primitive Weyl localization is not such a direct
limit over C: all its elements would be integral over C, whereas a Weyl
coordinate has independent PBW powers. Corollary 2.7 also counts
generators after central localization, rather than the stated division
fibers. Thus those sources do not directly supply the Weyl conclusion;
the matrix argument proves its own applicability bridge. Ferrand,
Section 2.5, also warns that primitive-polynomial localization need not
commute with arbitrary central localization. Historical novelty, human
review and new formal verification remain open.

## Prescribed right factors and global comparison inspected 30 October 2026

The [stratified theorem](../docs/stratified-generation.md#prescribed-offsets-and-regular-right-tails)
retains arbitrary prescribed offsets and right factors regular at every
selected prime. Its existing orthogonal fractional columns can be
multiplied by the right factor while their test columns are changed in
the inverse order. Finite-prime fusion preserves earlier elements
exactly. No new infinite-parameter genericity input is used.
[Global comparison](../docs/global-projective-comparison.md) uses
repeated exact-kernel projections and support separation to construct
several separated dual columns. The general tensor statement explicitly
requires left Ore for common left-denominator clearing; left Noetherianity
suffices by the opposite-ring tensor theorem. In the Weyl case the
content-preserving anti-involution supplies it as well. Separated
central-adic layers still prove the closed-to-generic Weyl rank comparison
and the older stratified bound. The stronger dimension-independent bound
below does not use that specialization argument or prime-height descent.
The classical local-global precedents above remain relevant to its
historical comparison. No independent originality, human-review or
formal-verification gate is closed by this composition.

## Polynomial-direction matrix pivots inspected 30 October 2026

The [tensor-content theorem](../docs/tensor-content-generation.md)
now proves maximum closed-division-fiber rank plus one globally under
its selected principal-quotient finiteness hypothesis. The new matrix
lemma uses the existing finite free right k[t]-coordinates to separate
columns, then finite free left k[t]-coordinates to separate rows.
The domain and transcendence assumptions make both modules torsion-free
over the polynomial principal ideal domain. Basis-independent content
is preserved exactly. The explicit free pivot and presentation reduction
therefore apply without Weyl or lattice coordinates and without a finite
central-spectrum dimension. The stated quantum and filtered adapters
inherit this bound, retaining their structural hypotheses and exclusions.
The support-pairing method keeps the Ferrand attribution above; no
commutative module-finite local-global theorem is applied implicitly.

The same right support separation proves Bass stable range one for the
content localization: after clearing a common right denominator, a pair
generating the unit right ideal has collective content C, and separated
powers give a primitive linear combination. With left Ore, common left
clearing makes the correction an actual polynomial power in R. This uses
only the structural localization hypotheses, not principal-quotient
dimension. The support argument retains the attribution above; it does
not establish historical priority or constrained matrix completion at
varying fibre capacities.

Only right Noetherianity of the tensor ring is needed. A complete
right-sided central-ideal Ore proof replaces the unqualified Noetherian
localization input: the central Rees ring gives right Artin--Rees,
finitely many quotient Ore equations give an approximation modulo a
large ideal power, and Artin--Rees corrects it exactly. This is the
right-sided specialization of the classical central-ideal method
recorded by [Ardakov--Brown, Section 3.6, pp.11--12](https://arxiv.org/abs/math/0412401v1),
with its side-specific premise proved in the note. No completion is
used. Two-sided regularity still follows separately from residue domains
and separated coefficient layers. This weakening concerns ordinary and
prescribed-affine module generation; left denominator clearing for projective
comparison remains an explicit separate assumption. Exact historical
novelty, human review and formal verification remain open.

## Unit approximation and affine generation inspected 30 October 2026

[Relative affine generation](../docs/relative-affine-generation.md)
separates two assumptions on a regular right Ore localization: every
localized scalar becomes a unit after an integral correction with a
prescribed right denominator, and every finitely generated torsion
quotient is generated in a prescribed affine slot. Elementary Schur
elimination extends scalar unit approximation to integral diagonal
corrections of square matrices. Choosing localized generators and then
absorbing their integral torsion quotient proves the affine generator
bound with one additional slot. This abstract consumer assumes neither
Noetherianity, a field nor dimension separately from those two properties.

In the tensor class, finite free left polynomial coordinates for a fixed
transcendental element tau prove unit approximation with the actual
correction tau^N: for b=r u^(-1), support separation makes
r+tau^N s u primitive. The prescribed-coset full-source
torsion theorem supplies the second property under its finite integer
principal-quotient hypothesis. Combined with exact integral dual columns,
this gives ceil((kappa+1)/t) affine blocks in global projective comparison,
where kappa is maximum closed-fiber cokernel rank and t the positive
minimum closed-fiber rank of ad. No central-dimension term remains.

The separated-support input retains Ferrand's Kronecker-method
attribution above. Estes--Guralnick's generator and retained-generator
results remain direct prior comparison targets, with their local-global
base and module-finite-limit hypotheses checked rather than silently
removed. The elementary matrix and torsion argument establishes the
applicability needed here; it does not establish historical priority or
a varying-profile optimum, and it does not replace arbitrary noncentral
prime-stratum compatibility by a rank-only rule.

Unit approximation is not a consequence of the torsion input. Let k be a
characteristic-zero field and R=A_1(k), with Weyl generators x,D satisfying
Dx-xD=1. Take denominators S={x^n:n>=0}. These are regular full bilateral
Ore denominators, and R/x^nR has length n for n>0, so the established
full-Ore theorem supplies prescribed-coset torsion compression. Its
localization is k[x,x^(-1)][D;d/dx]. Every unit has differential order
zero, but D+ax has positive order for every integral a in R. Thus the
scalar unit-approximation hypothesis fails for this smaller denominator
set, even though it holds for the full content denominator set in the
tensor theorem. This refutes an automatic applicability inference; it
does not refute the affine conclusion. The opposite Weyl symmetry also
supplies left torsion compression, so the bilateral construction below
covers this example. The purely right-sided torsion hypothesis remains
insufficient for either proof as currently written; the conclusion in
that scope is open.

## Left and right torsion compression inspected 31 October 2026

[Relative affine generation](../docs/relative-affine-generation.md)
also has an elementary bilateral proof that does not use scalar unit
approximation. A generator of the finite left torsion module
direct_sum_i R/(R s_i), in a prescribed left source s_q, gives integral
matrices D=diag(s_i), U and W with WDU=1. For a row G of actual
localized generators and an arbitrary prescribed offset row B, the row
Y_0=(G-BU)W satisfies (B+Y_0D)U=G in the original module. A common
left denominator clears a null row Z with ZDU=0 and last entry c in S.
Varying the correction along Z retains G while right prescribed-coset
torsion compression fills the remaining quotient using the last tail
c s_q. This proves the same one-additional-slot affine bound.

The consumer needs regular bilateral Ore localization and the two stated
torsion properties, without a field, dimension or Noetherian hypothesis.
For a concrete full-Ore producer, apply the existing compression theorem
to R and its opposite: R must be left and right Noetherian with an
infinite central field; nonzero R/sR require finite integer right
Gabriel--Rentschler dimension, and nonzero left R/(R s) require finite
integer left dimension separately. No tensor, transcendental-direction,
simple-ring or division-fiber condition is used. The earlier one-sided
unit-approximation proof retains its weaker left-side assumptions in
the tensor class.

This composition uses elementary split matrices and left and right
torsion compression. The Ferrand and Estes--Guralnick comparisons above
remain relevant prior work, with their stated hypotheses preserved; no
historical priority is asserted for the bilateral formulation. It does
not establish the same affine theorem from right torsion compression
alone or constrained comparison at varying fiber capacities.

## Source selection without a central field inspected 31 October 2026

[Relative full-Ore source selection](../docs/relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field)
now admits a proof without a central field or characteristic assumption.
The restricted Gabriel
quotients and critical section objects retain their classical framework.
If a common annihilator of earlier germs also killed a new independent
germ, adjunction would extend the resulting map across a finite
semisimple object and express that germ in the earlier endomorphism-ring
span. This contradiction gives annihilator separation. Full-denominator
escape shows that each forbidden correction fibre is a coset of an
infinite-index additive subgroup. Finite coset avoidance then chooses a
correction while killing all earlier inputs exactly. The quotient by an
endomorphism-ring span is used only as an additive quotient; that span
need not be an R-submodule. Ordinary simplicity of the section modules
and unrestricted Jacobson density are not asserted.

The coset lemma is classical: B. H. Neumann, *Groups covered by finitely
many cosets*, Publicationes Mathematicae Debrecen 3 (1954), 227–242,
[DOI 10.5486/PMD.1954.3.3-4.07](https://doi.org/10.5486/PMD.1954.3.3-4.07).
The [publisher's primary text](https://publi.math.unideb.hu/paper/2620)
was inspected at §§1–2, printed pages 227–228, and the bibliography on
page 242. Section 2 states that every member of an irredundant finite
coset cover has finite index, which gives the avoidance used here.
It credits Neumann's earlier *Groups covered by permutable subsets*,
[DOI 10.1112/jlms/s1-29.2.236](https://doi.org/10.1112/jlms/s1-29.2.236),
result (4.4); that earlier original result was not inspected. The current
proof includes an elementary proof of the needed abelian-group case.

The structural source-selection lemma uses regular full right Ore
denominators and finitely many ordered exact Gabriel localizations of
the torsion category. Sections remain in that category, and higher
localizations kill lower simple sections. Its consumer needs no field,
dimension or Noetherianity. For right Noetherian ordinal Krull strata,
at each ordinal level beta, every nonzero finitely generated submodule
of a simple section has dimension beta, even at limit beta; this proves
the cross-layer condition from the classical quotient machinery, without
an integer cutoff or a uniform ordinal-attainment claim. No finite
dimension of the selected principal quotients is needed. Direct controlled
lifting under finite length of F_(e+1)(R/dR), with current residual dimension e,
is therefore field-free and can retain additional tests on f+g; the
subsequent activated descent remains a separate step. These abstractions
do not change the Robson attribution or establish historical priority.

The same finite-subspace argument completes jointly generating germs v,w
to v+w(B+Ha)b, with prescribed B in R and a,b in S; w need not itself
be epic. In the controlled-lifting application this retains the original
affine source and all old tests. Finite higher length also bounds the new
residual dimension. The remaining issue is comparison with the colon
ideal: generation after adding that ideal does not prove vanishing of
the new residual's top stratum.

Stafford's [*Stable structure of noncommutative Noetherian rings*](https://doi.org/10.1016/0021-8693(77)90224-1),
Proposition 2.1, pp.247--249, is a field-free predecessor for right-coefficient
replacement. For a Noetherian module M of ordinal dimension r<Kdim R,
two elements a,b generating modulo dimension below r can be replaced by
a+bc with the same top-generation property, unless a specified ideal-factor
obstruction occurs. That obstruction contains a nonzero subquotient R/T for a
two-sided ideal T. For S-torsion M and full S it is impossible: R/T is
S-torsion, so T contains some full s in S and would equal R. Those dimension
hypotheses must be retained when invoking this proposition. Its right
coefficient does not supply the integral colon inclusion. Theorem 2.2,
p.249, retains the bound dimension(M)+1 for finitely generated M over a
simple right Noetherian ring under its dimension hypotheses, rather than
cyclicity in all dimensions. Both printed inequalities are non-strict,
contrary to the OCR extraction. Printed pages 247 and 249 were visually checked, with
pp.248,250--251 read in text. These precedents do not establish the missing
comparison or historical priority for the present formulation.

In the finite-length case, the stratum-zero argument works for an
arbitrary unital ring: if
R/dR has finite length, it gives the fixed-anchor identity without a field
or Noetherianity. If every selected R/sR has finite length, elementary
lifting gives prescribed-slot right torsion compression, cyclicity and the
one-additional-generator bound under these weaker hypotheses. Bilateral
Ore localization and finite length of all selected left quotients R/(R s)
also give left torsion compression; the bilateral affine theorem then
applies for every number of slots at least mu_T(M_T)+1.

The case of arbitrary finite integer Krull dimension still retains the
infinite central field. Activated descent uses a colon ideal depending on
the correction, and a finite-field linear-algebra example makes its old
scalar pencil fail at every scalar. That example is not a ring
counterexample. The Robson quotient-category and critical-module
precedents retain their attribution above; historical priority for this
selection formulation is not established.

## Deeper completion review inspected 31 October 2026

The [compact simple-ring proof](../docs/compact-simple-ring-proof-2026-10-31.md)
uses the classical Goldie localization, Gabriel quotient and finite critical
filtration machinery already attributed above. Its written contribution to
this dossier is a single fixed-anchor induction, including singular nonzero
affine tails. It requires finite integer dimension for the chosen regular
anchor quotient. Its module-generation consumer requires this condition for
every regular nonunit anchor. These are different quantifiers; neither is
an assertion for arbitrary ordinal dimension. The previous Robson and
Stafford comparisons remain in force. This review has not established
historical priority for the resulting abstract theorem or its corollaries.

The following primary sources were checked for the new comparisons:

* K. Ardakov's [doctoral thesis](https://people.maths.ox.ac.uk/ardakov/thesis.pdf),
  Proposition 2.2.7 and Theorem 2.2.8(i), records the classical transfer of
  Noetherianity and the inequality Kdim(R)<=Kdim(gr R) in the stated
  Zariskian setting, including positive Noetherian-symbol filtrations.
  The [core audit](../docs/core-audit-2026-10-31.md) supplies a separate
  right-ideal-lattice proof for symbols finite over a central Noetherian
  finite-dimensional ring, allowing a central subring that is not graded.
  Filtered dimension transfer itself is not claimed as a new result.
* The Stacks Project, [Tag 02JC](https://stacks.math.columbia.edu/tag/02JC),
  gives Nagata's block-localization construction over a field of a
  Noetherian ring of infinite dimension. The mixed-integer construction in
  [the intrinsic extension](../docs/universal-frontier-audit-2026-10-31.md)
  is proved there directly, including its finite-character argument and
  local dimensions. The cited field example does not itself establish the
  integer variant or the intrinsic-category equivalence. The extension to
  an infinite centre concerns the intrinsic prime-ring producer, not an
  unproved field-free full-Ore theorem at arbitrary dimension.
* The Stacks Project, [Tag 00DX](https://stacks.math.columbia.edu/tag/00DX),
  states Cayley--Hamilton over an arbitrary commutative coefficient ring.
  The [Azumaya polynomial proof](../docs/geometric-audit-2026-10-31.md)
  uses its standard reduced-characteristic-polynomial form, obtained by
  faithfully flat splitting, to produce the ordered reduced adjugate.
  The sharp generator-count criterion is deduced in the note from that
  classical identity and the separately proved primitive-polynomial
  compression theorem. No novelty is claimed for the adjugate construction.
* A. Quadrat and D. Robertz, *Computation of bases of free modules over the
  Weyl algebras*, Journal of Symbolic Computation 42 (2007), 1113--1141:
  the [authors' publication page and abstract](https://who.rocq.inria.fr/Alban.Quadrat/OreModules/bases.html)
  give a constructive proof and basis algorithm for stably free Weyl
  modules of rank at least two over a characteristic-zero field. This is
  a direct constructive predecessor. The present inspection was of that
  primary abstract, not a new full comparison of the algorithms. The
  arbitrary-base order-four central-row formula therefore has no asserted
  priority or comparative efficiency claim.
* G. Bellamy's [published survey PDF](https://eprints.gla.ac.uk/372520/2/372520.pdf),
  Question 7.3, was checked against the
  [publisher's version](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70373).
  Its displayed range includes the full-dimensional top endpoint.
  The [endpoint note](../docs/bellamy-endpoint-correction-2026-10-31.md)
  excludes that literal endpoint already for Weyl algebras by the ordinary
  principal-symbol dimension bound. A possible intended strict endpoint
  has not been confirmed with the author, and the remaining existence
  question is not solved by this correction.

The historical Stafford and Robson entries above retain their recorded
inspection scopes; metadata retrieval in this pass is not represented as
a fresh reading of unavailable full texts. The new model cross-reviews and
exact finite certificate replays are documented separately in
[the completion audit](../docs/completion-audit-2026-10-31.md#7-deeper-pass-compact-proof-new-scope-and-cross-review).
They do not certify literature novelty, replace human review, or establish
a paper-to-Lean correspondence.

## Direct descent, finite-data closure and marked K-theory inspected 31 October 2026

The [direct-quotient proof](../docs/direct-quotient-descent-2026-10-31.md)
retains the classical categorical inputs and their attribution above. Its
shortening is the explicit auxiliary-quotient inclusion; it does not claim
that finite critical filtrations, scalar pencils or filtered dimension
transfer are new. The [finite-data note](../docs/finite-data-compression-2026-10-31.md)
uses elementary finite witness transfer for directed unions, Ore localization
and ultraproducts. The latter is the relevant instance of the classical
ultraproduct theorem, proved directly with witness sequences in the note.
The projective and stable-range conclusions for arbitrary-index Weyl
algebras retain the finite-Weyl attributions already recorded in this ledger.

The substantive additional application is the complete eligible-stage
exhaustion of the existing Nagata differential example. Its underlying
Nagata construction and previous dimension calculation are preserved;
the new argument proves every anchor identity there without asserting a
general arbitrary-ordinal induction theorem.

For [the higher-rank marked-width classification](../docs/marked-width-k0-classification-2026-10-31.md),
the filtered K-theory input was checked in Deepam Patel,
[*K-theory of algebraic microdifferential operators and epsilon factors*](https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf),
Theorem 3.2.4, printed page 18, with the standing hypotheses at Section 3.2.
That statement recalls Quillen's theorem for positive filtrations: the
inclusion of the degree-zero ring induces a K-theory equivalence when the
Noetherian graded-regular and finite Tor-dimension conditions hold. For
R=A_1(C) with C smooth integral of finite type in characteristic zero,
gr R=C[t,xi] is regular Noetherian and free over C; the two-variable Koszul
resolution supplies the other finite Tor-dimension condition. Thus the
specific map K0(C)->K0(R) used in the width proof is an isomorphism.
This is a classical imported theorem, not a new K-theory computation.

The [rank-one Picard theorem](../docs/marked-picard-obstruction-2026-10-31.md)
and the explicit surface counterexample have a separate elementary proof
using the primitive-polynomial cyclic column, coefficient-chart units and
induced-line rigidity. They do not use Quillen's theorem or general
cancellation. The Bott width corollary uses the existing coefficient
projector and its previously verified second Chern class; it introduces
neither a new instanton connection nor a computation of the full K0 group.

The exact marked-width formula is a new written composition in this
dossier. The present source check does not establish historical priority
for that formula, its Picard special case, or the finite-data applications.


## Arbitrary-ordinal affine extraction inspected 31 October 2026

Gary Brookfield, *The length of Noetherian modules*, primary author-hosted
text: <https://www.calstatela.edu/sites/default/files/length.pdf>.
Theorems 4.1 (printed p.17), 4.6 (p.18), 4.10 and its criticality discussion
(p.20), Lemma 5.2 (p.21), and Theorem 5.8 (pp.27--28) were read directly.
The paper uses left modules; the application here is to the opposite ring.
Semiadditivity and extraction of a last Cantor term are modular-lattice
facts and also apply to Noetherian objects in the Gabriel quotient.
Theorem 5.8 already proves an unconstrained cyclic submodule of maximal
ordinal length for simple Noetherian rings. It does not identify that
submodule with the whole module. The new note
[affine ordinal length](../docs/affine-ordinal-length-2026-10-31.md) retains
an arbitrary offset and nonzero tail using regular annihilators, and gives
a separate prime intrinsic version. No priority claim for this refinement
or proof of the unrestricted Stafford identity follows.

Quadrat--Robertz's author page currently links to RR-8225, version 2
(4 March 2013), not directly to the journal typesetting:
<https://who.rocq.inria.fr/Alban.Quadrat/OreModules/Stafford.pdf>.
Definition 3, Eq. (6), Lemma 4 and Eqs. (7)--(8), printed pp.14--15,
were read directly. Their very-simple hypothesis is a three-to-two
reduction with two correction sources; it is not the fixed-first-affine
one-source law in this mandate. The source cannot be used to assume that
law for every simple Noetherian ring.

The official Stafford 1982 and Robson 1976 chapter pages, and the
Goodearl--Warfield appendix endpoint, were checked in this pass, but the
complete texts were not newly accessible through those endpoints. Their
older recorded primary-source audits above are retained with their dates;
metadata or a paywalled preview is not recorded as a fresh full-text read.

The [cyclic-critical reduction](../docs/cyclic-critical-reduction-2026-10-31.md)
uses only the classical critical-submodule existence theorem and ACC for
its finite filtration. A recent primary use of that existence fact is
K. A. Brown, P. A. A. B. Carvalho and J. Matczuk, *Critical and injective
modules over skew polynomial rings*, J. Pure Appl. Algebra 227 (2023),
107441, introductory Section 1.2:
<https://eprints.gla.ac.uk/299319/2/299319.pdf>.
The source cites McConnell--Robson Lemma 6.2.10. The new note includes the
minimal-dimension/deviation proof and the complete extension calculation;
the cited critical theory supplies no prescribed-tail generation theorem.
The countable-reflection note is a direct witness-closure construction in
the style of elementary-substructure arguments. Its precise simple and TA
applications are proved there; no originality of the general closure
method is claimed.


## Stafford generator counts and present proof scope — checked 1 November 2026

**Primary historical comparison (specific claims and sources, not a
claim of exhaustive priority search):**

| Source | Exact result relevant here | Implication / limit |
| --- | --- | --- |
| J. T. Stafford, *Module Structure of Weyl Algebras*, JLMS 18 (1978), Theorems 3.1, 3.7, 3.9, Conjecture 3.8; https://doi.org/10.1112/jlms/s2-18.3.429 | Two generators for Weyl one-sided ideals, two for finitely generated torsion modules; conjectural same-divisor source A_n=dA_n+FdA_n. | The 1978 theorems do **not** claim arbitrary torsion cyclicity; 3.8 is stronger than that cyclicity statement. |
| G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), Section 3; https://doi.org/10.1112/jlms.70373 | Explicitly distinguishes 1978 Theorem 3.7 two-generator torsion bound, the cyclicity conjecture, and slightly stronger original 3.8. | Its historical open status predates the project's later formal release; cite it for comparison, not as an audit of that later proof. |
| N. Caro and D. Levcovitz, *On a theorem of Stafford* (2010); https://arxiv.org/abs/1005.4427 | Records the two-generator ideal conjecture for noncommutative simple Noetherian rings. | The unrestricted project target (prescribed torsion compression) would be stronger; it is not settled by the recorded partial producers. |
| itpplasma/stafford38-formal, README and verification records; https://github.com/itpplasma/stafford38-formal | Reports Lean proof of the ordered same-divisor statement for Weyl A_n(k) in characteristic 0; fixed-source variant separately scoped. | Human paper-to-Lean comparison remains an independent gate. Do not cite Stafford 1978 as proving 3.8. |
| itpplasma/generalized-stafford-formal, README / PLAN; https://github.com/itpplasma/generalized-stafford-formal | Formal endpoints for simple filtered algebras over infinite central fields with commutative Noetherian domain symbols of finite Krull dimension, plus scoped finite-deviation anchored results. | The broader central-finite, intrinsic, matrix residue, crossed product and unrestricted claims are **not** thereby formalized. |

**Current mathematical consumer, distinguished from the producer:** the
written compact-corollaries proof shows S1 for a right Ore domain implies
cyclicity of every finite torsion module (mu=1); every finite right ideal
has at most two generators, and a general rank-r finite module has
r <= mu <= r+1, with two-relation presentations under finite
presentation. Splitting, K0 cancellation and other outputs have distinct
left Ore / opposite S1 hypotheses. In non-domain simple right Goldie
rings, the written rank bound uses normalized Goldie rank, not an
unqualified integer domain rank.

**Status/assumptions:** the written direct-quotient theorem requires an
infinite central field, a regular fixed anchor and finite *integer*
dimension of its quotient. Using that anchor-based producer to deduce
one-generator torsion generation for **all** finite torsion modules requires
its principal-quotient hypothesis for every regular anchor. The later
[fixed-ideal theorem](../docs/fixed-ideal-finite-dimension-2026-11-01.md)
instead treats each actual torsion module of finite integer dimension,
without bounding its principal presentations. The filtered-symbol
producer supplies this for its checked class; intrinsic infinite-centre,
field crossed-product, semilocal-head and finite-stage producers have
their own extra conditions. A multi-source finite-dimension result
without a central-field assumption is NOT a one-source theorem.

**Still missing:** the universal cyclic-critical source test and
unrestricted exact affine compression in arbitrary simple right
Noetherian rings. Neither proof nor target counterexample has been
committed. See [generator boundary status](../docs/generator-boundary-status-2026-11-01.md),
[completion audit](../docs/completion-audit-2026-10-31.md) and the live
[PLAN](../PLAN.md). These notes add no new historical priority,
human review, Lean build or theorem.

### Exact historical three-to-two statement — verified 1 November 2026

Bellamy's open-access 2026 JLMS survey, Section 3, restates **Stafford (1978), Theorem 3.1** in its full relative form: for any right ideal (I=aA_n+bA_n+cA_n) and any nonzero (d_1,d_2\in A_n), there exist (f,g\in A_n) with

    I=(a+c f d_1)A_n+(b+c g d_2)A_n.

Primary URLs: [Bellamy, Section 3](https://doi.org/10.1112/jlms.70373) (first published 7 January 2026); [Stafford 1978](https://doi.org/10.1112/jlms/s2-18.3.429). This is more informative than merely saying `mu(I)<=2`: it retains specified right tails for TWO corrections. It is **not** the later Conjecture 3.8 one-source same-divisor property `A_n=dA_n+FdA_n`, nor does it imply `mu(T)=1` for all torsion modules. The 1978 Theorem 3.7 gives `mu(T)<=2`; the new one-generator deduction uses the proposed/verified S38 theorem in the supported classes, not historical Theorem 3.7. Bellamy's historical “open” assessment was published before the project's 2026 formal proof work; it is not a contemporary verification of that work.

For a sharp nonprincipal example, see [the explicit Weyl ideal and split resolution](../docs/sharp-rank-one-boundary-2026-10-31.md): `I=x^2R+(xp-1)R` is not principal, even though `I+R ≅ R²`. This rules out advertising all ideals as 1-generated. The full statement/hypothesis matrix is [here](../docs/generator-boundary-status-2026-11-01.md). No new originality claim or general proof is made by this ledger correction.


**Proof-implication ledger (1 November 2026):** [one-generated torsion versus two-generated ideals](../docs/proof-ledger-generators-2026-11-01.md) contains the full implication diagram, fixed-anchor versus all-anchor assumptions, normalized Goldie-rank bounds, Ore-domain compression calculation, historical two-tail Stafford 3-to-2 distinction, and formal/novelty gates. This cross-reference adds no new theorem and leaves the unrestricted critical-source test open.

## Actual-quotient and integral-obstruction wave — 1 November 2026

The [fixed-I theorem](../docs/fixed-ideal-finite-dimension-2026-11-01.md)
uses the dossier's explicitly retained finite-stratum and finite-source
inputs. Its new algebra and module/witness consequences received separate
model review. The [matrix/trace obstructions](../docs/finite-centre-activation-obstructions-2026-11-01.md)
have complete algebraic proofs and a different model reviewer. Neither
package closes unrestricted S or claims external originality.

Primary sources checked for the [integral marked-square note](../docs/integral-marked-obstructions-2026-11-01.md):

- P. M. Cohn, *Free Ideal Rings and Localization in General Rings* (2006),
  Theorem 1.4.7, printed pp.80--82; one-sided extension p.106;
  atomicity qualification in Proposition 1.4.12, p.85.
  [Primary-author book](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf).
  The 1987 original is [Right Principal Bezout Domains](https://doi.org/10.1112/jlms/s2-35.2.251),
  JLMS 35, 251--262; its full proof was not retrieved in this pass.
- P. M. Cohn, *The Rational Hull of a Semifir*, research abstract in
  [Oberwolfach 18/1986, printed p.4](https://oda.mfo.de/bitstream/handle/mfo/876/full-text.pdf?isAllowed=y&sequence=1).
  [Full-paper metadata](https://doi.org/10.1112/jlms/s2-35.2.263), JLMS 35 (1987), 263--275.

Cohn’s Oberwolfach abstract, printed p. 4, specifies free indeterminates centralizing the coefficient division ring and a universal matrix localization with an infinite set of indeterminates. The [right Ore and tensor-derivative proof](../docs/lane-W53-D-double-derivation.md) supplies the prescribed multiplier in the stated right principal Bézout examples from this presentation.

The additional fullness-length falsifier check examined the author preprint
of Bovdi--Zabavsky, [Reduction of matrices over simple Ore domains](https://arxiv.org/pdf/1908.04545),
especially Theorems 2 and 4 and Corollary 1. Conditional theorems about
n-simple domains are not constructions of a strictly higher-fullness
Noetherian domain. No admissible counterexample was established by this
check.

P. M. Cohn, *On n-simple rings*, Algebra Universalis 53 (2005), 301–305.
Section 2, p. 301 defines \(n\)-simplicity by a uniform bound on the number
of two-sided multiples needed to obtain \(1\). Theorem 1 gives the exact
bound for simple Artinian rings. The diagonal direct limit of matrix rings
on pp. 302–303 has no finite bound. On p. 303 Cohn suggests the same for
the first Weyl algebra in characteristic zero. The explicitly named conjecture
on that page concerns embeddings of \(n\)-firs. Section 3, pp. 304–305
constructs a 2-simple domain without invariant basis number. Stafford's
Corollary 3.2(b), p. 435 (1978), already gives the bound two in every
Weyl algebra by taking its two prescribed tails equal. The direct
finite-length proof for the first Weyl algebra fixes the first left
coefficient to \(1\).
[Cohn, §§2–3](https://link.springer.com/content/pdf/10.1007/s00012-005-1908-2.pdf) · [Stafford, Corollary 3.2(b)](https://doi.org/10.1112/jlms/s2-18.3.429) · [Weyl proof](../docs/lane-W32-F-fullness-rank.md#the-first-weyl-algebra)

J. Olszewski, *On ideals of products of rings*, Demonstratio Mathematica
27 (1994), Proposition 2, pp. 4–5, gives the elementwise analogue for
matrices over a field. A matrix of rank \(q\) is a sum of \(m\) two-sided
multiples of a rank-\(r\) matrix exactly when \(q\le mr\).
[Olszewski, Proposition 2](https://www.degruyterbrill.com/document/doi/10.1515/dema-1994-0101/pdf#page=4)

O. V. Domsha and B. V. Zabavs'kyi, *2-simple Ore domains of stable
rank 1*, Ukrainian Mathematical Journal 62, Proposition 2, pp. 1667–1668,
deduce \(1=a\alpha+w b\beta\) with \(w\) a unit for any two nonzero
elements of a 2-simple domain of stable rank one. Their argument reduces
a unimodular pair using stable rank one on each side. The proposition
requires a uniform two-term bound as a hypothesis.
[Domsha and Zabavs'kyi, Proposition 2](https://link.springer.com/content/pdf/10.1007/s11253-011-0458-3.pdf#page=2)

## Prior-art pass for Theorem A (1 November 2026, wave 1, task L0-prior-art)

Scope: local copies only (Bellamy arXiv extraction, Caro--Levcovitz arXiv
PDF, Quadrat--Robertz INRIA report, the Global Stafford provenance audit).
Stafford's 1976--1985 papers were not available in the container and arXiv
was blocked by the network policy, so this is not a completed audit.

- Caro--Levcovitz, arXiv:1005.4427v1, abstract: two-generation of one-sided
  ideals in every noncommutative Noetherian simple ring is stated as a
  conjecture, without attribution; their Theorem 5.2 proves it for
  differential operators over formal and convergent Laurent-series fields.
- Bellamy (arXiv 2510.19344, Cor. 2.5, citing Stafford 1976 Cor. 1.5): a
  simple right Noetherian ring of Krull dimension n has n+1-generated right
  ideals. Conjecture 3.4 (torsion cyclicity) is recorded as open for A_n.
- Quadrat--Robertz (Def. 3, Lemma 4, Theorem 3, from Coutinho--Holland or
  Stafford as cited there): very simple domains have two-generated finitely
  generated left ideals; simple Noetherian rings of Krull dimension 1 are very
  simple. This is a calibration case of Theorem A at Kdim R = 1.
- Search summary only, not read: Bell, PAMS 137 (2009), arXiv:0712.3794,
  recalls two-generation for simple Noetherian algebras of Krull dimension 1.

Classification: no read source states Theorem A (infinite centre and
Kdim R <= omega giving cyclic torsion modules and two-generated right ideals),
and the general two-generator statement appears only as a conjecture. This
absence is not an originality claim. Open follow-ups: read Stafford 1976 and
1977 directly (left/right dimension hypotheses), locate the first statement of
the general two-generator conjecture, verify Bell 2009.

### Primary-source reading of the local Stafford corpus (1 November 2026, wave 2)

Read from the local PDFs in `itpplasma/stafford` (`literature/pdfs/nextcloud/`):
Stafford 1978 (J. LMS), 1981 (J. Algebra 69) with the 1983 corrigendum (J. Algebra
82), Bull. LMS 1981 stable range, the 1982 Springer LNM chapter, 1985 (Invent.),
and Coutinho 1991 (basic elements). The 1981 text layer is garbled OCR; key
statements were checked against page images. Stafford 1976 (Bull. LMS 8) and
1977 (J. Algebra 47) are not in the corpus and are cited only through Bellamy.

- **Base case already known (no centre hypothesis).** 1982 chapter, Prop. 1.3,
  p. 74 (quoted): for R simple Noetherian non-Artinian, M = sum a_iR finitely
  generated Artinian and f != 0, M = (a_1 + sum_{i>=2} a_i lambda_i f)R; the Remark
  on p. 75 gives R = fR + lambda fR when Kdim R = 1 and f is regular. Stafford calls
  it a special case of Stable structure II (J. Algebra 52, 1978), Thm 5.1 (not
  local; to be checked). Hence Theorem A at delta = 0 and its fixed-ideal form for
  Artinian R/I are classical and must be attributed.
- **Weaker general bounds.** 1981 Thm 3.1 (p. 320), Cor 3.7 (p. 327), Cor 4.6
  (p. 332): for simple rings, torsion M has s(M) <= Kdim M + 1 and related rank
  bounds; no field or centre hypothesis; stated for two-sided Noetherian rings
  (p. 316). The 1983 corrigendum re-proves Prop 4.2 for infinite Kdim by transfinite
  induction (its Prop A lowers dimension one element at a time) but gives no
  omega*k-type bound.
- **Weyl algebras.** 1978 Thm 3.1, Cor 3.2, Thm 3.7 (torsion modules stably
  2-generated), Conjecture 3.8 with its stated equivalence to stable cyclicity of
  torsion modules, Thm 3.9, and Section 5 Questions 2--4 (Q3 asserts without proof
  two-generation for Shamsuddin's infinite-Kdim simple ring; Q4 doubts
  two-generation for arbitrary simple rings).
- **Mechanism.** No paper in the corpus uses an avoid-finitely-many-bad-scalars
  argument for generation; the proofs use critical submodules, prime annihilators,
  RfcR = R and Noetherian induction.
- **Coutinho 1991** Thms 7.1, 8.1: basic elements of the shape x + zt (same affine
  shape, unrelated content for torsion modules over simple rings); Cor 8.5 gives
  Kdim R + 1 generators for torsion modules.

Bounded verdict (these papers only, not a priority claim): Theorem A at
delta >= 1, the module corollaries at Kdim >= 2 under infinite centre and
Kdim R <= omega, the k-slot transfinite bound, and the generic central scalar
mechanism do not appear in this corpus. Still unsearched before any novelty
statement: Stafford 1976, 1977, 1978 (Stable structure II), Coutinho Trans. AMS 323
(1991), McConnell--Robson Ch. 11, and post-1991 work on generator counts over
simple rings with infinite centre.

## Finite centres, finite residue fields and closed-point sieves (checked 11 November 2026)

Question: does any source state, refute or supply a mechanism for C, G1 or G2
when the centre Z(R) is finite? R is simple right Noetherian; C is the first
gap of PLAN Section 4 (for a proper right ideal I containing a regular element
with R/I critical and every t != 0, some H gives I + HtR = R); G1 says that
right ideals are two-generated and G2 that finite Goldie-torsion modules are
cyclic. A place of a module N is a maximal submodule of N. Searched: the local
PDF corpus, the local Zotero library (it holds only the Stafford and Coutinho
items already listed above) and web sources. Bibliographic data were checked
against Crossref and arXiv metadata.

Each entry separates what the source states from our reading for C. Status
tags: **primary, re-checked** = read in the primary text and checked a second
time, independently, against the PDF; **primary** = read once in the primary
text; **secondary only** = known only through the named secondary source.
Re-checked on 11 November 2026 against the local PDFs in `literature/pdfs/`:
McConnell-Robson 1.5.12, 1.8.5, 6.7.4, 6.7.6, 6.7.8, 6.9.22, 6.9.24, 11.3.4
and 11.3.7 (page images), Bell arXiv v2 pp.1-2, Warfield p.20 and Goodearl
LNM 734 pp.123-124 (text layer).

**Conclusion.** No source read states, poses or refutes C, G1 or G2 for simple
right Noetherian rings with finite centre or of characteristic p, and no
counterexample was found; this concerns the sources read and is not a claim
that none exists. Every finite-residue-field device found needs central
separators: Forster's Hilfssatz 1, Eisenbud-Evans Lemma 3 and Swan Lemma 4
separate places by central elements and use corrections uniform over all
central units, and the Nagata-ring and closed-point-sieve devices are
commutative. The other producers found bound the number of correction slots
by Krull dimension (Stafford 1978 II, McConnell-Robson 6.7, Stafford 1981) or
use the size of the field (Goodearl-Menal). No source found replaces, for a
simple right Noetherian ring with finite centre, the step that separates places
by central elements; such a step would have to handle infinitely many places
with finite endomorphism rings (F_p in the testbeds) using one correction
slot. No noncommutative analogue of the high-degree step of Poonen's sieve
(Lemma 2.6) was found, and a positive lower density of good h in growing
windows at a 1-critical module with finite endomorphism rings is unproved
(reopen condition of ledger rows SJ-18 and CF-43).

### Generation and stable range without field or centre hypotheses

- **Stafford, stable structure II.** J. T. Stafford, *Stable structure of
  noncommutative Noetherian rings, II*, J. Algebra 52 (1978) 218-235,
  doi:10.1016/0021-8693(78)90270-3. Primary, re-checked (Theorem 5.1 on the
  page image).
  - *States.* Theorem 5.1, p.232, credited to Robson: let R be simple left
    Noetherian with Kdim R > r, M a torsion left module with Kdim M <= r, and
    a, b in M with Kdim M/(Ra+Rb) < r; then for every d != 0 some f gives
    Kdim M/R(a+dfb) < r. Theorem 5.5, p.234: if R is simple left Noetherian
    with Kdim R = n and I_0, ..., I_n are nonzero left ideals with I_0
    essential, then R = I_0 + I_1 r_1 + ... + I_n r_n for some r_i. Neither
    statement assumes anything about the centre or a base field. Stafford
    calls his 1982 Proposition 1.3 a special case of Theorem 5.1, which the
    1 November 2026 reading above left to be checked.
  - *Reading for C.* Through R^op the right-module form is
    Kdim M/(a+bfd)R < r: the classical strict drop with a prescribed right
    tail, valid for every centre (compare ledger row DI-7), which drives
    extension closure. At an r-critical module with a = 0 the conclusion
    reduces to htR != 0 for some h, so it gives nothing toward C at critical
    modules.
- **Stafford, stable range.** J. T. Stafford, *On the stable range of right
  Noetherian rings*, Bull. London Math. Soc. 13 (1981) 39-41,
  doi:10.1112/blms/13.1.39. Primary, re-checked (theorem on the page image).
  - *States.* Theorem, p.39: if R is right Noetherian with Kdim R <= n-1 and
    R = a_0R + ... + a_nR, then R = sum_{i=0}^{n-1} (a_i + a_n f_i)R for some
    f_i. Remark, p.40: Kdim may be replaced by Kmax, the Krull dimension of the
    semilattice of right ideals that are intersections of maximal right
    ideals; for commutative R, Kmax R <= dim(max R). The proof chooses no
    scalars.
  - *Reading for C.* Kmax is the noncommutative analogue of dim(max R), the
    invariant behind the j-spectrum devices of Swan and Eisenbud-Evans. Like
    the other results of this subsection, the theorem bounds the number of
    correction slots by a dimension.
- **McConnell-Robson, stable range and Krull dimension.** J. C. McConnell and
  J. C. Robson, *Noncommutative Noetherian Rings*, Graduate Studies in
  Mathematics 30, American Mathematical Society, 2001, doi:10.1090/gsm/030
  (local PDF page = book page + 21). Primary, re-checked (6.7.4, 6.7.6, 6.7.8,
  11.3.4 and 11.3.7 on the page images; 11.3.2 in the text layer).
  - *States.* 6.7.4(ii), p.221: for R right Noetherian, if K(R/J(R)_R) = n
    then n+1 is in the stable range of R_R, where J(R) is the Jacobson
    radical. With 11.3.4, p.414 (sr R is the least positive integer in the
    stable range of R_R, and the left and right stable ranks are equal), this
    gives sr R <= K(R/J(R)_R) + 1 <= Kdim R + 1; for simple R, J(R) = 0. The
    stable-rank bound is 6.7.4(ii), not 11.3.7(ii): 11.3.7, p.415, states
    (i) glr R <= sr R and (ii) glr R <= K(R/J(R)_R) + 1 for R right
    Noetherian, a bound on the general linear rank glr.
    6.7.6, p.222: for R right Noetherian and n in N the following are
    equivalent: no nonzero factor ring has Krull dimension <= n; some k bounds
    the number of generators of every finitely generated module of Krull
    dimension <= n; every such module is (n+1)-generated; n+1 is in the stable
    range of every such module. 6.7.8, p.222, for R simple right Noetherian:
    (i) if M is finitely generated with K(M) < K(R), then K(M)+1 is in the
    stable range of M; (ii) if K(R) = n < infinity, every right ideal is
    (n+1)-generated; (iii) if R is not right Artinian, every module of finite
    length is cyclic. 11.3.2, p.413: over Z the unimodular row (5,2) is
    stable and (2,5) is not.
  - *Reading for C.* None of these results uses a field or the centre, and
    each bounds the number of correction slots by Krull dimension. Finite
    length is settled by 6.7.8(iii) for every centre, so the finite-centre case
    begins at 1-critical modules with infinite head.

### Finite-centre test rings

- **McConnell-Robson, Ore extensions and crossed products.** Same book.
  Primary, re-checked (1.5.12, 1.8.5, 6.9.22 and 6.9.24 on the page images).
  - *States.* 6.9.24, p.242: if R is commutative Noetherian and not Artinian
    and S = R[x; delta] or R[x, x^{-1}; sigma] (the setting fixed in 6.9.12,
    p.235) is simple, then K(S) = K(R); the book refers to Goodearl-Warfield
    1982 and Daintree 1984. 6.9.22, p.241: if R is commutative Noetherian with
    K(R) < infinity, then K(S) = sup{K(R), ht Q + 1 : Q a semistable prime}.
    1.8.5, p.36: R[x, x^{-1}; sigma] is simple iff R has no proper nonzero
    sigma-stable ideals and no power of sigma is inner. 1.5.12, p.25: a
    crossed product R*G with R right Noetherian and G polycyclic-by-finite is
    right Noetherian.
  - *Reading for C.* One simple Ore step over a commutative Noetherian base
    that is not Artinian does not raise Krull dimension. Finite-centre test
    rings of Krull dimension >= 2 therefore come from crossed products of
    fields with transcendental coefficients by polycyclic-by-finite groups
    (1.5.12, 1.8.5; Goodearl, LNM 734, Proposition 1, the simplicity criterion
    used in Example II below), the class of the testbed R_P; no ready-made
    alternative was found. This is a reading, not a theorem: it is not shown
    that every finite-centre simple right Noetherian ring of Krull dimension
    >= 2 has this form.
- **Bell, quadratic growth.** J. P. Bell, *Simple algebras of Gelfand-Kirillov
  dimension two*, Proc. Amer. Math. Soc. 137 (2009) 877-883,
  doi:10.1090/S0002-9939-08-09724-4, arXiv:0712.3794. The local arXiv v2 is
  titled *A note on simple domains of GK dimension two*; page numbers are
  those of v2. Primary, re-checked (text layer of v2).
  - *States.* Theorem 1.1, p.2: for any field k, a finitely generated simple
    Goldie k-algebra of quadratic growth (C_1 n^2 <= dim_k V^n <= C_2 n^2 for
    a frame V) is Noetherian of Krull dimension 1. Corollary 1.2, p.2: the
    same holds for a domain without the Goldie hypothesis, and then every left
    and right ideal is two-generated, which Bell attributes to Stafford. Bell
    defines Goldie by conditions on right ideals and measures Krull dimension
    on left ideals (pp.1-2).
  - *Reading for C.* A simple test algebra that is affine over F_p and of
    quadratic growth has Krull dimension 1, where C reduces to finite length.
    A finite-centre test ring of Krull dimension >= 2 must therefore be
    non-affine over F_p, like R_P with coefficients F_p(mu1, mu2), or fail to
    have quadratic growth. The reading uses right Krull dimension, which
    follows from Theorem 1.1 for the opposite algebra once that algebra is
    Goldie in Bell's sense; this side condition is not checked here.
- **Differential operators in characteristic p.** S. P. Smith, *Differential
  operators on the affine and projective lines in characteristic p > 0*,
  Séminaire d'Algèbre Paul Dubreil et Marie-Paule Malliavin, LNM 1220,
  Springer 1986, 157-177, doi:10.1007/BFb0099511: primary for p.158 (read
  once), secondary only for Table 1. J. Öinert, J. Richter and S. D.
  Silvestrov, *Maximal commutative subrings and simplicity of Ore
  extensions*, J. Algebra Appl. 12 (2013), no. 4, 1250192, arXiv:1111.1292:
  abstract only.
  - *States.* Smith, p.158: for char k = p > 0, D(A^1_k) is neither finitely
    generated nor Noetherian; it is the union of the rings
    End_{k[t^{p^n}]} k[t]. Its simplicity (Table 1) was seen only in a
    secondary listing. Öinert-Richter-Silvestrov, abstract: R[x; id, delta]
    is simple iff its centre is a field and R is delta-simple.
  - *Reading for C.* D(A^1_k) in characteristic p is excluded as a test ring
    because it is not Noetherian; the cited source covers A^1 only. Our own
    argument, not from a source and not audited: for commutative R of
    characteristic p, R^p lies in the centre of R[x; delta], so simple
    differential polynomial rings over commutative coefficient rings of
    characteristic p have infinite centre (consistent with ledger row FA-13).

### Closed-point sieves

- **Poonen.** B. Poonen, *Bertini theorems over finite fields*, Ann. of Math.
  (2) 160 (2004), no. 3, 1099-1127, doi:10.4007/annals.2004.160.1099,
  arXiv:math/0204002. Primary, read once in arXiv v1; page numbers are those
  of v1, and the Annals version was not compared.
  - *States.* Theorem 1.1, p.2: for X smooth of dimension m over F_q, the set
    of homogeneous f with H_f ∩ X smooth has density zeta_X(m+1)^{-1}.
    Theorem 1.2, p.2, adds Taylor conditions on a finite subscheme Z;
    Theorem 1.3, p.3, allows infinitely many local conditions. Section 2, "The
    closed point sieve", p.3: Lemma 2.1, p.3 (the forms S_d of degree d
    surject onto H^0 of a finite subscheme for d >> 1); Lemma 2.2, p.4 (low
    degree); Lemma 2.4, p.5 (medium degree, via #U(F_{q^e}) <= c q^{em});
    Lemma 2.6, pp.5-7 (high degree, via the decoupling
    f = f_0 + sum g_i^p t_i + h^p and Bézout).
  - *Reading for C.* The low range matches the finite-length theorem, and the
    medium range is the prototype of the first-moment window criterion (ledger
    row SJ-18). The high range uses commutativity, central p-th powers and a
    filtration by finite-dimensional F_q-spaces; no noncommutative analogue
    was identified, and no noncommutative use of the sieve was found.

### Finite residue fields in generator and stable-range arguments

- **Eisenbud-Evans.** D. Eisenbud and E. G. Evans, Jr., *Generating modules
  efficiently: theorems from algebraic K-theory*, J. Algebra 27 (1973)
  278-305, doi:10.1016/0021-8693(73)90106-3. Primary, re-checked (text
  layer).
  - *States.* p.279 names three techniques, among them a Chinese remainder
    theorem for finitely many primes "even with containment relations", going
    back to Forster's Hilfssatz 1. In the proof of Lemma 3, p.291, the
    multiplier r is chosen in the earlier primes p_i (i < v) and outside p_v,
    and condition (*) must hold for every r in R - p_v. Lemma 5, p.292, holds
    for all central units r. Lemma 6, p.293: if A is semisimple Artinian and
    the cyclic module M is Am_1 + Am_2, then some a gives M = A(m_1 + a r m_2)
    for all central units r; the authors say that this is "(essentially)"
    Swan's Lemma 4.
  - *Reading for C.* Finite residue fields cost nothing here: places are
    separated by central ring elements, and the correction is uniform over
    central units. A simple ring with finite centre has only the nonzero
    elements of that centre as central multipliers, so this separation is not
    available.
- **Swan.** R. G. Swan, *The number of generators of a module*, Math. Z. 102
  (1967) 318-322, doi:10.1007/BF01110912. Primary, re-checked (text layer).
  - *States.* Theorem 1, p.318: the Forster-Swan bound for modules over an
    algebra that is module-finite over a commutative ring. Lemma 3 (Bass),
    p.321: if A is semilocal and A = Au + 𝔄 for a left ideal 𝔄, then u + a is
    a unit for some a in 𝔄; the proof uses Krull-Schmidt cancellation.
    Lemma 4, pp.321-322: if N is cyclic over semilocal A and N = Au + Q, then
    some q in Q gives N = A(u + aq) for every central unit a.
  - *Reading for C.* The semilocal case is free of field size, as in the
    semilocal-head producer (ledger rows PR-9, BD-10). The finite-centre case
    is hard because of infinitely many places without central separators, not
    because residue fields are small.
- **Lombardi-Quitté, local-global rings.** H. Lombardi and C. Quitté,
  *Commutative Algebra: Constructive Methods. Finite Projective Modules*,
  Algebra and Applications 20, Springer 2015, arXiv:1605.04832. Primary, read
  once in the arXiv text; pages as in that text.
  - *States.* Chapter IX, Section 6. Definition 6.1, pp.513-514: a ring is
    local-global if every polynomial whose values generate the unit ideal
    represents a unit; "every primitive polynomial represents a unit" is the
    stronger, older notion. Fact 6.2: local rings and residually
    zero-dimensional rings are local-global. Fact 6.7, pp.516-517: the Nagata
    ring A(X) is faithfully flat over A, and over it every primitive
    polynomial represents a unit. 6.8: a local-global principle for
    equivalence of matrices.
  - *Reading for C.* Over a residue field F_q the polynomial X^q - X takes no
    unit value: the commutative form of the specialization obstruction of
    ledger row CF-12. The commutative repair passes to A(X) and then descends
    an isomorphism class. For C this would mean descending a source through an
    extension, which the forbidden inferences (ledger Part D) do not allow as
    an automatic step. The original papers of McDonald-Waterhouse and
    Estes-Guralnick were not read.
- **Vaserstein-Suslin (secondary only).** L. N. Vaserstein and A. A. Suslin,
  *Serre's problem on projective modules over polynomial rings, and algebraic
  K-theory*, Math. USSR Izv. 10 (1976) 937-1001,
  doi:10.1070/IM1976v010n05ABEH001822, known only through S. Sharma,
  *Unimodular rows over affine algebras over algebraic closure of a finite
  field*, arXiv:2210.05554v3, Section 2.3.
  - *States (Sharma, Theorem 2.1, citing Vaserstein-Suslin Corollary 17.3,
    Corollary 18.1 and Theorem 18.2).* Let R be affine of dimension d >= 2
    over a subfield of the algebraic closure of F_p, or over Z. For d = 2,
    E_3 acts transitively on Um_3; for d >= 3, sr R <= d. Sharma's
    Corollary 2.10 cites Vaserstein: if R/rad R is a product of matrix rings
    over division rings, then sr R = 1.
  - *Reading for C.* In K-theory finite residue fields improve Bass's bound
    d + 1 by one, so there they help. The mechanism was not checked in the
    primary text.
- **Goodearl-Menal (secondary only).** K. R. Goodearl and P. Menal, *Stable
  range one for rings with many units*, J. Pure Appl. Algebra 54 (1988)
  261-287, doi:10.1016/0022-4049(88)90034-5, known only through P. A. A. B.
  Carvalho, C. Lomp and J. Matczuk, *Stable range one for rings with central
  units*, arXiv:1910.04410, Section 4.
  - *States (as reported there, citing Goodearl-Menal Theorem 2.4).* An
    algebra over an uncountable field with countably many right (or left)
    primitive ideals, all of whose primitive factors are Artinian, has unit
    1-stable range.
  - *Reading for C.* The field's cardinality is used to avoid countably many
    bad scalars, the mechanism of the infinite-centre step E1 (ledger rows
    DI-32, SJ-15, SJ-16); it gives nothing over a finite centre.
- **Warfield, commutative calibration.** R. B. Warfield, Jr., *Stable
  generation of modules*, in Module Theory, LNM 700, Springer 1979, 16-33,
  doi:10.1007/BFb0063457. Primary, re-checked (text layer of the local PDF).
  - *States.* p.20: Z is generated by 2 and 5 but by no integer 2 + 5n, so Z
    is not stably generated by one element (compare McConnell-Robson 11.3.2).
  - *Reading for C.* In a commutative ring C fails at once, because
    htR + I = R forces t to be a unit modulo I. The nearest commutative
    statement is affine stable range one, which holds for semilocal rings
    (Swan, Lemma 3) and fails for Z. C can only come from simplicity.

### Open problems and candidate counterexamples

- The only open-problem statements found are the general ones already
  recorded above (Stafford 1978 JLMS, Section 5, Questions 3 and 4;
  Caro-Levcovitz, arXiv:1005.4427). None is specific to a finite centre or to
  characteristic p, and no counterexample was found.
- J. Cozzens and C. Faith, *Simple Noetherian Rings*, Cambridge Tracts in
  Mathematics 69, Cambridge University Press 1975, section "Open problems",
  pp.113-117, doi:10.1017/CBO9780511565700.010. Primary for p.113 only: its
  problems (1)-(4) concern Morita equivalence and idempotents.
- W. D. Blair, *Rings with a bounded number of generators for right ideals*,
  Proc. Amer. Math. Soc. 98 (1986) 1-6,
  doi:10.1090/S0002-9939-1986-0848862-0. Primary (p.1, read once):
  Jategaonkar's example concerns classical Krull dimension in rings that are
  only right Noetherian. Reading: not relevant to simple rings.
- D. B. Webber, *Ideals and modules of simple Noetherian hereditary rings*,
  J. Algebra 16 (1970) 239-242, doi:10.1016/0021-8693(70)90029-3: metadata
  only; the content was not read.
- K. R. Goodearl, *Simple Noetherian rings — the Zalesskii-Neroslavskii
  examples*, Ring Theory Waterloo 1978, LNM 734, Springer 1979, 118-130,
  doi:10.1007/BFb0103156. Primary, re-checked (text layer of the local PDF).
  Example II, pp.123-124: a simple Noetherian ring of Krull dimension 1 that
  is not Morita equivalent to a domain, built over F(z)[a, a^{-1}], with F of
  characteristic 2, by F(z)-automorphisms, so its centre contains F(z).
  Reading: the centre is infinite, so this is not a finite-centre example.

### Not read in the primary text

- Webber 1970 (metadata only).
- Cozzens-Faith, pp.114-117.
- Vaserstein-Suslin, Sections 17-18 (reported through Sharma).
- Goodearl-Menal, Theorem 2.4 (reported through Carvalho-Lomp-Matczuk).
- McDonald-Waterhouse and Estes-Guralnick, the original papers behind the
  commutative local-global repair.
- Brookes, Theorem A: the reading that quantum tori over finite fields are
  not simple rests on a secondary account of this theorem.
- Smith, Table 1 (simplicity of D(A^1_k), seen only in a secondary listing).
- Also not checked in the primary text: McConnell-Pettit 1988 and Jordan 1984
  (named without further record), and the body of Öinert-Richter-Silvestrov
  (abstract only).

## Cyclic vectors for modules with connection

Nicholas M. Katz, *A Simple Algorithm for Cyclic Vectors*, American Journal
of Mathematics 109 (1987), 65–70. Theorems 1 and 2 on p. 65 concern a
free module of rank n with connection over a differential ring R with a
slice z (its derivative is 1) and (n−1)! invertible. Given a basis, the
construction gives a cyclic basis locally. In Theorem 2 a list of translates
of z suffices when the constant subfield has more than n(n−1) elements.
The determinant argument is on pp. 66–67. The Nagata proof uses a vector
constrained by a prescribed differential expression, a finite presentation
that allows relations, and one choice of rational parameters over every
surviving block. [Katz, pp. 65–67](https://web.math.princeton.edu/~nmk/old/simplealgorithm.pdf) · [Prescribed expressions, Lemmas 1–2](../docs/lane-W25-T-differential-jets.md)

## Chow classes of a complementary hyperplane

Burt Totaro, *Group Cohomology and Algebraic Cycles*, Lemma 2.2, p. 10,
gives invariance of Chow groups under affine bundles. For the space of
a line with a chosen complementary hyperplane, the projection to the
line is such a bundle. The projective bundle formula gives its integral
Chow ring, and the Whitney formula computes the Chern classes of the
complementary hyperplane and its direct sums.
[Totaro, Lemma 2.2](https://assets.cambridge.org/97811070/15777/excerpt/9781107015777_excerpt.pdf#page=10) · [Stacks, Lemma 42.36.2](https://stacks.math.columbia.edu/tag/02TX) · [Stacks, Lemma 42.40.3](https://stacks.math.columbia.edu/tag/02UI) · [Application to factorizations](../docs/lane-W33-F-amplified-fullness.md)

## Surjectivity in a prescribed family of maps

Robin Baidya, *Surjective and splitting capacities*, arXiv:1710.06010v2.
The conventions on p. 4 allow right modules over a module-finite algebra
over a commutative ring. Definition 1.1 takes local capacity using maps
in the given global family. Theorem 1.13(1), p. 7, chooses a map in the
same family that is surjective on a finite-dimensional basic set when
the pointwise capacity dominates one plus the dimension of each point's
closure. Taking the support of the target as the basic set gives global
surjectivity. [Primary text, pp. 4–7](https://arxiv.org/pdf/1710.06010v2#page=7) ·
[Application to prescribed tails](../docs/lane-W40-B-local-surjections.md)

## Stable range two at finite centre (checked 25 December 2026)

Question: does any source prove right stable range at most two for a simple
right Noetherian ring of Krull dimension 2 with finite centre? Stafford,
[*Stable structure of noncommutative Noetherian rings*](https://doi.org/10.1016/0021-8693(77)90224-1),
Theorem 2.5, p. 251, gives stable range at most Kdim R + 1 for right ideal
invariant rings, which include simple rings, hence at most 3 here. Theorem
2.2, p. 249, shortens generating tuples of modules of Kdim n - 1 over a
simple ring to n entries, which for R/aR of Kdim 1 gives two generators and
nothing more. Web searches on generic terms (stable range or stable rank of
simple Noetherian rings, skew Laurent rings, crossed products, quantum tori)
found no bound of two outside Weyl algebras in characteristic 0. Stable
range two follows from prescribed-tail compression of R/aR
([rank consequences, Section 2](../docs/rank-consequences.md#2-prescribed-tail-triple-reduction-proved-from-torsion-compression)),
which is the open δ=1 compression itself, so the literature offers no
independent route.
