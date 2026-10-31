# A uniform theorem for arbitrary-coefficient geometric operator families

Research derivation, 31 October 2026. The proof composes the existing filtered, tensor-localization, rank-preservation and cancellation theorems, with a finite-coefficient descent written below. It removes the honest Z-grading requirement of the earlier arbitrary-base theorem in the UNTWiSTED coefficient case. Azumaya coefficients are handled separately for Weyl algebras in [Artinian cancellation](artinian-cancellation-2026-10-31.md). This is a written theorem with explicit dependencies, not an independent audit or a novelty/Lean claim.

## 1. A single hypothesis package

Let k be a characteristic-zero field. Let A != k be a nonzero simple unital k-algebra with Z(A)=k. Give A an exhaustive nonnegative multiplicative k-filtration containing 1 in degree zero. Assume its ACTUAL associated graded algebra G is a commutative finitely generated geometrically integral k-algebra. No connectedness, local finiteness of the filtration pieces, or honest grading on A is required.

Let C be ANY nonzero commutative k-algebra and R=A tensor_k C. For a maximal ideal m of C, set

    A_m=A tensor_k kappa(m),       D_m=Frac(A_m),
    r_m(M)=dim_(D_m)(M tensor_R D_m),
    q(M)=max_m r_m(M).

The maximum exists for finitely generated M. The fibre algebras A_m are Noetherian domains, as follows from their geometrically integral affine symbol algebras. Tensor extensions of finite projective modules have integer fibre ranks, possibly varying.

**Theorem.** Under these hypotheses:

(a) Every finitely generated right R-module M satisfies

    q(M) <= mu_R(M) <= q(M)+1.                               (1)

For q>=q(M)+1, arbitrary offsets b_i in M and primitive coefficient tails s_i in R admit generators b_i+y_i s_i. Primitive means that the coefficients in any k-basis of A generate C.

(b) The primitive elements form a full bilateral regular Ore set S. Every finitely generated S-torsion module has a generator in every prescribed coset b+Ms, s in S.

(c) Every finite projective of constant fibre rank r>=1 has

    P = R^(r-1) direct_sum I,

where I is a two-generated projective right ideal containing a primitive element.

(d) Every finite projective P with r_m(P)>=2 at all maximal m cancels arbitrary common finite projective summands. The ranks need not be constant. Equality in K0(R) therefore determines these projectives up to isomorphism.

(e) Left and right Bass stable range of R are exactly two.

The same generator statements hold on the left. These are algebraic statements, with no bounded-order, analytic norm or algorithmic complexity claim. In particular (1) does not imply that every ideal of this generally NONSIMPLE R is two-generated.

## 2. Finite-type structural input, checked without Stafford conclusions

For every field extension L/k, tensoring the filtration is exact and gives gr(A_L)=G tensor_k L, a commutative affine domain. Thus A_L is a bilateral Noetherian domain. Simplicity of A and Z(A)=k give simplicity of A_L by the finite bimodule-density coefficient extraction used in [tensor content localization](tensor-content-generation.md). This assertion uses actual coefficient extraction, not the generally false claim that arbitrary tensor products of simple algebras are simple.

For any finite-type commutative k-algebra E, the tensor filtration gives gr(A tensor_k E)=G tensor_k E, a commutative affine algebra of finite Krull dimension. Therefore A tensor E is bilateral Noetherian and has finite integer module Krull dimension by the existing filtered comparison. Every selected principal quotient has finite integer dimension.

A contains a transcendental element tau. If every element had filtration degree zero, then G=A would be commutative and simple with centre k, forcing A=k. Otherwise take tau of positive degree. Additivity of nonzero degrees in the domain G makes the powers of tau linearly independent over k.

These checks supply every hypothesis of finite-type content localization and [tensor rank preservation](tensor-rank-preservation.md): full regular primitive denominators, division residues, open rank loci, and rank preservation by all sufficiently high powers of tau. The finite-type relative torsion theorem supplies prescribed torsion compression. The same facts hold for A^op, whose actual symbols are again G and whose centre is k. Thus the primitive set is bilateral Ore and left compression holds as well; an anti-involution of A is NOT required.

