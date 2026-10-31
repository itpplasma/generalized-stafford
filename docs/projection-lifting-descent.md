# Projection lifting and conditional module compression

A lifted endomorphism of a finite residual head combines two module
elements into one and preserves an affine right tail. For a finitely
presented source, its lift exists exactly when the generator images remain
integral and one marked relation row vanishes. A fixed lift equation can
also be solved centrally locally and glued globally. None of these facts
constructs an auxiliary source or a compatible choice of head projection.

All modules are right modules over a unital ring $R$.

## 1. Lifting through a finite presentation

Fix a finite presentation $R^m\xrightarrow{D}R^n\xrightarrow{\pi}X\to0$.
Here $D$ is an $n$-by-$m$ matrix acting on columns by left multiplication,
and $e_i$ denotes a standard basis column in the relevant free module.
Put $q_i=\pi(e_i)$ and $q=(q_1,\ldots,q_n)$, a row, so $qD=0$.
For an $R$-linear map $\rho:X\to W$ and
$p\in\operatorname{End}_R(W)$, put $N=\rho(X)$ and $K=\ker\rho$.

**Lifting criterion.** There is $T\in\operatorname{End}_R(X)$ with
$\rho T=p\rho$ if and only if both tests hold:

1. $p(\rho(q_i))\in N$ for every $i$.
2. Choose $y_i\in X$ with $\rho(y_i)=p(\rho(q_i))$ and put
   $Y=(y_1,\ldots,y_n)$. Then $[YD]=0$ in the additive group
   $K^m/(K^nD)$, where $K^nD=\{kD:k\in K^n\}$ and $k$ is a row.

The second test is defined after the first succeeds. Since
$\rho(YD)=p(\rho(qD))=0$,
its row lies in $K^m$. Replacing $Y$ by $Y+k$ changes it by $kD$, so
its class is independent of the choices. If $T$ exists, choose
$y_i=T(q_i)$ to get $YD=0$. Conversely, if $YD=kD$, then
$Y'=Y-k$ kills all relations and $T(qa)=Y'a$ is well-defined for every
column $a\in R^n$. It satisfies the lifting equation on the generators.
No injectivity of $D$ is assumed. The subgroup $K^nD$ need not be an
$R$-submodule, and the quotient is only an additive group.

To identify the actual extension obstruction, define

$$
 Z_D(K)=\{z\in K^m:za=0\text{ for every }a\in\ker D\}.
$$

Both $YD$ and $K^nD$ lie in $Z_D(K)$. Maps
$\phi:\operatorname{im}D\to K$ correspond exactly to rows in $Z_D(K)$
by $z_j=\phi(De_j)$, with inverse $\phi_z(Da)=za$. Thus the standard
presentation calculation gives additive-group identifications

$$
 \operatorname{Ext}^1_R(X,K)
 \cong\frac{\operatorname{Hom}_R(\operatorname{im}D,K)}
 {\operatorname{im}\operatorname{Hom}_R(R^n,K)}
 \cong\frac{Z_D(K)}{K^nD}\ \subseteq\ \frac{K^m}{K^nD}.       \tag{1}
$$

Here is a direct verification, including the marked sign. In any extension
$0\to K\to E\to X\to0$, lift the free basis of $R^n$ into $E$.
Its restriction to $\operatorname{im}D$ is a map $\phi$ into $K$;
changing the free lift changes $\phi$ by a restriction from $R^n$.
Conversely, the extension associated to $\phi$ is

$$
 (K\oplus R^n)/\{(-\phi(b),b):b\in\operatorname{im}D\}.
$$

Its injection is $k\mapsto[k,0]$ and its projection is $[k,a]\mapsto qa$.
These constructions are inverse, and addition of extensions adds the
relation maps. Under the first test the pullback
$E_p=\{(x,y)\in X\oplus X:\rho(y)=p(\rho(x))\}$ is an extension
of $X$ by $K$ via first-coordinate projection. It splits precisely when
a lift $T$ exists. Lifting its free basis to $(q_i,y_i)$ gives relation
map $Da\mapsto YDa$, hence the positive class $[YD]$ in (1).
Explicitly $[k,a]\mapsto(qa,k+Ya)$ identifies its displayed presentation
with $E_p$. If $D$ is injective, $Z_D(K)=K^m$; otherwise only the
subquotient in (1), rather than the whole larger group, computes Ext.

