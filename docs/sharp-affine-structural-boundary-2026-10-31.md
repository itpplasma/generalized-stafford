# Sharp structural boundaries for the universal affine Stafford identity

31 October 2026. Baseline inspected: main at `3afc09a54578234e44bff4b28c13633f2cec5dc7`, including the two parallel source-selection/exchange issues and the current PLAN.

**Status.** Sections 1 and 3 are unconditional structural arguments. Section 2 combines the new necessary condition with the EXISTING direct-quotient producer, retaining its proof/review status. Sections 4-5 give genuine counterexamples and sharp numerical bounds. This does NOT settle the universal identity inside arbitrary simple right Noetherian rings, and does not turn a failed proof technique into a counterexample. PLAN.md remains the live authority. No independent human review, new Lean verification, or historical novelty claim is made.

All rings are nonzero, associative and unital. Modules are right modules. Regular means a non-zero-divisor on both sides. Define Aff(R) to mean

    for every regular d, every a != 0 and every B,
    there exist H,U,V in R with 1 = dU + (B+Ha)dV.

The requirement that a be merely NONZERO, rather than full or componentwise nonzero, is essential to the structural classification below.

## 1. An unconditional simplicity obstruction

**Theorem 1.** Let R be a semiprime right Goldie ring. If Aff(R) holds, then

    R is simple, OR R is semisimple Artinian.

Consequently EVERY nonsimple, non-Artinian semiprime right Goldie ring is an actual counterexample to the universally quantified affine law. No dimension, field, characteristic or Noetherianity hypothesis is used in this necessity theorem. The theorem does not assert the converse for arbitrary simple rings.

The semisimple Artinian exception is real: every regular element there is a unit, so Aff(R) holds with U=d^{-1}, V=0, independently of H,a,B.

### Lemma 1.1: fullness of every regular element

For a semiprime right Goldie ring R, the following are equivalent:

1. Every regular d is full, meaning RdR=R.
2. R is a finite direct product of simple right Goldie rings.

**Proof.** Suppose 1. For any two-sided ideal J, its left and right annihilators agree; write K=Ann(J). For completeness, if xJ=0, the two-sided ideal JxR has square zero, so semiprimeness gives Jx=0. The opposite argument proves the reverse implication. Also J intersect K=0, since this intersection is an ideal with square zero.

The ideal J+K is essential as a right ideal. Indeed, if a right ideal L has zero intersection with J+K, then LJ is contained in L intersect J and is zero. Therefore L is contained in the left annihilator K, and hence L=0. Goldie's regular-element theorem now supplies a regular d in J+K. Since d is full and J+K is two-sided, J+K=R.

Thus every two-sided ideal has a complementary two-sided ideal, giving a central-idempotent decomposition. Repeatedly split any nonsimple factor. Each split increases the number of nonzero independent right ideals, so finite right uniform dimension forces termination. The result is a finite direct product of simple rings. The factors inherit the right Goldie conditions.

Conversely, in a finite product of simple rings, a regular element has a nonzero component in every factor. Each component generates its entire factor as a two-sided ideal, so the element is full. QED.

### Proof of Theorem 1

Apply Aff(R) with a=1 and B=0. The identity 1=dU+HdV puts 1 in RdR, so every regular d is full. Lemma 1.1 gives

    R = R_1 x ... x R_m

with each R_i simple right Goldie. If m=1, R is simple and there is nothing further to prove.

Suppose m>=2. Fix a factor i and any regular s in R_i. Let d have component s at i and identity components elsewhere. Let a=1-e_i, where e_i is the central idempotent of that factor, and take B=0. Then d is regular and a is nonzero, but the i-component of HadV is zero. Aff(R) implies

    1_i = s U_i.

Regularity makes this right inverse two-sided: s(U_i s-1_i)=0. Hence every regular element of R_i is a unit. By Goldie's theorem its classical quotient is simple Artinian; since its denominators were already units, this quotient equals R_i itself. All factors are therefore simple Artinian, and R is semisimple Artinian. QED.

### Explicit counterexample extraction

The proof yields a complete negative-case split, not only an abstract implication.

* If some regular d is not full, use that d with a=1, B=0. Both summands always lie in the proper ideal RdR.
* Otherwise Lemma 1.1 splits R into simple factors. If R is nonsimple and not Artinian, some factor has a regular nonunit s. Use the padded d and a=1-e_i above. A certificate would give a right inverse to s, which is impossible.

