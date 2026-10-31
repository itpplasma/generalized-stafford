# The excluded top-dimensional endpoint in Bellamy's Question 7.3

31 October 2026. This is a short scope correction, not a claim to solve the
intended family of simple-module existence problems. It does not use Stafford
compression or any new module-generator theorem.

The published version of Bellamy, *Module structure of Weyl algebras*,
JLMS 113 (2026), e70373, page 13, Question 7.3, includes the endpoint
`0 <= i <= (dim L)/2` in its proposed simple-module dimensions
`GKdim(M_i)=(dim L)/2+i`. Both the publisher's HTML and the published PDF
were checked on 31 October 2026:

- https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70373
- https://eprints.gla.ac.uk/372520/2/372520.pdf

That top endpoint is impossible already for the Weyl algebra. The likely
intended positive-dimensional range has a strict upper inequality; this
interpretation has not been confirmed with the author. No correspondence was
sent, and the published text has not been altered.

## 1. The elementary upper bound

Let U be a filtered k-algebra with exhaustive nonnegative unital filtration,
finite-dimensional filtration pieces, and actual associated graded algebra
G a connected finitely generated commutative domain of dimension N>0.
Then every nonzero simple right U-module M satisfies

    GKdim M <= N-1.

Indeed M is cyclic, say M=U/J. The ideal J is nonzero. Otherwise U itself
would be simple as a right module and hence a division ring. But G has a
positive-degree element, which lifts to a nonzero positive-degree element of
U. Additivity of nonzero filtration degrees prevents that lift from having a
right inverse. Thus U is not a division ring.

Choose 0 != d in J. Since J is proper and F_0 U=k, d has positive degree.
With the induced filtration, multiplication by d is strict up to its degree
shift, because G is a domain. Therefore

    gr(U/dU)=G/(sigma(d)).

The homogeneous nonzero nonunit sigma(d) cuts a proper closed subset of the
affine domain Spec G. Its dimension is at most N-1. The quotient filtration
and finite-type commutative symbols identify this dimension with
GKdim(U/dU); the surjection U/dU -> M gives the required upper bound.
The left-module proof is identical. This is standard filtered dimension
reasoning, not an additional Stafford theorem.

## 2. Consequence for the literal question

For U=A_n(C), n>=1, the Bernstein symbols form a polynomial domain of
dimension 2n, so every simple module has GK dimension at most 2n-1.
The unique symplectic leaf of C^(2n) is quantized by U itself, and U is simple,
so every nonzero simple module has annihilator zero. Consequently the
`i=n` case of the displayed Question 7.3 would demand a simple module of
dimension 2n, which cannot exist.

This gives a negative answer to that literal inclusive-endpoint formulation.
It does not establish existence for the remaining dimensions. For positive
leaf dimension 2n, the plausible range to investigate is

    0 <= i < n,

with the zero-dimensional leaf handled separately. The proof above does not
assert this is the correct range for every primitive quotient with singular
or nonreduced actual symbols. The domain hypothesis is explicit.

## 3. Effect on this repository's programme

The live plan should distinguish three claims:

1. The printed full-dimensional endpoint is excluded already in the classical
   Weyl example.
2. Existence in the remaining possible dimensions is a separate question and
   is not proved by cyclicity, two-generation, or cancellation.
3. Bellamy's support, leaf-quantization, Ext-finiteness, canonical-simplicity,
   and quantum/Poisson isomorphism questions retain their separate scopes.

This correction is useful for avoiding an impossible target. It should not
be counted as a major new theorem, a resolution of the intended geometric
question, or evidence of historical priority.
