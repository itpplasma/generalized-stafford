# Integral semilinear mixing over centrally finite division coefficients

1 November 2026. Research baseline: `be5adc93f2f8b7c2509b06608d9cc2ff882840f9`.
Concurrent fixed-I wave at `6a91f58637718fcfc8aeda943aef3f5175e20b3c`
was read before integration and is preserved.
Mode: DISCOVER / REPAIR, followed by self-audit and finite exact controls.
The live authority is [PLAN.md](../PLAN.md).

**Outcome.** The semilinear mixing lemma and crossed-product theorem below
have complete written proofs. They remove the coefficient-FIELD restriction
from the characteristic-free multiaffine producer when the coefficient
division ring is finite over its centre. This is an original-ring scalar
certificate, not just a certificate after extension. It tests the plan's
finite-algebra/marked-descent mechanism and rules this class out of the
counterexample search. It does NOT resolve C-fin, D-inf, unrestricted S, or
arbitrary-prime TA. No independent review, new Lean build, historical priority,
or universal algorithmic complexity claim is made.

All rings are nonzero, associative and unital. All vector spaces/modules are
right-sided unless a commutative coefficient field is specified. Regular
means regular on both sides. Products retain their displayed order.

## 1. Exact theorem

Let D be a division ring, K=Z(D), and [D:K]=s^2<infinity. Let

    R = D * G = direct_sum_(g in G) u_g D

be an associative crossed product: every u_g is a homogeneous unit, u_1=1,
and products of homogeneous units differ from u_(gh) by units of D. The
conjugations may form a weak action with a D*-valued cocycle. On K they
induce an ordinary action of G. Assume that action on K is faithful.

**Theorem A.** If G is amenable, R is simple with centre K^G. Fix ANY separable
maximal subfield L of D. For every two-sided regular d in R, every a!=0 in R,
and every B in R, there are

    H in L, U,V in R,        1=dU+(B+Ha)dV.                  (1)

For every finite list of such triples, one H in that same L works for all
of them, with separate U,V. L need not be G-invariant. There is no restriction
on characteristic, |K^G|, quotient Krull dimension, or domainhood of R.
The tail a may be singular; the anchor d may not be singular.

**Theorem B.** If the crossed product R above is right Noetherian, the
amenability hypothesis is automatic. Therefore (1), with its common-H
refinement, holds under the stated division-coefficient and faithful-centre
hypotheses with right Noetherianity alone.

The existence of a separable maximal subfield of a finite central division
algebra, its degree s, and splitting over an algebraic closure are classical
central-simple-algebra inputs; see Section 9. There is no assumption that D
is a crossed product over L or that L/K is Galois. The crossed product D*G
in the theorem is a different structural datum.

### Relation to existing producers

The earlier [generic division-coefficient argument](generic-mixing-compression.md)
requires full polynomial orbit density of K. In perfect positive
characteristic, Frobenius relations can violate that hypothesis.
The [multiaffine argument](multiaffine-crossed-products-2026-10-31.md)
removes that restriction for FIELD coefficients only. Here the extra step is
to choose H through a separable maximal field, split its distinct eigenlines,
and descend a nonzero coordinate intersection as a right D-subspace.
No commutative determinant is taken directly over a division ring.

## 2. Two field lemmas, with their exact strengths

These are the existing field-mixing inputs, recalled to make the new
coefficient extension self-contained. They are not claimed as new results.

**Lemma 2.1 (multiaffine separation).** If theta_1,...,theta_m:L -> Omega are
distinct unital field embeddings, and P in Omega[z_1,...,z_m] is nonzero and
multiaffine, then some h in L satisfies P(theta_1(h),...,theta_m(h))!=0.
The embeddings need not fix any preassigned common subfield.

Proof. Suppose a nonzero such relation exists; choose one of least total
degree n. It is not constant. For each b in L,

    P(z+theta(b))-P(z)

