# Symplectic normalization of Weyl module tests

Let R=A_n(k), where n>=1 and k has characteristic zero. All modules are right
modules. Use the Bernstein filtration and good module filtrations, and write
dim M for the dimension of gr M, equivalently Bernstein/GK dimension, with
dim 0=-infinity. The construction below supplies the coordinate models used
in [the effective Weyl algorithm](effective-weyl-algorithm.md).

## 1. Normalization theorem

Fix n<=e<=2n-1 and finitely many finitely generated R-modules M_i with
dim M_i<=e. One symplectic linear change of Weyl coordinates makes every M_i
finite over

    C_e=A_(e-n)(k)[x_(e-n+1),...,x_n].

This contains e-n complete Weyl pairs and 2n-e unpaired x-coordinates.
Put D_e=Frac(C_e) and T_e=R(C_e minus {0})^(-1), the actual right Ore
localization constructed in [the coordinate producer](coordinate-producer.md).
Then each M_i tensor_R T_e is finite-dimensional over D_e. For every
subquotient N of any M_i,

    N tensor_R T_e=0 iff dim N<e.

The unpaired x_j belong to Z(D_e), and the remaining partials give

    T_e=D_e[partial_(e-n+1),...,partial_n;delta_j],
    delta_i(x_j)=Kronecker(i,j).

Thus the surviving tests have the central differential coordinates required
by [controlled chart sources](controlled-chart-sources.md).

## 2. Isotropic kernels and symplectic coordinates

Let V be the 2n-dimensional point space of Spec gr R and q=2n-e. Over an
algebraic closure let X be the union of the characteristic supports of the
M_i. It is conical of dimension at most e, so its projectivization Y has
dimension at most e-1. The empty projectivization is harmless.

In the isotropic Grassmannian IG(q,V), the q-planes containing a fixed line
L identify with IG(q-1,L^perp/L). From

    dim IG(q,2n)=q(2n-q)-q(q-1)/2

their codimension is 2n-q=e. The incidence of pairs (K,[v]) with [v] in
Y intersect P(K) consequently has dimension at most dim IG(q,V)-1.
Its projection is closed because Y is projective. Hence a nonempty open
set of isotropic q-planes K has P(K) intersect Y empty, simultaneously for
the finite family.

For such K, ann(K) is a coisotropic e-plane of linear functions. Its
restricted alternating form has radical dimension q and rank 2(e-n).
An adapted symplectic basis therefore puts these functions in the form
generating C_e. Their common zero set in X consists only of the origin.

The change of coordinates can be chosen over k. The good locus pulls back
to a nonempty open in Sp_(2n), whose dense rational big cell has parameters
A in GL_n and symmetric B,C, represented by

    [[A, A B], [C A, C A B+A^(-transpose)]].

A nonzero polynomial over k cannot vanish on every rational parameter tuple:
the infinite prime subfield is Zariski dense in affine space over k.
Thus the good open contains a point with rational big-cell parameters.
The induced symplectic linear change is a Bernstein-filtered Weyl automorphism.
The [quantitative refinement](effective-weyl-bounds.md) replaces rational
enumeration by a bounded integer Cayley grid and controls coordinate heights.

## 3. Finite graded and filtered models

Put S=gr R and B=gr C_e, a polynomial algebra on e degree-one coordinates.
For G_i=gr M_i, the support of G_i/B_+G_i is

    Supp G_i intersect V(B_+),

by localized Nakayama. The choice of coordinates makes this support the
origin, so the quotient is finite-dimensional over k. Choose homogeneous
lifts of a basis. Induction on degree shows they generate G_i over B:
after removing its quotient class, the remainder lies in positive-degree
B times smaller-degree pieces. The good grading is bounded below.

Lift the resulting generators to M_i. Principal-symbol subtraction followed
by descending filtration induction shows that they generate M_i over C_e.
The induced C_e-filtration is good.

If L is a submodule of M_i, its induced gr L is a B-submodule of the finite
B-module gr M_i and is finite because B is Noetherian. Quotient filtrations
give the same assertion for every subquotient N. These filtrations are good
for both R and C_e, and therefore

    GKdim_(C_e) N=dim gr N=dim N.

This controls every later subquotient in the same coordinates, including
ones not listed when normalization was chosen.

## 4. Rank detection and universal lower-dimensional vanishing

For a finite C_e-module N with this good filtration,

    N tensor_(C_e) D_e!=0 iff GKdim_(C_e) N=e.

Indeed, a vector without a nonzero C_e-annihilator embeds C_e into N and
forces growth dimension at least e. Hence dimension below e kills the
localization. Conversely, zero localization gives a nonzero annihilator c_i
for every member v_i of a finite generating list. Each cyclic v_i C_e is a
quotient of C_e/c_i C_e. Additivity of degree in the graded domain gives

    gr(c_i C_e)=symbol(c_i) B.

These cyclic quotients have dimension at most e-1, and the same holds for
their finite sum. This proves the equivalence. Finite C_e generation also
gives finite right-D_e dimension after localization. The bimodule identity
T_e=R tensor_(C_e) D_e identifies this with N tensor_R T_e on the correct side.

