# L4c: a generic difference source for modules finite over T

1 November 2026. Task `L4c-difference-source`, mode **REPAIR**. Based on `8c9e15921c85b9fb0a9cd846a5369d51fd2cce67`. Complete
written proof. Independent component proof-audits PASS: Sections 1--4
(descent and source extraction) and Sections 5--7 (specialization and
application), frozen SHA256 `497f4c780a862bd2ceccfd9c21e84851f5ec3c074dd95112b571f31c43f8dbbd`. No universal S theorem
is claimed.

This note proves prescribed affine cyclicity for every right R_P-module
that is finite over the quantum-torus coefficient ring T. In particular it
proves S at the legitimate anchor w-1, with every nonzero tail in R_P and
every offset. The source is integral. It does not pass a localized source
back to R_P by clearing the source's denominator.

Concurrent work through `2ccad82` is preserved: [W4-A](lane-W4-A-w-anchors.md)
also proves the w-kappa family by a different argument. The theorem here
uses finite-T parameter descent and is independent of that chart argument.

## 1. The abstract statement

Let T be a ring with a central subfield K, let alpha be an automorphism of
T preserving K, write sigma=alpha restricted to K, and put

    R = T[w^+/-1;alpha],       w t = alpha(t) w.

Assume:

1. R is simple.
2. For every positive finite integer r, if

       L = K(X_(i,j) : 1 <= i <= r, j in Z)

   is a rational function field in algebraically independent variables,
   then T_L = T tensor_K L is right Noetherian. Extend alpha to T_L by
   alpha(X_(i,j))=X_(i,j+1); thus it is sigma on K. This is well-defined
   because K is central in T. Let theta, when present in a presentation of
   T, fix all these variables.
3. Sigma has full finite-orbit polynomial separation: for every r, every
   nonzero polynomial D over K in finitely many variables X_(i,j), there
   are c1,...,cr in K with

       D((sigma^j(ci))_(i,j)) != 0.                       (1.1)

**Theorem 1.** Let M be a right R-module finite as a right T-module. For
every x in M and every nonzero s in R, some h in M satisfies

    M = (x+h s) R.                                        (1.2)

The assumptions impose no Krull-dimension bound and no centrality of K
in R. The conclusion is only for modules finite over T.

The proof constructs h as a finite sum

    h = sum_i m_i c_i,        m_i in M, c_i in K,

with coefficients on the RIGHT. It retains the offset x and the displayed
tail s.

## 2. Scalar extension of the module

Use L from assumption 2 and extend sigma by the variable shift. Put

    R_L = T_L[w^+/-1;alpha],       M_L = M tensor_K L.

The latter is tensor extension of the underlying right K-vector space.
For t in T, b in L, and m in M define

    (m tensor b) . t = (m t) tensor b,
    (m tensor b) . c = m tensor (bc),           c in L,
    (m tensor b) . w = (m w) tensor alpha^-1(b).

The last formula is well-defined on the K-balanced tensor product: since
k w = w sigma^-1(k), changing m k tensor b into m tensor kb gives the
same result. The defining skew relation and its inverse then hold, so
this defines a right R_L-module. Right multiplication by w is invertible,
is alpha^-1-semilinear over T_L, and maps the original subspace M to M.

In particular M_L is finite over T_L. It is also the induced module
M tensor_R R_L: the right-normal-form map identifies R_L with
R tensor_K L as a left R-module, and its tensor with M gives the asserted
identification. A K-basis of L makes this left R-module free, hence
faithfully flat. The construction above establishes the right action
directly, without assuming that K is central in R.

## 3. A field-of-definition lemma

**Lemma 3.1.** Let V be an arbitrary K-vector space and E1,E2 subfields
of a common field L containing K, with E1 intersect E2 = K. Suppose a
subspace W of V tensor_K L is the scalar extension of a subspace over E1
and also of a subspace over E2. Then

    W = (W intersect V) tensor_K L.                       (3.1)

