# Explicit compression at primitive polynomial denominators

31 October 2026. Standalone written derivation. This note does not use S1 for arbitrary operators, the filtered Stafford theorem, prime torsion absorption, tensor rank preservation, or the finite-coefficient generator theorem. Its field argument is elementary finite-support D-module theory; its coefficient argument is the classical Dixmier lemma, proved below. Historical novelty and independent review remain open.

All modules are RIGHT modules. Let C be a nonzero commutative Q-algebra and R=A_1(C)=C<t,p>/(pt-tp-1). Coefficients in C commute with t,p. A polynomial d=sum a_j t^j is primitive when its coefficients generate C. A displayed differential order is degree in p in left-coefficient normal form.

## 1. Explicit cyclic column: necessary and sufficient condition

**Theorem.** Let d in C[t], let D>=1 be an integer bounding its degree, and let r>=2. Put

    v=(1,p^D,p^(2D),...,p^((r-1)D))^T.

Then

    (R/dR)^r = (v+dR^r)R

if and only if d is primitive. In particular, for primitive d there are U,V in R such that

    1=dU+p^D dV.                                             (1)

The same source p^D works for any finite collection of primitive polynomials of degree at most D, with separate U,V. No restriction on the dimension, nilpotents or Noetherianity of C is imposed. Only the cyclic column/source is explicit in this theorem; the proof does not provide a small uniform bound for all reconstruction cofactors.

If d specializes to a nonzero constant, its principal quotient is zero and the assertion is immediate. The bound D is allowed to exceed the actual degree, so degree drops in coefficient families cause no exception.

### 1.1 Proof over an algebraically closed characteristic-zero field

Let the coefficient field be K and write d=c product_alpha (t-alpha)^(m_alpha), with total degree n>0. For each root alpha let S_alpha=K[z], with right action

    f t=f'+alpha f,       f p=z f.

These actions satisfy the RIGHT-module Weyl relation. Each S_alpha is simple: repeated application of t-alpha takes any nonzero polynomial to a nonzero constant, and p generates all polynomials. Its R-endomorphisms are scalars, since commuting with p means multiplication by a polynomial and commuting with t forces that polynomial to be constant. Distinct roots give nonisomorphic simples: t-alpha is locally nilpotent on S_alpha, while it is invertible on S_beta for beta!=alpha.

There is an isomorphism

    R/dR -> direct_sum_alpha S_alpha^(m_alpha),
    1+dR |-> (z^j)_(alpha,0<=j<m_alpha).                      (2)

Here is an explicit check, avoiding a general Kashiwara theorem. Right K[p]-normal forms on the left are sum_(i=0)^(n-1) t^i f_i(p). In (2) their coefficient matrix is

    W_(alpha,j),i(z)=(d/dz+alpha)^i z^j
      =sum_(k=0)^j binom(j,k) z^(j-k) (i)_k alpha^(i-k).

The convention is (i)_k=0 for k>i, including the corresponding term at alpha=0. For each root, the triangular matrix binom(j,k)z^(j-k) has diagonal one. The remaining matrix is the confluent Vandermonde/Hermite-interpolation matrix, hence invertible over K. Thus W has nonzero constant determinant and is invertible over K[z], proving (2).

In r copies of (2), the column v has, for each fixed alpha, components

    z^(iD+j),       0<=i<r, 0<=j<m_alpha.

They are linearly independent over K, since m_alpha<=n<=D. In a finite direct sum of copies of pairwise nonisomorphic simple modules, a vector generates precisely when its components in each simple type have no nonzero linear relation over the endomorphism division ring. To verify this criterion, a proper cyclic submodule has a nonzero simple quotient of its complementary semisimple summand; a homomorphism to that simple module gives just such a relation. Conversely any relation defines a nonzero homomorphism killing the vector. Thus v generates. A faithful field extension proves the assertion over any characteristic-zero field as well.

### 1.2 Passage to arbitrary commutative coefficients

Retain the coefficients a_j of d and a finite primitive witness sum a_j b_j=1 in a finitely generated Q-subalgebra C_0 of C. Define

    N=A_1(C_0)^r / (d A_1(C_0)^r + v A_1(C_0)).

This module is finitely generated. Extend Q faithfully to an uncountable algebraically closed field Omega of characteristic zero. The algebra A_1(C_0 tensor_Q Omega) is finitely generated over Omega and consequently has countable Omega-vector-space dimension. If N tensor_Q Omega were nonzero, it would have a simple quotient L. Its endomorphism ring is Omega by the classical Dixmier lemma. Therefore the central coefficient algebra C_0 tensor_Q Omega acts on L through a character to Omega. In this coefficient fibre d is a NONZERO polynomial, because its primitive witness survives, and Section 1.1 says N has zero fibre. This contradicts the quotient L. Hence N tensor_Q Omega=0; faithfulness gives N=0. Right-exact base change C_0->C proves the desired generating equality. No flatness of C over C_0 is assumed.

