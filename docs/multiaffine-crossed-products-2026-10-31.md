# Characteristic-free affine Stafford identities for faithful field crossed products

31 October 2026. Baseline: `generalized-stafford@4e846ed7a6e48602a55dfc5ff6f19989b3bfc5ee`.

**Status.** This note proves the exact affine identity for a class of rings,
not just a reduction of that identity. It removes the Frobenius exclusion
from the existing field-coefficient amenable crossed-product argument.
The unrestricted simple right Noetherian theorem and arbitrary-prime TA
remain open. The proof below was self-audited and tested by exact finite
computations; no independent model audit, human review, Lean build, or
historical-priority claim is made for this addition.

## 1. The theorem

Let K be a field of any characteristic and G an amenable group acting
faithfully on K by automorphisms sigma_g. Let

    R = K *_(sigma,c) G

be a crossed product, possibly with a normalized K*-valued cocycle.
Concretely, R has a right K-basis (u_g)_(g in G) of units, u_1=1, with

    u_g b = sigma_g(b) u_g,
    u_g u_h = c(g,h) u_(gh),       c(g,h) in K*,

and associative multiplication. Because K is commutative, sigma is an
ordinary group action, even in the twisted case. For an arbitrary ring
element regular means regular on both sides.

**Theorem A.** The ring R is simple and has center K^G. For every regular
d in R, every nonzero a in R, and every B in R, there exist

    H in K,       U,V in R

such that

    1 = dU + (B+Ha)dV.                                    (1)

In fact, for every finite list of such triples (d_i,a_i,B_i), ONE H in K
works for the whole list, with separate U_i,V_i.

There is no assumption on the size of K^G, on Krull dimension,
Noetherianity, domainhood of R, or Zariski density of automorphism orbits.
The scalar H need not be central in R. Regularity of d is retained;
a is allowed to be singular. Amenability is used for a finite support
estimate, not for simplicity.

This extends the field-coefficient part of `generic-mixing-compression.md`
and the pure-difference part of `finite-coalgebra-compression.md`.
Those arguments required a nonzero polynomial certificate to survive an
orbit specialization. For field coefficients, a determinant minor suffices,
and that determinant is MULTIAFFINE. This much smaller polynomial class
is always separated by distinct field automorphisms, including Frobenius.
No assertion about arbitrary division-ring coefficients follows from
commutative determinants.

## 2. Restricted-degree independence of field embeddings

A polynomial is multiaffine when each variable has degree at most one.

**Lemma 2.1.** Let sigma_1,...,sigma_n:K -> L be distinct unital field
homomorphisms, where L is a field. If P in L[Z_1,...,Z_n] is nonzero and
multiaffine, there exists h in K with

    P(sigma_1(h),...,sigma_n(h)) != 0.                     (2)

In characteristic p the same conclusion holds whenever each individual
variable degree is less than p. In characteristic zero it holds for
arbitrary P.

**Proof.** We use Artin's linear independence of distinct field
homomorphisms, recalled below. Fix the allowed individual degree bounds
(one for the multiaffine case, p-1 in characteristic p, or no bound in
characteristic zero). Suppose a nonzero polynomial vanishes on the
specified orbit. Choose such a polynomial P of least total degree m.
A constant nonzero polynomial cannot vanish, so m>0. For every b in K,

    D_b P(Z) = P(Z+sigma(b))-P(Z)

has total degree at most m-1, retains the allowed individual bounds, and
vanishes on all orbit tuples. Minimality gives D_b P=0 as a polynomial.

Write P=sum_nu c_nu Z^nu and choose a top-degree monomial c_nu Z^nu
with c_nu!=0. Pick i with nu_i>0 and put beta=nu-e_i. The coefficient
of Z^beta in D_b P is

    sum_j (beta_j+1) c_(beta+e_j) sigma_j(b) = 0
                                                        (3)

for every b. Coefficients outside the support or degree bounds mean zero.
Only top-degree terms contribute. Artin independence forces each
coefficient in (3) to vanish. In particular nu_i c_nu=0. But nu_i is
nonzero in L: it is one in the multiaffine case, less than p under the
restricted positive-characteristic bounds, or a positive integer in
characteristic zero. This contradiction proves the lemma. QED.

For completeness, Artin independence follows by taking a relation with
minimal support, comparing its evaluations at xy and x times one
homomorphism's value at y, and choosing y that distinguishes two supported
homomorphisms. Subtraction gives a nonzero relation with smaller support;
a one-term relation is impossible since every homomorphism sends 1 to 1.
This is the classical character-independence theorem, not a new input.

Full orbit density is genuinely stronger than Lemma 2.1. In a perfect
field of characteristic p, the distinct maps id and Frobenius satisfy
Z_2-Z_1^p=0 on every orbit tuple. That relation has individual degree p,
which is precisely outside the lemma's bound. It says nothing against
separation of nonzero multiaffine polynomials.