Every finitely generated R-module of dimension below e is killed by T_e,
even without normalization. Otherwise a vector nontorsion over C_e would
embed C_e and force Bernstein growth at least e. Tensor products commute
with directed unions, so the functor also kills every module locally of
Bernstein dimension below e.

## 5. Categorical detection and changing charts

Let Q_e be the Gabriel quotient by modules locally of Bernstein dimension
below e. On finitely generated modules its kernel is exactly dimension
below e: good filtrations make this a Serre class, and its directed-union
extension is hereditary localizing. The exact Ore tensor functor factors
through Q_e by Section 4.

A cokernel of a morphism into Q_e(M_i) is Q_e(N) for a quotient N of M_i,
by the Gabriel subobject correspondence. Sections 3--4 therefore imply

    a map into Q_e(M_i) is epic iff its localized map is epic.

Moreover Q_e(M_i) has finite length. Every nonzero subquotient has nonzero
localization by the same detection result. Each strict subobject inclusion
therefore changes the localized D_e dimension by at least one, bounding
chain lengths by dim_(D_e)(M_i tensor_R T_e). This argument uses Bernstein
dimension throughout, without identifying it with ordinary GR dimension.

Categorical generators become actual generators of the finite-dimensional
T_e-module, and offsets become actual vectors. The controlled chart-source
construction consequently returns original-ring sources for these tests.
Representing external categorical maps still requires their roof data.

This also permits different normalizations during descent. If a chart
normalizing R/I kills R/(I+gdL R), then this quotient has dimension below e
by Section 4. Every new weight-e chart, including one chosen to normalize
R/J, kills it by universal lower-dimensional vanishing. Thus in the J-chart
the image of gdL generates the cokernel of fd, and fdL=0 modulo J supplies the
activated-pencil relation. Old tests remain assertions in Q_e independent
of their coordinate realization. Different weights may use different
normalizations and the simultaneous source construction.

## 6. Computing finite chart models

Assume k has effective arithmetic and equality, and finite filtered
presentations with effective Weyl/PBW Groebner operations are supplied.
The following procedure terminates.

1. Compute gr M_i using a Bernstein-compatible filtered or homogenized
   presentation. Enumerate rational big-cell parameters with det A!=0.
   In each candidate coordinate system test finite-dimensionality of
   gr M_i/B_+gr M_i by commutative module Groebner reduction. Section 2
   guarantees a successful candidate.
2. Retain the quotient bases and their reduction expressions. Lift them
   to C_e-generators of M_i. To express a requested vector, reduce its
   principal symbol using these expressions and recurse on strictly smaller
   degrees; subtracting the lifted combination then lowers filtration degree.
3. Compute the R-syzygies of this generating list from the given module
   presentation. Intersect that syzygy module with C_e^b using a PBW block
   elimination order placing complementary partials above C_e-monomials.
   If a leading monomial divides a C_e-only term, it is C_e-only, and
   elimination makes its whole basis element C_e-only. Reduction therefore
   uses only C_e-only quotients and yields a finite C_e-presentation.
4. Tensor this presentation with D_e and use noncommutative Gaussian
   reduction to obtain a right-D_e basis. Compute remaining partial actions
   first on the C_e-generating list by the filtered reductions, then extend
   to rational coefficients by the derivation rule.

The elimination order in step 3 need not preserve Bernstein degree; it is
distinct from the filtered order in step 1. Weyl commutators are constants,
so the block order is an admissible solvable PBW order.

Fraction arithmetic in D_e can use PBW intersections cC_e intersect dC_e,
retaining the nonzero common multiple and its multipliers. Ore existence
makes this intersection nonzero. These witnesses give common right
denominators, arithmetic and equality; inversion swaps numerator and
denominator. The module actions are differential rather than D_e-linear:

    delta(c^(-1))=-c^(-1)delta(c)c^(-1),
    (v a)partial_j=(v partial_j)a-v delta_j(a).

Thus the output consists of coordinates, finite C_e-presentations, finite
D_e bases and actions, with symbolic reduction identities. The use of these
models in the two-call recursion is described in
[the effective Weyl algorithm](effective-weyl-algorithm.md).

## 7. Source degree and the applicable strata

In normalized coordinates the remaining differential order of p=ab satisfies

    mu=ord_remaining(ab)<=deg_B(ab)<=deg_B(a)+deg_B(b).

For a surviving test of right-D_e dimension r>=1,
[the differential chart-source theorem](controlled-chart-sources.md)
returns H in the original Weyl algebra with

    deg_B H<=mu+2r-2.

Its partial words and central linear coordinate have Bernstein degree one;
symplectic linear changes preserve that degree. Coefficient-division
inverses used in computing the model do not occur in this H.

For 0!=I proper, a principal right ideal dR contained in I gives
dim(R/I)<=2n-1 because gr(R/dR)=S/(symbol d).
[Bernstein's inequality](https://mathweb.ucsd.edu/~nwallach/WeylAlgebra.pdf)
gives
dim(R/I)>=n. Thus every nonzero torsion stratum needed here lies in the
range of the theorem and has at least one remaining partial.
