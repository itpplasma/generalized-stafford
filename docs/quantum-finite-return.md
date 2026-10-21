# Finite-return certificates in quantum tori

This gives an integral coefficient-input theorem, explicit witnesses and a
sharp shift-sparsity bound. It does not prove the affine identity for arbitrary
noncommuting inputs in a quantum torus. Its relation to the common filtered
proof and the remaining frontier is recorded in [PLAN.md](../PLAN.md).

## 1. A finite-return lemma with an exact integral certificate

Let C be a commutative unital ring, sigma an automorphism of C, and R a
unital ring containing C and an invertible t satisfying

    t c t^{-1} = sigma(c),       c in C.

Let d be in C. Suppose an integer D >= 1 has the following property: for
every maximal ideal m of C containing d, the set

    Z_m = {r in Z : sigma^r(d) in m}

has cardinality at most D. Then there exist explicit H in Z[t], and u,v in R,
such that

    1 = d u + H d v.

Here Z[t] denotes integer coefficients mapped into R; the construction is valid
in every characteristic. No simplicity, Noetherianity or Ore assumption is
needed for this lemma.

Choose r_i = 3^(i-1), 1 <= i <= D, and put r_0 = 0. Every ordered nonzero
difference r_i-r_j for 0 <= i,j <= D is distinct. Indeed, differences between
two positive powers of 3 have 3-adic valuation equal to the smaller exponent,
then the larger exponent is determined. Such a difference cannot itself be a
power of 3, since 3^a-1 is not a power of 3. Positive and negative differences
cannot coincide.

Set

    H   = sum_i t^(r_i),
    g_i = product_{j != i} sigma^(-r_j)(d),
    c_i = sigma^(r_i)(d)
          product_{j != i} sigma^(r_i-r_j)(d).

All displayed coefficient products lie in the commutative ring C. Expanding
the conjugation rule gives the exact identity

    H d g_i t^(-r_i) = c_i + d e_i,

where

    e_i = sum_{k != i} sigma^(r_k)(d)
          product_{j != i,k} sigma^(r_k-r_j)(d) t^(r_k-r_i).

For k != i, the omitted j=k factor in the full product is sigma^0(d)=d;
commutativity moves it to the left. This is the load-bearing use of C's
commutativity.

We claim the ordinary commutative ideal (d,c_1,...,c_D) in C is the unit
ideal. Otherwise choose a maximal ideal m containing it. Since d is in m,
0 belongs to Z_m. For c_i to be in the prime ideal m, one factor must lie in
m, so either r_i belongs to Z_m or r_i-r_j belongs to Z_m for some j != i.
These are exactly the differences r_i-r_j with j in {0,...,D}, j != i.
All are nonzero, and every such difference is unique globally. Consequently
one element of Z_m minus {0} can invalidate at most one index i. At most
D-1 indices are invalid, leaving a c_i outside m: contradiction.

Choose a commutative Bezout certificate

    1 = d b + sum_i c_i b_i,       b,b_i in C.

Then the required witnesses are

    u = b - sum_i e_i b_i,
    v = sum_i g_i t^(-r_i) b_i.

Substitution verifies `d u + H d v = 1` exactly. There are no denominators in
R and no localization/lifting step. Obtaining b,b_i effectively is a separate
commutative ideal-membership task. In a Laurent polynomial ring over a
computable field, Groebner basis computation with inverse-variable relations
terminates and supplies this certificate.

## 2. Application to every coefficient divisor in the quantum test

Let k be a field, q in k^* of infinite multiplicative order, and let

    T_n = k<x_i^+-, y_i^+->,
    y_i x_i = q x_i y_i,

with every other pair of distinct generator types commuting. Let
C=k[x_1^+-,...,x_n^+-]. For every nonzero d in C the S1 identity holds in T_n,
with the explicit finite sum H above.

Write d = sum_{a in A} d_a x^a, with distinct exponent vectors a and nonzero
d_a. Choose an integer vector w such that the integers w.a are distinct on A.
Put

    t = product_i y_i^(w_i),
    D = max_{a in A} w.a - min_{a in A} w.a.

If A has one element, d is a unit and the conclusion is immediate. Otherwise
D >= 1. To verify the finite-return property, take a maximal ideal m of C
containing d, and let p_i be the image of x_i in the residue field K=C/m.
Every p_i and every nonzero d_a remain nonzero. The Laurent polynomial

    P_m(z) = sum_{a in A} d_a p^a z^(w.a)

is nonzero because its exponents are distinct. After multiplication by one
power of z it has degree D and nonzero constant term. Moreover

    sigma^r(d) mod m = P_m(q^r).

The elements q^r in K are all distinct: k embeds in K. Therefore this
expression vanishes for at most D integers r. The finite-return lemma applies.
No algebraic closure, Nullstellensatz, or descent from an extension field is
required; residue fields suffice directly.

This proves a uniform coefficient-divisor theorem in every number of pairs,
including n=2, without claiming the full twisted-symbol theorem.

## 3. A direct affine theorem for coefficient inputs

The restricted S1 theorem does not automatically imply the affine theorem.
Nevertheless the same isolation mechanism proves it directly when d and a
are nonzero elements of C, and B is arbitrary in T_n.

If d is a unit the result is immediate. Otherwise choose w separating the
monomial supports of both d and a. Write D_d >=1 and D_a >=0 for their
projected exponent widths. Let B=sum_{beta in E} b_beta y^beta have s shifts.
Write sigma_beta for conjugation by y^beta, and sigma for sigma_w. Set

    N = D_a + (s+1) D_d.