## 3. Generic affine diagonal mixing, with a multiaffine denominator

**Lemma 3.1.** Let P,Q be K-subspaces of K^n with

    dim P + dim Q >= n,

and let M_0 be a K-linear endomorphism of K^n. Over F=K(z_1,...,z_n),
put T=M_0+diag(z_1,...,z_n). Then

    P_F + T Q_F

contains some coordinate vector e_j.

**Proof.** The determinant of T has the monomial z_1...z_n with coefficient
one, so T is invertible. If W=P_F+TQ_F=F^n, the conclusion is immediate.
Otherwise the dimension formula gives a nonzero vector w=Tv in
P_F intersect TQ_F, with v in Q_F. Differentiate this equality with
respect to z_i, fixing K. The fixed subspaces P_F,Q_F are preserved by
these derivations, so

    e_i v_i = partial_i(w)-T partial_i(v) in W.

Some v_j is nonzero. Multiplying by v_j^(-1) gives e_j in W. Derivations
of the rational function field and this calculation work in every
characteristic. QED.

This is the diagonal specialization of the existing affine mixing lemma;
the argument is included to expose the exact input used here.

**Lemma 3.2.** Suppose A,E,C are matrices over K with the same number n
of rows, E has independent columns, C=M_0 E, and

    rank A + rank E >= n.

For N(z)=[A, C+diag(z)E], there are j, a nonzero multiaffine polynomial
Delta(z), and polynomial columns p(z),q(z) such that

    A p(z)+(C+diag(z)E)q(z)=e_j Delta(z).                 (4)

**Proof.** Lemma 3.1 gives e_j in the generic column space of N(z).
Let r be its generic rank. Select r independent columns and r rows with
nonzero r-by-r determinant Delta. Every row depends on its own variable
z_i at most linearly, so Delta is multiaffine. The selected columns
span the full generic column space. Cramer's rule on the selected rows,
with adjugate numerators, gives their coefficients with common denominator
Delta. The remaining rows satisfy the same equality because e_j belongs
to that generic column space. Clearing Delta yields (4) as a polynomial
identity. Insert zeros in unused columns. QED.

Only Delta needs to be multiaffine. No bound on the individual degrees
of p or q is used. This avoids multiplying unrelated denominator
polynomials and accidentally losing the degree bound.

## 4. Proof of Theorem A

### Simplicity and center

In a nonzero two-sided ideal choose a nonzero element with smallest group
support cardinality. Multiplication by units on either side and a nonzero
field scalar normalizes the identity coefficient to one. If the normalized
element x has a coefficient at g!=1, faithfulness supplies b in K with
sigma_g(b)!=b. Then xb-bx is nonzero, has no identity coefficient, and
has strictly smaller support, a contradiction. Thus x=1 and R is simple.
For a central element the same commutator calculation forces support at
1 only. Commuting with all u_g then gives precisely K^G.

### Finite support spaces

Fix d,a,B and put e=ad!=0 and f=Bd. Nonvanishing of e uses RIGHT
regularity of d. Let D,E,L be their finite group supports, with E nonempty,
and put c=|E^(-1)E|>=1. By the Følner condition choose a finite nonempty
F_0 subset G such that, with

    W=(D union E union L) F_0,

one has |W|<(1+1/c)|F_0|. The stronger Følner choice with identity in
the finite multiplier set ensures this also when some support omits 1.
Let X be the right K-span of u_w for w in W.

Left multiplication by d maps the span of (u_h)_(h in F_0) injectively
into X, by LEFT regularity of d. Its image P has dimension |F_0|.
Greedily choose F_1 subset F_0 whose sets Eh, h in F_1, are pairwise
disjoint. Each choice excludes at most c possibilities, so
|F_1|>=|F_0|/c. The vectors e u_h, h in F_1, have nonempty disjoint
supports and are independent. Let their span be Q. Thus

    dim P+dim Q >= (1+1/c)|F_0| > |W|=dim X.

Cocycle coefficients are nonzero and change none of these support or
independence arguments. On Q define M_0(e u_h)=f u_h and extend linearly
to X. This is well-defined because the e u_h are independent; it does
not require e to be regular.

### Specialization in the original coefficient field

Let A be the matrix of the d-images of the full frame F_0, and E_1,C_1
the matrices of the e-images and f-images of the packed frame F_1.
Lemma 3.2 supplies (4) for [A,C_1+diag(z_w)E_1]. The homomorphisms
sigma_(w^(-1)), w in W, are distinct by faithfulness. Lemma 2.1 therefore
supplies H in K with

    Delta((sigma_(w^(-1))(H))_w) != 0.

Evaluate the POLYNOMIAL identity (4) and divide its coefficients by this
nonzero scalar in K. Since

    H u_w = u_w sigma_(w^(-1))(H),