For PRIME right Goldie rings the necessity is even shorter: a nonzero proper two-sided ideal J contains a regular d by Goldie's theorem. Then dU+HdV belongs to J for every H,U,V, so it cannot be 1. Thus in the prime class Aff(R) forces simplicity, without an Artinian exception beyond the simple Artinian case.

## 2. An exact if-and-only-if boundary in the current producer's ambient class

**Theorem 2.** Let R be semiprime right Noetherian, containing an infinite central field. Suppose R/dR has finite integer right Gabriel--Rentschler dimension for every regular nonunit d. Then

    Aff(R)  iff  R is simple or semisimple Artinian.

In particular, this holds when R itself has finite integer right Krull dimension. In the prime subcase the equivalence is simply Aff(R) iff R is simple.

**Proof.** Necessity is Theorem 1, since semiprime right Noetherian rings are right Goldie. If R is simple, apply the existing theorem in `direct-quotient-descent-2026-10-31.md` separately at each regular nonunit d; unit anchors are immediate. If R is semisimple Artinian, regular anchors are units, as above. QED.

This is a genuine exact boundary within the stated ambient class: every excluded nonsimple, non-Artinian member fails the identity. The sufficient simple-ring direction is an imported programme result, not a fresh independent verification of that result. The theorem does NOT prove the finite-dimension or infinite-field assumptions necessary. Existing positive examples already go beyond both restrictions.

## 3. Exact fixed-input classification over every semilocal ring

The earlier `singular-anchor-matrix-rank-criterion-2026-10-31.md` classifies fixed inputs in one simple Artinian ring. The following extends it through arbitrary Jacobson radicals.

Let R be semilocal, so with J=Jac(R) one has

    R/J = product_i M_(n_i)(D_i),

a finite product of matrix rings over division rings. There is no regularity assumption on the specified inputs d,a,B here. Let d_i,a_i,B_i be their residue matrices. On the right D_i-vector space V_i=D_i^(n_i), put

    D0_i = im(d_i),        A_i = a_i d_i,
    K_i = ker(A_i),        pi_i: V_i -> V_i/D0_i,
    r_i = rank(d_i),       s_i = rank(a_i d_i),
    g_i = dim_(D_i) pi_i(B_i d_i(K_i)).

**Theorem 3.** There exist H,U,V in R with 1=dU+(B+Ha)dV if and only if

    n_i-r_i <= s_i+g_i      for every residue factor i.

For fixed d,a, solvability for EVERY offset B is equivalent to

    rank(d_i)+rank(a_i d_i) >= n_i      for every i.

**Proof of the matrix criterion.** In one factor set W=V/im(d), A=ad, X=pi Bd. Solvability is equivalent to surjectivity of X+pi H A. On ker A this map is fixed and has image X(ker A). The complementary source has dimension rank A. Thus surjectivity requires

    dim W <= dim X(ker A)+rank A.

Conversely choose a complement L to ker A. The map A|L is an isomorphism onto im A. If the inequality holds, choose any surjection from L onto W/X(ker A), lift it to W, and specify pi H on im A to make X+pi H A equal this chosen map on L. Extend pi H to V, then lift it to an endomorphism H of V. Together with the fixed image on ker A, the new map is onto W. Thus im d and im((B+Ha)d) span V. Choosing preimages of a basis gives U,V with the required matrix identity. This works over arbitrary division rings.

**Passage to R.** Necessity follows by reduction modulo J. For sufficiency, choose one successful H_i in each residue factor and lift their tuple to H in R. Put L=dR+(B+Ha)dR. The matrix criteria give L+J=R. Thus 1=l+j with l in L and j in J. Since 1-j is a unit, L contains a unit and L=R. Membership of 1 gives actual U,V in R. This is ordinary Jacobson-radical lifting, not a lift of an arbitrary quotient-category endomorphism.

Finally, B=0 has every g_i=0, and every g_i is nonnegative. This proves the all-offset criterion. QED.

**Corollary 3.1.** For ANY nonzero semilocal ring R,

    Aff(R) iff every regular element of R is a unit.

**Proof.** The reverse direction is immediate. Suppose d is regular but not a unit. At least one residue d_i is singular. Choose a nonzero matrix a_i with a_i d_i=0 and set the other components of the residue a to zero. Lift this nonzero tuple to a nonzero a in R and take B=0. In factor i one has r_i<n_i and s_i=0, violating Theorem 3. QED.

