# Projection lifting and conditional integral descent

A semisimple head admits a projection that activates a jointly generating
correction in every characteristic. For a cyclic integral source, that
projection lifts exactly when its value remains in the integral image and
one additive extension class vanishes. These two tests give a conditional
compression theorem without Noetherian, Ore or dimension hypotheses.

All modules are right modules over a unital ring $R$.

## 1. The exact cyclic lifting criterion

Let $d\in R$ be left-regular, meaning $dr=0$ implies $r=0$, and put
$X=R/dR$, $q=1+dR$. Given an $R$-linear map $\rho:X\to W$ and
$p\in\operatorname{End}_R(W)$, set $N=\rho(X)$ and $K=\ker\rho$.
There exists $T\in\operatorname{End}_R(X)$ with $\rho T=p\rho$ if and
only if both of the following tests hold:

1. $p(\rho(q))\in N$.
2. For one lift $y\in X$ with $\rho(y)=p(\rho(q))$,
   $yd+Kd=0$ in the **additive group** $K/Kd$, where
   $Kd=\{kd:k\in K\}$.

The second test is defined after the first succeeds. Indeed,
$\rho(yd)=p(\rho(qd))=0$, and replacing $y$ by $y+k$ changes $yd$ by
$kd$. If a lift $T$ exists, take $y=T(q)$, so $yd=0$. Conversely, if
$yd=kd$, put $y'=y-k$. Then $y'd=0$, and

$$
 T(qr)=y'r
$$

is well-defined, since $qr=0$ means $r\in dR$. It satisfies the desired
equation on $q$, hence on $X$. This elementary equivalence itself does not
require left-regularity. The idempotence of $p$ is also unnecessary.

For the standard extension interpretation, the first test is equivalent
to $pN\subseteq N$, and makes the first-coordinate map in

$$
 0\longrightarrow K\longrightarrow
 E_p:=\{(x,y)\in X\oplus X:\rho(y)=p(\rho(x))\}
 \longrightarrow X\longrightarrow0
$$

surjective; the injection is $k\mapsto(0,k)$. A splitting is exactly a
map $x\mapsto(x,T(x))$ with $\rho T=p\rho$. The projective resolution

$$
 0\longrightarrow R\xrightarrow{\,r\mapsto dr\,}R
 \longrightarrow X\longrightarrow0
$$

gives $\operatorname{Ext}^1_R(X,K)\cong K/Kd$ as additive groups:
evaluation at $1$ identifies the induced map on $\operatorname{Hom}$
with $k\mapsto kd$. Lifting $q$ to $(q,y)$ in $E_p$ gives
$(q,y)d=(0,yd)$, so the marked extension class is exactly $yd+Kd$.
This is the usual projective-presentation calculation.

There is an equivalent source-ring test. Put $n=\rho(q)$ and
$A=\{a\in R:na=0\}$, so $K=A/dR$. After finding $b\in R$ with
$nb=p(n)$, the second test becomes

$$
 bd\in dR+Ad.                                             \tag{1}
$$

These are additive groups; $Ad$ need not be a right ideal. If
$bd=dc+ad$ with $a\in A$, then $h=b-a$ satisfies $hd=dc$ and
$T(qr)=qhr$ is the lift. Thus every lifted source operator is represented
by an integral coefficient $h$ with $hd\in dR$.

## 2. Projection activation in a categorical head

Let $F:\mathcal T\to\mathcal C$ be an exact Gabriel quotient of a
hereditary torsion category $\mathcal T$ of right $R$-modules, and let
$G:\mathcal C\to\mathcal T$ be its fully faithful right-adjoint section.
For $z\in G(V)$, its cyclic image means the image of
$F(zR)\to FG(V)\cong V$. Call $z$ epic if this image is $V$;
two germs are jointly epic if their cyclic images sum to $V$.
A section has no nonzero subobject killed by $F$: adjunction makes every
map from such a subobject into $G(V)$ zero.

