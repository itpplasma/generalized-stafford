# Bass stable range two after one Weyl pair

Research deduction, 31 October 2026. This is a short consequence of the new [relative unimodular-correction theorem](relative-cancellation-2026-10-31.md), conditional on its explicitly consumed rank-preservation and left torsion-compression producers. It is not an independent audit of those producers. No historical priority, new Lean verification or independent review is claimed.

## 1. Exact statement

Let C be a nonzero commutative Q-algebra and n>=1. For the ordinary Weyl algebra R=A_n(C), with its variables commuting with C, the written argument gives

    left Bass stable range(R) = right Bass stable range(R) = 2.

Here right stable range at most two means that, whenever

    aR+bR+cR=R,

there are u,v in R such that

    (a+cu)R+(b+cv)R=R.                                      (1)

The left-handed version reverses the factors. The coefficient algebra need not be Noetherian, reduced, integral, finite-dimensional, or finite-type. This is algebraic Bass stable range, NOT topological stable rank of an analytic completion.

## 2. Upper bound: the free rank-two specialization

First suppose C is a finitely generated commutative Q-algebra. The Weyl adapter in [relative cancellation, Section 6](relative-cancellation-2026-10-31.md#6-weyl-algebras-over-finite-type-coefficient-rings) verifies the division-residue detection, exact localized counts, Noetherian rank topology, RP and left prescribed torsion compression used there.

Take P=R^2. A left-unimodular column (a,b,c) has a witness

    alpha*a+beta*b+gamma*c=1.

It is the unimodular element ((a,b),c) of P direct_sum R. The relative unimodular-correction theorem produces u,v in R for which (a+uc,b+vc) is left unimodular. This is exactly left stable range at most two. No general projective classification theorem is needed for this specialization.

The anti-involution fixing C and x_i and sending partial_i to -partial_i transports this conclusion to (1), proving the right bound as well.

For arbitrary C, take any unimodular row/column and its finite witness. All coefficients in those finitely many Weyl elements lie in a finitely generated Q-subalgebra C_0 of C. PBW embeds A_n(C_0) in A_n(C), so the unimodularity identity already holds in A_n(C_0). Obtain the correcting coefficients there and extend them to C. Unlike the more general projective cancellation descent, this free-module specialization needs no additional constant-rank witness: P=R^2 is already free over every coefficient model.

## 3. The lower bound has an elementary witness

The row

    (x_1, partial_1*x_1)

is right unimodular, since

    x_1*(-partial_1)+(partial_1*x_1)*1=1.

It cannot be reduced to a one-element right-unimodular row. Indeed choose a maximal ideal m of C and pass to the characteristic-zero field k=C/m. If some h in R made x_1+partial_1*x_1*h right invertible, its reduction would be right invertible in A_n(k). But if h_bar=0, that element has Bernstein degree one; if h_bar!=0, its degree is degree(h_bar)+2, since the degree-one first term cannot cancel its leading term. Nonzero degrees add in A_n(k), so a positive-degree element cannot have a right inverse. This is a contradiction.

Thus right stable range is not one. The anti-involution gives the corresponding left conclusion. Combined with Section 2, both are exactly two.

This lower-bound proof is independent of all generalized Stafford producers. The substantive new-scope input is the upper bound in Section 2.

## 4. Consequences and boundaries

Every unimodular row of length at least three can be reduced, by the usual elementary shear argument, to a coordinate row. Therefore stably free modules of rank at least two are free, and every stable K1 class has a two-by-two matrix representative. These are standard stable-range consequences; they should not be presented as separate novel theorems.

The result does not imply that every ideal of R is two-generated. For example, central coefficient ideals can require arbitrarily many generators in C; the relative module theorem measures their fibre sizes rather than suppressing them. Nor does stable range two assert that every projective is free, rank-one cancellation, small global dimension, or injectivity of GL_2/E_2 -> K1.

The case n=0 is deliberately excluded. The assertion concerns adjoining at least one canonical noncommuting pair. The positive-characteristic ordinary Weyl algebra and all-divided-power operator rings have different structures and are outside this deduction.

For smooth or continuous function coefficient algebras, the same algebraic statement applies, but it does not preserve differential order, norms, self-adjointness or physical boundary conditions.

## 5. Attribution and verification boundary

For a characteristic-zero FIELD, stable range two is classical Stafford theory. Bellamy's survey explicitly recalls the stronger prescribed-tail three-to-two reduction for ideals: G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), e70373, Theorem 3.1; https://arxiv.org/html/2510.19344v2.

The exact arbitrary-commutative-coefficient formulation requires comparison with Stafford's general generator/stable-range literature before novelty is asserted. Searches did not establish priority. The proof here isolates the statement and its dependency chain: tensor RP and bilateral relative torsion compression -> free rank-two affine correction -> stable range two; the lower bound is the explicit row above.

Section 5 of the relative-cancellation note previously withheld a stable-range assertion. The present free-module specialization supplies precisely the additional short deduction; it does not extend that note to arbitrary module or matrix-residue settings.
