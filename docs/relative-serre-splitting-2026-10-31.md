# Relative Serre splitting and one-pair Weyl stabilization

Research derivation, 31 October 2026. The abstract theorem below is proved from explicit localization hypotheses. Its Weyl application consumes the existing [finite-coefficient descent theorem](finite-coefficient-descent.md), at baseline `5430cce6b3c20d749cfe505317a1bbcfb216ea0a`. It does not independently verify that upstream theorem. No historical novelty, Lean verification, or independent review is asserted.

The point is a splitting theorem over nonsimple rings, not a new claim that every such ring satisfies S1 for every nonzero element. Constant localized fibre rank is essential to the statement used here.

## 1. Abstract hypotheses

Let R be a nonzero unital ring, S a bilateral Ore set of elements regular on both sides, and T=R[S^{-1}]. Let Omega be a nonempty index set with surjections T -> D_w onto division rings. Assume:

1. Every simple right T-module factors through one of these division residues.
2. Every finitely generated right T-module N has

       mu_T(N) = max_w dim_(D_w)(N tensor_T D_w).

3. Every s in S has an exact same-divisor certificate

       1 = s u + H s v.

Condition 3 implies exact prescribed-tail cyclicity of finitely generated S-torsion modules, by [scalar compression, Section 2](scalar-compression.md#2-regular-tails-and-exact-compression). The abstract argument needs no Noetherianity, domain, central field, or global dimension bound.

**Theorem.** Let P be a finitely generated projective right R-module with

    dim_(D_w)(P tensor_R D_w)=r

for every w, where r is a fixed positive integer. Then

    P is isomorphic to R^(r-1) direct_sum I,

where I is a finitely generated projective right ideal with I_T=T. In particular I contains an element d of S and, for every such d, is of the form

    I=dR+zR.

Consequently I is isomorphic to eR^2 for a rank-one-localized idempotent e in M_2(R). A projective with all the displayed ranks zero is zero.

This is a relative splitting theorem. It does NOT assert cancellation of I, triviality of I, stable range two of R, or classification by K0 over arbitrary coefficient rings.

## 2. Exact localized ranks give localized projective freeness

A nonzero finite T-module has a simple quotient. By hypothesis 1, that quotient factors through D_w for some w, so the module's D_w-fibre is nonzero. Thus these residues detect zero among finite modules.

The projective P_T is finite and has generator number r by hypothesis 2. A surjection T^r -> P_T splits. Its kernel K is finite projective. Tensoring this split sequence with D_w is exact, so dim K_w=r-r=0 at every w. Detection gives K=0. Therefore P_T is free of rank r.

Moreover P -> P_T is injective: P is a direct summand of a finite free R-module and R -> T is injective. This also proves the final zero-rank assertion. The same argument applies to every projective direct summand obtained below, as soon as its residue ranks are constant.

## 3. A free summand from two localized columns

Suppose r>=2 and fix the first two vectors e_1,e_2 of a basis of P_T, with dual coordinate maps F_i:P_T -> T. Write

    e_i=p_i s_i^{-1},   p_i in P, s_i in S.

Then F_i(p_j)=delta_ij s_j. Clear common LEFT denominators on the values of F_i at a finite R-generating family of P. This gives c_i in S and integral right-linear maps

    phi_i:P -> R,     phi_i(p_j)=delta_ij c_i s_j.

Put d_i=c_i s_i in S. Right Ore gives a common multiple

    e=d_1 b_1=d_2 b_2 in S.

Apply hypothesis 3 to e, writing 1=e u+H e v. Set

    p=p_1 b_1 u+p_2 b_2 v,
    psi=phi_1+H phi_2.

The cross terms vanish and psi(p)=1. Hence

    P=pR direct_sum ker(psi).

The complement is a finite projective and has constant residue rank r-1, because the splitting remains split in every residue. Section 2 makes its localization free again. Repeating gives R^(r-1) plus a finite projective P_1 whose localization is T.

This is the exact point where left Ore is used: clearing the dual maps. It is not inferred merely from right Ore or from a numerical generator bound.

## 4. The rank-one remainder is a two-generated ideal

Choose an isomorphism (P_1)_T -> T. Clear one common left denominator c in S on the images of a finite generating family of P_1. Left multiplication by c produces an injective R-linear map P_1 -> R. Let I be its image. It is a finite projective right ideal, and I_T=T because c is a unit in T.

Represent 1 in I_T as i s^{-1} with i in I and s in S. Equality in the injective localization gives i=s, so I intersects S. For any d in I intersect S, the finite module I/dR is S-torsion: it embeds in R/dR, whose elements have S-annihilators by right Ore. Hypothesis 3 and the scalar compression lemma make I/dR cyclic. Lifting a generator gives I=dR+zR. A split surjection R^2 -> I supplies the idempotent representation. This completes the theorem.

## 5. Weyl algebras over arbitrary commutative Q-algebras

Let C be any nonzero commutative Q-algebra, n>=1 and R=A_n(C). No Noetherianity or finiteness condition on C is imposed. For a maximal ideal m of C let

    D_m=Frac(A_n(C/m)),
    S={s in R : s maps to a nonzero element in every A_n(C/m)}.

Equivalently, the normal-form coefficients of s generate the unit ideal of C. The finite-coefficient theorem with the untwisted coefficient algebra B=C supplies right Ore, regularity, the exact localized generator formula and detection by the D_m. It also supplies prescribed-coset torsion cyclicity. Applying it to R/dR with offset Bd and tail ad recovers the scalar same-divisor certificate for d,a in S; in particular hypothesis 3 holds.

There is a C-linear anti-involution fixing x_i and sending partial_i to -partial_i. It preserves fullness, equivalently primitive coefficient content, so preserves S. Applying it to right Ore gives left Ore. Therefore all three hypotheses above hold.

**Corollary.** Every finite projective right A_n(C)-module of constant closed-fibre Ore rank r>=1 has

    P = A_n(C)^(r-1) direct_sum I,

where I is a two-generated projective right ideal containing a primitive denominator. In particular a rank-at-least-two such module has a free summand, independently of dim C, n, and whether C is Noetherian, reduced, or integral.

For an ordinary finite projective C-module E of constant rank r, the extension E tensor_C A_n(C) satisfies the constant-fibre hypothesis. This provides an especially transparent application. The algebra contains differentiation in the new Weyl variables only; the original elements of C remain central.

This corollary is deliberately NOT asserted for arbitrary Azumaya coefficients using the same proof: matrix residues have primitive-column costs and need not satisfy the division-residue freeness argument as stated. Nor is a projective of varying fibre rank being assigned a single global r.

## 6. A rank-one realization theorem for algebraic K0

Let C be a smooth integral finite-type algebra over a characteristic-zero field k, and R=A_1(C). Quillen's classical filtered K-theory theorem gives

    K0(C) -> K0(R)

as an isomorphism induced by extension of scalars. Indeed use the Bernstein filtration with F_0R=C and gr R=C[x,xi]. The graded ring is regular Noetherian; it is free over C, and C has its length-two Koszul resolution over C[x,xi]. These verify the finite-Tor hypotheses of the filtered theorem. Rank on a closed coefficient fibre of R agrees, under this isomorphism, with ordinary rank on C.

**Corollary (one canonical pair realizes every positive virtual rank).** For every alpha in K0(C) of rank r>0 there is a two-generated projective right ideal I of A_1(C), with I_T=T, such that

    alpha maps to (r-1)[R]+[I].

In particular every virtual rank-one class on Spec C is represented by a rank-one projective ideal of A_1(C). It need not be represented by an ordinary line bundle on Spec C.

**Proof.** Write alpha=[E]-[F]. Choose a projective complement F' with F+F'=C^m. Then E+F' has rank r+m. Extend to R and apply Section 5:

    (E+F') tensor_C R = R^(r+m-1) direct_sum I.

Subtract m[R]. This proves the formula. Every finite projective R-module has constant residue rank, since its K0 class comes from K0(C) and ranks commute with the coefficient residue maps. Rank zero forces the module to be zero by the detection argument. Thus, under the classical K0 identification,

    K0(R)^+ = {0} union {alpha in K0(C) : rank(alpha)>0}.

Only one added Weyl pair is needed, regardless of the dimension of Spec C. QED.

This is stronger than merely having many geometric examples: higher algebraic K0 information can be represented in a single noncommutative rank-one ideal. However the deduction is short and inherits most of its weight from the finite-coefficient generator theorem. It is NOT a rank-one classification theorem; many ideals may have the same class. It does not solve the Hodge conjecture, compute K0(C), or make every projective free.

## 7. A genuine smooth/topological application, with its boundary

Take C=C^infinity(Y,R) for a compact smooth manifold Y and E a smooth real vector bundle of constant rank r. A finite smooth trivializing cover and a metric realize its section module as a direct summand of C^N. Thus it is finite projective. The corollary applies to

    Gamma(Y,E) tensor_C A_1(C).

It has r-1 free operator summands plus one two-generated projective operator ideal. The same argument applies to complex vector bundles on compact Hausdorff spaces via the classical Serre-Swan correspondence and C=C(Y,C).

This application does not contradict the bump-function obstruction to S1 for arbitrary nonzero smooth coefficients. Only primitive full denominators receive S1 here; a bump function is not such a denominator. Nor does it trivialize the original vector bundle. It adds an auxiliary polynomial variable and its derivative, and the remaining rank-one object is a projective module over that operator algebra, not necessarily an ordinary line bundle.

For r>=2 the first splitting gives finite differential matrices A,B in the auxiliary variable with BA=1 on one scalar component. It yields an exact differential direct summand, not a unitary transformation, a symmetry-preserving frame, or an efficient numerical scheme. No K0(C)->K0(A_1(C)) isomorphism is claimed for arbitrary smooth/continuous coefficient rings: Section 6 used regular finite-type algebraic coefficients specifically.

## 8. What remains and where impact could grow

The theorem gives existence and a constructive formula once localized bases, their integral denominators and scalar certificates are known. It does not supply efficient algorithms for finding those inputs, and it does not establish a nonsimple rank-two cancellation theorem. Proving such cancellation with exact hypotheses, or an effective low-order differential realization preserving useful geometry, would be materially stronger.

The most concrete next tests are: compare this constant-fibre, arbitrary-base splitting statement with the full Stafford/Warfield literature; obtain explicit nontrivial rank-one representatives of virtual rank-one K0 classes that are not line bundles; and determine which cancellation obstructions survive after one Weyl extension. Avoid replacing these questions by claims of an already established landmark.

## Primary literature used for comparison

- D. Quillen, *Higher algebraic K-theory I* (1973), filtered-ring theorem. Precise recalled statement: D. Patel, *K-theory of algebraic microdifferential operators and epsilon factors*, Theorem 3.2.4, p.18, https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf (the theorem page was visually inspected).
- G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), e70373; https://arxiv.org/html/2510.19344v2. Sections 2-3 explain the classical Serre/Stafford splitting lineage.
- A. De Stefani, T. Polstra and Y. Yao, *Generalizing Serre's Splitting Theorem and Bass's Cancellation Theorem via free-basic elements*, https://arxiv.org/abs/1608.08591. Theorem A and the introduction give dimension-dependent commutative splitting and attribute broad noncommutative predecessors to Stafford.
- A. Quadrat and D. Robertz (2014), https://who.rocq.inria.fr/Alban.Quadrat/OreModules/acta14.html, for constructive splitting over very simple domains. The present arbitrary-base algebra is nonsimple in general.

The search did not establish whether the exact arbitrary-base, constant-fibre formulation above was previously published. Classical ingredients and short deductions are not being claimed as independent discoveries.
