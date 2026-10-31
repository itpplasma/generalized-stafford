# Field-free absorption from finite length in the unfaithfulness quotient

<a id="field-free-torsion-absorption-over-prime-rings"></a>

Over a prime right Noetherian ring, a finitely generated Goldie-torsion
module admits absorption whenever its image modulo locally unfaithful
modules has finite composition length. Ordinary finite length suffices,
but is unnecessary: a faithful infinite-length example below has simple
image and a finite endomorphism field. Uniform quotient-length hypotheses
give a conditional producer; the ordinary finite-length producer also
recovers Noetherianity from the right Goldie hypothesis.

All rings and modules are unital; modules are right modules. An element is
**regular** if multiplication by it on either side is injective. For a module $X$,
write $\operatorname{Ann}_R(X)=\{r\in R:Xr=0\}$ for its ordinary two-sided annihilator.
**Finite length** means finite composition length, a stronger condition than finite generation.

<a id="1-the-local-finite-length-theorem"></a>

## 1. The local quotient-length theorem

**Theorem.** Let $R$ be a nonzero prime right Noetherian ring and $C$ a
finitely generated Goldie-torsion right $R$-module. In its Goldie-torsion
category $\mathcal T$, let $\mathcal U$ consist of modules whose every
finitely generated submodule has nonzero ordinary annihilator. If the image
of $C$ in $\mathcal T/\mathcal U$ has finite length, then for every
$x\in C$ and $0\ne a\in R$, some $h\in C$ satisfies

$$
                 \operatorname{Ann}_R(C/(x+ha)R)\ne0.             \tag{1}
$$

Write $S$ for the regular elements. Goldie's theorem makes $S$ a right
Ore denominator set. A module is **Goldie-torsion** if each of its elements
is killed on the right by some member of $S$, equivalently if its
localization at $S$ is zero. Let $\mathcal T$ be the category of these
modules. It is a hereditary localizing Grothendieck subcategory of the
right-module category, with ordinary submodules and exact sequences.
Every finite set of torsion elements has a common right annihilator in
$S$, by successive right Ore common multiples.

Among finitely generated objects of $\mathcal T$, let $\mathcal U_0$
consist of the modules with nonzero ordinary annihilator. This is a Serre
subcategory: subobjects and quotients preserve annihilators, and in an
extension $0\to A\to X\to D\to0$ with $AI=0$ and $DJ=0$ for nonzero
two-sided ideals $I,J$, one has $XJI=0$, with $JI\ne0$ by primality.
Let $\mathcal U$ consist of modules whose finitely generated submodules
belong to $\mathcal U_0$. This class is localizing. For extensions,
intersect a finitely generated middle submodule with the first term;
right Noetherianity makes the intersection finitely generated, so the
Serre argument applies. Quotients use finite lifts, coproducts use finite
support and finite direct sums, and subobject closure is immediate. Thus

$$
 X\in\mathcal T\text{ finitely generated}:\quad
 X\in\mathcal U\ \Longleftrightarrow\ \operatorname{Ann}_R(X)\ne0. \tag{2}
$$

Take the exact Gabriel quotient $F_U:\mathcal T\to\mathcal A=
\mathcal T/\mathcal U$ and its fully faithful right-adjoint section
$G_U:\mathcal A\to\mathcal T$. These sections are torsion modules by
their codomain. Adjunction gives $\operatorname{Hom}(Y,G_U(V))=0$ for
$Y\in\mathcal U$. Hence every nonzero cyclic submodule $gR$ of a
section is faithful: otherwise its nonzero inclusion contradicts this
vanishing. Faithfulness here means $\operatorname{Ann}_R(gR)=0$.

For $V\in\mathcal A$, call $w\in G_U(V)$ a **germ**, and call it epic
if $F_U(wR)\to F_UG_U(V)\cong V$ is onto. Several germs jointly generate
if their cyclic images sum to $V$. The adjunction unit
$\eta_X:X\to G_UF_U(X)$ becomes an isomorphism after $F_U$. A Gabriel quotient
sends simple objects to simple objects or zero, since its subobjects
lift; therefore $F_U(X)$ has finite length whenever $X$ does.

