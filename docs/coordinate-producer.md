# Polynomial and Laurent coordinate localizations

Ordered one-variable subalgebras give a concrete producer for the
[localization theorem](localization-theorem.md). This includes Weyl algebras
with arbitrary characteristic-zero division coefficients and simple crossed
products by finite-rank free abelian groups.

## 1. One-variable torsion with right coefficients

Let D be a division ring and

    P=D[z;sigma,delta],       zc=sigma(c)z+delta(c),

where sigma is an **automorphism** and delta is a sigma-derivation:
delta(ab)=sigma(a)delta(b)+delta(a)b. The automorphism assumption gives a
right-D basis 1,z,z^2,... as well as the usual left-coefficient form, since

    c z = z sigma^(-1)(c)-delta(sigma^(-1)(c)).

Every cyclic torsion right P-module is finite dimensional over D. To see
the division side explicitly, take a nonzero annihilator
p=sum_(i=0)^h z^i a_i, a_h!=0. A polynomial with leading term z^N b, N>=h,
can have that term cancelled by the right multiple

    p z^(N-h) c,
    c = sigma^(-(N-h))(a_h)^(-1) b.

All other terms have smaller degree. Repeated cancellation gives a
representative of degree <h modulo the right ideal pP. Thus P/pP is spanned
on the right over D by 1,...,z^(h-1), and every cyclic module killed at its
generator by p is its quotient. If h=0, p is a unit.

The same conclusion holds for P=D[z^+-;sigma]. Multiply an annihilator on
the right by a power of z to arrange
p=sum_(i=0)^h z^i a_i with a_0,a_h nonzero. Polynomial division reduces
positive powers. Multiplying the annihilator relation by z^(-1) gives

    v z^(-1) = -sum_(i=1)^h v z^(i-1) sigma(a_i) sigma(a_0)^(-1).

The span of v,...,v z^(h-1) is consequently stable under z and z^(-1),
and under D. It contains vP, proving the Laurent assertion as well.

## 2. Successive one-variable torsion

**Lemma.** Let T contain D and subalgebras P_1,...,P_s containing D. Suppose
T is additively spanned by ordered products P_1...P_s and every cyclic
torsion right P_j-module is finite dimensional over D. If a finitely generated
right T-module M is torsion over every P_j, then M is finite dimensional
over D.

**Proof.** Let W_0 be the finite right-D span of a T-generating list of M.
Define W_j=W_(j-1)P_j, taking additive spans. If W_(j-1) is generated over D
by v_1,...,v_b, then

    W_j=sum_l v_l P_j,

because D is contained in P_j. Each summand is a finite-dimensional cyclic
torsion module, so W_j is finite dimensional. The ordered-product spanning
assumption gives M=W_s. QED.

Intermediate spaces need not remain invariant under earlier P_i. This is
why the argument accommodates additive commutators, as well as multiplicative
commutation relations.

## 3. A coordinate producer

Let R be a simple Noetherian domain containing an infinite central field.
Give it finitely many coordinates indexed by {1,...,m}. For each subset E
let C_E be a nested Noetherian Ore subdomain, with C_empty=D_0 a division
ring. Assume the following concrete presentation properties:

1. S_E=C_E minus {0} is a right Ore set in R; write D_E=Frac(C_E) and
   T_E=R S_E^(-1).
2. T_E has ordered PBW spanning form in the remaining coordinates over D_E.
   For every j outside E, its one-coordinate subalgebra P_(E,j) is an
   automorphic skew polynomial algebra as in Section 1, or an automorphic
   skew Laurent algebra, over D_E.
3. Localization of T_E at all nonzero elements of P_(E,j) exists and is
   T_(E union {j}), compatibly with the embeddings of R.

Use all coordinate subsets as localizations, with weight |E|. The empty
localization is R, so proper right ideals are detected. Define delta(I) as
the largest cardinality of a subset E with T_E/I T_E nonzero.

Suppose E survives and |E|=delta(I). Every single-coordinate enlargement
vanishes. By localization transitivity and the Ore zero criterion, each
vector in M=T_E/I T_E is annihilated by a nonzero element of every P_(E,j).
Thus M is torsion over each such algebra. Sections 1--2 make M finite
dimensional over D_E. Every strict T_E-submodule chain is then a strict
D_E-subspace chain, so M has finite length. There are only finitely many
coordinate subsets. All hypotheses of the localization theorem follow.

This argument defines delta directly through coordinate survival. It does
not need an identification with GK dimension. The coordinate assumptions
must be proved in each application; an unspecified PBW presentation alone
does not imply them.

## 4. Crossed products

For R=D_0*Z^m, coordinate C_E is the crossed product over the corresponding
coordinate subgroup. It is an iterated skew Laurent Noetherian domain.
Remaining coordinate units normalize C_E and its nonzero elements, extend
to D_E, and give the required Laurent PBW forms and actual fraction rings.
Enlarging E by one coordinate gives precisely the fraction division ring
of its one-variable algebra. These denominator and transitivity arguments
are proved in [the crossed-product construction](crossed-products.md).

Consequently a simple crossed product with an infinite central field has
the affine Stafford identity. The ordered-product lemma supplies the
finite-length step without a separate growth-dimension theorem.

