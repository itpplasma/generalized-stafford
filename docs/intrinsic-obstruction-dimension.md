# Stafford descent in the quotient by ordinary unfaithfulness

Finite integer dimension after removing locally unfaithful torsion modules
gives the constrained affine conclusion at a fixed regular denominator over
a prime right Noetherian ring with an infinite central field, including singular tails.

All rings and modules are unital, and modules are right modules. An element is
**regular** if multiplication by it on either side is injective. Write
$\operatorname{Ann}_R(X)=\{r\in R:Xr=0\}$ for the ordinary two-sided annihilator of $X$.

## 1. The fixed-anchor theorem

Let $R$ be a nonzero prime right Noetherian ring containing an infinite
central field $k$. Its regular elements form a right Ore denominator set.
Let $\mathcal T$ be the category of **Goldie-torsion** modules: every element
is killed on the right by a regular element. Let $\mathcal U$ consist of
modules whose every finitely generated submodule has nonzero ordinary
annihilator, and write

$$
 P:\mathcal T\longrightarrow\mathcal A=\mathcal T/\mathcal U
$$

for the exact Gabriel quotient. Fix regular $d\in R$ and put $A_0=P(R/dR)$.
The finite intrinsic dimension convention and tests are defined in Sections 2 and 3.

**Theorem.** Suppose $\dim_{\mathcal A}(A_0)\le N$ for an integer $N\ge0$,
assigning dimension $-1$ to zero. For every $0\ne a\in R$, every $B\in R$,
and every finite compatible test list $(e_i,V_i,q_i,z_i,b_i)$ from Section 3
with $0\le e_i\le N$, there is $H\in R$ such that $f=B+Ha$
passes all the tests and

$$
       \operatorname{Ann}_R\bigl(R/[dR+fdR]\bigr)\ne0.       \tag{1}
$$

Thus $dR+(B+Ha)dR$ contains a nonzero two-sided ideal. No ordinary dimension
bound on $R/dR$ is assumed. Active tests require $ab_i\ne0$. A test with
$ab_i=0$ is compatible exactly when its constant value $z_i+q_iBb_i$ is
already epic; it imposes no restriction on $H$. One may enlarge $N$ to
include any finite list of nonnegative integer strata. If $A_0=0$, (1) is
automatic and the same source selection handles the compatible tests.

For a simple ring the conclusion is $dR+(B+Ha)dR=R$. The hypothesis concerns only this $d$.

## 2. Intrinsic finite bounds and finite top length

The finitely generated unfaithful objects form a Serre class. In an
extension with submodule killed by a nonzero ideal $I$ and quotient killed
by a nonzero ideal $J$, the middle term is killed by $JI\ne0$.
Right Noetherianity makes intersections with finitely generated middle
submodules finitely generated. Together with finite lifts for quotients
and finite support for coproducts, this proves that $\mathcal U$ is
localizing. In particular, for finitely generated $Y\in\mathcal T$,

$$
          PY=0\quad\Longleftrightarrow\quad
          \operatorname{Ann}_R(Y)\ne0.                       \tag{2}
$$

An exact Gabriel quotient $Q$ with right-adjoint section $G$ preserves
Noetherian objects. Indeed a subobject $D\subseteq Q(C)$ has canonical lift
$C(D)=\ker(C\to GQ(C)\to G(Q(C)/D))$ with $Q(C(D))=D$.
These lifts preserve inclusions and strictness, so lift chains. Every torsion
module is a directed union of Noetherian submodules; applying $P$ to such a
union in a section shows that $\mathcal A$ is locally Noetherian.

Define finite bounds without assuming dimension exists for every object.
Let $\mathcal D_{-1}=\{0\}$, and for integers $n\ge0$ let
$C\in\mathcal D_n$ mean that every descending chain of subobjects of $C$
has all but finitely many successive factors in $\mathcal D_{n-1}$.
These are the finite Gabriel–Rentschler deviation bounds;
$\mathcal D_0$ is the Artinian class. The classes are increasing and
Serre. For the extension step, intersect a descending chain with the
subobject and project it to the quotient: each successive middle factor
is an extension of the corresponding two outer factors. Induction on $n$,
starting with $\mathcal D_{-1}$, proves closure under extensions.
Restricting and lifting chains proves subobject and quotient closure.
Consequently finite intrinsic dimensions take their maximum in an exact
sequence. For a nonzero object with a finite bound its dimension is the
least such $n$; assign dimension $-1$ to zero.