Suppose $V$ has finite length. For each simple composition type $Q$, put
$E_Q=\operatorname{End}_{\mathcal A}(Q)$,
$L_Q=\operatorname{Hom}_{\mathcal A}(V,Q)$ and $W_Q=G_U(Q)$.
Then $E_Q$ is a division ring; a composition series of $V$ makes $L_Q$ a
finite-dimensional left $E_Q$-space. The left $E_Q$ and right $R$ actions on $W_Q$ commute.
A germ $w$ is epic exactly when every evaluation
$L_Q\to W_Q$, $f\mapsto G_U(f)(w)$, is injective. Indeed an epic germ
detects every nonzero $f$. Conversely a nonzero cokernel of its localized
cyclic image has a simple quotient, giving a nonzero $f$ whose evaluation
is killed by $F_U$; that evaluation is zero because $W_Q$ has no nonzero
$\mathcal U$-subobject. Joint evaluations give the same criterion for
joint generation.

## 2. Escape, separation, and completion

**Escape lemma.** Fix simple $Q$, put $E=E_Q$, $W=W_Q$, and take
$0\ne g\in W$, $0\ne b\in R$ and a finite-dimensional left
$E$-subspace $Y\subseteq W$. Some $r\in R$ has $grb\notin Y$.
Otherwise $Z=\operatorname{span}_E(gRb)$ is finite dimensional. A finite
$E$-basis of $Z$ has a common regular right annihilator $s$, since
$W\in\mathcal T$. Commuting actions give $Zs=0$, hence $(gR)bs=0$.
Faithfulness of $gR$ gives $bs=0$, contradicting regularity of $s$ and
$b\ne0$. This uses no regularity of $b$.

**Separation lemma.** Take finitely many vectors $w_j$ in simple
sections, and $v\in W_Q$ outside the $E_Q$-span of those $w_j$ of its
own simple type, identifying isomorphic types. Let
$K=\{r\in R:w_jr=0\text{ for every }j\}$, a right ideal. Then
$vK\ne0$. Otherwise $(w_1,\ldots,w_n)r\mapsto vr$ defines an
$R$-linear map from the cyclic tuple submodule $L$ to $W_Q$. Exactness
embeds $F_U(L)$ in the finite semisimple sum of the corresponding simple
objects. Extend the localized map to that sum using a complement.
Maps between distinct simple types vanish; maps $Q\to Q$ have
coefficients in $E_Q$. Adjunction and naturality identify the original
map with that linear combination of coordinate projections. Evaluation
at the generating tuple puts $v$ in the excluded span, a contradiction.
All these objects are in $\mathcal T$; $F_U$ is never applied to $R$.

**Joint-germ completion.** If $V$ has finite length, $z,q\in G_U(V)$
jointly generate $V$, and $0\ne b\in R$, some $H\in R$ makes
$z+qHb$ epic. For each simple type $Q$ of $V$, set
$P_Q(f)=G_U(f)(q)$, $Z_Q=\{G_U(f)(z):f\in L_Q\}$ and
$U_Q=\operatorname{im}P_Q$. Choose a basis of each finite-dimensional
$U_Q$ and process these finitely many vectors, starting with $H=0$.
For the current basis vector $v$ of type $Q$, let $K$ annihilate all
previous vectors. Separation supplies $r_0\in K$ with $vr_0\ne0$.
Put $Y=Z_Q+\operatorname{span}_{E_Q}\{wHb:w\text{ previously processed
of type }Q\}$. Escape for $vr_0$ and $b$ supplies $s\in R$ with
$vr_0sb\notin Y+E_Q(vHb)$. Replace $H$ by $H+r_0s$.
All previous values stay fixed because $wr_0=0$, while the new value
$v(H+r_0s)b$ lies outside $Y$. At the end, $u\mapsto uHb$ is injective
from $U_Q$ to the additive quotient $W_Q/Z_Q$, as an $E_Q$-linear map.
For nonzero $f\in L_Q$ with $P_Q(f)\ne0$, this prevents cancellation
against $G_U(f)(z)$. If $P_Q(f)=0$, joint generation gives
$G_U(f)(z)\ne0$. Every evaluation of $z+qHb$ is injective, proving epicity.
The zero target is immediate. This completion needs no central scalar or finite additive avoidance.