has smaller total degree and vanishes on every theta(h), by additivity of
the embeddings. Minimality makes it the zero polynomial. Choose a nonzero
top monomial c_S product_(i in S) z_i and i in S. The coefficient at the
monomial indexed by T=S minus {i} in this difference is

    sum_(j notin T) c_(T union {j}) theta_j(b)=0

for all b. Artin independence of distinct embeddings forces c_S=0, a
contradiction. Artin independence itself follows by subtracting evaluations
at xy and at x times one chosen embedding of y in a relation of minimal
support. No factorial or division by the characteristic is involved. QED.

**Lemma 2.2 (generic diagonal coordinate).** Let A,E,C be matrices over a
field F with n>=1 rows, E with independent columns, and
rank(A)+rank(E)>=n. Assume C=M E for a fixed linear map M; this holds for
arbitrary C of the same source size when E has independent columns.
There exist a coordinate j, a nonzero multiaffine polynomial Delta(z), and
polynomial columns p,q such that

    A p+(C+diag(z)E)q=e_j Delta(z).                         (2)

Proof. Write P=im A, Q=im E and T=M+diag(z) over F(z). The determinant of
T contains product_i z_i with coefficient one, so T is invertible. If
P+TQ is the whole space, it contains a coordinate. Otherwise the dimension
inequality gives a nonzero w=Tv in P intersect TQ, with v in Q. Differentiating
in z_i, the fixed scalar-extended subspaces P,Q retain their elements, so

    e_i v_i = partial_i w - T partial_i v in P+TQ.

Some v_i is nonzero, proving coordinate containment. Choose independent
columns spanning the generic column image and a nonzero maximal minor
Delta on appropriate rows. Each row depends only affinely on its own z_i;
therefore Delta is multiaffine. Adjugate reconstruction on those rows, with
zeroes in unused columns, clears the coordinate certificate to (2). The
other rows obey the same identity because the selected columns span the
full generic column image. Only Delta, not p or q, needs the degree bound.
This argument works in all characteristics and does NOT assert full row
rank of the mixed matrix. QED.

## 3. The new semilinear division-coefficient lemma

**Lemma 3.1.** Let D,K,L,s be as in Section 1 and n>=1. Let tau_1,...,tau_n be ring
automorphisms of D whose restrictions to K are pairwise distinct. Let
A in M_(n,p)(D), E,C in M_(n,q)(D), with A and E of full column rank and
p+q>=n. Then there are H in L and an index j such that

    e_j in im_D [A, C+diag(tau_i(H))E].                    (3)

Here e_j is a coordinate column with entry 1_D, not a matrix unit in a
splitting algebra. This is a statement over the ORIGINAL division ring.

Proof. Fix an algebraic closure Omega of K and a splitting isomorphism

    D tensor_K Omega = M_s(Omega).

Replace the entries of A,E,C by their s-by-s matrices. Their column maps on
Omega^(ps), Omega^(qs) have ranks ps and qs. This follows either by exact
scalar extension and the matrix-column functor, or by extending the split
injections A,E over D. Thus the expanded target has ns rows and the rank
sum is at least ns.

For each i, tau_i(L) is a separable maximal K-subfield of D. Its s different
K-embeddings mu_(i,l):tau_i(L)->Omega diagonalize its action on Omega^s.
Indeed its scalar extension is Omega^s. The s primitive idempotents are
nonzero orthogonal idempotents in M_s(Omega) summing to 1, so each has rank
one. Choose a basis P_i which diagonalizes this subfield.

The resulting eigenvalues of tau_i(H) are

    theta_(i,l)(H)=mu_(i,l)(tau_i(H)),       1<=l<=s.

These ns field embeddings L->Omega are pairwise distinct. Within a fixed
i, separability gives distinct embeddings. For i!=j their restrictions to
K are tau_i|K and tau_j|K, hence differ. This does not require tau_i(L)=L.