<a id="1-the-exact-cyclic-lifting-criterion"></a>

### 1.1. The cyclic criterion and its source-ring form

For $X=R/dR$, $q=1+dR$, take $D=(d)$. The tests become
$p(\rho(q))\in\rho(X)$ and, for a chosen lift $y$ of that value,
$yd+Kd=0$ in the additive group $K/Kd$.
If $d$ is left-regular, meaning $dr=0$ implies $r=0$, then
$0\to R\xrightarrow{r\mapsto dr}R\to X\to0$ is a free resolution,
so all of $K/Kd$ is $\operatorname{Ext}^1_R(X,K)$. Without regularity,
the actual numerator is $\{k\in K:kr=0\text{ whenever }dr=0\}$.

Put $w_0=\rho(q)$ and $A=\{a\in R:w_0a=0\}$, so $K=A/dR$.
After choosing $b\in R$ with $w_0b=p(w_0)$, the relation test is exactly

$$
 bd\in dR+Ad.                                             \tag{2}
$$

The sum is additive; $Ad$ need not be a right ideal. Writing
$bd=dc+ad$ with $a\in A$ gives $h=b-a$, $hd=dc$, and the lift
$T(qr)=qhr$. This fixes the side and order of the source coefficient.

## 2. Projection activation in a categorical head

Let $F:\mathcal T\to\mathcal C$ be an exact Gabriel quotient of a
hereditary torsion category $\mathcal T$ of right $R$-modules, with
fully faithful right-adjoint section $G:\mathcal C\to\mathcal T$.
For $z\in G(V)$, its cyclic image is the image of
$F(zR)\to FG(V)\cong V$. A germ is epic if that image is $V$;
two germs are jointly epic if their cyclic images sum to $V$.
A section has no nonzero subobject killed by $F$, by adjunction.

Suppose $H\in\mathcal C$ is semisimple, $v,u\in G(H)$, $vL=0$
for $L\in R$, and $v,uL$ are jointly epic. Let $A_v$ be the cyclic
image of $v$, choose $H=A_v\oplus B_v$, and let $p$ project onto $B_v$
with kernel $A_v$. Then

$$
 v+G(p)(u)\text{ is epic in }H.                           \tag{3}
$$

Indeed $G(p)(v)=0$, and $G(p)(uL)$ has cyclic image $B_v$.
For $w=v+G(p)(u)$, one has $wL=G(p)(uL)$, so its cyclic image contains
$B_v$. Modulo $B_v$, its image is that of $v$, namely $H/B_v$.
It is therefore all of $H$. No field or regularity of $L$ is used.

For a finite-length object $V$, a finite intersection of maximal
subobjects of minimum length equals its radical $\operatorname{rad}V$.
Consequently its head $H=V/\operatorname{rad}V$ embeds in a finite sum
of simples and is semisimple. The radical is superfluous: a proper
subobject lies in a maximal one, which also contains the radical, so
their sum remains proper. A subobject surjecting onto the head is thus $V$.

## 3. Conditional compression of an arbitrary module

Keep $F,G$ as above. Let $X\in\mathcal T$ be arbitrary, take $v,u\in X$,
and put $K_0=\operatorname{ann}_R(u)$, a right ideal, and $J=vK_0$,
a submodule of $X$.
Assume that for some $L\in R$,

$$
 V=F(X/J)\text{ has finite length},\qquad vL\in J,\qquad
 F\bigl(X/(vR+uLR)\bigr)=0.                               \tag{4}
$$

Let $H=V/\operatorname{rad}V$ and let $\rho_0:X\to G(H)$ be adjoint
to the canonical epimorphism $F(X)\to V\to H$. Write
$v_H=\rho_0(v)$, $u_H=\rho_0(u)$. These germs satisfy
$v_HL=0$ and are jointly epic as $v_H,u_HL$, by (4) and exactness.

**Module compression theorem.** Suppose $p\in\operatorname{End}_{\mathcal C}(H)$
makes $v_H+G(p)(u_H)$ epic, and there is an integral endomorphism
$T\in\operatorname{End}_R(X)$ with $\rho_0T=G(p)\rho_0$. Then