**Proof of the theorem.** Choose generators $u_1,\ldots,u_m$ of $C$
and put $C_i=xR+\sum_{j\le i}u_jR$, starting with $z_0=x$.
Inductively suppose $F_U(z_{i-1}R)\to F_U(C_{i-1})$ is onto. In
$G_U(F_U(C_i))$ the unit images of $z_{i-1}$ and $u_i$ jointly generate,
by exactness. Joint-germ completion with tail $a$ gives $H_i\in R$
such that $z_i=z_{i-1}+u_iH_i a$ satisfies
$F_U(z_iR)\twoheadrightarrow F_U(C_i)$; naturality of the unit identifies
this cyclic image with that of the completed germ. Exactness makes
$F_U(C_i)$ a subobject of the finite-length $F_U(C)$, so it meets the
completion hypothesis. Finally
$z_m=x+ha$ with $h=\sum_i u_iH_i$, and $F_U(C/z_mR)=0$.
The quotient is finitely generated, so (2) proves (1). A zero quotient has annihilator $R$. $\square$

## 3. Principal quotients and the uniform producer

**Fixed-anchor consequence.** If regular $d$ has $F_U(R/dR)$ of finite length,
then for every $B\in R$ and $0\ne a\in R$ some $H\in R$ satisfies

$$
       \operatorname{Ann}_R(R/[dR+(B+Ha)dR])\ne0.                  \tag{3}
$$

Right Ore makes $R/dR$ torsion. Apply (1) with offset $Bd+dR$ and tail
$ad\ne0$, and lift the correction as $h=H+dR$. Its generated element
is exactly $(B+Ha)d+dR$. For any right ideal $I$,
$\operatorname{Ann}_R(R/I)$ is the largest two-sided ideal contained
in $I$: apply it to $1+I$ for one inclusion, and use two-sidedness for the other.
Thus (3) gives the asserted nonzero ideal containment in the displayed right ideal.

**Quotient-length uniform producer.** Suppose $R$ is already nonzero prime
right Noetherian and $F_U(R/dR)$ has finite length for every regular $d$.
Then $R$ satisfies **torsion absorption (TA)**: (1) for every finitely
generated Goldie-torsion $C$, every offset and every nonzero tail.
Indeed each cyclic generator module $c_iR$ is an image of some $R/d_iR$
with $d_i$ regular; exactness and a finite sum make $F_U(C)$ finite length.
This hypothesis retains right Noetherianity; quotient-category finite length
does not justify the ordinary chain argument that follows.

**Ordinary finite-length producer.** A nonzero prime right Goldie ring $R$ such that
$R/dR$ has finite length for every regular $d$ is right Noetherian and
satisfies **torsion absorption (TA)**: (1) for every finitely generated
Goldie-torsion $C$, every offset $x$ and every nonzero tail $a$.
To recover Noetherianity, let $I_1\subseteq I_2\subseteq\cdots$ be
right ideals, put $I=\bigcup_n I_n$, and choose by Zorn's lemma a right
ideal $J$ maximal subject to $I\cap J=0$. Then $I+J$ is essential, meaning
it meets every nonzero right ideal: if nonzero right ideal $K$ misses $I+J$,
then $J+K$ still misses $I$ and properly contains $J$, a contradiction. The regular-element criterion
for essential right ideals in semiprime right Goldie rings supplies
$d\in(I+J)\cap S$. Write $d=i+j$ with $i\in I_n$, $j\in J$.
For $m\ge n$, the ideals $I_m+J$ contain $dR$, so finite length of
$R/dR$ makes them stationary. Equality $I_m+J=I_N+J$ implies
$I_m=I_N$, since $I\cap J=0$. Thus every ascending chain terminates
and $R$ is right Noetherian. If $c_1,\ldots,c_t$ generate a torsion
module $C$, choose regular $d_i$ with $c_id_i=0$. Each $c_iR$ is an
image of $R/d_iR$, so their finite sum $C$ has finite length. The local
theorem now gives (TA), directly. $\square$

