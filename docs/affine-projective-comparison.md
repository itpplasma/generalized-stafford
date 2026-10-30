# Affine projective comparison over simple Goldie rings

Singular endomorphisms of finite projective modules satisfy the same
strict rank bound as the domain case, provided torsion modules admit
prescribed-tail cyclic generators. The construction preserves an arbitrary
injective affine tail and every prescribed offset. It applies even when
the image of the endomorphism is nonprojective and does not split.

All modules are right modules, rings are unital, and products of maps mean
composition. An element of a ring is *regular* if multiplication by it is
injective on both sides. For a simple left and right Goldie ring $R$, write
$Q=Q(R)\cong M_s(D)$ for its classical quotient ring, where $D$ is a
division ring and $s$ is a positive integer. Write $X_Q=X\otimes_RQ$.
A module $C$ is *Goldie-torsion* if $C_Q=0$.

## 1. The comparison theorem and its torsion hypothesis

Consider the following property of $R$:

$$
 \text{for every finitely generated Goldie-torsion }C,
 \quad x\in C,\quad 0\ne e\in R,
 \quad C=(x+he)R\text{ for some }h\in C.                 \tag{TC}
$$

The element $e$ may be singular. In particular, ordinary torsion cyclicity
alone is weaker than the hypothesis used here.

**Theorem.** Let $R$ be simple, left and right Goldie, and satisfy
$\mathrm{(TC)}$. Let $P$ be a nonzero finitely generated projective right
$R$-module, let $0\ne d\in\operatorname{End}_R(P)$, and put

$$
 n=\operatorname{length}_Q(P_Q),\qquad
 r=\operatorname{length}_Q((dP)_Q),\qquad
 \ell=\lfloor n/r\rfloor.
$$

These are composition lengths over $Q$, so $1\leq r\leq n$; they are
not normalized by dividing by $s$. For every injective
$a\in\operatorname{End}_R(P)$ and every prescribed
$B_1,\ldots,B_\ell\in\operatorname{End}_R(P)$, there exist
$H_1,\ldots,H_\ell,U_0,\ldots,U_\ell\in\operatorname{End}_R(P)$ with

$$
 \operatorname{id}_P
   =dU_0+\sum_{i=1}^{\ell}(B_i+H_i a)dU_i.                 \tag{1}
$$

Thus $\lfloor n/r\rfloor+1$ terms suffice, with the first copy of $d$
retained. Neither $dP$ nor its saturation is assumed projective or split.
There is no hypothesis that $R$ is Morita equivalent to a domain.

This is the semisimple-localization case of the
[common matrix-local comparison theorem](relative-local-projective-comparison.md).
That theorem also treats nonsimple rings and arbitrary affine maps with
positive adjustable residue capacity. The integer equality criteria
below concern Goldie quotient lengths and retain their stated hypotheses.

**Noetherian specialization.** The theorem applies if $R$ is simple,
left and right Noetherian, contains an infinite central field, and every
nonzero principal quotient $R/bR$, with $b$ regular, has finite integer
right Gabriel–Rentschler Krull dimension. In particular, finite integer
right Krull dimension of $R$ suffices.

