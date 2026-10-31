# Finite dimension without central scalars: exact width and activation boundary

31 October 2026. Baseline: `8b24f8f136d1cf85024b23843d87b55e7e8c51c6`.
Concurrent singular-anchor work through `3afc09a54578234e44bff4b28c13633f2cec5dc7`
was inspected and is preserved.
This pass targets the two-term affine identity for every simple right
Noetherian ring of finite integer right Krull dimension, with no condition
on the centre. That target is NOT proved here. The results below are a
complete dimension-dependent affine theorem and a sharp diagnosis of the
finite-scalar activation step. They are not a target counterexample.

All rings are nonzero, associative and unital. All modules are right
modules. Regular means regular on both sides. Dimension is the right
Gabriel--Rentschler dimension, with dimension -1 for zero. The proof was
self-audited; no independent review, Lean build, or priority claim is made.

## 1. Characteristic-free affine width, with common coefficients for finite families

**Theorem 1.** Let R be simple and right Noetherian. Let d_1,...,d_s be a
finite list of regular elements. Suppose every nonzero R/d_jR has finite
integer dimension at most N, where N>=0. For every array of prescribed
B_(j,i) in R and nonzero a_(j,i) in R, 1<=j<=s, 1<=i<=N+1, there exist

    H_1,...,H_(N+1), U_j, V_(j,i) in R

such that, for every j,

    1 = d_j U_j + sum_(i=1)^(N+1) (B_(j,i)+H_i a_(j,i)) d_j V_(j,i).  (1)

The SAME H_i serves every input j at position i. The offsets and tails can
all differ. Tails can be singular. If R has finite right dimension n>=1,
one may take N=n-1 for every list of regular anchors, so n correction
slots suffice. If n=0, every regular element is a unit and no correction
is needed.

The numerical dimension-dependent generator bound is classical Stafford /
Robson territory, not a new two-generator theorem. The precise simultaneous
prescribed-slot statement and its short deduction are recorded here to
expose what the current field-free selection input really supplies.
Historical priority for this formulation has not been established.

### Proof

Use the finite-source theorem in
[additive source selection](additive-rank-source-selection-2026-10-31.md),
Theorem 2. Its input is the classical additive Amitsur rank lemma, ordinary
faithfulness in a simple ring, and finitely many finite-length Gabriel
quotient objects. It does not assume the two-term Stafford law.

Set J_(j,0)=d_jR. At step i, omit j for which J_(j,i-1)=R. For each remaining
j put C_j=R/J_(j,i-1) and e_j=dim C_j. This is a Noetherian Goldie-torsion
module, since it is a quotient of R/d_jR. In the torsion-category Gabriel
quotient F_(e_j) killing dimensions below e_j, V_j=F_(e_j)(C_j) has finite
composition length. The section-unit image q_j of 1+J_(j,i-1) is epic.
Use offset z_j=q_j B_(j,i)d_j and nonzero tail t_j=a_(j,i)d_j. The tail is
nonzero because d_j is regular, not because a_(j,i) is regular.

Simultaneous field-free source selection gives one H_i such that every
z_j+q_j H_i t_j is epic. Define the ACTUAL increasing right ideals

    J_(j,i)=J_(j,i-1)+(B_(j,i)+H_i a_(j,i))d_jR.

Their residual quotients have zero F_(e_j)-image and dimension at most e_j;
hence their dimensions are strictly less than e_j. There are at most N+1
nonzero levels, so J_(j,N+1)=R for every j. Membership of 1 gives the
individual U_j,V_(j,i) with exactly the displayed multiplication order.
If no tests remain at a step, take H_i=0; later cofactors can be zero.

For the ring-dimension assertion, a regular nonunit d gives a strictly
descending chain R>dR>d^2R>... . Multiplication by d^k identifies every
successive quotient with R/dR. Deviation in a ring of dimension n forces
this quotient's dimension below n. In dimension zero a regular nonunit
would give an impossible descending chain in an Artinian module. QED.

**Scope.** For one anchor of quotient dimension N=0, (1) IS the requested
two-term identity, as already known from finite-length compression. For
N=1 it gives three summands, not two. For general N it gives N+2 summands,
counting the retained dU. One must not collapse the sum into a single
product: the independent right cofactors V_i prevent that inference.

The proof avoids activation entirely by retaining the previous generated
right ideal. This is exactly the freedom that the one-correction theorem
forbids. Formal finiteness of the number of dimension levels does not
compress N+1 correction slots into one.

## 2. An exact scalar-activation budget

Let k be a central field, and let V be a finite-length object in a k-linear
abelian category with a k-linear section functor G to R-modules. For each
simple composition type Q set

    m_Q = dim_(End(Q)) Hom(V,Q),     b(V)=sum_Q m_Q.

This sum is finite; it is the composition length of the semisimple head.
Let v,u in G(V), with v epic in the sense of the source-selection note.