Proof. Choose a K-basis of V. For every finite subset of this basis let
V0 be its finite-dimensional span. Intersections commute with field
extension: apply exact scalar extension to the kernel of the map
W_i direct_sum (V0 tensor_K Ei) -> V tensor_K Ei,
(u,v) mapping to u-v. Thus W intersect (V0 tensor_K L) is defined over
both Ei. Its unique reduced row-echelon basis, in the fixed coordinate
basis of V0, has entries in both Ei and hence in K. This finite-dimensional
intersection therefore descends to K. Every vector has finite basis
support, so taking the union over V0 proves (3.1). QED.

**Lemma 3.2 (difference descent).** Every R_L-submodule N of M_L descends
to an R-submodule N0 of M:

    N0 = N intersect M,       N = N0 tensor_K L.           (3.2)

Proof. M_L is finite over the right Noetherian ring T_L. Hence N has
finitely many T_L-generators. Their coefficients involve only a finite
set F of variables X_(i,j). Put E_F=K(X_(i,j):(i,j) in F). The T_L-span
of these generators is scalar extension of their T_(E_F)-span. Thus N
is defined over E_F as an L-vector subspace of M_L.

Choose an integer q so large that F and F-q are disjoint, where q shifts
the second index. Because N is an R_L-submodule,

    N w^q = N.

If n1,...,nk generate N over T_L, then n1 w^q,...,nk w^q also generate
N over T_L: move a right T_L-coefficient across w^q using alpha^-q.
These new generators involve variables only in F-q. Right w^q sends
their original M-components to original M-components and sends K to K.
Consequently N is also defined over E_(F-q).

These disjoint rational subfields have intersection K inside L. Lemma
3.1 gives (3.2). Intersecting with the original M shows that N0 is stable
under every element of R, so it is an R-submodule. QED.

Finite generation over T_L is essential here. Finite generation only
over R_L would introduce unbounded parameter shifts when taking the
generated submodule and would not give the asserted finite field of
definition.

## 4. The generic source is an actual generator

If M=0, take h=0. Otherwise, simplicity gives R s R=R. Since M is finite
over T, it is finite over R, and there are finitely many m_i in M with

    M = sum_i (m_i s) R.                                  (4.1)

For example, choose R-generators y_l of M and a finite identity
1=sum_j r_j s v_j; the elements m_i can be the finite list y_l r_j.

Choose independent variables with one index i per element of this list,
and in M_L define

    h_gen = sum_i m_i X_(i,0),
    z_gen = x + h_gen s,
    N = z_gen R_L.

By Lemma 3.2, N=N0 tensor_K L for an R-submodule N0 of M. Write the tail
in its finite right-coefficient normal form

    s = sum_n w^n s_n,       s_n in T.

The exact order calculation is

    (m_i X_(i,0)) w^n s_n
      = (m_i w^n) s_n X_(i,-n).

Indeed X_(i,0) w^n = w^n X_(i,-n), and the variables commute with T.
It follows that

    z_gen = x + sum_(i,n) ((m_i w^n) s_n) X_(i,-n).        (4.2)

Pass to (M/N0) tensor_K L. Since z_gen lies in N, (4.2) is zero. The
finitely many distinct variables X_(i,-n), together with 1, are linearly
independent over K. Applying coordinate functionals to the finite
K-span of its module coefficients shows

    (m_i w^n) s_n in N0

for every i,n. Summing over n gives m_i s in N0. By (4.1), N0=M, and
hence N=M_L. This proves that z_gen really generates M_L. No inference
from success at one parameter point to generic success was used.

## 5. Return to coefficients in K

Choose finitely many R-generators y_l of M. Since z_gen generates M_L,
there are V_l in R_L with

    y_l = z_gen V_l.

Every V_l has finite Laurent w-support and finite T-support, and its
scalar coefficients are rational functions in finitely many X_(i,j).
Choose a common nonzero polynomial denominator D over K on the RIGHT so
that every V_l D has polynomial parameter coefficients. Then

    y_l D = z_gen (V_l D).                                (5.1)