Thus the universal law has a complete answer for semilocal rings, including nonsemiprime and non-Noetherian examples. Nontrivial simple non-Artinian rings lie outside this semilocal class; the corollary does not settle their identity.

## 4. Genuine failures when trying to enlarge the ring class

### 4.1 Even regular FULL anchors are insufficient in prime rings

Let k be any field, R=M_3(k[t]), and

    d=diag(t,t,1),        a=1,        B=0.

R is prime and left/right Noetherian. The anchor is regular on both sides, as follows by multiplying its nonzero diagonal entries against the rows or columns of a matrix over the domain k[t]. It is also full: with matrix units E_ij,

    sum_(i=1)^3 E_(i3) d E_(3i) = I_3.

Nevertheless there are NO H,U,V with I_3=dU+HdV. Specialize t=0. The two summands then have rank at most one each, whereas I_3 has rank three. This proof applies to all possible polynomial matrices, not a bounded search.

The same example works in the semilocal ring M_3(k[t]_(t)), where Theorem 3 is a complete necessary-and-sufficient test. Thus replacing simplicity merely by primality plus fullness of the selected regular anchor is false. This does not contradict the relative full-Ore producer: fullness of one anchor is not its full Ore-set hypothesis.

### 4.2 Central parameters destroy the unrestricted rank-one generator bound

Let A=A_1(k), char(k)=0, and

    R=A[t_1,...,t_m],        I=(t_1,...,t_m)R.

R is a prime Noetherian domain with commutative Noetherian domain symbols of finite dimension. In particular it retains the ordinary filtered and finiteness hypotheses; it is not simple.

First, d=t_1 is regular but central and noninvertible. Every dU+(B+Ha)dV belongs to the proper ideal t_1R. The affine identity fails for every a,B at that anchor.

Second,

    rank_R(I)=1,        mu_R(I)=m.

The upper generator bound m is displayed. For the lower bound, put C=k[t_1,...,t_m] and n=(t_1,...,t_m). Then

    I/I^2 = A tensor_k (n/n^2) = A^m

as a right R/I=A-module. If I had q generators, A^m would have q generators over A. Passing to the division ring of fractions of A forces q>=m. Thus the rank-one bound two fails by an ARBITRARILY LARGE amount after adding central coefficient parameters.

This does not contradict the programme's coefficient-family bounds: those use the largest FIBRE rank, not only the generic Goldie rank. Here the fibre at all t_i=0 has rank m, not one. Nor may primitive-denominator conclusions be extended to the nonprimitive denominator t_1.

## 5. Sharpness of the conclusions is separate from the ring-class boundary

### 5.1 Two ideal generators and rank-two cancellation are already sharp

The existing `sharp-rank-one-boundary-2026-10-31.md` gives the actual Weyl ideal

    I=x^2 A_1(k)+(xp-1)A_1(k),        px-xp=1,

with I nonprincipal but I direct_sum A_1(k) isomorphic to A_1(k)^2. Its proof is independent of the universal conjecture: the syzygy column (p,-x)^T has left inverse (-x,-p), and the Bernstein-symbol argument excludes a principal generator. Consequently one cannot replace two generators by one, or cancel at rank one, even in the original simple Weyl case. This is a classical phenomenon, not a new discovery claimed here.

### 5.2 Rank plus one is optimal at every integer rank

Let R be a right Ore domain, d a nonzero nonunit, and r>=0. Then

    M=R^r direct_sum (R/dR)

has rank r and exactly r+1 generators. The displayed generators give the upper bound. If r>0 and a surjection R^r -> M existed, localization at the nonzero elements would give an isomorphism Q^r -> Q^r over the fraction division ring Q. Its kernel would localize to zero, hence be torsion. But a submodule of R^r is torsionfree, so the kernel would be zero and M would be free. This is impossible because M has the nonzero torsion submodule R/dR. For r=0, M is nonzero cyclic and needs one generator.

Thus the extra generator cannot be removed from a general rank-plus-one theorem.

### 5.3 Finiteness is necessary for the unrestricted module conclusions

Over A_1(k), the countable direct sum of copies of A_1(k)/xA_1(k) is torsion but not cyclic or finitely generated: any finite collection of vectors has finite support, preserved by the ring action. Thus finite generation cannot simply be deleted from torsion cyclicity.