$$
 z=v+T(u)\quad\text{satisfies}\quad
 J\subseteq zR,\qquad F(X/zR)=0.                          \tag{5}
$$

If $v\in b+Xa$ and $u\in Xa$ for specified $b\in X$, $a\in R$,
then $z\in b+Xa$. Here $Xa=\{xa:x\in X\}$ is an additive subgroup,
which need not be an $R$-submodule. Section 2 always supplies an
activating projection $p$; its integral lift is the additional hypothesis.
If $X$ is finitely presented, Section 1 gives exactly the two tests for
that lift, with $\rho=\rho_0$ and target endomorphism $G(p)$.

For the proof, every $k\in K_0$ satisfies
$zk=vk+T(uk)=vk$, so $J=vK_0\subseteq zR$. The subobject $F(zR/J)$
of $V$ maps onto the head by the lifting equation. Superfluity makes
it all of $V$, and exactness gives $F(X/zR)=0$.
Finally $T(xa)=T(x)a$ proves the affine-tail assertion. No endomorphism
of $X/J$ is required of $T$, and $F$ is never applied to $R$ itself.

<a id="3-integral-compression-from-the-two-lifting-tests"></a>

### 3.1. The cyclic integral correction and scalar activation

Take $X=R/dR\in\mathcal T$, $q=1+dR$, $v=qfd$ and $u=qgd$, with
$f,g,L\in R$ and $fdL\in dR$. Put

$$
 K_0=\{s\in R:gds\in dR\},\qquad J_R=dR+fdK_0,
$$

so $J=J_R/dR$. The remaining conditions (4) say that $F(R/J_R)$
has finite length and $F(R/(dR+fdR+gdLR))=0$. Every endomorphism of
$X$ has $T(q)=qh$ for some $h\in R$ with $hd\in dR$.
Thus (5), whenever the head endomorphism activates and its two cyclic
lifting tests succeed, gives

$$
 J_R\subseteq I':=dR+(f+hg)dR,\qquad F(R/I')=0.             \tag{6}
$$

If $f=B+ra$ and $g=sa$ for $B,r,s,a\in R$, then
$f+hg=B+(r+hs)a$ preserves the original source tail. At the module level the corresponding additive tail is $X(ad)$.
No regularity of $d$ is needed for this conditional conclusion.