**Lemma 2.** At most b(V) scalars lambda in k make v+lambda*u non-epic.
Zero is not bad. For a finite list of such pencils, the number of bad
scalars is at most the sum of their b(V)'s.

**Proof.** Fix Q. Evaluation at v is an injective End(Q)-linear map P from
Hom(V,Q) to G(Q). Choose a linear retraction L of P, and let A be evaluation
at u. Failure of injectivity of P+lambda*A implies failure of
1+lambda*LA. For lambda!=0 this gives the central eigenvalue -lambda^(-1)
of the m_Q-dimensional endomorphism LA. Eigenvectors for distinct central
eigenvalues are independent, by the usual subtraction induction, so there
are at most m_Q such scalars. Take the union over Q and over the finite
list of pencils. The epic-germ detector supplies the equivalence with
epimorphy. QED.

**Finite-field criterion.** If k=F_q and the total budget b is less than
q-1, a good NONZERO scalar exists. In the direct-quotient descent this
budget includes its auxiliary quotient and all retained tests. This is
an a posteriori sufficient criterion, not a dimension-only bound or a
proof that the budget inequality always holds.

The estimate is sharp already in linear algebra. On a (q-1)-dimensional
space indexed by c in F_q^*, let P=1 and let A be diagonal with entries
-c^(-1). Then P+lambda*A is singular at EVERY nonzero lambda, since its
c=lambda coordinate vanishes. The count concerns the chosen central field; a larger endomorphism
division ring does not by itself enlarge the available central scalar set.

## 3. An actual simple Noetherian ring where every projective pencil direction fails

The following strengthens a bare finite-matrix warning: it realizes the
failure in valid regular-anchor auxiliary data for every finite field.
It includes the direction g itself, so swapping f and g or merely changing
the basis of their scalar span does not cure the failure.

**Theorem 3.** For every prime power q there are a simple bilateral
Noetherian domain R with Z(R)=F_q and right dimension one, a regular
nonunit d, elements f,g, and nonzero T with L=Td, such that

    I=dR+fdR,       Q=dR+gdLR,
    R/I is simple,  R/Q has finite length,
    fdT is in dR (hence fdL is in dR),
    (1+I)gdL generates R/I,

but

    dR+(alpha*f+beta*g)dR != R
             for every (alpha,beta) in F_q^2.                     (2)

Nevertheless the SAME d has an actual certificate 1=dU+hd with h,U in R.
Thus (2) refutes only this fixed scalar-pencil method, not Stafford.

### The ring and its simple module

Put K=algebraic-closure(F_q), sigma(c)=c^q, theta=sigma^(-1), and

    R=K[t,t^(-1);sigma],       tc=sigma(c)t.

Skew polynomial division over the field, after Laurent normalization,
shows that every left and right ideal is principal. Hence R is bilateral
Noetherian. Leading terms prove it is a domain. In a nonzero two-sided
ideal choose an element of least Laurent width, normalize its lowest
exponent to zero and constant coefficient to one, and commute with K.
A nonzero commutator has smaller width. If every such commutator is zero,
each nonzero positive exponent would make a nontrivial power of sigma fix
all of K. That is impossible. The normalized element is 1, proving simplicity.
Commuting with K excludes nonzero Laurent exponents in a central element;
commuting with t then gives Z(R)=K^sigma=F_q.

Every quotient R/sR, s!=0, is finite-dimensional over K, bounded by the
Laurent width of s, by leading- and trailing-term reduction. Consequently
it has finite R-module length. For any chain of nonzero principal right
ideals the consecutive quotients are of this form. This proves dim R<=1.
The strict chain of powers of the nonunit t-1 proves dim R=1.

Let S=K as a right R-module, with its usual K-action and x*t=theta(x).
The relation defining R holds. It is simple, and End_R(S)=F_q.
A vector (z_1,...,z_m) generates S^m exactly when its coordinates are
F_q-linearly independent. For sufficiency use the columns of the first m
t-translates. Their Moore matrix is nonsingular: a relation among columns,
after applying sigma^(m-1), would give a nonzero q-linearized polynomial
of degree at most q^(m-1) vanishing on the q^m elements of the F_q-span
of the z_i. Necessity follows by applying an F_q-linear coordinate relation.
This argument proves the criterion without importing a cyclicity theorem.

Every nonzero element s=sum_j t^j c_j acts surjectively on S. Indeed
x*s=sum_j theta^j(x)c_j. After applying a sufficiently high sigma power,
solving x*s=b is solving a nonconstant polynomial equation over the
algebraically closed field K. Distinct exponents prevent cancellation of
its nonzero highest coefficient. The coordinatewise action on S^m is
therefore also surjective.

### Explicit auxiliary data

Set m=q+1 and choose eta=(eta_1,...,eta_m) to be an F_q-basis of F_(q^m).
It is a cyclic vector of X=S^m and is killed by

    d=t^m-1.