the resulting coefficients beta_h,delta_h satisfy, in R itself,

    d (sum_(h in F_0) u_h beta_h)
      +(B+Ha)d (sum_(h in F_1) u_h delta_h)=u_j.

Define

    U=(sum_(h in F_0) u_h beta_h) u_j^(-1),
    V=(sum_(h in F_1) u_h delta_h) u_j^(-1).

Right multiplication by the actual group unit inverse gives (1), with
exactly its stated order. All coefficients lie in R. No extension field,
Galois descent, trace, norm, matrix-corner compression, or ordinal
termination argument is used.

### One H for a finite list

If G is finite, R is finite-dimensional as a right K-space. Left
multiplication by any regular d is bijective, so d has a right inverse;
regularity then makes that inverse two-sided. Choose H=0, U_i=d_i^(-1),
V_i=0 for every input.

Suppose G is infinite. For each triple choose the finite frames above.
Right-translate its F_0 and F_1 by a group element r_i so that its new
target support W_i r_i is disjoint from all previous target supports.
Only finitely many r_i are forbidden, so this is possible. Right
translation preserves all cardinality and packing bounds. Apply Lemma 3.2
to the translated frames themselves. The resulting nonzero determinants
Delta_i involve disjoint variable sets. Their product is therefore still
multiaffine and nonzero. Lemma 2.1 applied to that product chooses ONE H
for which every Delta_i survives. The preceding reconstruction produces
each U_i,V_i. QED.

No common-H conclusion is inferred by multiplying multiaffine polynomials
in overlapping variable sets. The disjoint right translations are essential
to this particular proof of finite compatibility.

## 5. Exact module consequences under right Noetherianity

If R in Theorem A is right Noetherian, simplicity and Goldie's theorem
supply its regular right Ore set. Every finitely generated Goldie-torsion
right module C has, for every x in C and every nonzero a in R, a generator
x+ha with h in C.

Indeed, for torsion elements x,y and nonzero t, choose a common regular
right annihilator b of x,y. Theorem A at anchor b, tail t, offset zero
gives

    1=bU+HtbV.

For z=x+yHt one has zbV=y and z(1-bVHt)=x. Thus
xR+yR=zR, retaining any earlier affine offset. Finite iteration proves
the assertion. In particular the cyclic-critical source condition (CC)
is proved for THIS class of rings. Every right ideal is at most
two-generated: after Goldie localization a right ideal is generated by
one element of the simple Artinian quotient, and lifting a generator
leaves a finitely generated torsion quotient. This last argument may
choose an integral generator of the localized ideal by clearing a right
denominator.

These are consumers of Theorem A, not assumptions in its proof.
Corresponding left conclusions have the opposite-ring hypotheses.

## 6. A finite-centre dimension-two family with a Frobenius relation

Fix a prime p and let

    K = union_(m>=0) F_p(X^(1/p^m),Y^(1/p^m)),

inside a fixed perfect closure. Define commuting automorphisms

    sigma(X)=X^p, sigma(Y)=Y^p,
    tau(X)=X^p,   tau(Y)=Y.

They extend compatibly to the displayed union. The first is full
Frobenius; the second has inverse obtained by adjoining the pth root
of X while fixing Y. Their powers satisfy

    sigma^i tau^j(X)=X^(p^(i+j)),
    sigma^i tau^j(Y)=Y^(p^i).

Algebraic independence makes this Z^2 action faithful. Put

    R_p=K[u^(+/-1),v^(+/-1);sigma,tau],       uv=vu.

Two automorphic skew-Laurent steps make R_p left and right Noetherian.
Leading monomials for an order on Z^2 show it is a domain. The simplicity
argument above applies. Its center is exactly F_p because K^sigma=F_p.
Thus Theorem A proves (1) for ALL nonzero d,a and every B in R_p, with
H in K, not just after a scalar extension.

The old full orbit-density hypothesis fails: the coordinates at 1 and
u satisfy Z_u^p-Z_1=0 for every inverse-action orbit. This is not a
failure of (1); it is an exclusion removed by the multiaffine argument.

For completeness, r.Kdim(R_p)=2 and Kdim(R_p/(u-1)R_p)=1. The standard
skew-Laurent dimension bound gives r.Kdim(R_p)<=2. Write
B_0=K[v^(+/-1);tau]. Laurent telescoping identifies R_p/(u-1)R_p with
B_0, with its usual right B_0 action and right u action sigma^(-1),
where sigma fixes v. The submodules (v-1)^m B_0 are sigma-stable and
strictly descending: equality would make v-1 a unit, whereas nonzero
Laurent widths add and v-1 has width one. Hence this quotient is not
Artinian. The chain R_p>(u-1)R_p>(u-1)^2R_p>... has each successive
factor isomorphic to that quotient, by domain cancellation. Consequently
R_p cannot have dimension at most one. The upper bound proves dimension
two, and the same chain forces the quotient's dimension below two.
It is therefore one, as asserted.