These identities belong to the module over the parameter polynomial
ring; no rational denominator remains. The variable-shift automorphism
preserves that polynomial ring. Assumption 3 chooses c_i in K with
D((sigma^j(c_i))) nonzero. The substitution

    X_(i,j) -> sigma^j(c_i)

commutes with alpha and with multiplication by original R elements.
It therefore specializes (5.1) to identities in M itself. The specialized
scalar D(c) belongs to K* and is an actual unit of R. Multiplying each
identity on the RIGHT by D(c)^-1 shows every y_l belongs to

    (x + (sum_i m_i c_i) s) R.

This proves Theorem 1. The scalar D(c) need not be central in R; its
inverse is used only in the displayed right order.

## 6. Check the assumptions for the audited R_P

Use

    K = F_p(mu1,mu2),
    T = K[u1^+/-1,u2^+/-1][z^+/-1;theta],
    theta(u_i)=mu_i u_i,       theta restricted to K = id,
    alpha(mu^m)=mu^(Pm),       alpha(u^x)=u^(Px),
    alpha(z)=z,
    R_P = T[w^+/-1;alpha].

Simplicity and bilateral Noetherianity of the original ring are audited
in [lane L4](lane-L4-rp-candidate.md#2-the-candidate-r_p-class-n). No faithful
action on K by the entire grading group is asserted.

For the countable rational field L of Section 1, theta fixes its new
variables, and

    T_L = L[u1^+/-1,u2^+/-1][z^+/-1;theta].

The coefficient ring is a Laurent polynomial ring over the FIELD L, so
it is Noetherian. The automorphic skew-Laurent extension by z is right
Noetherian by the ordinary skew Hilbert basis theorem. This directly
checks the required extension property, including its countably many
parameter variables; it is not an inference that every Noetherian
K-algebra has that extension property.

It remains to check full polynomial separation in the actual K.

**Lemma 6.1 (full orbit separation).** For hyperbolic P as above and any
prime p, sigma on K satisfies assumption 3.

Proof. Put v=e1 and b=1+mu1. In the Laurent UFD
A=F_p[mu1^+/-1,mu2^+/-1], the elements

    b_j = sigma^j(b) = 1 + mu^(P^j v),       j in Z,

are irreducible. The exponent P^j v is primitive, so a unimodular monomial
change of coordinates turns b_j into 1+t, whose quotient Laurent ring
is a domain. They are pairwise nonassociate: two binomials of this form
can be associates only if their exponent vectors are equal or opposite.
An equality P^j v = +/- P^k v with j != k would give a nonzero vector
fixed by a positive power of P. This is excluded.

Thus the b_j are multiplicatively independent in K*. Let Q be a nonzero
polynomial over K in finitely many variables Z_j. For its distinct
monomials indexed by exponent vectors nu, put

    lambda_nu = product_j b_j^nu_j.

Unique factorization shows these are pairwise distinct. At c=b^n the
orbit evaluation of Q is

    sum_nu a_nu lambda_nu^n.

For n=0,...,k-1, where k is its number of monomials, these are the
Vandermonde evaluations at k distinct elements lambda_nu of K. The
Vandermonde determinant is nonzero in every characteristic. They cannot
all vanish unless every coefficient a_nu is zero. Thus the finite-orbit
tuples of c in K separate every nonzero polynomial, with no degree
restriction.

For finitely many independent families i, apply the same argument
successively to the nonzero polynomial's coefficients, or use the tensor
product of the finite Vandermonde matrices. One may choose each c_i
among b^n, n>=0. This proves precisely assumption 3. QED.

## 7. The integral Stafford identity at finite-T anchors

**Corollary 7.1.** In the audited R_P, let d be regular and suppose
R_P/dR_P is finite over T. For every a != 0 in R_P and B in R_P there
are H,U,V in R_P with

    1 = d U + (B+H a) d V.                                (7.1)

Proof. In M=R_P/dR_P let q=1+dR_P. Apply Theorem 1 with

    x=q B d,        s=a d.

Right regularity of d gives a d != 0. Write the produced h as q H,
using that M is cyclic over R_P. Then

    x+h s = q (B+H a) d

generates M. Hence some V in R_P has q=q(B+H a)dV. The difference
1-(B+H a)dV lies in dR_P, giving U in the stated right order.

More concretely, lift the finitely many m_i used in Section 4 to m_i=q r_i
with r_i in R_P. The specialized source has

    H = sum_i r_i c_i,

with c_i in K on the right. The identities in Section 5 provide the
integral cofactor V after right division by the actual scalar unit D(c).
Finally 1-(B+Ha)dV=dU is an identity in the original ring. No inverse of
a nonunit of T, of C, or of R_P appears in this return. QED.

For d=w-1, the audited telescoping map identifies R_P/dR_P with T_T,
so the finite-T hypothesis holds with one generator. Consequently (7.1)
holds at w-1 for EVERY nonzero a in R_P and EVERY B in R_P, including
tails containing w. Each m_i then has a representative in T, so H may be
chosen in T. Equivalently, for a in T and b=pi(B), this constructs h in T
with

    sum_j alpha^j(alpha^-1(b+h a)-(b+h a)) T = T.

The same corollary applies whenever the extreme nonzero w-coefficients
of d are units in T. After shifting the lowest degree to zero, the
relations d w^n reduce all positive degrees using the unit leading
coefficient and all negative degrees using the unit trailing coefficient.
Thus the quotient is generated over T by a finite interval of w-powers.

For example,

    d = w^2 + (u1+u2+z)w + 1

has unit extreme coefficients and noncollinear support in the (z,w)
plane, so Corollary 7.1 applies beyond segment supports.

This finite-T condition is not automatic. A coefficient anchor such as
1+u1+u2 has a quotient with unbounded w-degrees over T, and a nonunit
extreme coefficient prevents the displayed degree reductions. This note
does not prove S for those anchors, for arbitrary R_P modules, for every
class-N ring, or for arbitrary simple right Noetherian rings.

## 8. Verification scope and cycle record

The written proof uses three independent load-bearing mechanisms:
finite-T Noetherianity and difference descent; coefficient extraction and
source retention; full orbit separation and right-denominator
specialization. These received separate proof-audit scopes. The checker
`python3 -I research/lane_L4c_difference_source.py` verifies the sign
X_(i,0) w^n = w^n X_(i,-n); small exact Vandermonde examples check the
concrete orbit arithmetic. No finite
test establishes descent or the all-source conclusion.

```text
TASK / MODE / RESULT:
  L4c-difference-source / REPAIR / positive theorem, component audits PASS.
CLAIM AND SCOPE:
  Prescribed affine cyclicity for every right R_P-module finite over T;
  integral S at every regular anchor with R_P/dR_P finite over T,
  including w-1, with every nonzero a in R_P and every B.
EVIDENCE:
  Complete generic-source, field-of-definition and specialization proof;
  actual source h=sum m_i c_i and integral H,U,V reconstruction.
FIRST GAP:
  none in the stated finite-T scope;
  arbitrary anchor -> finite-T quotient is false in general.
SURVIVING CONDITIONAL SUFFIX:
  Any additional anchor proved to have finite-T quotient enters (7.1)
  immediately; no critical-source or FS hypothesis is assumed.
NON-CLAIMS:
  No all-H counterexample; no all-anchor theorem for R_P; no universal S,
  G1 or G2 claim; no faithful centre action for the full R_P grading group;
  no inference from a localized source or from finitely many tests.
LEDGER:
  Proposed positive resolution of CF-28 at the designated R_P anchor;
  FA-12 remains a candidate at anchors outside the finite-T scope.
NEXT DISTINCT ACTION:
  Study non-finite-T anchors without assuming their residual modules
  have a finite field of definition.
```
