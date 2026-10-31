# Affine projective comparison over simple right Goldie rings

Finite projective modules admit anchored affine comparison using only a
classical right quotient and prescribed-tail generation of torsion modules.
The affine map may be singular: the bound counts the part of the retained
image on which it can act. One actual primitive column absorbs the final
torsion residual, even when the retained image is nonprojective and nonsplit.

All modules are right modules, rings are unital, and products of maps mean
composition. An element is *regular* if multiplication by it is injective
on both sides. For a nonzero simple right Goldie ring $R$, write
$Q=Q(R)\cong M_s(D)$ for its classical right quotient ring, where $D$ is
a division ring and $s$ is a positive integer. Write $X_Q=X\otimes_RQ$.
A module $C$ is *Goldie-torsion* if $C_Q=0$.

## 1. The comparison theorem and its torsion hypothesis

Consider the following property of $R$:

$$
 \text{for every finitely generated Goldie-torsion }C,
 \quad b\in C,\quad 0\ne e\in R,
 \quad C=(b+ye)R\text{ for some }y\in C.                 \tag{TC}
$$

The element $e$ may be singular. Neither ordinary torsion cyclicity nor
the version restricted to regular $e$ supplies the hypothesis used here.

**Theorem.** Let $R$ be a nonzero simple right Goldie ring satisfying
$\mathrm{(TC)}$. Let $P$ be a nonzero finitely generated projective right
$R$-module, and let $d,a\in\operatorname{End}_R(P)$. Put

$$
 \begin{gathered}
 D_0=\operatorname{im}d_Q,\qquad
 n=\operatorname{length}_Q(P_Q),\qquad
 r=\operatorname{length}_Q(D_0),\\
 t=\operatorname{length}_Q(a_QD_0)>0,\qquad
 \kappa=n-r,\qquad
 \ell=\left\lceil\frac{\kappa+1}{t}\right\rceil.
 \end{gathered}
$$

These are composition lengths over $Q$, without normalization by $s$;
thus $1\leq t\leq r\leq n$. For every prescribed
$B_1,\ldots,B_\ell\in\operatorname{End}_R(P)$, there exist
$H_1,\ldots,H_\ell,U_0,\ldots,U_\ell$ in the same endomorphism ring with

$$
 \operatorname{id}_P
   =dU_0+\sum_{i=1}^{\ell}(B_i+H_i a)dU_i.                 \tag{1}
$$

Neither $dP$ nor its saturation is assumed projective or split. The
abstract theorem needs no left Goldie condition, Noetherianity, central
field, or Morita equivalence to a domain. If $t=r$, then
$\ell=\lfloor n/r\rfloor$. In particular, every injective $a$ gives the
strict bound of $\lfloor n/r\rfloor+1$ terms, with the first copy of $d$
retained. No sharpness claim for every singular-$a$ configuration is made.

The [matrix-local comparison theorem](relative-local-projective-comparison.md)
provides a complementary extension to nonsimple rings under bilateral
Ore localization. The proof here avoids left denominators by constructing
an actual primitive-valued row. The integer equality criteria below
concern Goldie quotient lengths and retain their injective-tail scope.

**Noetherian specialization.** The theorem applies if $R$ is simple and
right Noetherian, contains an infinite central field, and every nonzero
principal quotient $R/bR$, with $b$ regular, has finite integer right
Gabriel–Rentschler Krull dimension. In particular, finite integer right
Krull dimension of $R$ suffices.