Suppose $H\in\mathcal C$ is semisimple, $v,u\in G(H)$, and $L\in R$
satisfies $vL=0$, while $v,uL$ are jointly epic. Let $A_v$ be the cyclic
image of $v$, choose a complement $B_v$ in $H$, and let $p$ project onto
$B_v$ with kernel $A_v$. Then

$$
 v+G(p)(u)\quad\hbox{is epic in }H.                       \tag{2}
$$

Indeed $G(p)(v)=0$, and $G(p)(uL)$ has cyclic image $B_v$.
For $w=v+G(p)(u)$ one has $wL=G(p)(uL)$, so its cyclic image contains
$B_v$. Modulo $B_v$ that image is the image of $v$, namely all of
$H/B_v$. It is therefore $H$. No scalar field or regularity of $L$ is used.

If $V$ has finite length, its radical $\operatorname{rad}V$ is the
intersection of its maximal subobjects. A finite intersection of minimum
length equals this intersection, so the head $H=V/\operatorname{rad}V$
embeds in a finite sum of simples and is semisimple. The radical is
superfluous: a proper subobject lies in a maximal one, which also contains
the radical, so their sum remains proper. Consequently a cyclic image
surjecting onto the head equals $V$.

## 3. Integral compression from the two lifting tests

Keep $F,G$ as above and a left-regular $d$ with $X=R/dR\in\mathcal T$.
Choose $f,g,L\in R$ with $fdL\in dR$, and define right ideals

$$
 K_0=\{s\in R:gds\in dR\},\qquad J=dR+fdK_0.
$$

Assume that $V=F(R/J)$ has finite length and that

$$
 F\bigl(R/(dR+fdR+gdLR)\bigr)=0.                          \tag{3}
$$

Let $H=V/\operatorname{rad}V$, and let
$\rho_0:X\to G(H)$ be adjoint to the canonical epimorphism
$F(X)\to V\to H$. In $G(V)$ let $q_J$ be the image of $1+J$ under
the adjunction unit, and put $v=q_Jfd$, $u=q_Jgd$.
Then $vL=0$, and (3) says that $v,uL$ are jointly epic in $V$.
Their head images $v_H,u_H$ therefore satisfy Section 2. Choose its
complement projection $p\in\operatorname{End}_{\mathcal C}(H)$.

**Conditional compression theorem.** If the two tests of Section 1 hold
for $\rho_0$ and $G(p)$, there is $h\in R$ such that