Indeed, the [singular-tail torsion theorem](prime-affine-generation.md#2-torsion-compression-in-a-prescribed-coset)
provides, for every $C,x,e$ in $\mathrm{(TC)}$, an $h$ such that the
ordinary two-sided annihilator of $C/(x+he)R$ is nonzero. Simplicity
forces this quotient to vanish. This implication uses the ordinary
annihilator, not an annihilator of an object in a quotient category.
Left Noetherianity supplies the left Goldie localization needed below;
the torsion theorem itself needs only right Noetherianity.

The [scalar-S1 domain theorem](projective-anchored-width.md) retains its
separate scope: it does not require Noetherianity or a central field.
The abstract theorem here likewise uses neither assumption once
$\mathrm{(TC)}$ and bilateral Goldie localization are available.
In fact, Section 1 of that domain theorem proves $\mathrm{(TC)}$ from
scalar S1. Thus both the domain argument and the present Noetherian
specialization feed the same abstract projective comparison theorem.

## 2. Integral columns and separated dual maps

Finite projectivity embeds $P$ as a direct summand of some $R^N$.
Consequently $P$ embeds in $P_Q$ and is Goldie-torsion-free. Exactness of
Goldie localization identifies $(dP)_Q$ with $\operatorname{im}d_Q$.
Since $d\ne0$, its image has positive length. Since $a$ is injective,
$a_Q$ is an injective endomorphism of a finite-length module and hence
an automorphism.

Choose a decomposition into simple right $Q$-modules

$$
 \operatorname{im}d_Q=W_1\oplus\cdots\oplus W_r.
$$

For each $j$, choose $0\ne w_j\in W_j$ and a preimage $v_j\in P_Q$
under $d_Q$. Right localization writes $v_j=p_jt_j^{-1}$, with $p_j\in P$
and $t_j\in R$ regular. Then

$$
 x_j=d(p_j)=w_jt_j\in dP\cap W_j,\qquad x_jQ=W_j.        \tag{2}
$$

The $x_j$ have independent simple localized spans. They need not be
right-linearly independent over $R$: their right annihilators may be
nonzero.

For each $j$, choose a $Q$-linear map $F_j:P_Q\to Q$ vanishing on
$a_QW_l$ for $l\ne j$ and nonzero on $a_QW_j$. Such a map exists because
these simple submodules form a direct sum, each embeds in the right
regular $Q$-module, and the sum has a complement in $P_Q$.

Choose a split embedding $j_0:P\to R^N$ and retraction $p_0:R^N\to P$.
The map $F_j(p_0)_Q$ is a finite row of elements of $Q$. Bilateral
Goldie localization supplies a common regular **left** denominator $c_j$
whose multiplication clears all entries of this row. Hence

$$
 Z_j=(c_jF_j(p_0)_Q)j_0\in\operatorname{Hom}_R(P,R),
 \qquad Z_ja x_l=0\ (l\ne j),\qquad
 e_j=Z_ja x_j\ne0.                                      \tag{3}
$$

Here $c_j$ multiplies values in $Q$ on the left, which is right-linear.
Its invertibility in $Q$ preserves nonzeroness. No right multiplication
of every vector of $P$ by a noncentral denominator is being defined.
This is the only step requiring left denominator clearing.

The restriction of $c_jF_ja_Q$ to $W_j$ is a nonzero homomorphism from a
simple module. It identifies $W_j$ with $e_jQ$ and sends $x_j$ to $e_j$.
Writing $\operatorname{ann}_Q(v)=\{q\in Q:vq=0\}$ for the right
annihilator of an individual element, we obtain

$$
 \operatorname{length}_Q(e_jQ)=1,
 \qquad \operatorname{ann}_Q(x_j)=\operatorname{ann}_Q(e_j). \tag{4}
$$

In particular, the $e_j$ may be singular. Property $\mathrm{(TC)}$
was deliberately stated for every nonzero tail.

## 3. Filling the localized quotient and its torsion residual

Put $M=P/dP$ and let $\pi:P\to M$ be the quotient map. Its localized
length is $k=n-r$. There are $L=\ell r$ column slots, indexed by
$(i,j)$ with $1\leq i\leq\ell$ and $1\leq j\leq r$. Writing
$n=\ell r+t$ with $0\leq t<r$ gives

$$
 L-k=r-t\geq1.                                          \tag{5}
$$

The prescribed offset for slot $(i,j)$ is $b_{ij}=\pi B_ix_j$.
Every localized element $b_{ij}+ye_j$, with $y\in M$, has cyclic
$Q$-length at most one. In fact, the common right annihilator in (4)
kills both summands, so their sum generates a quotient of the simple
module $Q/\operatorname{ann}_Q(x_j)$.

Order the slots arbitrarily. Choose their first $k$ adjustments
successively so that their localized cyclic spans form a direct sum.
Suppose the preceding spans have sum $W\subsetneq M_Q$. If the current
offset $b$ lies outside $W$, take its adjustment to be zero. Otherwise,
the image $T$ of $M$ in $M_Q/W$ is nonzero, since its $Q$-span is
$M_Q/W$. As a nonzero module over a simple ring, $T$ is faithful.
Since the slot's $e_j$ is nonzero, some $y\in M$ has $ye_j\notin W$.
Thus $b+ye_j$ lies outside $W$. Its cyclic localized module is simple,
so it increases the length of the sum by exactly one.

After these $k$ choices, let $C$ be the quotient of $M$ by their integral
cyclic submodules. It is finitely generated and Goldie-torsion. By (5)
there is a next slot. Apply $\mathrm{(TC)}$ to its prescribed image of
$b_{ij}$ and its nonzero tail $e_j$, then lift the resulting adjustment
from $C$ to $M$. The first $k+1$ adjusted columns generate $M$ over $R$.
Set unused adjustments to zero. The argument includes $k=0$ and $C=0$.

## 4. Realizing the adjustments by endomorphisms

Lift every chosen $y_{ij}\in M$ to $\widetilde y_{ij}\in P$ and
let $Y_{ij}:R\to P$ send $z$ to $\widetilde y_{ij}z$. Define

$$
 H_i=\sum_{j=1}^rY_{ij}Z_j\in\operatorname{End}_R(P).
$$

The separated duals (3) give exactly

$$
 \pi(B_i+H_i a)x_j=b_{ij}+y_{ij}e_j.                     \tag{6}
$$

These columns generate $P/dP$. Since every $x_j$ belongs to $dP$, the
map

$$
 \Phi:P^{\ell+1}\longrightarrow P,\qquad
 \Phi(p_0,\ldots,p_\ell)
       =dp_0+\sum_{i=1}^{\ell}(B_i+H_i a)dp_i
$$

is onto. Projectivity of the target $P$ supplies an integral section of
$\Phi$. Its component maps are $U_0,\ldots,U_\ell$, and the section
identity is (1). This uses no splitting of $dP$, no extension of a map
defined only on $dP$, and no claim that a rational section is integral.

## 5. Sharpness and the exact integer-rank obstruction

In any identity with $m$ terms, every localized summand has image length
at most $r$. Thus

$$
 m\geq\lceil n/r\rceil.                                 \tag{7}
$$

When $n/r$ is nonintegral, the theorem attains this lower bound for
every fixed injective tail and prescribed offset tuple.

Suppose $n/r=q$ is an integer. The least number of terms is either $q$
or $q+1$. The [marked-image criteria](projective-anchored-width.md#5-exact-marked-image-criteria-at-integer-equality)
apply here: their proofs require only a semiprime right Goldie ring
with simple Artinian quotient. With $L=dP$, $N=P/L$ and quotient map
$\pi:P\to N$, the unshifted identity with $a=\operatorname{id}_P$ and
zero offsets has $q$ terms precisely when

$$
 L\text{ is a direct summand of }P,
 \qquad N\cong L^{q-1}.                                 \tag{8}
$$

For a fixed injective $a$ and offsets $B_1,\ldots,B_{q-1}$, $q$ terms
are possible precisely when $L$ splits and some isomorphism
$\Theta:L^{q-1}\to N$ has columns satisfying

$$
 \theta_i-\pi B_i|_L=f_i a|_L,
 \qquad f_i\in\operatorname{Hom}_R(P,N).                  \tag{9}
$$

Under the identification of $L$ with $aL$, the extension obstruction is
measured by

$$
 \operatorname{coker}\bigl[
   \operatorname{Hom}_R(P,N)\longrightarrow
   \operatorname{Hom}_R(aL,N)\bigr]
       \cong\operatorname{Ext}^1_R(P/aL,N).
$$

One must find a $\Theta$ for which all the required classes vanish.
The additional term in (1) gives the exact $q+1$ alternative when the
appropriate criterion fails. For a prescribed tuple of $q$ offsets in
(1), testing whether the last term can be omitted uses its first $q-1$
offsets. At $q=1$, the criterion reduces to $dP=P$.

The bound is uniformly sharp already over Weyl matrix rings, as shown
by the [explicit domain examples](projective-anchored-width.md#4-rank-lower-bound-and-the-extra-term).
The [idempotent with ordinary width two and anchored width three](anchoring-obstruction.md)
shows why the marked complement cannot be recovered from rank alone.

## 6. Right Noetherian comparison for full corners

Unshifted idempotent comparison requires no left Noetherian hypothesis.
Let $E$ be simple and right Noetherian with an infinite central field
and finite integer right Gabriel–Rentschler dimension. Write
$Q(E)=M_n(D)$, let $0\ne e=e^2\in E$, and let $r$ be the composition
length of $eQ(E)$. Put $f=1-e$ and $B=eEe$, with identity $e$.
For a finitely generated right $B$-module $X$, let $\mu_B(X)$ be its
least number of generators, with $\mu_B(0)=0$.

The full idempotent $e$ gives the Morita equivalence $M\mapsto Me$.
It sends $eE$, $E$ and $fE$ to $B$, $Ee$ and $fEe$, respectively.
The corner $B$ is simple and right Noetherian, contains the central
field $ke$, and has finite right Krull dimension: the equivalence
identifies submodule lattices and gives

$$
 \operatorname{Kdim}(B_B)
   =\operatorname{Kdim}((eE)_E)
   \leq\operatorname{Kdim}(E_E).
$$

Its quotient ring is $Q(B)=eQ(E)e\cong M_r(D)$. The localized
$B$-modules $Ee$ and $fEe$ have composition lengths $n$ and $n-r$,
so their normalized Goldie ranks are $n/r$ and $(n-r)/r$.

Define the *ordinary width* $\mu(e)$ as the least $m\geq1$ such that
$1=\sum_{i=1}^m h_i e u_i$. Define the *anchored width*
$\mu_{\mathrm{anch}}(e)$ as the least $m\geq1$ such that
$1=e u_0+\sum_{i=1}^{m-1}h_i e u_i$. Then exactly

$$
 \mu(e)=\mu_B(Ee),\qquad
 \mu_{\mathrm{anch}}(e)=1+\mu_B(fEe).                     \tag{10}
$$

Indeed, an ordinary certificate is an epimorphism $(eE)^m\to E$,
which splits by projectivity of $E$. An anchored certificate induces
an epimorphism $(eE)^{m-1}\to fE$ after multiplication by $f$.
Conversely, such an epimorphism splits, and extending its section
through the projection $E\to fE$ gives
$1=e+\sum h_i e u_i$. Morita equivalence turns these epimorphisms into
precisely the generator problems in (10).

Apply the [right Noetherian generation theorem](stratified-generation.md#1-the-theorem)
to $B$. Its simple-ring specialization gives

$$
 \lceil n/r\rceil\leq\mu(e)\leq\mu_{\mathrm{anch}}(e)
     \leq\lfloor n/r\rfloor+1.                          \tag{11}
$$

For $f=0$ the anchored width is one directly. Otherwise the last
inequality follows from
$\mu_B(fEe)\leq\lfloor(n-r)/r\rfloor+1$.
Both widths equal $\lceil n/r\rceil$ when $n/r$ is nonintegral.
For integer $n/r=q$, (10) retains the actual complement and determines
whether the anchored width is $q$ or $q+1$.

The same unshifted formulas apply to a nonzero von Neumann regular
element $d\in E$, meaning $dxd=d$ for some $x\in E$. Then $e=dx$ is
idempotent and $dE=eE$, with $e=dx$ and $d=ed$. Substituting these
identities in either kind of certificate shows that both widths depend
only on the indicated principal right ideal. This argument does not
extend the full affine theorem to right Noetherian rings alone.

## 7. A singular nonprojective image with exact width three

Lorenz's characteristic-two crossed product gives a sharp example whose
image is not projective. Let $k=\mathbb F_2(\lambda)$ with $\lambda$
transcendental and set

$$
 A=k\langle x^{\pm1},y^{\pm1}\mid xy=\lambda yx\rangle,
 \qquad \sigma(x)=x^{-1},\quad \sigma(y)=y^{-1},
 \qquad S=A\oplus Ag,
$$

where $g^2=1$, $gz=\sigma(z)g$, and $\sigma$ fixes $k$.
[Lorenz, Example 1.8, Theorem 2.4 and Example 2.5](https://doi.org/10.1112/jlms/s2-32.1.41)
give simplicity, bilateral Noetherianity, Goldie rank two, and even
Goldie lengths for all finitely generated projective $S$-modules.
The quantum torus $A$ has right Krull dimension one: the commuting-subgroup
criterion of Brookes, stated as [Gupta, Theorem 5.1](https://arxiv.org/abs/1409.6434v2),
identifies this dimension with the largest rank of a commuting exponent
subgroup of $\mathbb Z^2$. Commutation of exponent vectors $(i,j)$ and
$(u,v)$ requires $iv-ju=0$, since $\lambda$ has infinite order. The
largest rank is therefore one. Since $S_A\cong A^2$, restriction of
submodule chains gives

$$
 \operatorname{Kdim}(S_S)\leq\operatorname{Kdim}(S_A)=1.
$$

Thus the Noetherian specialization applies to $S$.
Let $d=1+g$ and $U=dS$. Then $d^2=0$ and

$$
 0\longrightarrow U\longrightarrow S\longrightarrow U
   \longrightarrow0.
$$

For example, identify $U$ with $A$ via $p\mapsto dp$; the quotient map
$S\to A$ is $p+qg\mapsto p+\sigma(q)$, with right multiplication by
$g$ acting as $\sigma$. Thus $U$ has Goldie length one and is
nonprojective. A two-term ordinary certificate would give an epimorphism
$U^2\to S$. Its kernel has localized length zero and lies in the
Goldie-torsion-free module $U^2$, hence is zero. The resulting
isomorphism $U^2\cong S$ would make $U$ projective, a contradiction.
Both ordinary and anchored widths are therefore at least three.
With $P=S$, the lengths in the theorem are $n=2$ and $r=1$. Hence,
for every prescribed regular $a\in S$ and every $B_1,B_2\in S$, the
least number of terms in (1) is exactly three. Here regularity of $a$
makes its left multiplication map on $S$ injective.

For an explicit unshifted certificate, put

$$
 q=1+\lambda^4,\qquad
 \alpha=x(y^2+\lambda^4)/q,\qquad
 \beta=y(1+\lambda^4x^2)/q,
 \qquad u_0=1+x\alpha+y\beta.
$$

Writing $T(z)=z+\sigma(z)$, the right-order identities are

$$
 T(x)\alpha+T(y)\beta=1,
 \qquad 1=du_0+xd\alpha+yd\beta.                         \tag{12}
$$

The first follows by multiplying by $q$ and expanding
$(x^2+1)(y^2+\lambda^4)+(y^2+1)(1+\lambda^4x^2)=q$,
using $x^2y^2=\lambda^4y^2x^2$. Comparing the two crossed-product
coefficients gives the second. Hence both widths are exactly three.
This sharpness calculation uses the actual nonsplit image, without
extending an arbitrary homomorphism from that image.

## 8. Scope and attribution

The proof separates the singular-tail torsion theorem from integral
projective reconstruction. The reconstruction uses uniform localized
columns, separated integral duals and projective lifting; these are
classical Goldie and projective-module methods. Its stronger scope comes
from supplying the precise torsion statement for modules that need not
have finite length. Prescribed-tail and projective methods in Stafford's
work remain prior mathematical inputs; no historical priority claim is
made for this composition.

The abstract theorem requires bilateral Goldie localization and
$\mathrm{(TC)}$. The stated Noetherian specialization obtains the latter
from an infinite central field and finite integer dimensions of every
regular principal quotient. Arbitrary ordinal principal-quotient
dimensions, finite central fields, and a full affine theorem under right
Noetherianity alone are not established here. The right-only corner
comparison has its separately stated finite-dimension hypotheses.
Human review, formal verification, semantic correspondence and novelty
remain separate questions, as recorded in [the live plan](../PLAN.md).