Apply the block-diagonal row change P=diag(P_i) to the expanded matrices.
The parameter action now becomes a diagonal whose entries are the distinct
theta_(i,l)(H). Lemma 2.2 supplies a coordinate certificate with a nonzero
multiaffine denominator in ns INDEPENDENT variables. Lemma 2.1 chooses
H in the original field L for which that denominator survives. After this
specialization, the expanded mixed column image contains a nonzero vector
supported in one block j of size s.

It remains to justify the integral descent; a split eigenvector is not a
unit of D. Set

    N=im_D[A,C+diag(tau_i(H))E] subset D^n,
    E_j=e_j D subset D^n.

The block vector just obtained can be placed in one matrix column, with
the other s-1 columns zero. Since the expanded maps act independently on
matrix columns, this gives a nonzero element of

    (N tensor_K Omega) intersect (E_j tensor_K Omega).

Exact field extension commutes with intersections: apply it to the kernel
of N direct_sum E_j -> D^n, (x,y) |-> x-y. Consequently

    (N intersect E_j) tensor_K Omega != 0.

Faithfulness of field extension gives N intersect E_j!=0. But E_j is a
ONE-DIMENSIONAL right D-space. Its nonzero D-subspace N intersect E_j is
therefore all of E_j. In particular e_j belongs to N, proving (3).

Actual coefficients over D are obtained by solving the finite right-D
linear system in (3), for example by division-ring elimination. No Omega
coefficient is used in the final solution. QED.

**Important base-change boundary.** K need not be central in R=D*G.
We did NOT form a ring R tensor_K Omega. We extended finite right-D vector
spaces and their right-D-linear maps, which are K-linear because K is
central in D. We specialized H BEFORE descending the intersection. This is
not a claim that an arbitrary certificate over an extension descends.

**Why division is load-bearing.** In M_2(F), the nonzero right ideal
E_11 M_2(F) is proper. A nonzero split coordinate intersection would not
make that whole algebra line belong to N. The argument specifically uses
the one-dimensional right space over the original DIVISION ring. It does
not take a corner of each factor of an arbitrary matrix identity.

## 4. Finite support frames and reconstruction in R

First, R is simple. In a nonzero two-sided ideal choose an element of
smallest support, translate it and scale its coefficient so its identity
coefficient is 1. A commutator with K has zero identity coefficient. If a
nonidentity g is in its support, faithful action on K supplies a scalar
whose commutator at g is nonzero; this contradicts minimal support. The
normalized element is therefore 1. Commuting a central element with K
similarly leaves only the identity component; commuting with D puts its
coefficient in K, and commuting with all u_g gives centre K^G.

Fix d,a,B and write e=ad!=0, f=Bd. Put c=|S_e^(-1)S_e|, where S_e is the
nonempty group support of e. The finite-set Folner condition supplies a
nonempty finite F_0 for which

    W=(S_d union S_e union S_f)F_0,
    |W|<(1+1/c)|F_0|.

Include the identity in the multiplier set when choosing F_0. The d-images
of the right D-basis vectors u_h, h in F_0, are independent, by LEFT
regularity of d. Greedily choose F_1 subset F_0 with disjoint supports
S_e h, h in F_1. Each choice excludes at most c indices, so
|F_1|>=|F_0|/c. The nonzero disjoint-support vectors e u_h are independent.
Nonvanishing e=ad used RIGHT regularity of d, not regularity of a.

In X=direct_sum_(w in W) u_w D, let A be the columns d u_h for F_0, and
E,C the columns e u_h,f u_h for F_1. They satisfy

    rank_D A+rank_D E > |W|.

Put tau_w(b)=u_w^(-1)b u_w. Then

    H u_w=u_w tau_w(H).

The restrictions tau_w|K are pairwise distinct. Apply Lemma 3.1 to obtain
H in L and original division coefficients beta_h,gamma_h with

    d U_0+(f+He)V_0=u_j,
    U_0=sum_(h in F_0)u_h beta_h,
    V_0=sum_(h in F_1)u_h gamma_h.