For any $X$ in Section 3, an infinite field $k\subseteq Z(R)$ induces
$k$-linear quotient and section functors. For $\lambda\in k$,
$p=\lambda\operatorname{id}_H$ lifts by $T=\lambda\operatorname{id}_X$.
When a presentation is used, choosing $y_i=q_i\lambda$ gives
$YD=(qD)\lambda=0$, so both lifting tests hold. The
[activated pencil lemma](relative-full-ore-2026-10-30.md#3-epic-germs-and-finite-source-selection)
makes $v_H+\lambda u_H$ epic outside finitely many scalars. Scalar
activation and the projection construction therefore use the same lifting law.

For dimension descent, let $\delta$ be a dimension function non-increasing
on quotients, and let a level $e$ satisfy this detector property on the
relevant quotients: $\delta(Y)\le e$, $F(Y)=0$ imply $\delta(Y)<e$. If $\delta(R/J_R)\le e$, (6) gives $\delta(R/I')<e$.
The [mixed-anchor colon comparison](prime-boundary-compression.md#5-the-colon-comparison)
supplies the first bound from those on $R/(dR+fdR)$ and $R/(dR+gdLR)$
in its stated setting. No auxiliary dimension bound, construction of $g$,
or preservation of previously imposed tests is supplied here.

## 4. Central local-global lifting for one fixed endomorphism

Let $C$ be a commutative unital ring with a unital map $C\to Z(R)$.
Keep $X$ finitely presented, $W$ arbitrary, and $\rho:X\to W$ and
$p\in\operatorname{End}_R(W)$ globally fixed. There is a lift
$\rho T=p\rho$ over $R$ if and only if there is one after central
localization at every maximal ideal of $C$. Neither $R$ nor $W$ need
be finite as a $C$-module, and $C$ need not be Noetherian.

Indeed, for any multiplicative set $S\subseteq C$, write $R_S,X_S,W_S$
for their central localizations. Finite presentation identifies
$\operatorname{Hom}_R(X,W)$ with the kernel of the $C$-linear row map
$W^n\to W^m$, $Y\mapsto YD$. Exact localization preserves that kernel
and finite powers, giving

$$
 S^{-1}\operatorname{Hom}_R(X,W)
 \cong\operatorname{Hom}_{R_S}(X_S,W_S).
$$

Taking $W=X$ gives the endomorphism identification, compatible with
composition by $\rho$. Consequently the localization of
$M=\operatorname{coker}(\operatorname{End}_R(X)\xrightarrow{T\mapsto\rho T}
\operatorname{Hom}_R(X,W))$ is the local lift cokernel. The fixed class
$[p\rho]\in M$ vanishes precisely when its localization vanishes at
every maximal ideal: a nonzero element's proper annihilator lies in a
maximal ideal, where no denominator outside it can kill the element.

This also constructs a lift from a finite central cover. If
$c_1,\ldots,c_r\in C$ generate the unit ideal and local lifts exist over
$C[c_i^{-1}]$, write them as $A_i/c_i^{a_i}$. Clearing their equations
by further powers gives $B_i\in\operatorname{End}_R(X)$ and $n_i\ge0$
with $\rho B_i=c_i^{n_i}p\rho$. The powers $c_i^{n_i}$ still generate
the unit ideal. Choose $b_i\in C$ with $\sum_i b_ic_i^{n_i}=1$;
then $T=\sum_i b_iB_i$ is a global lift. A solution at a maximal ideal
extends to a principal neighborhood: represent it by $A/s$ and choose
a further denominator $t$ killing $\rho A-sp\rho$; invert $st$.
The resulting neighborhoods cover the maximal ideals, and their central
elements generate the unit ideal, so a finite subfamily suffices.

These standard presentation and Hom-localization calculations solve a
linear lifting equation for a fixed global $p$. They do not glue unrelated
local projections, select compatible activation data, or assert that the
whole Ext group commutes with localization. No idempotence of the lift
is needed.

<a id="4-the-two-obstructions-are-independent"></a>

## 5. The two prescribed-lift obstructions are independent

For failure of the integral-image test, take $R=A_1(\mathbb Q)[z]$,
where $\partial x-x\partial=1$ and $z$ is central, and $d=x^2$.
Put $M=\mathbb Q[z,t]$, with right $\partial$ multiplying by $t$,
right $x$ differentiating in $t$ and $z$ acting on coefficients.
The map $R/x^2R\to M^2$ sending $q$ to $(1,t)$ is an isomorphism:
the unique normal form $A(\partial,z)+xB(\partial,z)$ maps to
$(A(t,z),tA(t,z)+B(t,z))$. Embed it in $W=\mathbb Q(z)[t]^2$
and call the map $\rho$. Its kernel is zero, but the $R$-linear idempotent
$p(a,b)=(a+b/z,0)$ sends $\rho(q)$ to $(1+t/z,0)\notin M^2$.
Thus membership fails while the extension group is zero.
This is an actual section for coefficient localization, as in the
[quotient identification](centroid-source-boundary.md#4-a-simple-section-need-not-permit-exact-integral-interpolation).
Other projections may preserve the integral image.

Conversely, in the [nonsplit cyclic anchor](anchor-idealizer-boundary.md#3-a-cyclic-anchor-with-only-scalar-actions-on-its-head),
write $N_0$ for the simple radical of $X=R/dR$. Its head is a double
copy of a simple module with endomorphism field $\mathbb F_2$. Every
endomorphism of $X$ acts on that head by zero or identity, as proved there
from two independent extension classes. For the surjection
$\rho:X\to X/N_0$, the image test holds for every head projection.
Projection onto the second summand is nonscalar. In the cited coordinates,
$x_0$ is a coefficient-field variable, $q=(0,1,x_0)$, and
$y=(0,0,x_0)$ lies above its value on $q$. Then $yd\in N_0$ but
$yd\notin N_0d$: otherwise the cyclic criterion would lift that nonscalar
projection, contradicting the scalar-head calculation. This proves the
marked class is nonzero without a formula for the principal generator $d$.
Neither example excludes a joint choice of auxiliary source and projection.