Choose r_i to be N successive powers of 3, starting sufficiently far out
that r_i w is not a shift in E. Put H=sum_i t^(r_i), t=y^w, and G=B+H a.
The shift set of G is the disjoint union of E and {r_i w}; the coefficient
at r_i w is sigma^(r_i)(a), which is nonzero.

For each i set

    g_i = product_{beta in E} sigma_(-beta)(d)
          product_{j != i} sigma^(-r_j)(d).

Expanding G d g_i t^(-r_i) gives

    G d g_i t^(-r_i) = c_i + d e_i,

for an explicitly computable e_i, where

    c_i = sigma^(r_i)(a d)
          product_{j != i} sigma^(r_i-r_j)(d)
          product_{beta in E} sigma^(r_i) sigma_(-beta)(d).

Indeed every unwanted shift beta has its own inverse-shifted d factor in
g_i, which becomes d after conjugation. All factors are in C, so it can be
moved to the left. This also works for the unwanted original B shifts and
their arbitrary coefficients b_beta.

At any maximal ideal m containing d, at most N-1 indices i make c_i vanish:

* The factors sigma^(r_i)(d) and sigma^(r_i-r_j)(d) together invalidate at
  most D_d-1 indices, by the same Sidon counting and 0 in Z_m argument.
* The factor sigma^(r_i)(a) invalidates at most D_a indices, by the projected
  polynomial root bound for a.
* For each beta in E the factor sigma^(r_i) sigma_(-beta)(d) invalidates at
  most D_d indices. Its projected polynomial has the same distinct exponents
  as d and nonzero coefficients after evaluating in C/m.

Their sum is D_d-1+D_a+s D_d=N-1. Thus (d,c_1,...,c_N)=C. A commutative
Bezout certificate and the formula from Section 1 give

    1 = d U + (B+H a) d V

in T_n. H has N shifts. If the first chosen exponent is 3^M, the largest
exponent is 3^(M+N-1); M must also avoid the finitely many shifts of B.
The argument is constructive over an effective field.

This remains restricted in exactly the following way: d,a belong to C.
It does not prove the affine identity for arbitrary noncommuting a or d.
When a has multiple y-shifts, isolating one term within each translated
block introduces fixed intra-block translates of d; these can vanish for
every i, defeating the finite-return counting. This is a specific next
obstruction to repair.

## 4. A precise obstruction to a monomial source

For n=2 and d=(x_1-1)(x_2-1), no single quantum-torus monomial H satisfies
`d T_2 + H d T_2 = T_2`.

Write H = c x^a y^b. Since H is a unit and x^a commutes with d,

    H d = sigma_b(d) H,
    sigma_b(d) = (q^(b_1)x_1-1)(q^(b_2)x_2-1).

At the torus point x_1=1, x_2=q^(-b_2), both d and sigma_b(d) vanish. Thus
the ideal J=(d,sigma_b(d)) in C is proper. The direct-sum normal form
T_2 = direct_sum_{a in Z^2} C y^a shows

    d T_2 + H d T_2 = J T_2 != T_2.

This is not a counterexample to S1: the multi-term source from Section 2
works. It rules out the naive attempt to transfer a single monomial source
uniformly to quantum geometry.

## 5. Constructive costs and exact limit

### Sharp shift-sparsity for a product divisor

For n>=1 and d=product_{j=1}^n(x_j-1), write an arbitrary H in normal form

    H = sum_{beta in B} h_beta(x) y^beta,

where the nonzero Laurent coefficients h_beta are in C. If |B|=s<n,
enumerate B as beta_1,...,beta_s. Evaluate x_1=1 and
x_{i+1}=q^(-beta_i,(i+1)) for 1<=i<=s, setting unused x-coordinates to 1.
These values are all nonzero. Then d vanishes, and sigma_{beta_i}(d)
vanishes through its (i+1)-th factor. The coefficient ideal

    J=(d, h_beta sigma_beta(d) : beta in B)

is proper. Normal form gives d T_n + H d T_n contained in J T_n, hence
proper. Therefore every successful H has at least n distinct y-shifts.

This lower bound is attained by the finite-return construction. Put
t=y_1...y_n. On every coefficient maximal-ideal residue field,

    sigma^r(d)=product_j(q^r p_j-1)

vanishes for at most n integers r. Take D=n in Section 1. The resulting H
has exactly n shifts and admits an exact certificate. Thus the minimum number
of distinct y-shifts is exactly n for this family. The Laurent coefficient
complexity is unrestricted in the lower bound; this is a genuine source
support obstruction, not merely a failed choice of constant coefficients.

This is a restricted-divisor theorem with a sharp sparsity result, not a
universal minimum-generator or complexity theorem. The count concerns distinct shift exponents, with arbitrary Laurent
coefficients allowed in each term.

### General costs and unresolved bridge

For the S1 construction of Sections 1–2, the source has D terms and largest t-exponent 3^(D-1). Each g_i has D-1
shifted factors of d; each c_i has D factors, with Newton support contained
in D times the Newton polytope of d. Conjugation changes coefficients by
explicit q-powers and leaves exponent support unchanged.

If coordinate exponent widths of d are m_1,...,m_n, a mixed-radix choice
of w gives D <= product_i(m_i+1)-1. No good complexity is claimed: the
Sidon construction and commutative Bezout step can be very large. Better
Golomb-ruler sets could reduce source exponents without changing the proof.

For arbitrary d in T_n, its conjugates need not commute. Products used to
annihilate unwanted components then have d in the wrong position. Ore common
multiples exist, but do not supply the commutative primality/nonvanishing
argument proving (d,c_i)=C. This is the exact missing extension, not a proof
of the universal statement.