The map r -> eta*r identifies R/dR with X: it is onto, and both sides
have right K-dimension m. Write eta=1+dR under this identification.

Choose an F_q-basis of F_(q^q), labelled

    (b_c)_(c in F_q^*), b_infinity.

Take T=t^q-1 and L=Td. Choose w in K with w*L=1, using the surjectivity
just proved. Define vectors, in the stated coordinate order,

    v=((b_c)_(c in F_q^*), b_infinity, 0),
    u=((-c^(-1)*b_c)_(c in F_q^*), 0, w).

All first q coordinates of v are killed by T, so vT=0 and vL=0. Also

    uL=(0,...,0,1).

Surjectivity of right d on X and cyclicity of eta give f,g in R with
eta*f*d=v and eta*g*d=u. These are actual finite skew polynomials:
choose coordinatewise preimages under d, then solve the invertible m-by-m
Moore system to express each preimage as eta times a polynomial of degree
less than m.

The image I/dR is S^q direct_sum 0, because the b coordinates are independent.
The image Q/dR is the last copy of S, because uL is its standard generator.
Thus R/I is simple, R/Q has length q, fdT (and fdL) is in dR,
and gdL generates R/I.
The second-call source is exactly F_2=gdT, with F_2d=gdL and tail dT;
this is the ordered zero-offset tail for a=1, r=1 in the direct proof.

For (alpha,beta)!=(0,0), if beta=0 the last coordinate of alpha*v+beta*u
vanishes. If alpha=0 its infinity coordinate vanishes. Otherwise choose
c=beta/alpha in F_q^*: its c coordinate vanishes. Therefore no such vector
generates X. This proves (2), including all projective pencil directions.
On V=R/Q, however, v IS epic, as required by the ordinary-pencil step.

Finally choose h with eta*h*d=eta, again using surjectivity under d.
Then 1-hd belongs to dR, giving 1=dU+hd, with V=1. For offset B=f and
tail a=1, use H=h-f. Thus there is an exact solution outside the failed
scalar plane. The example cannot be promoted to a target counterexample.

**Consequence.** A finite Krull-dimension hypothesis alone does not make
the old scalar-activation method valid: all displayed auxiliary conditions
can hold at e=0, in a ring of dimension one, for every size of finite centre,
while every direction in the fixed scalar plane fails. This does NOT rule
out choosing a different correction jointly with its activating operation.

## 4. Executed controls and the precise remaining implication

`python3 research/check_finite_centre_activation.py` constructs f,g,d,T,L,h,U
for q=2 in GF(2^24)[t,t^(-1);Frobenius], embedded in the ring over K above.
The finite coefficient subring itself is not simple and is NOT claimed to be.
The script verifies its modulus, right-normal multiplication, the Moore
reconstruction, fdL membership, the ordered second-call identity, failure
of f,g,f+g, and the good exact certificate 1=dU+hd. Wrong-order and corrupted
cofactor controls are rejected. `research/finite_centre_activation_certificate.json` records every coefficient;
the checker also compares its reconstructed certificate with that file.

The executed checker passed 687 counted assertions. Further controls test
the sharp scalar budget in eight finite fields, seeded finite matrix pencils,
and 125 skew associativity cases. These are
finite controls only. Simplicity, right Noetherianity, the all-q theorem,
and the universal affine width theorem rest on the written proofs.

The requested one-correction statement for finite-dimensional simple rings
still lacks a proof of:

    finite-dimensional simple right Noetherian R, regular d, a!=0, B
       ==> 1=dU+(B+Ha)dV for some H,U,V in R,

when the centre is finite and the existing class-specific producers do not
apply. Theorem 1 removes the centre condition by retaining extra generators;
it does not remove those extra generators. Theorem 3 invalidates a fixed
scalar-plane repair; it does not disprove existence of an unrestricted H.
The infinite-centre theorem and the independent predecessor results are
neither withdrawn nor promoted by this pass. No new Lean theorem is claimed.

## Sources and attribution boundary

The field-free finite-source input and its classical Amitsur attribution are
in `docs/additive-rank-source-selection-2026-10-31.md`. The original finite
strata and Goldie inputs are those of `docs/direct-quotient-descent-2026-10-31.md`.
Stafford, *Completely Faithful Modules and Ideals of Simple Noetherian Rings*,
BLMS 8 (1976), 168-173, DOI 10.1112/blms/8.2.168, is a classical
numerical generator-bound predecessor. Its publisher metadata, not a fresh
full-text comparison, was retrieved in this pass. Robson's quotient-category
bounds retain their recorded attribution in `literature/SOURCES.md`.
The elementary scalar eigenvalue argument is not a new linear-algebra theorem.
No novelty follows from the lack of a located prior statement with the exact
simultaneous affine quantifiers or the all-q auxiliary counterexample.