Indeed, right Noetherianity supplies the right Goldie condition. The
[singular-tail torsion theorem](prime-affine-generation.md#2-torsion-compression-in-a-prescribed-coset)
provides, for every $C,b,e$ in $\mathrm{(TC)}$, a $y$ such that the
ordinary two-sided annihilator of $C/(b+ye)R$ is nonzero. Simplicity
forces this quotient to vanish. This implication uses the ordinary
annihilator, not an annihilator of an object in a quotient category.
No left Noetherianity is needed in either this implication or the
comparison argument.

The [scalar-S1 domain theorem](projective-anchored-width.md) retains its
separate scope: it does not require Noetherianity or a central field.
Section 1 of that theorem proves $\mathrm{(TC)}$ from scalar S1.
Thus its torsion argument and the present Noetherian specialization feed
the same abstract projective comparison theorem.

## 2. An integral primitive column and row

Finite projectivity supplies a split embedding
$\iota:P\to R^N$ and retraction $p_0:R^N\to P$. In particular, $P$
embeds in $P_Q$, and exact right Ore localization identifies $(dP)_Q$
with $D_0$. Since $Q$ is simple Artinian, its modules are semisimple.
Choose a simple submodule $W\subseteq D_0$ on which $a_Q$ is injective;
this is possible because $a_QD_0\ne0$. Choose $0\ne w\in W$ and a
preimage $v\in P_Q$ under $d_Q$. Write $v=ps^{-1}$ with $p\in P$ and
$s\in R$ regular. Then

$$
 x=d(p)=ws\in dP,\qquad xQ=W,\qquad ax\ne0.               \tag{2}
$$

Some coordinate row $z_0:P\to R$ of $\iota$ has $q=z_0ax\ne0$.
The nonzero map $(z_0)_Qa_Q:W\to Q$ has simple image $qQ$.
Simplicity gives $RqR=R$, so some $b\in R$ satisfies $qbq\ne0$.
Otherwise an expression $1=\sum_j\alpha_jq\beta_j$, multiplied by $q$
on the left, would imply $q=0$. Define the actual row and tail

$$
 Z=qbz_0:P\longrightarrow R,\qquad e=Zax=qbq\ne0.          \tag{3}
$$

The whole image of $Z_Q$ lies in $qQ$, and its restriction after $a_Q$
to $W$ is nonzero. Hence $Z_Qa_Q|_W:W\to qQ$ is an isomorphism.
In particular, $eQ=qQ$ has composition length one. The row is already
defined over $R$: no rational row, left denominator, or lifted primitive
idempotent is needed. The element $e$ may be singular.

Put $V=(dP)^\ell\subseteq P^\ell$ and let $A$ act componentwise by
$a$ on $P^\ell$. Reserve the last column by setting

$$
 \xi=(0,\ldots,0,x)\in V,\qquad
 \mathcal Z=(0,\ldots,0,Z):P^\ell\to R,\qquad
 K=\ker(\mathcal ZA|_V).
$$

Exact right Ore localization gives
$K_Q=\ker(\mathcal Z_QA_Q|_{V_Q})$, without finite generation of $K$.
The map $\mathcal Z_Q$ sends $A_QV_Q$ onto $qQ$. Taking preimages under
$A_Q$ shows that $A_QK_Q$ is its kernel on $A_QV_Q$. Therefore

$$
 \operatorname{length}_Q(A_QK_Q)=\ell t-1\geq\kappa.       \tag{4}
$$

## 3. Strict rank increase with integral corrections

We need one separation fact. If $N$ is a right $Q$-module,
$0\ne\bar u\in N$ and $0\ne c\in Q$, there is $h\in R$ such that
$hQ$ is simple and $\bar u h c\ne0$. To prove this, retain $q$ from
Section 2. Since $RqR=R$, the nonzero $R$-module $\bar uRqR=\bar uR$
is faithful. If every $\bar u\alpha q\beta c$ vanished for
$\alpha,\beta\in R$, a right denominator $s$ with $0\ne cs\in R$
would give a nonzero annihilator of this module. Thus
$h=\alpha q\beta$ works for some $\alpha,\beta$. The module $hQ$ is
simple, being a nonzero image of the simple module $qQ$.

For an actual tuple $H=(H_1,\ldots,H_\ell)$ define

$$
 \Psi_H:V\to P,\qquad
 \Psi_H(v)=\sum_i(B_i+H_i a)v_i,\qquad
 S_H=D_0+\Psi_{H,Q}(K_Q)\subseteq P_Q.
$$

Choose such a tuple maximizing $\operatorname{length}_Q(S_H)$; the
attained lengths form a nonempty subset of $\{0,\ldots,n\}$.
Suppose this maximum is less than $n$. Write $\pi_Q:P_Q\to P_Q/D_0$
for the quotient. A semisimple complement $L$ of
$\ker(A_Q|_{K_Q})$ in $K_Q$ has length $\ell t-1\geq\kappa$ by (4),
whereas the image of $\pi_Q\Psi_{H,Q}|_L$ has length less than
$\kappa$. Hence there is $0\ne v=(v_i)\in L$ with
$\Psi_{H,Q}(v)\in D_0$ and some $a_Qv_j\ne0$.

A frame row $z:P\to R$ has $c=z_Qa_Qv_j\ne0$, and a frame column
$u=p_0(e_\alpha)$ lies outside $S_H$. Apply the separation fact in
$P_Q/S_H$ to $\bar u$ and $c$, obtaining $h\in R$ with simple $hQ$
and $uhc\notin S_H$. Replace the actual endomorphism $H_j$ by
$H_j+uhz$. On $D_0\oplus K_Q$ consider

$$
 F(y,k)=y+\Psi_{H,Q}(k),\qquad
 T(y,k)=uhz_Qa_Qk_j.
$$

The image of $T$ has length at most one. The vector
$(-\Psi_{H,Q}(v),v)\in\ker F$ maps under $T$ to $uhc\notin\operatorname{im}F$.
Thus $\operatorname{im}T$ is simple and
$T(\ker F)=\operatorname{im}T$, so
$\operatorname{im}T\subseteq\operatorname{im}(F+T)$.
The identity $F=(F+T)-T$ then also puts $\operatorname{im}F$ inside
$\operatorname{im}(F+T)$. Since the two former images intersect
trivially, the length increases by one. This contradicts maximality.
Consequently an actual tuple satisfies

$$
 D_0+\Psi_{H,Q}(K_Q)=P_Q.                                \tag{5}
$$

This argument uses neither central pencils nor any finite generation
assumption on $K$. If $\kappa=0$, (5) holds immediately.

## 4. Absorbing the torsion residual and splitting the epimorphism

Let $M=P/dP$, with quotient map $\pi:P\to M$, and put
$C=M/\pi\Psi_H(K)$. This is finitely generated as a quotient of $P$,
and (5) gives $C_Q=0$. Let $b_0$ be the image of
$\pi\Psi_H(\xi)$ in $C$. Apply $\mathrm{(TC)}$ to $C,b_0$ and the
nonzero tail $e$ in (3). Lift the resulting $y\in C$ to
$\widetilde y\in P$ and let $Y:R\to P$ send $1$ to $\widetilde y$.
Replace $H_\ell$ by $H_\ell+YZ$.

The resulting change of $\Psi_H$ is $Y\mathcal ZA$. It vanishes on
$K$ and takes $\xi$ to $Ye$. Thus the new $\pi\Psi_H(V)$ contains
the previous $\pi\Psi_H(K)$ and maps onto its quotient $C$:

$$
 \pi\Psi_H(V)=M.                                         \tag{6}
$$

Since $V=(dP)^\ell$, the actual map

$$
 \Phi:P^{\ell+1}\longrightarrow P,\qquad
 \Phi(p_0,\ldots,p_\ell)
       =dp_0+\sum_{i=1}^{\ell}(B_i+H_i a)dp_i
$$

is onto. Projectivity of its target $P$ supplies an $R$-linear section.
Its component maps $U_0,\ldots,U_\ell$ give (1). No section of $d$
or extension of a map defined only on $dP$ is used.

## 5. Sharpness and the exact integer-rank obstruction

In any identity with $m$ terms, every localized summand has image length
at most $r$. Thus

$$
 m\geq\lceil n/r\rceil.                                 \tag{7}
$$

For the injective-tail specialization, $t=r$. When $n/r$ is
nonintegral, the theorem attains this lower bound for every fixed
injective tail and prescribed offset tuple.

Still with an injective tail, suppose $n/r=q$ is an integer. The least
number of terms is either $q$ or $q+1$. The [marked-image criteria](projective-anchored-width.md#5-exact-marked-image-criteria-at-integer-equality)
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
only on the indicated principal right ideal. The full affine theorem
under these hypotheses follows directly from Sections 1–4.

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
projective reconstruction. The reconstruction uses an actual primitive
column and row, strict rank increase over a simple Artinian quotient,
and projective lifting. Goldie localization and these projective-module
methods are classical inputs. Prescribed-tail arguments in Stafford's
work remain prior mathematical inputs; no historical priority claim is
made for this composition.

The abstract theorem requires a simple right Goldie ring and
$\mathrm{(TC)}$ for every nonzero tail, including singular ones. The
stated right Noetherian specialization obtains this property from an
infinite central field and finite integer dimensions of every regular
principal quotient. No left Goldie or left Noetherian condition is
required. Arbitrary ordinal principal-quotient dimensions, finite central
fields in this specialization, and $\mathrm{(TC)}$ for arbitrary simple
right Goldie rings remain outside the result. The corner comparison
retains its separately stated finite-dimension hypotheses. Human review,
formal verification, semantic correspondence and novelty remain separate
questions, as recorded in [the live plan](../PLAN.md).
