# Stafford identities from Gabriel localizations

The [weighted localization theorem](localization-theorem.md) extends from
fraction rings to exact Gabriel quotient categories. The local objects need
finite length only at the largest surviving weight. Source selection follows
from ordinary torsion over the original ring, rather than simplicity of the
section modules or projectivity of the localized regular object.

## 1. Quotients, scalars and local tests

Let R be a simple right Ore domain containing an infinite central field k.
Let F:Mod-R -> C be an exact Gabriel quotient, with fully faithful right
adjoint S, the section functor. Write A=F(R). For r in R, left multiplication
ell_r:R->R is right R-linear. If x:A->V, define

    x r=x composed with F(ell_r).

Then (x r)s=x(rs). A map x generates V when it is an epimorphism.
Here A is the object F(R), Q below is a simple object, and E is its
Schur division ring; r denotes a ring element. These differ from the base
domain A, fraction ring Q and rank r in the projective and rank notes.
We use the canonical central k-action: multiplication by lambda in k is a
natural endomorphism of the identity on Mod-R and descends to C. It commutes
with every morphism. For a nonzero simple Q this embeds k into the center
of the division ring E=End_C(Q), since nonzero field scalars act invertibly.

An admissible test consists of a finite-length object V=F(M), with M an
ordinary torsion right R-module, an epimorphism e:A->V, a **nonzero** b in R,
and a map z:A->V. An element f in R satisfies it when z+e(fb) is epic.

For a simple Q put H_Q=Hom_C(V,Q). It is a left E-vector space of dimension
at most length(V), by applying left exact Hom to a composition series.
Evaluation h |-> h e is injective. More generally,

    x:A->V is epic iff h |-> h x is injective for every simple Q.

Indeed a proper image has a nonzero finite-length cokernel and hence a
simple quotient. Only the finitely many simple composition types of V need
be tested. The section S(Q) need not be simple as an R-module, and A is
not assumed projective.
Robson (1976, Propositions 4.1–4.2, pp.165–166) already supplies
cyclic-top lifting; his Definition 1.4 (p.154) requires cyclicity uniformly
over ordinary inverse images, not just an abstract epimorphism from A.

## 2. Torsion section modules and escape

Fix a simple Q with Hom_C(V,Q)!=0. Adjunction identifies

    W=Hom_C(A,Q)=S(Q)

as right R-modules, with a commuting left E-action. If N is a submodule of
W and F(N)=0, adjunction gives Hom_R(N,W)=0, so its inclusion forces N=0.
Consequently every nonzero submodule N of W has F(N)=Q. Exactness preserves
finite intersections; thus any two nonzero submodules of W intersect
nontrivially. In other words, W is uniform.

A nonzero map F(M)->Q corresponds to a nonzero map M->W, so W has a nonzero
ordinary torsion vector. Over a right Ore domain torsion vectors form a
submodule: common nonzero right multiples combine annihilators, and an Ore
equation transfers an annihilator of u to one of ur. If v in W were
nontorsion, vR would be isomorphic to R and contain no nonzero torsion
vector. Uniformity makes it intersect the torsion submodule, a contradiction.
Therefore W is an ordinary torsion R-module.

**Escape lemma.** For any torsion right R-module W with a commuting left
division-ring E-action, g!=0 in W, b!=0 in R, and finite-dimensional left
E-subspace Y, some r in R has grb outside Y.

**Proof.** Otherwise gRb is contained in Y. Simplicity gives
1=sum_i a_i b c_i, so gR is contained in sum_i Y c_i. Thus U=span_E(gR)
is a nonzero finite-dimensional E-space stable under R. Choose an E-basis.
Each basis vector has a nonzero right annihilator, and the right Ore
property gives a nonzero element in their finite intersection. It kills U
because the actions commute. But Ann_R(U) is a two-sided ideal since U is
R-stable. Its nonzero element contradicts simplicity and U!=0. QED.

## 3. Linear pencils and a source with prescribed tail

Element-wise dimension reduction is prior (Stafford 1977, Proposition 2.1,
pp.247–249), as is prescribed-right-tail affine unimodularity under its
rank and Noetherian hypotheses (Theorem 4.1, pp.254–255).