For scalar identities, by contrast, global Noetherianity is not necessary. The countably infinite Weyl algebra A_infinity(k) is the union of its finite-rank Weyl algebras. Any fixed d,a,B lies in a finite stage, so a certificate there remains a certificate in the union. Yet its right ideal sum_(i>=1) x_i A_infinity(k) is not finitely generated. A finite list lies in the sum for finitely many i, while a new x_j is excluded by the ordered PBW basis. Thus all-ideal two-generation, which itself implies right Noetherianity, cannot follow from the scalar law without the relevant finiteness hypothesis.

### 5.4 No uniform differential-order bound, even at input order zero

In A_1(k), let d=x^m, a=1, B=0, m>=1. If H has differential order less than m, write H=sum_(j<m) f_j(x)p^j. The Leibniz formula shows every coefficient of Hx^m is divisible by x. Therefore

    x^mR+Hx^mR is contained in xR != R.

Any successful H must have differential order at least m, although d and a both have differential order zero. The bound m is attained by H=p^m. Indeed, with E=xp,

    x^m p^m = product_(j=0)^(m-1)(E-j),
    p^m x^m = product_(j=1)^m(E+j).

These two polynomials are coprime in k[E]. A polynomial Bezout identity gives 1=x^m U+p^m x^m V. This is an explicit sharp family, not a new universal algorithm or a claim that small generator count implies small computational cost.

## 6. What this does NOT prove

The theorem inside arbitrary simple right Noetherian rings remains unresolved here. The critical-source obligation in PLAN is still

    I contains a regular element, R/I is nonzero critical, t!=0
        ==> exists H: I+HtR=R.

The structural necessity theorem excludes nonsimple non-Artinian semiprime Goldie rings. It does not provide a counterexample satisfying the simple-ring hypotheses. The semilocal classification addresses an entire other class exactly, but simple non-Artinian rings are not semilocal.

In particular it would be FALSE to label finite principal-quotient dimension, an infinite centre, characteristic zero, or global Noetherianity as necessary for the scalar identity merely because one producer uses them. The existing crossed-product and finite-data theorems supply successful cases beyond those assumptions. No unique global maximal class is established by this note.

The exact new scoped classification is Theorem 2. The global necessity is Theorem 1. The exact fixed-input classification is Theorem 3. These are distinct conclusions with distinct scopes.

## 7. Sources, verification and coordination

The external ring-theoretic inputs are classical Goldie theory and the Jacobson-radical unit property. Richard G. Swan, *Goldie's theorem*, Theorem 3.2 and Lemmas 3.13 and 3.16, provides the quotient-ring and regular-element inputs:
https://www.math.uchicago.edu/~swan/expo/Goldie.pdf

Existing programme inputs/comparisons:

* `direct-quotient-descent-2026-10-31.md`: sufficient finite-quotient-dimension producer, imported in Theorem 2.
* `singular-anchor-matrix-rank-criterion-2026-10-31.md`: the matrix criterion, reproved in Section 3 before radical lifting.
* `sharp-rank-one-boundary-2026-10-31.md`: explicit classical nonprincipal stably free ideal.
* `finite-data-compression-2026-10-31.md` and `multiaffine-crossed-products-2026-10-31.md`: successful extensions beyond the original technical hypotheses, not counterexamples.

For historical context, J. T. Stafford, *Stably free, projective right ideals*, Compositio Mathematica 54 (1985), 63-78, https://www.numdam.org/item/CM_1985__54_1_63_0/ ; G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), e70373, https://doi.org/10.1112/jlms.70373 . No historical priority is inferred from this elementary synthesis.

Run `python3 research/check_sharp_affine_boundary.py`. The standard-library check exhausts all 4,096 triples in M_2(F_2), finds 3,552 solvable triples, and verifies one seeded radical lift for EACH successful triple by an actual inverse certificate over M_2(F_2[epsilon]/epsilon^2). It also detects 288 fixed-offset rescues and exhausts all 512 residue corrections in the rank-one M_3 obstruction. The radical parts are seeded samples, not an exhaustive dual-number classification. The universal theorems rest on the proofs above; these finite tests do not establish them.

Only additive new files are introduced in this pass. Existing PLAN, proofs, formal repositories, and parallel work are preserved. No unqualified universal theorem or completed review gate is asserted.