This is positive-dimensional principal-quotient coverage with FINITE
center, not a disguised finite-length case. No claim is made that every
simple finite-centre ring has this crossed-product presentation.

## 7. A finite exact certificate in the example

At p=2 take d=1+u+v, a=1, B=0 and H=X^4+Y^4. The right source frame is
(1,v,u), and the target frame is (1,v,v^2,u,uv,u^2). Define

    D = [[1,0,0], [1,1,0], [0,1,0],
         [1,0,1], [0,1,1], [0,0,1]],
    z = (X^4+Y^4, X^2+Y^4, X+Y^4,
         X^2+Y^2, X+Y^2, X+Y),
    M = [D,diag(z)D].

The nonzero determinant in F_2[X,Y] is

    Delta = X(X+1)Y(Y+1) *
      [X^4+X^2 + Y^4(X^2+X+1)
                 + Y^2(X^4+X+1) + Y(X^4+X^2)].

This also specifies exact finite witnesses without printing long rational
expansions. Let (b_0,b_v,b_u,c_0,c_v,c_u)^T be

    adj(M) (1,0,0,0,0,0)^T / Delta.

Then

    U=b_0+v b_v+u b_u,
    V=c_0+v c_v+u c_u

satisfy 1=dU+HdV in R_2. All six coefficients are in F_2(X,Y), a subfield
of K. Their placement to the RIGHT of the group units is part of the
certificate. The matrix represents those exact right-coordinate products.

## 8. Verification, provenance, and the remaining universal gap

`research/check_multiaffine_crossed_products.py` checks:

* evaluation-map ranks in 11 finite fields: F_(2^m), 1<=m<=6;
  F_(3^m), 1<=m<=3; and F_(5^m), 1<=m<=2, both multiaffine and individual
  degree less than p;
* all 3,600 size-two affine matrix cases with nonzero one-column A,E
  over F_4, and 1,000 seeded size-three cases over F_8;
* 108 exhaustive F_4 cases where every PRIME-FIELD parameter fails but
  an actual automorphism-orbit specialization succeeds;
* the displayed size-six rational-function and cleared adjugate identity,
  with wrong-automorphism and falsely-central-H controls rejected.

The finite-field computations use exact polynomial arithmetic and verify
the irreducible moduli. The symbolic part uses SymPy over F_2(X,Y), not
floating point or evaluation at numerical samples. These computations
verify only their stated finite claims and displayed certificate.
Simplicity, Noetherianity, all-input quantifiers, and the universal
interpolation and crossed-product theorems rest on the written proofs.

**Adversarial self-audit.** The determinant, not an arbitrary rational
common denominator, is specialized. Row multiaffinity is preserved in
characteristic two. In a finite family, determinant variables are made
disjoint BEFORE multiplication. The offset map is defined only after
restricting ad to independent packed columns. Right regularity proves
ad!=0, left regularity gives the d-image rank. The final group inverse
stays on the right. Twisting changes nonzero support coefficients but
not these arguments. No assertion about noncommutative determinants or
arbitrary division coefficients is substituted for field linear algebra.

**Universal outcome.** The unrestricted assertion for an arbitrary
simple right Noetherian R still requires the unproved cyclic-critical
source test in `cyclic-critical-reduction-2026-10-31.md`. Theorem A supplies
that test for faithful amenable field crossed products only. No target
counterexample has been found. Prime-ring TA outside this simple class
is not resolved. No universal success is claimed.

### Sources and exact use

1. Artin/Dedekind independence of characters: Stacks Project, Section 9.13,
   Lemmas 9.13.1 and 9.13.3, https://stacks.math.columbia.edu/tag/0CKK.
   The source was read directly. The restricted-degree finite-difference
   deduction is proved above; no historical originality is asserted.
2. The generic affine-diagonal derivative argument and finite support
   packing come from this dossier's `generic-mixing-compression.md`,
   Sections 1-2, and `finite-coalgebra-compression.md`, Sections 3-4,
   at the stated baseline. They are included here in the exact field
   scope needed. The characteristic-free minor specialization is the
   additional step; the old orbit-density criterion itself is not false.
3. K. R. Goodearl and T. H. Lenagan, *Krull dimension of skew-Laurent
   extensions*, Pacific J. Math. 114 (1984), 109-142, Part A, pp.110-112:
   https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf.
   Page 110 was visually inspected and the module paragraph on p.112 was
   read in the extracted text. These supply Noetherianity and the
   one-step upper bound on right Krull dimension, not any Stafford identity.

No downloaded literature, machine-specific cache, or untested Lean source
is part of the mathematical evidence committed with this note.