Finally set

    U=U_0 u_j^(-1),     V=V_0 u_j^(-1).

Then f+He=(B+Ha)d and (1) follows. With a cocycle, u_j^(-1) is the actual
unit inverse; no identification with an unadjusted u_(j^-1) is made.
The proof retains one source and one right cofactor throughout; it does not
factor a sum of products into a single product.

### Common H for finite lists

If G is infinite, right-translate the finite support frames for different
triples so their W-sets are disjoint. There are only finitely many forbidden
translates at each step. Every row/eigenline across all frames then has a
distinct embedding of L, and the product of the chosen determinant minors
is multiaffine because their variables are disjoint. Lemma 2.1 supplies one
H preserving them all. Reconstruct separate U,V as above.

If G is finite, Artin's fixed-field theorem gives [K:K^G]=|G|. Hence R is
finite-dimensional over K^G. It is simple Artinian, so every regular anchor
is a unit; H=0 works for every triple. Thus disjoint translates are not
assumed to exist in a finite group. This proves Theorem A completely.

## 5. Noetherian corollary and an actual joint exchange

A right Noetherian crossed product has finite positive right uniform
dimension r. An injection R^(m+1)->R^m would imply (m+1)r<=mr, impossible.
It therefore has the right strong rank condition. Kropholler--Lorensen's
Theorem A, for strongly graded rings with DOMAIN identity component, implies
G is amenable. D is a division ring, hence a domain, so the theorem applies.
It imports no Stafford or generator hypothesis. This proves Theorem B.

There is also an explicit return to the plan's joint-exchange operation.
Suppose I contains regular d, t!=0 and J_0=I+H_0 tR is proper. Apply (1)
with a=t and B=0, obtaining

    1=dU+Ht dV,       w=dV.

Define K_0=H-H_0 and v=wH_0t. Then

    (H_0+K_0)tv-H_0t = -dU H_0t in I.

Also K_0t is outside J_0: otherwise Ht lies in J_0, and the displayed
certificate puts 1 in J_0, a contradiction. Thus J_0 is strictly enlarged
within the permitted family. This construction follows from the independent
semilinear producer in Sections 2-4; it does not assume the universal
exchange principle in order to prove it.

In this ring class the cyclic-critical source test is consequently proved,
with H in any fixed separable maximal subfield L. The existing scalar/module
interface then gives prescribed affine cyclicity of finitely generated
Goldie-torsion modules. All-prime TA and the arbitrary-ring critical-source
test are not supplied by this corollary.

## 6. A finite-centre, positive-characteristic, dimension-one calibration

This example verifies that the new argument is compatible with the first
centre-removal test and with division degree greater than the characteristic.
It is a CONTROL, not an assertion that this particular ring was outside all
older producers; it also admits a field-crossed-product description.

Let K be the perfection of F_4(X,Y), and let zeta in F_4 have order three.
Define the nine-dimensional K-algebra

    D=K<alpha,beta>/(alpha^3-X, beta^3-Y, beta alpha-zeta alpha beta).

It is a central division algebra of degree 3. Here is a direct verification.
Give K its rank-two monomial valuation with v(X)=(1,0), v(Y)=(0,1), and
value group Gamma=Z[1/2]^2 in lexicographic order. X is not a cube, so
K(alpha)/K is a separable cyclic degree-three field extension. The skew
polynomial construction with beta alpha=zeta alpha beta and beta^3=Y
therefore gives the basis alpha^i beta^j, 0<=i,j<3.

Assign c alpha^i beta^j value v(c)+(i/3,j/3). Distinct basis terms lie in
different cosets modulo Gamma, so a nonzero finite sum has a UNIQUE smallest
term. Multiplication of such smallest terms is nonzero and has the sum of
the values. Thus D has no zero divisors. Finite K-dimension makes every
nonzero element invertible. Commuting with alpha and beta leaves exactly K
as centre.