Consequently the existing relative generation, Serre-splitting and [Artinian cancellation](artinian-cancellation-2026-10-31.md) theorems apply over every finite-type E. For cancellation their residue matrix sizes are all one. This is the entire substantial upstream input of the present note.

## 3. All-prime rank openness

For a finite matrix H over A tensor E, the normalized rank at a prime p is its rank over Frac(A tensor kappa(p)). Its upper-threshold loci are open on Spec E, not only on MaxSpec E.

Indeed localize the coefficient algebra at p. The ideal pE_p has finite central generators, and the residue operator ring has commutative affine domain symbols and is Noetherian. The central-ideal Ore lemma and coefficientwise Krull intersection give the local regular fraction ring. Gaussian elimination follows residue pivots there. Its two inverse identities use finitely many operator numerators, central denominators and equality witnesses. For each inverted numerator choose one coefficient outside p. After clearing finitely many central denominators, their product defines a principal neighbourhood on which the SAME certificate remains invertible. This is exactly the finite Gaussian-chart proof in tensor rank preservation, with p maximal in E_p; no finite-type residue field over k is necessary.

Extending a coefficient field preserves these ranks: A_L embeds in A_K for L subset K and both are domains. Every nonzero denominator remains nonzero, so their quotient division rings embed. Tensoring finite-dimensional vector spaces over the smaller division ring preserves rank. Thus a model's rank conditions pull back to the actual coefficient ring.

For a projective idempotent e of size N, both ranks of e and 1-e have open upper-threshold loci and sum to N. Hence projective rank is locally constant on Spec E. We use either the open inequality rank(e)>=2 or the open equality rank(e)=r as appropriate.

## 4. Finite witnesses force an entire coefficient model into a good open

Let E subset C be finite type and let an open G subset Spec E contain the contractions of all maximal ideals of C. Its inverse image is open and therefore contains every prime of C. Principal opens D(f_i) subset G cover Spec C after pullback. A finite subfamily and a coefficient identity

    sum_i c_i f_i=1,    c_i in C,

exist by quasi-compactness. Replace E by E[c_i]. Its ENTIRE spectrum maps into G. Rank conditions then hold at all primes of the enlarged model. This avoids the false assumption that maximal ideals contract to maximal ideals, and does not require C to be flat over E.

Primitive coefficients also have finite witnesses: if s has content C, finitely many coefficients and their unit-ideal expression suffice. Retain them in E, and s is primitive already in the model. A finite collection of elements, idempotents, maps and inverse identities can always be retained together because A tensor_k E embeds in A tensor_k C.

## 5. Generation without finite presentation

First let M=coker(H:R^h -> R^p) be finitely presented. Descend H to a finite-type model E. The cokernel rank bound <=q(M) is an all-prime open by Section 3. Force the entire model into this open by Section 4. Finite-type generation gives q(M)+1 generators there, and right exact base change gives them in M. Tensoring any generating surjection with D_m gives the lower bound in (1).

For a merely finitely generated M, write M=R^p/K. At each maximal coefficient fibre, finitely many ACTUAL elements of K span a relation image of sufficiently large rank to give cokernel rank at most q(M). Each such finite relation list has an all-prime open good locus by Section 3, after retaining its coefficients. These loci cover all maximal ideals, hence all primes, of C. Quasi-compactness selects finitely many lists. Their concatenation produces a finitely presented cover M' -> M with q(M')=q(M). Apply the preceding argument to M'. This does not assume K finitely generated.

For the affine assertion, lift all offsets to R^p before taking M'. Retain their finite coordinates and primitive witnesses for the tails in the coefficient model. The finite-type affine theorem then supplies the required corrected generators, and their equality passes to M. No flatness or algorithmic efficiency is inferred.

## 6. The denominator and projective assertions