We use an elementary division-space fact. If P:D->W is injective and
E-linear, D has finite dimension n, and Q_0:D->W is E-linear, then
P+lambda Q_0 fails to be injective at at most n scalars lambda in k.
Choose an E-linear retraction pi with pi P=id. A nonzero kernel vector
for lambda!=0 gives eigenvalue -lambda^(-1) of pi Q_0. Eigenvectors for
distinct central eigenvalues are E-independent, as follows by applying the
Lagrange projection polynomials to a dependence. At zero P is injective.
The reversed pencil Q_0+lambda P also has only finitely many exceptions.

**Rank lemma.** For injective E-linear P:D->W, where D is finite dimensional
and W is a torsion section module as above, and for b!=0, some r in R makes

    d |-> P(d)rb

injective. Choose r_0 maximizing its rank t. If d_0!=0 is in its kernel,
escape supplies r with w=P(d_0)rb outside its image Y. Choose a section
j:Y->D of the old map. For lambda!=0, the map associated to r_0+lambda r,
on the subspace j(Y)+E d_0, has the rescaled form

    (y,alpha) |-> y+alpha w+lambda P(j(y))rb.

The first two terms define an injective map on Y direct_sum E. The pencil
fact makes this map injective outside finitely many lambda, contradicting
maximum rank. This proves the lemma.

For an admissible test apply the rank lemma to P(h)=he, separately for
each simple composition type Q of V. Combine the resulting witnesses by
r_old+lambda r_new. Injectivity for earlier types survives by the ordinary
pencil; the new type is handled by the reversed pencil. A common r makes
e(rb) epic by the generator criterion.

**Finite affine source selection.** For any finite admissible test list,
a!=0 and B in R, some f=B+Ha satisfies every test.

To prove it, first use the nonzero tails a b_i. Solve each test without its
offset and combine the witnesses with the same pencils. This gives H_0 with
every e_i(H_0 a b_i) epic. Reversed pencils then give a common lambda for
which every

    z_i+e_i(B b_i)+lambda e_i(H_0 a b_i)

is epic. Take H=lambda H_0. All sources are elements of the original R;
no map has been lifted through an epimorphism in C.

## 4. Ordinary and activated generating pencils

If x:A->V is epic and V has finite length, x+lambda y is epic outside
finitely many scalars. Apply the linear pencil fact to h |-> hx and
h |-> hy for the finitely many simple composition types. The reversed
generating pencil has the same conclusion.

For the activated version, suppose vL=0 and
[v,uL]:A direct_sum A -> V is epic. We claim v+lambda u is epic outside a
finite set. For each simple Q set H=Hom_C(V,Q), W=Hom_C(A,Q),

    P_0(h)=hv,       Q_0(h)=hu,       T_L(w)=wL.

Then T_L P_0=0 and (P_0,T_L Q_0) is injective. Put K=ker P_0 and choose
a complement H_0. If Q_0(k) lies in im P_0, applying T_L forces k=0.
Hence the map

    P:H_0 direct_sum K -> W,       P(h,k)=P_0(h)+Q_0(k)

is injective. For lambda!=0,

    (P_0+lambda Q_0)(h+lambda^(-1)k)=P(h,k)+lambda Q_0(h).

The linear pencil fact gives injectivity outside finitely many scalars.
Take their union over simple types and include zero. This proves the claim.
In particular, [v,uL] epic suffices; coefficient expressions for a chosen
generator of V are unnecessary.

## 5. Colon support union by exactness

For d!=0 and f,g in R choose L!=0,C with fdL=dC by right Ore. Set

    I=dR+fdR,       I_1=dL R+gdL R,
    K={s in R : gd s belongs to dR},       J=dR+fdK.

Suppose F(R/I)=F(R/I_1)=0. In C put B_0=im F(ell_d),
v=F(ell_(fd)), w=F(ell_(gd)), L_0=im F(ell_L). Exactness identifies
the image K_0 of F(K) in A with ker(A --w--> A/B_0).
The second vanishing says

    A=im(dL)+im(wL).

Thus w(L_0) maps epically onto A/B_0, and the kernel-image theorem gives
A=K_0+L_0. The first vanishing says A=B_0+vA, while vL_0 is contained in
B_0 because fdL=dC. Consequently

    A=B_0+vK_0=im F(J -> R),       F(R/J)=0.