Define commuting automorphisms sigma,tau by

    sigma|K: X -> X^4, Y -> Y^4;  sigma(alpha)=alpha^4, sigma(beta)=beta^4;
    tau|K:   X -> X^4, Y -> Y;    tau(alpha)=alpha^4,   tau(beta)=beta.

Both fix F_4. The relations are preserved because 4=1 modulo 3. The maps
are onto: K is perfect, and alpha^4=X alpha, beta^4=Y beta, so their images
generate D. They commute on K,alpha,beta and therefore on D. The Z^2-action
on K is faithful: sigma^m tau^n sends X to X^(4^(m+n)) and Y to Y^(4^m).

Let R=D[u^(+/-1),v^(+/-1);sigma,tau], with u and v commuting. Iterated
skew-Laurent leading terms and the automorphism Hilbert basis theorem make
R a bilateral Noetherian domain. Section 4 proves simplicity. Its centre is
K^(sigma,tau)=F_4, since fixed points of sigma satisfy c^4=c.

The regular nonunit d=u-1 has principal quotient C of right Krull dimension
EXACTLY ONE. To see this without a dimension formula for R, put
S=D[v^(+/-1);tau]. Reduction of u-powers identifies C with S as a right
S-module; right multiplication by u becomes sigma^(-1) on S. Each nonzero
R-submodule N contains fS for some nonzero skew Laurent polynomial f.
Leading/trailing coefficient reduction over D makes S/fS finite-dimensional
over D. Therefore every C/N, N!=0, has finite R-module length. On the other
hand, left multiplication by v-1 is an injective R-endomorphism of C with
proper image. It is R-linear because sigma fixes v, and properness follows
from S/(v-1)S=D as a nonzero right D-space. Its iterates give an infinite
strict descending chain. Hence C is 1-critical, not finite-length.

For a=1,B=0 there is the particularly short actual certificate

    H=alpha^4=X alpha,
    U=-(X-1)^(-1),
    V=alpha^2/[X(X-1)].

Because H u=u alpha, direct expansion gives

    1=(1-u)U+H(1-u)V.

Thus use anchor 1-u, which generates the same principal ideal as u-1.
Equivalently, right-clear W=X(X-1) to obtain the polynomial identity

    X(X-1)=(1-u)(-X)+alpha^4(1-u)alpha^2.                 (4)

The denominator W is a nonzero unit of D, so right clearance is reversible.
In characteristic two the minus signs equal plus signs, but the factor order
still matters. Theorem A gives all nonzero tails and offsets, not just this
one displayed input. It also permits a separable maximal subfield not
preserved by the group. This example has char(K)=2<3=degree(D); no hidden
restriction degree(D)<char(K) occurs in the proof.

For orientation, the particular D above is cyclic over K(alpha), and sigma,
tau preserve that field. Its resulting alternative field-crossed-product
presentation explains why this calibration must NOT be advertised as an
uncovered counterexample candidate or as proof of historical novelty.
The general theorem does not assume a G-invariant or Galois maximal subfield.

## 7. Exact computational controls

Run `python3 research/check_division_coefficient_mixing.py` (Python 3, SymPy).
The executed checker passes 562 explicitly counted assertions. It writes
its results and two certificate files; all supports and coefficients are
exact and untruncated.

1. Hamilton quaternions over Q(x,y), with two commuting shifts, give an actual
   affine identity for d=1+u, a=i+v j, B=x j and noncentral H=x i+x^2 y.
   The reconstructed U has four group terms and V two. Put

       r=j-(2y-1)/(y-1),    k=i/[2(y-1)]-(2x-1)/2;
       V=[1+(1+u)k] r^(-1).

   Right-coefficient division of 1-(B+Ha)dV by 1+u supplies the recorded U.
   The full ordered identity is checked, not merely its quotient remainder.