$$
 hd\in dR,\qquad J\subseteq I':=dR+(f+hg)dR,\qquad
 F(R/I')=0.                                              \tag{4}
$$

If $f\in B+Ra$ and $g\in Ra$ for specified $B,a\in R$, then
$f+hg\in B+Ra$.

To prove this, the tests give an endomorphism $T$ of $X$ with
$\rho_0T=G(p)\rho_0$, represented by $T(q)=qh$ and $hd\in dR$.
For $s\in K_0$, write $gds=dc$. Then

$$
 fds=(f+hg)ds-hdc\in I',
$$

which proves $J\subseteq I'$. Applying the lifting equation to $qgd$
gives $\rho_0(qhgd)=G(p)(u_H)$, while $\rho_0(qfd)=v_H$.
Thus the cyclic image of $q_J(fd+hgd)$ in $V$ surjects onto $H$ by (2).
Superfluity makes that image all of $V$. It is $F(I'/J)$, so exactness
gives $F(R/I')=0$. Finally, if $f=B+ra$ and $g=sa$, then
$f+hg=B+(r+hs)a$. Every module to which $F$ was applied is a subquotient
of $X$; no application of $F$ to $R$ is needed.

Only this particular projection needs a lift. The stronger requirement
that every $s\in\operatorname{End}_{\mathcal C}(H)$ admit a
$T\in\operatorname{End}_R(X)$ with $\rho_0T=G(s)\rho_0$ is sufficient.
A separate lift through $\operatorname{End}(V)$ is unnecessary.

More generally, (4) holds for any $p\in\operatorname{End}_{\mathcal C}(H)$
for which $v_H+G(p)(u_H)$ is epic and the two lifting tests hold: the same
proof uses only this epicity. Section 2 supplies an activating projection
in every characteristic; its integral lifting remains an additional test.

If $k\subseteq Z(R)$ is an infinite field, equip the quotient and section
with their induced $k$-linear structures. For $\lambda\in k$, put
$p=\lambda\operatorname{id}_H$. Its lift is $T=\lambda\operatorname{id}_X$:
in the two tests one can choose
$y=q\lambda$, with $yd=q d\lambda=0$. The
[activated pencil lemma](relative-full-ore-2026-10-30.md#3-epic-germs-and-finite-source-selection)
makes $v_H+\lambda u_H$ epic outside finitely many $\lambda\in k$.
Thus scalar activation is a specialization of the same lifting criterion.
The choice of an auxiliary $g$ satisfying the required bounds remains separate.

For dimension descent, let $\delta$ be a dimension function non-increasing
on quotients, and let a level $e$ have this detector property on the
relevant quotients: $\delta(Y)\le e$ and $F(Y)=0$ imply $\delta(Y)<e$.
If $\delta(R/J)\le e$, (4) gives $\delta(R/I')<e$ by the quotient bound.
The [mixed-anchor colon comparison](prime-boundary-compression.md#5-the-colon-comparison)
supplies $\delta(R/J)\le\max\{\delta(R/I),\delta(R/Q)\}$ for
$I=dR+fdR$ and $Q=dR+gdLR$ in its stated dimension setting.
No preservation of previously imposed tests follows from (4).

## 4. The two obstructions are independent

For failure of the integral-image test, take $R=A_1(\mathbb Q)[z]$,
where $\partial x-x\partial=1$ and $z$ is central, and $d=x^2$.
Put $M=\mathbb Q[z,t]$, with right $\partial$ multiplying by $t$ and
right $x$ differentiating in $t$ and $z$ acting on coefficients. The map
$R/x^2R\to M^2$ sending
$q$ to $(1,t)$ is an isomorphism: the unique normal form
$A(\partial,z)+xB(\partial,z)$ maps to $(A(t,z),tA(t,z)+B(t,z))$.
Embed this lattice in $W=\mathbb Q(z)[t]^2$ and call the map $\rho$.
Its kernel is zero, but the $R$-linear idempotent
$p(a,b)=(a+b/z,0)$ sends $\rho(q)$ to $(1+t/z,0)\notin M^2$.
Thus the first test fails while the extension group is zero.
This is an actual section for coefficient localization; the
[quotient identification](centroid-source-boundary.md#4-a-simple-section-need-not-permit-exact-integral-interpolation)
also explains why its simple categorical constituents need not be simple
ordinary $R$-modules. Other projections may preserve the lattice.

Conversely, in the [nonsplit cyclic anchor](anchor-idealizer-boundary.md#3-a-cyclic-anchor-with-only-scalar-actions-on-its-head),
write $N_0$ for the simple radical of $X=R/dR$. The head is a double
copy of a simple module with endomorphism field $\mathbb F_2$. Every
endomorphism of $X$ acts on that head by zero or identity, as proved there
from two independent extension classes. For the surjection $\rho:X\to X/N_0$,
the first test holds for every head projection. Projection onto the second
summand is nonscalar. In the cited coordinates, $x_0$ is a coefficient-field
variable, $q=(0,1,x_0)$, and $y=(0,0,x_0)$ lies above its value on $q$. Then
$yd\in N_0$ but $yd\notin N_0d$: otherwise Section 1 would lift that
nonscalar projection, contradicting the scalar-head calculation.
This certifies the marked nonzero class without specifying a formula for
$d$. These are obstructions to prescribed lifts. They neither rule out a
joint choice of source and projection nor establish unconditional compression.
