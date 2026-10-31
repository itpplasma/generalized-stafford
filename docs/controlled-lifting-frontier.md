# Direct controlled lifting and its finite-head boundary

A direct lifting construction supplies a correction that both generates
the current top obstruction and keeps the auxiliary quotient's dimension
under control. In the [relative proof, Section 5](relative-full-ore-2026-10-30.md#5-proof-of-theorem-a),
a second recursive Stafford call performs this task. The construction here
replaces that call when the part of the principal quotient above the
residual dimension has a finite-length head in the relevant Gabriel quotient.
The lifting construction needs no central field, and its tests may lie
at arbitrary ordinal Krull strata. Its later descent step still uses an
infinite central field. The stronger finite-length condition holds when the
principal quotient is at most one dimension level above the residual.
An explicit example in the third Weyl algebra has both infinite higher
length and an infinite-length head, so neither sufficient condition can
be assumed at every step. This does not refute controlled lifting.

## 1. Conventions and the direct lifting lemma

All modules are right modules. Let R be a right Noetherian ring, with no
central-field assumption. Let S be a right Ore denominator set of
regular, full elements: each s in S is a non-zero-divisor on both sides
and generates the two-sided ideal R s R=R. Write Kdim for right
Gabriel--Rentschler Krull dimension, with Kdim(0)=-infinity.

Work in the category T_S of S-torsion modules, whose elements are killed
on the right by members of S. For an ordinal alpha, write F_alpha for
its exact Gabriel quotient by modules locally of dimension below alpha,
and G_alpha for the section functor taking values in T_S. We use the
ordinal dimension and finite-top-length facts of
[fixed-anchor gluing, Section 1](fixed-anchor-gluing.md#1-ordinal-strata-and-finite-top-length),
with the torsion-category restriction and germs of the
[relative argument, Sections 2--3](relative-full-ore-2026-10-30.md#2-why-the-torsion-category-not-all-of-mod-r).
In particular, for a finitely generated ordinal-dimensional X,

    F_alpha(X)=0  iff  Kdim X<alpha,
    Kdim X<=alpha  implies  length F_alpha(X)<infinity.

If X=R/I is S-torsion, its canonical germ q_I is the image of 1+I under
the adjunction unit X -> G_alpha F_alpha(X). The germ is called epic when
its cyclic submodule becomes all of F_alpha(X) after applying F_alpha.
Products q_I r mean ordinary right multiplication in the section module;
they do not require the usually undefined object F_alpha(R).

We use [source selection over ordered localizations](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field),
including its ordinal Krull specialization.
An admissible test is a tuple (alpha,V,q,z,b): alpha is its quotient
stratum, V a finite-length object there, q an epic germ, z any germ in
the same section module, and b in S. A source t in R satisfies the test
when z+q t b is epic. Given B in R and a in S, finite source selection
chooses H in R so that t=B+Ha satisfies any finite list of such tests.
When R contains an infinite central field k, ordinary epic pencils also
show that a test already satisfied by f remains satisfied by f+lambda g
outside finitely many lambda in k, for any fixed g in R.

**Lemma (direct controlled lifting).** Fix d,a in S and f in B+Ra, with
B in R. Suppose I=dR+fdR is proper and e=Kdim(R/I) is an ordinal. Assume

    length F_(e+1)(R/dR)<infinity.                         (H)

Then there are g in Ra and L in S such that

    fdL in dR,    Kdim R/(dR+gdLR)<=e,
    q_I gdL is epic in F_e(R/I).                          (1)

Condition (H) holds, in particular, if Kdim(R/dR)<=e+1. The lemma assumes
only the stated ordinal quotient machinery; it does not assume an
arbitrary-ordinal Stafford compression theorem or a separate ordinal
dimension for R/dR when (H) is known. Arbitrary additional finite tests
on f+g may be prescribed simultaneously.

**Proof.** The right Ore condition supplies L in S and C in R such that
fdL=dC. Put X=R/dR and Y=R/I. Both modules belong to T_S. The objects
V=F_(e+1)(X) and W=F_e(Y) have finite length, by (H) and finite top
length, respectively. Their canonical germs q_X and q_I are epic.

Apply finite source selection with affine source offset zero, affine
tail a, and the two admissible tests in the tuple notation just defined:

    (e+1, V, q_X, 0, dL),    (e, W, q_I, 0, dL).

The tail dL belongs to S. This gives g=Ha for some H in R such that
q_X gdL and q_I gdL are epic. Exactness and naturality identify the
cokernel of the first germ image with

    F_(e+1)(R/(dR+gdLR)).

Its vanishing gives Kdim R/(dR+gdLR)<e+1, equivalently dimension at most
e. The second test gives the last assertion of (1). This uses finite
source selection, rather than the relative Stafford compression theorem.
The source-selection argument uses finite-length targets, annihilator
separation, full-denominator escape and additive coset avoidance. It
requires neither a field nor finite integer indices.

For an additional test (alpha,V',q,z,b) on f+g, include the test
(alpha,V',q,z+qfb,b) on the zero-offset source g. Its value is
(z+qfb)+qgb=z+q(f+g)b. Finitely many such tests are therefore retained
without changing the argument. This does not assert that f+g itself
already lowers the residual dimension. QED.

### 1.1. A finite head suffices

For an object V, call a subobject K **superfluous** if C+K=V forces
C=V for every subobject C. The direct lifting lemma remains true if
(H) is replaced by the existence of an epimorphism pi:V -> A, where

    V=F_(e+1)(R/dR),    length A<infinity,
    ker(pi) is superfluous in V.                         (H_quot)

In the present setting V is Noetherian. Its radical rad(V), defined as
the intersection of its maximal proper subobjects, is superfluous.
Consequently the following intrinsic condition suffices:

    length(V/rad(V))<infinity.                           (H_head)

The quotient V/rad(V) is called the head of V. Condition (H) implies
(H_head), so the original lemma and its proof remain an easy sufficient
case. No semisimplicity of the head is needed.

**Proof.** First, an exact Gabriel quotient F with fully faithful right
adjoint G preserves Noetherian objects. For a subobject U of F(X), write
p_U:F(X) -> F(X)/U for the quotient and eta_X:X -> GF(X) for the unit.
Set

    N(U)=ker(G(p_U) eta_X).

Exactness of F identifies F(N(U)) with the kernel of F(G(p_U) eta_X).
Under the counit isomorphism FG -> Id, naturality and the triangle
identity identify this map with p_U, so F(N(U))=U as subobjects of F(X).
If U is contained in U', the quotient p_U' factors through p_U; applying
G to this factorization gives N(U) contained in N(U'). An ascending
chain of subobjects of F(X) therefore lifts to one in X and stabilizes
when X is Noetherian. This does not require G to preserve epimorphisms.
Apply this to the Noetherian S-torsion module X=R/dR to obtain that V
is Noetherian.

Every proper subobject C of a Noetherian object V is contained in a
maximal proper subobject P, since otherwise successive strict
enlargements contradict the ascending chain condition. Intersections
of subobjects exist in this Grothendieck category. If C+rad(V)=V with
C proper, then C and rad(V) both lie in such a P, a contradiction.
Thus rad(V) is superfluous, proving that (H_head) implies (H_quot).
For V=0 take rad(V)=0.

It remains to prove the lift under (H_quot). Choose L in S with fdL in
dR, as before, and put W=F_e(R/I), which has finite length. Compose

    t:X --eta_X--> G_(e+1)(V) --G_(e+1)(pi)--> G_(e+1)(A),
    q_A=t(1+dR).

Applying F_(e+1) and the counit identifies F_(e+1)(t) with pi. Since X
is cyclic, q_A is an epic germ in A; no module-level epimorphism under
G_(e+1) is asserted. Finite source selection with zero offset, affine
tail a, and the tests

    (e+1,A,q_A,0,dL),    (e,W,q_I,0,dL)

gives g=Ha in Ra. Put Z=(dR+gdLR)/dR and C=F_(e+1)(Z), viewed as a
subobject of V by exactness. Naturality identifies the selected cyclic
image in A with pi(C). The first test makes pi(C)=A, hence
C+ker(pi)=V and superfluity gives C=V. Exactness then yields

    F_(e+1)(R/(dR+gdLR))=0.

The quotient is finitely generated and S-torsion, so its dimension is
below e+1, equivalently at most e. The second test gives the remaining
epicity in (1), and additional tests on f+g have the same shifted
offset z+qfb as in the original proof. If A=0, superfluity forces V=0;
omit that vacuous test and the dimension bound already holds. QED.

Whenever the higher finite-length target is used in direct lifting or
the finite simultaneous constructions of Sections 4.2--4.3, it may
therefore be replaced by this finite head and its germ q_A. Epicity in
the head forces epicity in V by the same superfluity argument. All
other tests are unchanged. This is a sufficient condition; no example
in the stated full-Ore setting where V is non-Artinian and has
finite-length head has been established here. It does not prove lifting
for arbitrary non-Artinian V or all-ordinal Stafford compression.

## 2. The correction has the required descent property

For this section assume additionally that R contains an infinite central
field k. The field-free lift supplies precisely the input needed by the
existing colon and pencil argument. Set

    Q=dR+gdLR,    K={s in R:gd s belongs to dR},
    J=dR+fdK.

The module-level mixed-anchor colon lemma in
[the relative argument, Section 4](relative-full-ore-2026-10-30.md#4-a-module-level-mixed-anchor-colon-lemma)
gives Kdim(R/J)<=max(Kdim(R/I),Kdim(R/Q))<=e. It also gives

    J subset dR+(f+lambda g)dR

for every central scalar lambda. This maximum bound is for Krull
dimension, not composition length.

In F_e(R/J), let v=q_J fd and u=q_J gd. Then vL=0 because fdL belongs
to dR. The quotient by the image of v is F_e(R/I), and the last condition
of (1) says that uL generates this quotient. If F_e(R/J) is nonzero, it
has finite length, so the activated-pencil lemma makes v+lambda u epic
outside finitely many scalars in k. If F_e(R/J) is zero, its quotients
already have dimension below e. Consequently a suitable scalar gives

    Kdim R/(dR+(f+lambda g)dR)<e.

For any additional finite list of admissible tests already satisfied by
f, ordinary epic pencils exclude only finitely many more scalars. Since
k is infinite, one scalar meets all these requirements. The corrected
source remains in B+Ra because g belongs to Ra. In particular, when e=0
the corrected quotient is zero.

## 3. Finite higher length is not automatic

Let R=A_3(k) be the third Weyl algebra over a characteristic-zero field,
with generators x_i, partial_i satisfying
[partial_i,x_j]=delta_ij and all other generator commutators zero. This is
a simple Noetherian domain of finite right Krull dimension 3: see
[Stafford, Section 1, p.430](https://doi.org/10.1112/jlms/s2-18.3.429)
for the Noetherian domain and
[Bellamy, Sections 1 and 3](https://arxiv.org/html/2510.19344v2#S3),
citing McConnell--Robson Theorem 6.6.15, for simplicity and dimension.
Thus its nonzero elements are full and regular, and form an Ore set by
Goldie's theorem; k is infinite. The standing hypotheses apply. Take
S=R\{0}, d=x_1, a=1, and

    f=x_2 partial_1+(1/2)x_3 partial_1^2,
    I=x_1R+fx_1R.

The identities

    fx_1-x_1f=x_2+x_3 partial_1=:h,
    hx_1-x_1h=x_3

show first that h belongs to I, then that x_3 belongs to I, and finally
that x_2=h-x_3 partial_1 belongs to I. Here hx_1 belongs to the right
ideal I and x_1h belongs to x_1R. Conversely, the displayed expression
for f shows that fx_1 belongs to x_1R+x_2R+x_3R. Thus

    I=x_1R+x_2R+x_3R.

The quotient R/I is the polynomial module k[partial_1,partial_2,partial_3].
Right multiplication by x_i differentiates, and multiplication by partial_i
raises degree. Successive differentiation reduces a nonzero polynomial to
a nonzero constant, so this module is simple. Hence e=0.

Nevertheless F_1(X), for X=R/x_1R, is not Artinian. Consider the
descending submodules

    X_m=(x_1R+x_2^mR)/x_1R,    m=0,1,2,... .

Left multiplication by x_2^m identifies X_m/X_(m+1) with
R/(x_1R+x_2R): the Poincare--Birkhoff--Witt (PBW) basis gives exactly this
kernel. That factor is not Artinian, since its submodules generated by
x_3^j form a strict infinite descending chain. It has finite Weyl Krull
dimension at least one, and therefore survives F_1. Exactness makes all
the successive quotients F_1(X_m)/F_1(X_(m+1)) nonzero. Thus F_1(X) has
infinite length, although the current residual is simple.
This disproves (H) for these data. The same example also fails (H_head),
as follows.

### 3.1. The actual higher quotient has an infinite-length head

For the same R, S and X, put V=F_1(X). For every lambda in k define

    M_lambda=R/(x_1R+(x_2-lambda)R),    Q_lambda=F_1(M_lambda).

We prove that the Q_lambda are nonzero, pairwise nonisomorphic simple
quotients of V. Consequently V/rad(V) has infinite length. This uses the
actual torsion category T_S and works over every characteristic-zero
field k; algebraic closedness is not assumed.

Write B=A_1(k) for the Weyl algebra generated by x_3,partial_3, and
P=k[t_1,t_2]. PBW identifies M_lambda with P tensor_k B, with right
partial_i acting by multiplication by t_i for i=1,2, right x_1 acting
by differentiation in t_1, right x_2 acting by lambda plus differentiation
in t_2, and B acting on its own factor by right multiplication. The map
R -> P tensor_k B sending 1 to 1 tensor 1 is onto, with kernel precisely
the displayed defining right ideal. In particular, x_1 acts locally
nilpotently on X and each M_lambda, so these modules belong to T_S.

Every R-submodule of M_lambda is P tensor J for a unique right ideal J
of B. Indeed, for a submodule N set J=N intersection B, viewing B as
the constant polynomials. Then P tensor J is contained in N. In a
nonzero polynomial u=sum t_1^a t_2^b c_(a,b) in N choose a nonzero term
of maximal total degree a+b. Right multiplication by
x_1^a (x_2-lambda)^b kills every other term and extracts a!b! c_(a,b).
Thus c_(a,b) belongs to J. Reconstruct its monomial by multiplication by
partial_1^a partial_2^b, subtract it, and repeat to extract all coefficients.
This proves equality. The same argument works with any right B-module
as coefficient module, so all submodule intervals correspond as well:
the submodule lattice of M_lambda/(P tensor J) is that of B/J.

We need the following first-Weyl fact: B is Noetherian and not Artinian,
every B/J with J nonzero has finite length, and Kdim B=1. Here is a
direct proof. The Bernstein filtration B_n, spanned by
x_3^a partial_3^b with a+b<=n, has associated graded ring k[u,v]. Thus
B is Noetherian and a domain. For a nonzero element c of degree d>0,
additivity of degree gives

    gr(B/cB)=k[u,v]/(sigma(c)),
    dim_k (B/cB)_n=binom(n+2,2)-binom(n-d+2,2)
                    =d n+(3d-d^2)/2,    n>=d,

where sigma(c) is the leading homogeneous symbol. Every subquotient of
B/cB, with its induced filtration, has finitely generated associated
graded module over k[u,v]: graded submodules are finitely generated by
Noetherianity, and graded quotients retain this property. Its filtered
dimensions are bounded by those of B/cB, so its cumulative Hilbert
polynomial has degree at most one and a nonnegative integer slope.
Slope zero would make the subquotient finite-dimensional.
A nonzero finite-dimensional B-module is impossible, since the right
Weyl relation expresses the identity as a commutator of its two action
matrices, contradicting the trace identity in characteristic zero.
Thus every nonzero subquotient has slope at least one. Induced filtered
exact sequences are exact at every level, so these slopes add; every
finite strict submodule chain in B/cB has at most d nonzero factors.
Hence B/cB has finite length. Degree-zero c is a unit, and every B/J
with J nonzero is a quotient of some B/cB.

The chain B > x_3B > x_3^2B > ... is strict by PBW, so B is not Artinian.
In any descending chain of right ideals, each factor with nonzero lower
ideal embeds in B modulo that ideal and is Artinian. A zero lower ideal
is followed only by zero factors. The defining deviation condition gives
Kdim B<=1, hence Kdim B=1. Each nonzero right ideal contains cB
isomorphic to B, so it too has dimension one. The filtered argument is
also the first-Weyl case of the standard multiplicity proof in
[Mustață, Section 4.2, Theorem 4.11(ii) and Example 4.14, pp.29--31](https://websites.umich.edu/~mmustata/DmodulesNotes.pdf).
The direct proof above works over every characteristic-zero field and
needs no Bernstein inequality.

The submodule-lattice correspondence now shows that M_lambda has
dimension one, every nonzero submodule has dimension one, and every
quotient by a nonzero submodule has finite length. Let L_1 be the kernel
of F_1 in T_S, namely the locally Artinian modules. Since M_lambda is
Noetherian, it has no nonzero L_1-submodule: such a submodule would be
finitely generated and Artinian. Exactness and subobject lifting therefore
make Q_lambda nonzero simple. Explicitly, a subobject of Q_lambda is
F_1(N) for some N contained in M_lambda; if N is nonzero, the finite-length
quotient M_lambda/N is killed, and otherwise the subobject is zero.

It remains to distinguish these simple objects after Gabriel localization.
Every morphism Q_lambda -> Q_mu has a roof
M_lambda <-s- E -f-> M_mu with ker(s),coker(s) in L_1; see
[Stacks Project, Lemma 12.10.6](https://stacks.math.columbia.edu/tag/02MS).
The image f(ker(s)) is an L_1-submodule of M_mu and is therefore zero.
Thus f descends to an ordinary R-linear map N -> M_mu, where
N=im(s) is contained in M_lambda and M_lambda/N belongs to L_1.
This reduction checks arbitrary Gabriel morphisms, not only ordinary Hom.

For lambda!=mu, right multiplication by T=x_2-lambda is locally nilpotent
on N. On the entire M_mu it is the invertible k-linear operator c+D,
where c=mu-lambda!=0 and D is differentiation in t_2. Its inverse is
c^(-1) sum_(j>=0) (-c^(-1)D)^j, a finite sum on each vector. For v in N
choose r with vT^r=0. R-linearity gives f(v)T^r=f(vT^r)=0, and
invertibility forces f(v)=0. This uses R-linearity of f without treating
right multiplication by T as R-linear. Every roof is zero, so
Hom(Q_lambda,Q_mu)=0 and the nonzero simple objects Q_lambda are
pairwise nonisomorphic.

Finally X maps onto every M_lambda, so exactness gives V ->> Q_lambda.
Each kernel is maximal and therefore contains rad(V). All these simple
quotients factor through V/rad(V). A finite-length object has only
finitely many isomorphism types of simple quotients, since every such
type occurs in a composition series. The infinite field k supplies
infinitely many types, proving that V/rad(V) has infinite length;
semisimplicity of the head is not needed. Thus the Section 3 data, with
their actual residual dimension e=0, fail (H_head) as well as (H).
This excludes automatic finite head as a route to direct lifting;
it does not refute controlled lifting or Stafford compression.

### 3.2. Finite epic tests do not force the controlled dimension bound

For the actual datum of Section 3, every finite list of admissible epic-germ
tests admits a source satisfying all tests whose auxiliary quotient still
has dimension at least one. Thus adding finitely many such tests cannot
by itself force the dimension bound in (1), even when activation and the
old tests are included.

Retain R=A_3(k), with k of characteristic zero, d=x_1, a=1 and
f=x_2 partial_1+(1/2)x_3 partial_1^2. As proved above,
I=x_1R+x_2R+x_3R is proper, R/I is simple and e=0. Fix

    L=x_1^2,    b=adL=x_1^3.

Writing x=x_1 and D=partial_1, the Weyl relations give

    f x^3=x [x_2(x^2D+3x)+(1/2)x_3(x^2D^2+6xD+6)],

so fdL belongs to dR. Both L and b remain fixed below.

Let T be any finite list of admissible tests (alpha,V,q,z,c) on H,
at arbitrary ordered ordinal strata, requiring z+qHc to be epic. Here
V has finite length, q is epic, z is arbitrary and c belongs to S,
as in Section 1. For each test, the ordinary central epic-pencil lemma
makes q(x_2-lambda)=qx_2-lambda q epic outside finitely many lambda in k.
Choose lambda outside the union of these finite exceptional sets and put
p=x_2-lambda. The modified tests (alpha,V,qp,z,c) are all admissible.

Apply [finite source selection](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field)
with source offset zero and source tail 1. It supplies K in R such that
z+(qp)Kc is epic for every modified test. Therefore H=pK satisfies T,
since

    z+(qp)Kc=z+qHc.

The order of the factors is unchanged. On the other hand Hb=pKb belongs
to pR, so there is an ordinary surjection

    R/(dR+HbR) ->> R/(x_1R+(x_2-lambda)R)=M_lambda.

Section 3.1 proves Kdim M_lambda=1. Monotonicity under quotients gives
Kdim R/(dR+HbR)>=1>e, which is the asserted failure of the controlled
dimension bound for this selected source.

The list T may include activation, namely the test
(0,R/I,1+I,0,dL). An old test (alpha,V,q,z,c) on f+H becomes a test on H
with offset z+qfc. Its modified germ is qp, while this offset stays fixed;
the selected value is z+qfc+(qp)Kc=z+q(f+H)c. Consequently the construction
retains activation and any prescribed finite list of old tests while its
auxiliary quotient still has dimension at least one.

This excludes an implication from finitely many admissible epic tests to
the missing dimension bound. It does not exclude a good source satisfying
the same tests, an exchange using additional integral information, or a
construction choosing another L. Without old tests, for example,
H=partial_1^3/6 gives Hb=1 modulo dR, hence a zero auxiliary quotient.

## 4. The remaining construction

Finite critical filtrations give finite length at the current top
dimension. They do not give finite length after killing only dimensions
at most e when higher dimensions of R/dR survive. The example above
refutes that proposed shortcut; it does not refute controlled lifting.

The unresolved target is to construct g and L satisfying (1) without
either (H_head) or (H_quot), for right Noetherian R and regular full Ore
S as above, whenever e=Kdim(R/(dR+fdR)) is an ordinal. The construction
must allow non-Artinian F_(e+1)(R/dR) and retain the same affine tail and finite
tests. Well-founded minimality can replace the termination argument only
after this improvement step is established for every input in that class.

Goodearl's [Lemma 1.2, pp.86--87, and remark on p.88](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf)
provide a relevant precedent: essential cyclicity is proved for fully
faithful homogeneous modules of ordinal dimension, and Jategaonkar's
monoform replacement removes Krull dimension from a rank-continuity
argument. Those results do not supply the prescribed-tail correction with
an arbitrarily low-dimensional cokernel required here.

### 4.1. The coefficient cannot always be chosen afterwards

Replacing scalar coefficients by all operators preserving the anchor
ideal does not by itself solve activation. Define its left idealizer by

    I_d={h in R:h dR is contained in dR}.

For every h in I_d, the colon ideal J from Section 2 satisfies
J subset dR+(f+hg)dR: if r belongs to K, then

    fd r=(f+hg)d r-h(gd r),

and the last term belongs to dR. Thus these operators retain the anchor
inclusion. They need not include an activating coefficient for the
particular g already chosen.

The [explicit counterexample](anchor-idealizer-boundary.md) is a simple
bilateral Noetherian principal ideal domain R over the two-element field,
with R/sR of finite length for every nonzero s in R. It supplies valid
controlled-lifting data with e=0 and L=Td, the ordered denominator of the
fixed-anchor induction. Its colon quotient is a sum of two isomorphic
simple modules. Every endomorphism of the anchor quotient acts there
by zero or the identity; each resulting corrected germ has one zero
coordinate and fails to generate. Thus no h in I_d activates this fixed g.

Relative compression already holds in this finite-length example. The
obstruction does not exclude another auxiliary correction, a joint
construction of the correction and coefficient, or a different descent
mechanism. The non-Artinian lifting problem and higher-dimensional
compression without an infinite central field remain open.

### 4.2. Joint-germ completion retains the affine source and old tests

Return to the field-free hypotheses of Section 1, allowing (H_head) in
place of (H), and choose g,L satisfying (1). Suppose f=B_0+H_0a already
satisfies a finite list of admissible tests. Put

    I=dR+fdR,    Q=dR+gdLR,
    K={r in R:gd r belongs to dR},    J=dR+fdK.

The mixed-anchor colon bound gives Kdim(R/J)<=e without a field
assumption, so V=F_e(R/J) has finite length. In its section put
v=q_Jfd and u=q_Jgd. As in Section 2, vL=0 and v,uL jointly generate V.
The [joint-germ completion lemma](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field)
requires only joint generation, so uL need not be epic on its own. Apply it
to the pair (v,uL), with zero source offset, source tail a and right
tail d. It supplies H in R such that q_JFd is epic, where

    F=f+gdLHa=B_0+(H_0+gdLH)a.                         (4.1)

Thus F lies in the original affine class B_0+Ra. For each old test
(alpha,V_i,q_i,z_i,b_i), add to the same application the pair

    v_i=z_i+q_i f b_i,    w_i=q_i gdL,

with right tail b_i. Its first germ is already epic, so the pair jointly
generates V_i. Its corrected value is z_i+q_i F b_i. Consequently one H
in (4.1) preserves every old test as well as the affine source.

The same choice can retain the dimension bound. Let A be the finite
head of F_(e+1)(R/dR), or a quotient supplied by (H_quot), with germ
q_A as in Section 1.1. The bound Kdim(R/Q)<=e in (1) makes q_AgdL epic.
Add the pair (0,q_AgdL) with
right tail dL to the same application. Its output q_AgdLHa dL is epic.
Since fdL belongs to dR, this is q_AFdL. Superfluity and exactness,
as in Section 1.1, therefore give

    F_(e+1)(R/(dR+FdLR))=0,
    Kdim(R/I_F)<=e,    I_F=dR+FdR.                    (4.2)

The dimension bound follows first for R/(dR+FdLR) from the quotient
kernel, and then for its quotient R/I_F. All these selections use only
finitely many ordinal layers and require no central field.

What remains is the integral comparison. Epicity of q_JFd gives only

    F_e(R/(J+I_F))=0.

It does not imply F_e(R/I_F)=0, even with the separate bound (4.2).
Unlike the scalar correction in Section 2, (4.1) has not been shown to
satisfy J subset I_F. Strict descent still needs that inclusion or
another proof that the remaining e-top vanishes. The fixed-g idealizer
counterexample does not refute this different right-coefficient
construction; it also does not provide the missing comparison.

The [right-completion counterexample](anchor-idealizer-boundary.md#6-a-right-completion-output-can-retain-the-top-obstruction)
shows that these output conditions alone cannot imply descent. Its anchor
is a sum of two simple modules, J is one summand, and I_F/dR is diagonal.
All the stated tests hold, including the optional higher tests and the
actual finite-basis selection condition, yet R/I_F remains simple and
nonzero at e=0. This does not exclude a different successful coefficient
or a joint choice of the auxiliary source and coefficient.

### 4.3. Reselecting the auxiliary source handles finite fixed quotients

When the auxiliary source may be reselected, ordinary source selection
gives a simpler construction than the fixed-g factorization (4.1).
Retain the data of Section 1, with I=dR+fdR proper and e=Kdim(R/I),
and assume (H_head), which follows from (H). Let f in B+Ra pass a
finite list Omega of admissible tests, and fix L in S with fdL in dR. Put

    C={g in Ra: Kdim R/(dR+gdLR)<=e
                 and q_IgdL is epic in F_e(R/I)},
    K_g={r in R:gd r belongs to dR},    J_g=dR+fdK_g.

The direct lift makes C nonempty with this fixed L, and the colon bound
gives Kdim(R/J_g)<=e for every g in C.

**Lemma.** Let J_1,...,J_m be any finite family of right ideals containing
dR with Kdim(R/J_i)<=e. There is h in C such that F=f+h lies in B+Ra,
retains Omega, and, with I_F=dR+FdR and J_*=intersection_i J_i, satisfies

    J_h subset I_F,       Kdim(R/I_F)<=e,
    F_e(R/(I_F+J_*))=0.                                  (4.3)

For an empty family set J_*=R and omit its vacuous test. The same F
generates the e-top modulo each individual J_i.

**Proof.** For a nonempty family, the diagonal map embeds R/J_* in the
finite sum of the R/J_i. Thus Kdim(R/J_*)<=e and V_*=F_e(R/J_*) has
finite length. Let q_* be its canonical germ, and let A and q_A be
the finite head and its germ at stratum e+1 from Section 1.1
(or use a quotient supplied by (H_quot)).
Apply ordinary source selection to h=Ha with
the three tests

    (e+1,A,q_A,0,dL),
    (e,F_e(R/I),q_I,0,dL),
    (e,V_*,q_*,q_*fd,d).

The third test is omitted when m=0.
For each old test (alpha,V,q,z,b), also include
(alpha,V,q,z+qfb,b). All targets have finite length, all tails belong
to S, and only finitely many ordinal strata occur. By Section 1.1 the
first two tests put h in C; the shifted tests retain Omega at F=f+h.
If r belongs to K_h, then hdr belongs to dR and fdr=Fdr-hdr belongs to
I_F. Hence J_h subset I_F, and the colon bound gives Kdim(R/I_F)<=e. The third
test says q_*Fd is epic; its cokernel is F_e(R/(J_*+I_F)). This proves
(4.3), and the individual assertions follow by quotient. QED.

The ideals J_i are fixed before selection; in particular they may be
the colons of any finite family of earlier controlled sources. The
newly produced colon J_h is not among those prescribed tests. If
J_* subset J_h, then (4.3) gives F_e(R/I_F)=0 and strict descent.
More generally, it suffices that
Kdim(J_*/(J_* intersection I_F))<e, by the exact sequence with middle
R/I_F and final quotient R/(I_F+J_*). The former subquotient is
S-torsion; no quotient functor is applied to J_* itself.

A sufficient uniform condition is Kdim(R/J_C)<=e, where
J_C=intersection_(g in C) J_g. One could then select against the single
finite-top quotient R/J_C, and the output would satisfy
J_C subset J_h subset I_F. The implication from (H) to this uniform
bound is false. A [counterexample in A_2](anchor-idealizer-boundary.md#7-finite-higher-length-does-not-bound-the-intersection-of-colons)
over a characteristic-zero field has e=0 and F_1(R/dR) simple, but
J_C=dR and Kdim(R/J_C)=1.
For an explicit sequence g_n in C, the colon J_(g_n) has quotient
length n+1, for integers n>=1; every finite intersection has finite-length
quotient. Each displayed source already makes f+g_n successful, so
even the intersection restricted to successful sources fails the bound.
The uniform criterion is sufficient but unnecessary.
Finite compatibility therefore leaves the diagonal problem
of activating the new source's own moving colon.
Right Noetherianity supplies no descending-chain condition on these
intersections. This is a corollary of the direct lift with additional
tests, not a replacement for the fixed-g result of Section 4.2 or a
field-free strict-descent theorem.

### 4.4. The exact length defect gives a conditional descent criterion

Retain the ring, denominator and ordinal quotient conventions of Section 1.
Fix d,a,L in S and f in B+Ra with I=dR+fdR proper and
e=Kdim(R/I) an ordinal. Suppose fdL belongs to dR and a controlled
auxiliary g in Ra has already been found, meaning that

    Q=dR+gdLR,    Kdim(R/Q)<=e,
    q_IgdL is epic in F_e(R/I).

No higher-length or finite-head hypothesis is needed in this section.
Put F=f+g and define the right ideals

    N={x in R:fdx belongs to dR},
    K={x in R:gdx belongs to dR},    J=dR+fdK,
    I_g=dR+gdR,    I_F=dR+FdR.

For the S-torsion modules below write ell(M)=length F_e(M), and put

    r=ell(R/I)>0,    q=ell(R/Q),    s=ell(R/I_g),
    t=ell(R/(N+K)),    m=ell((N+K)/(K+LR)),
    h=ell((I intersection I_F)/J),    r_F=ell(R/I_F).

All these lengths are finite. The exact identities are

    ell(R/J)=r+t,    q=t+m+s,
    r_F=t-h,        q=r_F+h+m+s.                         (4.4)

In particular r_F<=t<=q-s. If F retains the old admissible tests, it
strictly lowers the residual e-top length exactly when

    h+m+s>q-r.                                           (4.5)

Either t<r or q-s<r is sufficient, and hence so is q<r. This conclusion
needs no activation lemma or central field. Strict decrease of top length
need not yet decrease the residual dimension.

**Proof.** Since fdL belongs to dR, LR is contained in N. The maps
x -> fdx+J and x -> gdx+Q give isomorphisms

    I/J isomorphic to R/(N+K),
    I_g/Q isomorphic to R/(K+LR).

For the first, fdx belongs to J precisely when fdx=dy+fdk for some y
in R and k in K, or x-k belongs to N. For the second, gdx belongs to
Q precisely when gd(x-Ly) belongs to dR for some y in R. No factors
have been commuted. The short exact sequences

    0 -> I/J -> R/J -> R/I -> 0,
    0 -> (N+K)/(K+LR) -> R/(K+LR) -> R/(N+K) -> 0,
    0 -> I_g/Q -> R/Q -> R/I_g -> 0

give the first two equalities in (4.4). To justify the lengths before
using additivity, R/(K+LR), R/(N+K) and (N+K)/(K+LR) are torsion
subquotients of R/Q. Their dimensions are at most e. The first sequence
then gives Kdim(R/J)<=e, without a separate colon lemma. The quotients
R/I, R/J, R/Q and R/I_g are S-torsion because their defining ideals
contain dR; right Noetherianity and finite top length give finiteness.

For x in K the identity fdx=Fdx-gdx gives J subset I_F, while
gdL=FdL-fdL gives Q subset I_F. Thus R/I_F is also torsion of dimension
at most e. The controlled epic germ says F_e(R/(I+Q))=0. Its quotient
F_e(R/(I+I_F)) is therefore zero. The short exact sequence

    0 -> (I intersection I_F)/J -> I/J
      -> (I+I_F)/I_F -> 0

and the sequence

    0 -> (I+I_F)/I_F -> R/I_F -> R/(I+I_F) -> 0

give t=h+r_F by exactness. The argument of h is a torsion subquotient
of I/J, so it too has finite top length. Substitution into q=t+m+s
proves the remaining identities and (4.5). No functor is applied to R
or to an ordinary right ideal. QED.

These bounds can be sharp even for actual controlled sources passing a
previous fixed-colon test. Reuse the characteristic-two ring, anchor
X=H direct_sum H, and elements f,d,L of the
[right-completion example, Section 6](anchor-idealizer-boundary.md#6-a-right-completion-output-can-retain-the-top-obstruction).
Write g_0,s_0,z_0 for that example's g,s,z, to distinguish them from the
length s above. With affine class R and no old tests, take

    g=f+g_0,    F=f+g=g_0,
    u=q_Xgd=(s_0,z_0),    uL=(s_0,0),

where q_X=1+dR is the canonical germ at e=0. The ratio s_0/z_0 is not
fixed by the coefficient-field automorphism, so u and its translate
by the skew Laurent generator are linearly independent over that field
and generate X. Thus I_g=R.
The controlled image uL and the new image q_XFd both generate the first
summand; the original image q_Xfd generates the second. The annihilator
K of u kills both coordinates, so fdK is contained in dR and J=dR.
Consequently

    r=q=t=r_F=1,    m=s=h=0.

The previous colon is J_0=I, and I_F+J_0=R. Thus its fixed-colon test
passes while both bounds r_F<=t<=q-s are equalities with a nonzero
residual. This does not supply a positive global minimum of q: another
auxiliary has q=0 by finite-length source selection.

If f minimizes residual top length over the full admissible affine
class of residual dimension at most e and that minimum is positive,
then every admissible F=f+g satisfies q>=r+h+m+s. Minimizing q among
controlled auxiliaries adds no mutation. A strict exchange must still
construct a new admissible pair, including its annihilating denominator,
and compare the new auxiliary quotient; finite-test selection within the
q-minimizer locus has not been established. Neither (4.4) nor the fixed
quotient tests of Section 4.3 provide this missing construction.

## 5. The limit-ordinal obstruction to uniform minimality

In this section retain an infinite central field k for the activated
pencil step. The finite [uniform-bound argument](bounded-torsion-compression.md#4-compression-by-a-least-uniform-integer-bound)
needs more than well-foundedness: some affine datum must attain the least
bound valid for all data. At a limit ordinal, individual minimum values
may be cofinal below their supremum without attaining it. Finite critical
filtrations do not by themselves exclude this phenomenon.

**Lemma.** Let C have ordinal right Gabriel–Rentschler dimension. If
Kdim(C/N)<=beta for every nonzero submodule N of C, where beta is an
ordinal, then Kdim C<=beta+1. Consequently, if lambda is a nonzero limit
ordinal and C is lambda-critical, the dimensions of its nonzero proper
quotients are cofinal below lambda. Here lambda-critical means
Kdim C=lambda and Kdim(C/N)<lambda for every nonzero submodule N.

**Proof.** In a descending chain C_0>=C_1>=..., either the chain reaches
zero and stabilizes, or every C_(i+1) is nonzero. In the latter case
C_i/C_(i+1) embeds in C/C_(i+1), so its dimension is at most beta and
hence below beta+1. The descending-chain characterization of Krull
dimension gives the first assertion. If the proper quotient dimensions
of a lambda-critical C had a bound beta<lambda, it would give
Kdim C<=beta+1<lambda, a contradiction. QED.

### 5.1. An actual limit-critical full-Ore anchor

A limit-critical anchor does occur in the full-Ore setting. Write omega
for the first infinite ordinal. The example below has an omega-critical
cyclic S-torsion module R/dR and actual source residuals of every finite
dimension. Their finite intersections
retain the same two-relation cyclic presentation, while their total
intersection returns the anchor. Thus Noetherianity, bounded presentation
size and finite compatibility alone give no uniform bound below omega.
The residuals permitted by an affine constraint may form a smaller
family; their cofinality is not asserted.

The coefficient domain is Nagata's block-localization construction; see
[Stacks, Tag 02JC](https://stacks.math.columbia.edu/tag/02JC). We give its
needed properties explicitly. Over the rational field Q, put

    P=Q[z_(m,j):m>=1, 1<=j<=m],
    p_m=(z_(m,1),...,z_(m,m)),
    T=P minus union_(m>=1) p_m,
    C=T^(-1)P,    n_m=p_m C,    c_m=z_(m,1) in C.

Here the variables are independent and the m-th block has exactly m
variables. Each p_m is prime, so T is multiplicative and C is a domain.
A nonzero polynomial involves only finitely many blocks and belongs
to only finitely many p_m.

The maximal ideals of C are precisely n_m. To prove this, suppose an
ideal J of P is contained in the union of the p_m but in none individually.
Choose nonzero f in J. Finite prime avoidance supplies g in J outside
the finitely many p_m containing f. Consequently f and g never both
vanish modulo p_m. Among the finitely many blocks occurring in f or g,
at most one rational scalar lambda per block makes f+lambda g vanish
modulo p_m. Outside those blocks, a nonzero f+lambda g survives unchanged.
Avoiding those scalars and the at most one scalar making f+lambda g=0
therefore puts an element of J in T, a contradiction. Every ideal
disjoint from T thus lies in some p_m. Since the p_m remain proper
and pairwise incomparable after localization, the n_m are exactly the
maximal ideals. A nonzero element of C belongs to only finitely many
of them, by applying the same assertion to its numerator.

Let K_m be the rational function field over Q in all variables outside
block m. Localization gives

    C_(n_m)=P_(p_m)
      =K_m[z_(m,1),...,z_(m,m)]_(z_(m,1),...,z_(m,m)),

so each local ring is regular Noetherian of dimension m. The ring C
itself is Noetherian. Indeed, for a nonzero ideal I choose nonzero f in I.
Only finitely many maximal ideals contain f. At each of these choose
finitely many elements of I generating its localization. Together with
f these generate I: they do so at the chosen maximal ideals, and f is
a unit at every other maximal ideal. The quotient of I by their generated
ideal has zero localization at every maximal ideal and hence is zero.

For nonzero f, the Noetherian ring C/fC has only finitely many maximal
ideals. At n_m containing f, its localization is a quotient of the
regular local domain C_(n_m) by a nonzero element, so has dimension at
most m-1. Thus C/fC has finite classical dimension. For commutative
Noetherian rings of finite classical dimension, this is also their
Gabriel--Rentschler module dimension; see
[Goodearl--Warfield, Chapter 15](https://www.cambridge.org/core/books/abs/an-introduction-to-noncommutative-noetherian-rings/krull-dimension/B8AB25B87819F3D958ADAB4FD66CC36B).
Every C/I with I nonzero consequently has finite module dimension.
The zero quotient has the standing value -infinity.

The element c_m belongs only to n_m. Its quotient is therefore local
and equals its localization there:

    C/c_m C
      =C_(n_m)/c_m C_(n_m)
      =K_m[z_(m,2),...,z_(m,m)]_(z_(m,2),...,z_(m,m)).

Its module dimension is exactly m-1, with a field when m=1. These
quotient dimensions are unbounded among the finite integers.
On the other hand, every descending chain of ideals of C either
reaches zero and stabilizes or has each consecutive factor embedded
in C/I for a nonzero ideal I. Those factors have finite dimension,
possibly with no common finite bound. The descending-chain criterion
gives Kdim C<=omega; the quotients just displayed exclude every finite
value. Hence Kdim C=omega, and C is omega-critical because every
nonzero proper quotient has finite dimension.

Now set R=A_1(C), with Weyl generators x,y satisfying yx-xy=1 and
commuting with C, and put

    S={x^j:j>=0},    d=x,    M=R/xR.

Filter R by total degree in x,y, with coefficients in C of degree zero.
Its associated graded ring is the Noetherian domain C[X,Y], where X,Y
are the principal symbols of x,y. Thus R is a left and right Noetherian
domain. Every denominator x^j is regular and full: its two-sided ideal
contains (ad y)^j(x^j)=j!, where (ad y)(r)=yr-ry, and j! is a unit in C.
To check right Ore, write r in ordered monomials x^a y^b with y-degree
at most q.
For N>=j+q, normal ordering r x^N leaves every x-exponent at least j,
so r x^N belongs to x^jR. This is the required right Ore equation.

The right module M identifies with C[y]. Its right y-action is
multiplication by y and its right x-action is differentiation, with
positive sign:

    y^j x=x y^j+j y^(j-1),
    (sum_j a_j y^j)x=sum_(j>=1) j a_j y^(j-1) in M.

Its R-submodules are exactly I[y] for ideals I of C. For a submodule N,
put I=N intersect C. If an element of N has top term c y^j, right
multiplication by x^j gives j!c in N, so c lies in I. Then c y^j lies
in N; subtract it and repeat to obtain all coefficients. Conversely
each I[y] is stable under the right actions of C,x,y. This identifies
the submodule lattice, including every quotient interval, with the
ideal lattice of C. In particular

    Kdim_R(M/I[y])=Kdim_C(C/I),
    Kdim_R M=omega.

Thus M is omega-critical. It is S-torsion, since sufficiently high
powers of x kill each polynomial, and it is cyclic with generator 1+xR.
There is no assumption that the coefficient domain C has finite
Krull dimension or is finitely generated over Q.

For each m take the actual source f_m=y c_m, with affine tail a=1 in S
and offset B=0. Centrality of c_m gives

    f_m d=y c_m x=x c_m y+c_m,
    I_m=dR+f_m dR=xR+c_mR,
    Kdim_R(R/I_m)=m-1.

The principal coefficient ideals c_m C are pairwise comaximal, since
no maximal ideal contains c_m and c_l for m!=l. For a nonempty finite
set F of positive integers, let c_F=product_(m in F)c_m and f_F=y c_F.
The submodule-lattice description and the Chinese remainder theorem give

    intersection_(m in F) I_m=xR+c_F R=dR+f_F dR,
    C/c_F C isomorphic to direct_sum_(m in F) C/c_m C,
    Kdim_R R/(intersection_(m in F)I_m)=max_(m in F)(m-1)<omega.

Every finite intersection therefore retains the same two-column
presentation (d,f_F d) of a cyclic residual. Yet
intersection_(m>=1)c_m C=0, because a nonzero element of C belongs to
only finitely many n_m. The corresponding intersection of submodules
c_m C[y] is zero coefficientwise. Consequently

    intersection_(m>=1) I_m=xR,
    Kdim_R R/(intersection_(m>=1)I_m)=omega.

These are descending intersections, to which the ascending chain
condition supplies no stabilization. The construction disproves an
inference from Noetherianity, bounded presentation size and finite
compatibility alone to a uniform smaller ordinal bound for all proper
residuals. It does not establish cofinality of the minima over admissible
affine-tail and epic-germ data. In fact the same anchor has the successful
source f=y, since

    1=yx-xy=x(-y)+f x,
    xR+f xR=R.

For tail a=1, offset zero and no tests, the minimum residual dimension
is therefore -infinity, not one of the displayed cofinal finite values.
This is neither a refutation of controlled lifting nor a counterexample
to scalar compression. The attainment problem for the actual minima
remains separate.

### 5.2. Attainment still suffices

There is a precise sufficient condition for extending the uniform
argument. Use the full-denominator setting and admissible germ tests of
[Section 1](#1-conventions-and-the-direct-lifting-lemma), and fix d in S
with ordinal Kdim(R/dR). An affine datum D consists of a tail a in S,
an offset B in R and a finite list of admissible tests. A source for D
is an f=B+Ha satisfying that list. Put delta(X)=Kdim X, with
delta(0)=-infinity, and define

    m(D)=min {delta(R/(dR+fdR)) : f is a source for D},
    e=sup_D m(D).

Source selection makes every minimum nonempty and attained; the fixed
dimension of R/dR bounds all these minima. Suppose, additionally, that
some datum attains the uniform supremum e. Then e=-infinity, and every
datum admits a source f with R=dR+fdR.

Indeed, if e is an ordinal, choose an attaining datum and source f, and
put I=dR+fdR. Every datum has a source with residual dimension at most e.
Choose t in S and c in R with fdt=dc. Set L=tad and a'=adta, so
fdL belongs to dR. Apply this uniform bound to offset zero, tail a',
and the single e-stratum test requiring q_I f_2 d to be epic. The
resulting f_2=H_2a' has residual dimension at most e. With g=H_2a,

    f_2d=gdL,    Kdim R/(dR+gdLR)<=e.

These are exactly the inputs to the colon and pencil argument of
Section 2. It gives a corrected source f+lambda g satisfying the
original affine constraint and tests, with residual dimension below e,
contradicting the chosen minimum. No predecessor of e is used after
choosing the attaining datum. This conditional argument still uses a
second uniform optimization; it is not an independent controlled lift.

A compact topology on the family of affine data, with every superlevel
set {D:m(D)>=beta} closed, would suffice for attainment. If e is a
nonzero limit, these sets for beta<e are nonempty, nested closed sets;
compactness yields a datum in their intersection, whose minimum is e.
Successor suprema are attained directly, and e=0 is attained whenever
some minimum is nonnegative. If all minima are -infinity, generation
already holds.

Neither attainment nor such a compact topology has been established for
the actual affine data. Patch compactness of the prime spectrum concerns
a different family and does not supply this property. The remaining
routes are to prove attainment for an appropriate family closed under
the auxiliary construction, or to construct the controlled lift without
that uniform optimization. No all-ordinal compression theorem follows
from the conditional reduction alone.