For every integer $e\ge0$, let $\mathcal B_e$ consist of objects of
$\mathcal A$ whose Noetherian subobjects lie in $\mathcal D_{e-1}$.
This class is localizing. To lift a Noetherian subobject through an
epimorphism, express the source as a directed union of Noetherian
subobjects; finite generation puts the given subobject in one image,
and intersection with its inverse image gives a Noetherian lift.
This proves quotient closure. Extensions use Noetherian intersections
and the Serre property; coproducts use finite support. Its Noetherian
objects are precisely the Noetherian objects in $\mathcal D_{e-1}$, and
$\mathcal B_0=0$.
Write $Q_e:\mathcal A\to\mathcal C_e=\mathcal A/\mathcal B_e$ and
$E_e=Q_eP$, with right-adjoint section $G_e:\mathcal C_e\to\mathcal T$.

**Finite-top lemma.** If $C$ is Noetherian and $C\in\mathcal D_e$, then
$Q_e(C)$ has finite composition length, and it is zero exactly when
$C\in\mathcal D_{e-1}$.

The zero criterion follows from the kernel description; canonical lifting makes
the image Noetherian. An infinite strict descending chain would lift to one in $C$
with every successive factor surviving $Q_e$, hence outside $\mathcal D_{e-1}$. This contradicts
$C\in\mathcal D_e$, so the image is also Artinian and has finite length.

For each finitely generated torsion subquotient $Y$ of the fixed $R/dR$,
put $\delta(Y)=\dim_{\mathcal A}(PY)$, including $\delta(Y)=-1$ when
$PY=0$. All these values lie in $\{-1,0,\ldots,N\}$. Exact sequences
take maxima; (2) characterizes $\delta=-1$; and, for $\delta(Y)\le e$,
$E_e(Y)$ has finite length and vanishes exactly when $\delta(Y)<e$.
Only subquotients of $A_0$ receive these bounds. No critical-filtration transport is required.

## 3. Compatible germs and finite source selection

A **germ** in $V\in\mathcal C_e$ is an element of the actual torsion
module $G_e(V)$. It is **epic** if its cyclic image under $E_e$ is all of
$V$. A test $(e,V,q,z,b)$ consists of an integer $e\ge0$, a finite-length
$V\in\mathcal C_e$, an epic germ $q$, any germ $z$, and $0\ne b\in R$.
It asks that $z+qfb$ be epic. For the affine family $f=B+Ha$, call a test
compatible when $ab\ne0$ or its constant value for $ab=0$ is already epic.
For $X\in\mathcal T$, its unit map $X\to G_eE_e(X)$ preserves localized
cyclic images by naturality; the image of $1+I$ for $X=R/I$ is the unit germ.

Every nonzero cyclic submodule of a section is ordinarily faithful:
otherwise it belongs to $\mathcal U\subseteq\ker E_e$, contradicting
adjunction and its nonzero inclusion in the section. Sections are torsion.
For a simple $Q\in\mathcal C_e$, its division ring
$D=\operatorname{End}(Q)$ acts on $G_e(Q)$ on the left and commutes with
$R$. If $0\ne g\in G_e(Q)$ and $0\ne b\in R$, the left $D$-span of
$gRb$ cannot be finite dimensional: a finite basis has a common regular
right annihilator $s$, giving $(gR)bs=0$, hence $bs=0$ by faithfulness,
a contradiction. This is the escape property.