Every finite list of primitive elements belongs to the primitive set of some finite-type model, by its retained coefficient witnesses. Regularity of these elements in R follows by placing a hypothetical zero product in such an embedded model. Fullness and both Ore equations are finite identities in that model, hence hold in R. This proves (b)'s structural assertion.

For a finite S-torsion module C', choose its finite generators, common primitive annihilators, offset, and tail. Take a finitely presented module with those generators and just their stated annihilator relations; it is S-torsion and maps onto C'. Its finite data descend to a good model. The finite-type affine torsion theorem supplies the generator and witnesses, which descend to the required statement for C'. Alternatively apply the scalar criterion to fixed-anchor identities descended with their primitive witnesses.

For (c), descend an idempotent for P and force the open equality rank(P)=r to hold at every model point. Finite-type relative Serre splitting provides the isomorphism with R_E^(r-1)+I_E, where I_E is a projective two-generated ideal containing a primitive element. Retain the finite localized inverse-frame identities for its embedding in R_E. After base change all their denominators remain regular. Since a projective over R embeds in its regular localization, these identities still make the ideal map injective. Its image is the required ideal I, still two-generated and containing the retained primitive element. Arbitrary base change was NOT assumed to preserve an ideal inclusion merely because the original ideal was projective.

For (d), descend the projective idempotents and the given stable isomorphism with its inverse. Force rank(P)>=2 on the whole model. Finite-type Artinian cancellation supplies an isomorphism and inverse; base change preserves these identities. The shared summand's rank need not be constant.

## 7. Stable range: upper and lower bounds

Take P=R^2 in the unimodular-correction argument of Artinian cancellation. This gives left stable range <=2 over finite-type models; row data and their unimodularity witness descend to such a model for arbitrary C. Applying the same argument to A^op gives right stable range <=2.

For the lower bound choose d in A of positive filtration degree. The common filtered Stafford theorem supplies F_0 with dA+F_0dA=A. Replace F_0 by F=F_0+d^N, for N sufficiently large. This does not change the right ideal, because d^(N+1) belongs to dA, and makes deg(F)>0. The pair (d,Fd) is therefore right unimodular. At any coefficient residue field L, degrees still add in gr(A_L), and

    d+Fd h

has positive degree for every h in A_L: if h=0 this is d, and otherwise the second term has strictly larger degree than the first. It has no right inverse. Thus the pair cannot be shortened in R, since a right inverse would survive in A_L. The left lower bound follows by the same argument for A^op. Both stable ranges are exactly two.

This argument needs the simplicity/S1 input only for the fixed pair in A, not an S1 assertion for every nonzero element of the nonsimple coefficient extension R.

## 8. Applications and limits

Examples of A satisfying this package include:

* D_k(X) for a smooth geometrically integral positive-dimensional affine variety with constants k;
* simple affine PBW twisted differential-operator algebras on such a variety, via the symbol-contraction adapter;
* simple filtered quantizations with geometrically integral affine commutative symbols and centre k (in particular the supported conic complex cases);
* the verified Laurent-Euler family with polynomial/Laurent commutative symbols.

The Weyl case is a specialization, not an extra proof. Integral but not geometrically integral varieties require their own constant-field/connected-component checks. A central coefficient extension is a family of a FIXED algebra: this note does not treat arbitrary parameter-varying commutation relations, nonsimple members of a deformation family, or arbitrary Azumaya twists of A.

For projective coefficient modules E,F, stable equivalence gives stable equivalence after tensoring with A. Their fibre dimensions are the ordinary coefficient ranks. Therefore same-rank coefficient bundles of rank >=2 become actually equivalent over A tensor C. This includes smooth coefficient rings, but says nothing about preserving operator order, adjoints, boundary conditions or analytical norms. An isomorphism K0(C)->K0(A tensor C) is NOT asserted here; the algebra's own K0 classification and any classical comparison are separate statements.

The proof adds finite-model descent and applications to existing lemmas. Its mathematical novelty must be assessed against classical Stafford/Warfield generator and cancellation theory, rather than inferred from the number of corollaries. The unrestricted prime-ring TA and transfinite-descent problems are not solved.