## 5. Weyl coordinate rings for arbitrary subsets

Let D be any division ring of characteristic zero and R=A_n(D), with
variables x_i,p_i commuting with D and

    [p_i,x_j]=delta_ij,       [x_i,x_j]=[p_i,p_j]=0.

For any subset E of the individual 2n variables, let r be the number of
complete Weyl pairs in E and s the number of unpaired variables. Then

    C_E=A_r(D)[t_1,...,t_s],

with the t_i central relative to A_r(D). Equivalently, for F=Z(D), this is
D tensor_F A_r(F)[t_1,...,t_s]. Unpaired included variables commute with
each other and with every included pair because their partners lie outside
E. Iterated polynomial and differential Ore extension gives a bilateral
Noetherian domain, hence a fraction division ring D_E.

Each outside coordinate z_j induces the derivation delta_j=[z_j,-] on C_E.
It vanishes on D and every included coordinate except possibly its partner,
on which it takes value 1 or -1. These derivations commute, since their
commutator is ad([z_i,z_j]) and the Weyl constants are central.

## 6. Extending derivations and constructing the fraction ring

A derivation delta of an Ore domain C extends uniquely to Frac(C), with

    delta(a s^(-1))=delta(a)s^(-1)-a s^(-1)delta(s)s^(-1).

For well-definedness, send a to the upper triangular matrix with diagonal
entries a and upper entry delta(a). This is a ring homomorphism by Leibniz.
Every nonzero s maps to an invertible matrix over Frac(C), so the Ore
universal property extends the homomorphism. Its upper entry gives the
formula. Uniqueness follows by differentiating s s^(-1)=1. Commuting
derivations remain commuting after extension: their commutator vanishes on
C and the inverse formula then makes it vanish on Frac(C).

Over D_E adjoin the remaining coordinates in a fixed order, imposing

    z_j a=a z_j+delta_j(a),       [z_i,z_j]=c_ij in {0,1,-1}.

This is an actual iterated differential Ore extension. At the step adjoining
z_k, extend delta_k to the preceding algebra by delta_k(z_i)=c_ki. It
respects each coefficient relation because

    delta_k(z_i a-a z_i-delta_i(a))
      =delta_i delta_k(a)-delta_k delta_i(a)=0.

The central terms c_ki a-a c_ki cancel. Earlier Weyl commutators are respected
because the constants are central and every delta_k annihilates them. Call
this PBW algebra U_E. It is free on the right over D_E on the ordered
remaining-coordinate monomials. Original R has the same form over C_E,
so R embeds in U_E.

An element of U_E is a finite sum sum_alpha z^alpha d_alpha. Choose one
nonzero right denominator s in C_E with every d_alpha s in C_E. The sum
multiplied on the right by s belongs to R; hence every element is r s^(-1).
In particular, expressing s^(-1)r=r' t^(-1) gives rt=sr' with nonzero t in
C_E. Thus S_E is an actual right Ore set, and U_E=T_E=R S_E^(-1).

## 7. One-coordinate transitivity

Fix j outside E and put P=D_E[z_j;delta_j] inside T_E. Localizing
C_(E union {j}) first at S_E gives P by the same denominator construction.
Therefore, inside Frac(R),

    Frac(P)=Frac(C_(E union {j}))=D_(E union {j}).

Every other outside coordinate z_l acts by a derivation preserving P: it
sends D_E into D_E and sends z_j to the central constant c_lj. The relation
check in Section 6 applies again. Extend these derivations to Frac(P).
Reorder the remaining PBW variables so that z_j is included in the
coefficient algebra first, and repeat the construction over Frac(P).
A common right denominator in P proves that P minus {0} is a right Ore
set in T_E. The resulting differential PBW algebra is exactly T_(E union {j}).

Tensor-product transitivity then identifies the module localizations.
Vanishing of the enlarged localization means every vector is annihilated
by a nonzero polynomial in P. This proves all coordinate-producer
hypotheses, including when E contains just one member of a Weyl pair.
Two variables still outside E may have commutator 1; ordered-product
spanning, rather than simultaneous invariance, handles that case.

## 8. Simplicity, handedness and effective scope

For completeness, R=A_n(D) is simple. A nonzero two-sided ideal contains an
element of smallest total Weyl degree. If its degree is positive, commutation
with a suitable x_i or p_i gives a nonzero formal derivative of smaller
degree. Characteristic zero and PBW independence ensure one such derivative
is nonzero. The ideal therefore contains a nonzero element of D, a unit.
The prime field Q is infinite and central. Thus the localization theorem
proves the affine identity for arbitrary characteristic-zero division
coefficients. Its opposite version follows from
A_n(D)^op being isomorphic to A_n(D^op) after negating one member of each pair.

These arguments produce the structural localizations and finite-length
tests. Explicit computation additionally requires effective operations on
D and D_E, active-localization tests, and the module data used by
[finite source selection](proof-source-descent.md#4-one-test-finitely-many-tests-and-affine-sources).
Finite coordinate indexing alone does not provide those algorithms or
input-size bounds; see [effective construction](effective-construction.md).