This is support union for every exact Gabriel quotient. The elementary
inclusions J contained in I and J contained in dR+(f+alpha g)dR for central
alpha still hold: if gd s=dc, then

    dy+fd s=d(y-alpha c)+(f+alpha g)d s.

Only F is required to be exact. Exactness of the section functor, splitting
of epimorphisms and denominator coefficients play no role.

The second ideal here is dLR+gdLR, with changed divisor dL. It must not
be combined with the fixed-anchor ceiling N=Kdim(R/dR): R/dLR can have
larger dimension. [Fixed-anchor gluing](fixed-anchor-gluing.md#2-the-mixed-anchor-colon-lemma)
uses the different second ideal dR+gdLR and keeps d fixed.

## 6. The weighted categorical theorem

Let F_eta:Mod-R -> C_eta be exact Gabriel quotients with fixed weights
w_eta in {0,...,N}. Here N is a fixed global weight bound, not the
per-d principal-quotient dimension in fixed-anchor gluing. For nonzero
right ideals I define

    delta(I)=max {w_eta : F_eta(R/I)!=0},

with empty maximum -infinity. Assume:

1. delta(I)=-infinity exactly when I=R.
2. If delta(I)=e>=0, only finitely many active eta have weight e, and each
   corresponding F_eta(R/I) has finite length.

**Theorem (S1).** For every d!=0 there are H,U,V in R with

    1=dU+HdV.

Equivalently, for d,a!=0 and arbitrary B, there are H,U,V in R with
1=dU+(B+Ha)dV, by
[the elementary module mechanism, Corollary 4](proof.md#2-the-elementary-module-mechanism).

**Proof.** Use the
[shared synchronized induction](localization-theorem.md#4-the-theorem-and-synchronized-induction),
carrying finite admissible categorical tests. This is a dependency of the
proof here; the [fixed-d induction](fixed-anchor-gluing.md#3-induction-with-the-anchor-fixed)
is given separately and uses the mixed-anchor ideal instead. The synchronized
assertion P_h produces
f=B+Ha satisfying those tests and delta(dR+fdR)<=N-h. Section 3 proves P_0.

For its step let e=N-h. The first call gives f and I, and choose fdL=dC.
For each active weight-e quotient of I include its canonical generator
A_eta->F_eta(R/I) with tail dL. Every R/I here is ordinary torsion: a
common nonzero right multiple of r and any nonzero element of I annihilates
r+I. Thus these are admissible tests. The second call at (dL,a,0) gives
g=H_2 a and I_1, both with dimension bound e. Section 5 gives delta(J)<=e.
If delta(J)<e, the first f already suffices since J is contained in I.

Otherwise, at each active weight-e quotient V=F_eta(R/J), let v=fd-bar
and u=gd-bar be maps A_eta->V. We have vL=0. The cokernel of v is exactly
F_eta(R/I). If it vanishes, v is epic. If it does not, eta occurred in the
second-call list, so uL maps epically onto that cokernel and [v,uL] is epic.
Section 4 gives a generating ordinary or activated pencil at every such eta.
Old carried tests survive ordinary pencils. Choose one scalar alpha avoiding
the finitely many exceptions and put f'=f+alpha g=B+(H+alpha H_2)a.

The inclusions J contained in dR+f'dR prevent survival above weight e;
the generating pencils kill every active weight-e quotient. Thus P_(h+1)
holds. After N+1 steps no quotient survives. The first hypothesis gives the
actual ideal dR+f'dR=R, yielding U,V in R and the affine identity. QED.

Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is simultaneous constrained-source selection and synchronized
one-slot gluing. [PLAN.md](../PLAN.md) records the reported Stafford
(1978, 1982) inspections and remaining source gaps; the comparison is not
exhaustive and priority remains open. These documentary attributions do not
supply exact archival theorem statements sufficient to decide priority.

## 7. Concrete quotient families

An actual right Ore localization T=R S^(-1) supplies this categorical
formalism through F(M)=M tensor_R T: T is flat as a left R-module, so F is
exact, and its fully faithful right adjoint is restriction along the ring
epimorphism R->T. In particular F(R/I)=T/IT. Thus the fraction-ring families
already constructed fit these hypotheses without identifying their simple
T-modules with simple R-modules.

An intrinsic construction from dimension strata is treated separately in
[finite Krull dimension](intrinsic-finite-krull.md). The theorem here requires
the stated quotient and finite-top properties, independently of that producer.