The finite-dimensional evaluations of $\operatorname{Hom}(V,Q)$,
escape, and central pencils now give the following two facts, by the
[germ and pencil proofs in prime-boundary compression, Section 4](prime-boundary-compression.md#4-epic-germs-escape-and-finite-source-selection).
First, for any finite compatible test list there is $H$ such that $B+Ha$
passes it. For active tests choose $H_0$ making every $q_iH_0(ab_i)$ epic;
then the reversed pencils $z_i+q_iBb_i+\lambda q_iH_0ab_i$ are epic outside
finitely many $\lambda\in k$. Second, if $vL=0$ and $v,uL$ jointly
generate a finite-length object, then $v+\lambda u$ is epic outside
finitely many scalars. This **activated pencil** requires no regularity
of $L$: its evaluation proof multiplies relations by $L$ and never
cancels it. These proofs use only the section properties just established,
so apply to the intrinsic strata without identifying them with ordinary dimension strata.
Ordinary pencils also retain a previously epic germ under an arbitrary additive scalar perturbation.

## 4. Colon comparison and descent at the same anchor

Suppose $fdL\in dR$, allowing singular $L$, and set

$$
 I=dR+fdR,\quad Q=dR+gdLR,\quad
 K=\{s\in R:gds\in dR\},\quad J=dR+fdK.
$$

The map $r\mapsto gdr+Q$ has kernel $K+LR$, and its image is
$(dR+gdR)/Q\subseteq R/Q$. The map $r\mapsto fdr+J$ kills $K+LR$
and maps onto $I/J$. Thus $I/J$ is a quotient of a subobject of $R/Q$,
and exactness gives

$$
 \delta(R/J)\le\max\{\delta(R/I),\delta(R/Q)\}.            \tag{3}
$$

Every module receiving $\delta$ here is a finitely generated torsion
subquotient of $R/dR$, directly or through the displayed isomorphism.
For $\lambda\in k$, one also has $J\subseteq I_\lambda
=dR+(f+\lambda g)dR$: if $gds=dc$, then
$dy+fds=d(y-\lambda c)+(f+\lambda g)ds$.

For $h=0,\ldots,N+1$, assert uniformly in $a\ne0$, $B$, and the original
finite compatible tests that some $f=B+Ha$ passes them and has
$\delta(R/[dR+fdR])\le N-h$. Source selection proves the assertion at
$h=0$. Suppose it holds at $h$, with $e=N-h\ge0$.
Its first use gives $f$ and $I=dR+fdR$ with $\delta(R/I)\le e$.
If this is strict there is nothing to change. Otherwise right Ore gives
regular $T_0$ with $fdT_0=dC_0$ for some $C_0\in R$.
Since $adT_0\ne0$, primality gives $r\in R$ such that

$$
       a'=adT_0ra\ne0,\qquad L=T_0rad,
       \qquad fdL=dC_0rad.
$$

Use the assertion at $h$ a second time, with the same anchor $d$, offset
zero, tail $a'$, and only the new test $(e,E_e(R/I),q_I,0,d)$.
Here $q_I$ is the unit image of $1+I$, so is epic; the target has finite
length, and $a'd\ne0$. Write its source as $F_2=H_2a'$ and put $g=H_2a$.
Then, with exactly this multiplication order,

$$
 F_2d=gdL,\qquad\delta(R/[dR+gdLR])\le e,
 \qquad q_IgdL\text{ is epic}.
$$

Equation (3) gives $\delta(R/J)\le e$. In the finite-length object
$E_e(R/J)$, let $q_J$ be the unit germ of $1+J$ and set
$v=q_Jfd$, $u=q_Jgd$. Then $vL=0$. The cokernel of the cyclic image of
$v$ is $E_e(R/I)$, and naturality identifies the image of $uL$ there
with $q_IgdL$. Hence $v,uL$ jointly generate. The activated pencil makes
$v+\lambda u$ epic outside finitely many scalars. Ordinary pencils keep
every original test epic at $f+\lambda g$ outside finitely many further
scalars. The second call was not required to preserve those old tests.

Choose a common good $\lambda\in k$. Containment $J\subseteq I_\lambda$
bounds $\delta(R/I_\lambda)$ by $e$, while epicity makes
$E_e(R/I_\lambda)=0$, so $\delta(R/I_\lambda)<e$.
Finally $f+\lambda g=B+(H+\lambda H_2)a$, completing the induction.
At $h=N+1$ the residual has $\delta=-1$ and nonzero ordinary annihilator
by (2). That annihilator lies in $dR+fdR$, since it kills the class of $1$,
proving (1), including the zero-anchor case.

## 5. The field-free dimension-zero case

If $A_0$ has intrinsic dimension zero, it is Artinian and Noetherian,
hence has finite length. The [local quotient-length absorption theorem](finite-length-prime-absorption.md#1-the-local-quotient-length-theorem)
therefore proves (1) without any central field assumption. Explicitly,
apply that theorem to $C=R/dR$, offset $Bd+dR$, and nonzero tail $ad$;
a correction $h=H+dR$ gives $(B+Ha)d+dR$. The same conclusion holds when
$A_0=0$. This field-free implication concerns (1); the finite-test
strengthening above retains its own infinite central field hypothesis.

## 6. A strict improvement of the dimension hypothesis

Finite ordinary Gabriel–Rentschler dimension of $R/dR$ implies the
intrinsic finite bound: lift descending chains through $P$ and induct on
the finite bound for their successive factors. This implication does not
require a dimension for every object of $\mathcal A$.

The converse fails even for a nonzero simple image. Let $C$ be the Noetherian
domain over $\mathbb Q$ in the [Nagata block construction](controlled-lifting-frontier.md#51-an-actual-limit-critical-full-ore-anchor),
whose ideal lattice has Gabriel–Rentschler dimension $\omega$, the first
infinite ordinal. Put $R=A_1(C)=C\langle x,\partial\mid\partial x-x\partial=1\rangle$
and $d=x$. Its associated graded ring is the polynomial ring $C[u,v]$ in two variables,
so $R$ is a left and right Noetherian domain; $x$ is regular and full, since
its two-sided ideal contains $\partial x-x\partial=1$. The anchor $X=R/xR$ is $C[t]$,
with right $\partial$ acting by multiplication by $t$ and right $x$ by
differentiation. Powers of $x$ kill each polynomial, so $X\in\mathcal T$.
Its submodules are exactly $I[t]$ for ideals $I\subseteq C$: from a
polynomial of degree $j$, differentiation $j$ times extracts $j!$ times
its leading coefficient; subtract that term and repeat. Thus its complete
submodule lattice, including quotient intervals, is that of $C$, and
$\operatorname{Kdim}_R(X)=\omega$, where $\operatorname{Kdim}$ denotes ordinary
module Gabriel–Rentschler dimension.

Every nonzero $I[t]$ is faithful. Indeed, with $F=\operatorname{Frac}(C)$,
central localization gives $I[t]\otimes_C F=F[t]$. The first Weyl algebra
$A_1(F)$ is simple in characteristic zero, so this nonzero module is
faithful; the embedding $R\hookrightarrow A_1(F)$ proves the assertion.
Consequently $PX\ne0$ by (2). For every nonzero ideal $I$, however,
$X/I[t]$ is annihilated by the nonzero two-sided ideal $IR$, so its image
under $P$ is zero. Any nonzero subobject of $PX$ lifts to a nonzero
$I[t]\subseteq X$; the vanishing of $P(X/I[t])$ makes that subobject all
of $PX$. Hence $PX$ is nonzero simple, of intrinsic dimension zero,
although the same full regular anchor has ordinary dimension $\omega$.
This distinguishes the hypotheses; it does not give a transfinite descent.

## 7. Attribution

The dimension localizing classes and quotient-length descent mechanism
are classical. [J. C. Robson, *Cyclic and faithful objects in quotient
categories with applications to Noetherian simple or Asano rings* (1976)](https://doi.org/10.1007/BFb0080310),
printed p.162 and Theorem 4.3 on p.166, constructs dimension strata and
uses finite quotient length followed by lower-dimensional remainders.
That theorem assumes a simple Noetherian ring of finite ordinary dimension.
The present argument uses the ordinary-annihilator quotient and the
[escape, pencils, and colon comparison](prime-boundary-compression.md)
with an intrinsic bound on one anchor. These comparisons make no
originality claim. Neither transfinite descent nor a finite-field
extension of the positive-dimensional theorem is asserted.