For completeness, the Dixmier lemma used here has a short proof. For a countable-dimensional simple module over an uncountable algebraically closed field, Schur's lemma makes its endomorphism ring a division ring. A nonscalar endomorphism theta would be transcendental over the field. For any nonzero w, the vectors (theta-lambda)^(-1)w, indexed by field elements lambda, would be linearly independent: multiply a finite proposed relation by the product of the distinct theta-lambda and use that a nonzero polynomial in theta is invertible. This is an uncountable independent set in a countable-dimensional space, a contradiction. Thus every endomorphism is scalar. This standard argument is not claimed as new.

### 1.3 Necessity and the scalar identity

If d is not primitive, reduce at a maximal ideal containing all its coefficients. The supposed cyclic column would generate A_1(k)^r, impossible for r>=2 after extending to the quotient division ring. This proves necessity.

For r=2, generation of (0,1) supplies an element z with z=dV and p^D z=1 modulo dR. Thus 1=dU+p^D dV, in exactly the displayed order. Conversely any scalar identity of this form forces primitive content by reduction at a maximal coefficient ideal.

## 2. Polynomial denominators and exact coefficient packing

Primitive polynomials are closed under multiplication, as is checked in every coefficient residue field. They are non-zero-divisors in C[t] by McCoy's classical lemma. One elementary proof of that lemma chooses a nonzero polynomial g of least degree with fg=0: the highest coefficient of f annihilates g by minimality, then descending through the coefficients of f proves that a nonzero coefficient of g annihilates every coefficient of f. This is impossible if f is primitive. Leading p-coefficients then show that such polynomials are regular on both sides in R.

Their set S is bilateral Ore. For an operator a of order k, the product rule gives

    a s^(k+1) in sR.

The adjoint t->t, p->-p gives the other side. More generally,

    ord(a)<=k  ==>  a d^(L+k) in d^L R                       (3)

for any polynomial d and L>=1. Indeed every derivative of d^(L+k) of order at most k remains divisible by d^L. This does not require d to be square-free.

**Explicit packing corollary.** Suppose c_1,...,c_r in a right R-module have a common primitive polynomial annihilator b, of degree at most B>=1. Then

    sum_i c_i R = (sum_(i=1)^r c_i p^((i-1)B)) R.             (4)

Apply the explicit cyclic-column theorem to the surjection (R/bR)^r -> sum c_i R. For r=1 the assertion is tautological. This is a formula for the generator, not merely an existence statement.

In particular let J be a right ideal generated by w_1,...,w_r and containing d^L, with d primitive of degree <=D and ord(w_i)<=k. For B>=max(1,D(L+k)), (3)-(4) give

    J=d^L R+gR,       g=sum_(i=1)^r w_i p^((i-1)B).           (5)

Both generators are explicit. The bound ord(g)<=k+(r-1)B is deliberately simple rather than optimal. No application of a general two-generator theorem is hidden in (5).

## 3. A sharp order boundary, and what it does not imply

For d=t^m over a characteristic-zero field, every H of differential order k<m has Ht^m in tR, by the product rule. Hence

    t^mR+Ht^mR != R       when ord(H)<m.

Theorem (1) gives a certificate with H=p^m. Thus the minimum possible SOURCE order at this anchor is exactly m. There can be no absolute differential-order bound for all scalar same-divisor certificates.

This is NOT a lower bound for differential isomorphisms of arbitrary vector bundles. Different operator problems have different order invariants. In particular it does not contradict the uniform order-four completion for central unimodular rows in [commutator completion](commutator-completion-2026-10-31.md).

## 4. Scope, provenance and effective boundary

The explicit exponent separation is classical finite-support/cyclic-vector mathematics over a field; the uncountable-field argument is Dixmier's lemma. The new work here is the exact statement, its self-contained arbitrary-coefficient proof, and its use as a shorter independent input for the repository's geometric and Bott constructions. No historical first-discovery claim is made.

The conclusion covers arbitrary primitive polynomials in ONE coordinate, not arbitrary differential-operator anchors, arbitrary prime-ring TA, finite characteristic, or arbitrary prescribed full nonpolynomial tails. Over a computably presented coefficient ring, reconstruction cofactors can be found by enumerating finite PBW certificates (or appropriate noncommutative ideal algorithms); this observation is not a complexity bound.

Related classical sources: Bellamy, *Module structure of Weyl algebras*, https://doi.org/10.1112/jlms.70373 (holonomic cyclicity versus the stronger torsion conjecture); Etingof et al., *Introduction to Representation Theory*, Problem 2.3.18 (Dixmier's lemma); McCoy, *Remarks on Divisors of Zero*, Amer. Math. Monthly 49 (1942), 286-295, https://doi.org/10.1080/00029890.1942.11991226. Every implication needed above is written out; literature attribution is not a substitute for a proof.