2. Quaternion splitting, inverses, 216 skew associativity triples, a
   non-invariant maximal-subfield conjugation, and original-division-ring
   coordinate reconstruction are checked. A mixed matrix of rank three
   in a four-dimensional target rejects the false full-row-rank conclusion.
3. A characteristic-two symbol implementation checks (4), the automorphisms
   and 216 associativity triples, including fractional powers with
   power-of-two denominators. It rejects treating H as central.
4. Corrupted U, reversed automorphism sign, commuted Ha, and the inference
   that a split rank-one matrix is a unit are rejected.

The finite tests do not prove D is division in Section 6, R is simple or
Noetherian, the critical dimension, the universal mixing lemma, or infinite
termination. Those are written proofs. The tests are NOT an independent
mathematical review, and no Lean compiler/build was available in this pass.

## 8. Adversarial self-audit and exact remaining frontier

The load-bearing checks were: pairwise distinct embeddings even when L is
not invariant; rank scaling by s rather than s^2 in the split column functor;
one nonzero multiaffine minor rather than a product with repeated variables;
faithful-flat intersection descent AFTER original-field parameter selection;
the use of division to recover 1_D in a coordinate; singular-tail support
packing; the two different uses of regularity; cocycle-correct unit inverses;
and the finite-G/common-H exception. These are self-checks, not an assertion
that an independent agent or human reviewed the proof.

The general joint-exchange attempt did not construct retention data from
simplicity and right Noetherianity alone. This pass instead repairs one
specific proposed representation/finite-algebra route and proves its actual
return to the original source equation. It also converts a proposed
counterexample family into a supported positive class.

The extra hypotheses still used are a crossed-product presentation, a
coefficient division algebra finite over its own centre, and faithfulness of
the induced action on that centre. Right Noetherianity removes the separate
amenability premise but NONE of those three conditions. No representation
theorem supplies them for an arbitrary simple right Noetherian ring. Taking
D to be the Goldie quotient of an arbitrary ring does not supply the missing
finite integral support frames: its D-coordinate lines need not lie in R,
and regular d has already become a unit. That replacement loses the problem.
Centrally infinite division coefficients, nonfaithful centre actions, and
ungraded rings therefore remain outside this producer unless independently
covered elsewhere. C-fin, D-inf, and unrestricted S remain unproved and
unrefuted; arbitrary-prime TA is separate and unchanged.

## 9. Primary inputs and attribution

- Artin independence and separable splitting of a field:
  Stacks, Section 9.13, Lemmas 9.13.3-4,
  https://stacks.math.columbia.edu/tag/0CKK .
- Separable maximal fields in a finite central division algebra:
  Stacks, Proposition 11.8.5, https://stacks.math.columbia.edu/tag/0752 ;
  Section 11.8, https://stacks.math.columbia.edu/tag/074X . These supply only
  the standard central-simple-algebra inputs, not the Stafford identity.
- P. Kropholler and K. Lorensen, *Group-graded rings satisfying the strong
  rank condition*, Journal of Algebra 539 (2019), 326-338,
  arXiv:1901.10001v2. Theorem A, printed p.2, and its SRC-to-amenability
  proof, p.10, were read and their page images inspected in this pass:
  https://arxiv.org/pdf/1901.10001 . It explicitly allows a noncommutative
  domain identity component. The finite-set Folner criterion is Proposition
  2.1; it is the same support input used by the existing producer.
- The generic coordinate/multiaffine-minor mechanism and the field theorem
  are already in `multiaffine-crossed-products-2026-10-31.md`. The earlier
  division-ring rational mixing and its stronger orbit-density premise are
  in `generic-mixing-compression.md`. The new point in this dossier is the
  separable-eigenline choice plus original-division-coordinate descent.

No exhaustive prior-art search or historical-priority determination was made.