## 4. Rings of module dimension at most one

Write $\operatorname{Kdim}$ for right Gabriel–Rentschler module
dimension, the deviation of the submodule lattice, with
$\operatorname{Kdim}(0)=-\infty$. Dimension zero means Artinian for
nonzero modules; dimension at most one makes every descending chain
have eventually Artinian successive factors. If $R$ is right Noetherian
with $\operatorname{Kdim}(R_R)\le1$, regular $d$ gives isomorphisms
$R/dR\cong d^nR/d^{n+1}R$ by left multiplication by $d^n$.
The powers chain therefore forces $R/dR$ to be Artinian; it is also
Noetherian, hence has finite length. Every prime such $R$ satisfies (TA).

More generally, let $R$ be any right Noetherian ring of this dimension,
$M$ finitely generated, and $X$ a patch-closed set of proper two-sided
primes containing the annihilators of the simple quotients of $M$.
Every prime factor $R/P$ has module dimension at most one, since its
submodule lattice is an interval in that of $R_R$. The ordinary finite-length producer
supplies (TA) at every factor. Consequently the
[stratified bound](stratified-generation.md#1-the-theorem)
$\mu_R(M)\le b_X(M)$ applies: $\mu_R(M)$ is the generator number and
$b_X(M)$ is the cost defined there, with the same count branches.
No primality, semiprimeness, field, or domain assumption is imposed on
the global ring $R$. Its prime-chain heights are at most one: a strict
inclusion $P\subsetneq Q$ gives a nonzero ideal of the prime right
Goldie ring $R/P$, containing a regular $d$. Hence $R/Q$ is an Artinian
prime ring, thus simple Artinian, and admits no further strict prime inclusion.
The zero ring has only its zero unital module.

## 5. A faithful infinite-length module with finite quotient endomorphisms

Let $k=\mathbb F_3$, $A=k[x^{\pm1},y^{\pm1}]$ and
$\sigma(x)=x^2y$, $\sigma(y)=xy$. Put $\theta=\sigma^{-1}$ and

$$
 R=A[t,t^{-1};\sigma],\quad ta=\sigma(a)t,\qquad
 C=A,\quad c\cdot t=\theta(c),
$$

with the usual right $A$-action on $C$. These actions respect the skew
relation. In right-coefficient form $\sum_jt^ja_j$ sends $1$ to
$\sum_ja_j$, while $t^j-1\in(t-1)R$ for every integer $j$. Hence
$C\cong R/(t-1)R$. Skew Hilbert basis and leading terms make $R$ a
Noetherian domain, hence prime, with $\operatorname{Kdim}R\le3$ by the
skew-Laurent bound cited below. The regular element $t-1$ and right Ore
localization make $C$ Goldie-torsion.

The integer exponent matrix $B=\begin{pmatrix}2&1\\1&1\end{pmatrix}$
has determinant one and eigenvalues $(3\pm\sqrt5)/2$, so no nonzero integer vector is
periodic under $B$. No irreducible nonunit $f\in A$ has a finite
$\sigma$-orbit up to associates: if $\sigma^n(f)=cx^uy^vf$ and $S$
is its finite exponent support, then $B^n$ permutes the difference set
$S-S$. That forces $S-S=\{0\}$, making $f$ a Laurent unit.

The $R$-submodules of $C$ are exactly the $\sigma$-stable $A$-ideals.
For nonzero proper such $I$, its finitely many minimal primes are permuted
by $\sigma$. A height-one minimal prime would be generated by an
irreducible with a finite orbit; height zero is impossible over $I\ne0$.
Thus all have height two. The zero-dimensional finitely generated
$k$-algebra $A/I$ is Artinian and finite-dimensional over $k$, so $C/I$
has finite ordinary length. The maximal ideal $\mathfrak m=(x-1,y-1)$
is $\sigma$-stable, and $\mathfrak m^nI$ descends strictly for every
nonzero $I$: localize at $\mathfrak m$ and apply Nakayama to its nonzero
finite ideal module. This also holds for $I=A$. Thus $C$ and all its
nonzero submodules are non-Artinian, while every quotient by a nonzero
submodule is Artinian. In the deviation definition every descending chain
therefore has eventually Artinian factors, so $C$ is $1$-critical:
$\operatorname{Kdim}C=1$ and its proper quotients have smaller dimension.

Put $K=\operatorname{Frac}A$. Distinct powers of $\theta$ are linearly
independent over $K$ on $A$. Indeed, compare a shortest nonzero relation
at $bc$ with a suitable $\theta^j(b)$ multiple of its value at $c$;
choosing $b$ to separate two automorphisms removes one term but not all.
If $r=\sum_jt^ja_j$ kills a nonzero stable ideal $I$, choose $0\ne d\in I$
and evaluate on $db$ for arbitrary $b\in A$. The resulting identity
$\sum_j\theta^j(d)a_j\theta^j(b)=0$ forces every $a_j=0$.
Thus every nonzero submodule of $C$, including $C$, is ordinarily faithful.

Also $K^\sigma=k$. An invariant rational function has a principal divisor
with finite support permuted by $\sigma$; the absence of periodic
irreducibles makes that divisor zero. The function is then a Laurent unit,
and invariance forces its exponent to be zero. Commuting a central element
of $R$ with $A$ similarly removes all nonzero $t$-powers, giving $Z(R)=k$.

Define $F_1$ here to be the quotient of $\mathcal T$ by modules locally
of Krull dimension below one, without adjoining $\mathcal U$.
Criticality makes $F_1(C)$ simple, and $C$ has no nonzero submodule in
this kernel class. Independently, each $C/I$ with $I\ne0$ has nonzero
ordinary annihilator: its representation maps the infinite-dimensional
$k$-algebra $R$ into the finite-dimensional algebra $\operatorname{End}_k(C/I)$.
Hence $C/I\in\mathcal U$, whereas no nonzero submodule of $C$ is in
$\mathcal U$, by faithfulness and Noetherianity. Lifting subobjects through
the quotient shows that $F_U(C)$ is simple as well.

For either quotient, the Gabriel morphism description represents each
endomorphism by an $R$-linear map $I\to C$ on a nonzero stable ideal $I$:
all such ideals are dense, and the target has no nonzero kernel-class
submodule. An $A$-linear map $\phi:I\to A$ is multiplication by some $f\in K$.
Indeed, for $0\ne d\in I$, linearity gives $\phi(i)d=\phi(d)i$.
Commuting with $t$ forces $f=\theta(f)$, so $f\in k$; every scalar occurs.
Consequently

$$
 \operatorname{End}(F_1(C))=k=\operatorname{End}(F_U(C)).
$$

These are two separately defined quotients. In particular finite quotient
endomorphism fields coexist with ordinary faithfulness and infinite
ordinary length. For each integer $n\ge1$, $F_U(C^n)$ has length $n$.
The theorem therefore gives every offset and every nonzero-tail absorption
for $C^n$. No claim that every regular principal quotient of this $R$ has
finite $F_U$-length, or that this $R$ satisfies unrestricted (TA), follows.

<a id="5-attribution-and-scope"></a>

## 6. Attribution and scope

For simple Noetherian non-Artinian rings, prescribed nonzero-tail
generation of finite-length modules is already Stafford,
[*Generating modules efficiently over noncommutative rings*, Proposition
1.3, printed p.74 (1982)](https://doi.org/10.1007/BFb0092926).
The ordinary-annihilator quotient and faithful cyclic sections come from
[prime-boundary compression, Section 2](prime-boundary-compression.md#2-ordinary-unfaithfulness-and-joined-torsion-classes),
and separation and the basis construction from [field-free source selection, Section 3.1](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field).
For Goldie's theorem and the essential-ideal regular-element criterion see
[Swan, Theorem 3.2 and Lemmas 3.13 and 3.16](https://www.math.uchicago.edu/~swan/expo/Goldie.pdf).
The dimension input for the example is the automorphic skew-Laurent bound in
[Goodearl–Lenagan (1984), printed p.112](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf).
These are standard inputs; no originality claim is made. The quotient-length
producer is conditional. Its uniform hypothesis is not established for the
example, and unrestricted field-free (TA) remains open.
