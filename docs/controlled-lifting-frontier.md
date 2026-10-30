# Direct controlled lifting and its finite-length boundary

A direct lifting construction supplies a correction that both generates
the current top obstruction and keeps the auxiliary quotient's dimension
under control. In the [relative proof, Section 5](relative-full-ore-2026-10-30.md#5-proof-of-theorem-a),
a second recursive Stafford call performs this task. The construction here
replaces that call when the part of the principal quotient above the
residual dimension has finite length in the relevant Gabriel quotient.
The lifting construction needs no central field, and its tests may lie
at arbitrary ordinal Krull strata. Its later descent step still uses an
infinite central field. The finite-length condition holds when the
principal quotient is at most one dimension level above the residual.
An explicit example in the third Weyl algebra shows why it cannot be
assumed at every step.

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
R/(x_1R+x_2R): the Poincare--Birkhoff--Witt basis gives exactly this
kernel. That factor is not Artinian, since its submodules generated by
x_3^j form a strict infinite descending chain. It has finite Weyl Krull
dimension at least one, and therefore survives F_1. Exactness makes all
the successive quotients F_1(X_m)/F_1(X_(m+1)) nonzero. Thus F_1(X) has
infinite length, although the current residual is simple.

## 4. The remaining construction

Finite critical filtrations give finite length at the current top
dimension. They do not give finite length after killing only dimensions
at most e when higher dimensions of R/dR survive. The example above
refutes that proposed shortcut; it does not refute controlled lifting.

The unresolved target is to construct g and L satisfying (1) without
(H), for right Noetherian R and regular full Ore S as above, whenever
e=Kdim(R/(dR+fdR)) is an ordinal. The construction must allow
non-Artinian F_(e+1)(R/dR) and retain the same affine tail and finite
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

Return to the field-free hypotheses of Section 1, including (H), and
choose g,L satisfying (1). Suppose f=B_0+H_0a already satisfies a finite
list of admissible tests. Put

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

The same choice can retain the dimension bound. Let q_X be the canonical
germ of X=R/dR at stratum e+1. The object F_(e+1)(X) has finite length
by (H), and the bound Kdim(R/Q)<=e in (1) makes q_XgdL epic there.
Add the pair (0,q_XgdL) with right tail dL to the same application.
Its output q_XgdLHa dL is epic.
Since fdL belongs to dR, this is q_XFdL. Exactness therefore gives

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

Thus even a single limit-critical factor, if one occurs, has proper
quotients with no common dimension bound below its own dimension. This
is a conditional structural obstruction, not a construction of such a
factor in a particular ring. The residuals permitted by an affine
constraint may form a smaller family; their cofinality is not asserted.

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
