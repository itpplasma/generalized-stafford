# Scalar criteria for torsion compression

Torsion absorption with a prescribed offset and right tail is equivalent
to a scalar condition on principal right ideals. A family of allowed
annihilating ideals gives a common formulation of absorption over prime
right Goldie rings and exact torsion compression for regular right Ore
sets. Existence of the scalar certificates remains a hypothesis.

## 1. Compression modulo a family of ideals

Let $R$ be a unital ring and $S\subseteq R$ a multiplicative right Ore
set of regular elements, with $1\in S$ and $0\notin S$. Regular means
that multiplication on either side is injective. The right Ore property
says that for $r\in R$ and $s\in S$ there are $s'\in S$ and $r'\in R$
with $rs'=sr'$. All modules are unital right modules, and all ideals
below are two-sided unless a side is specified. An element is
*$S$-torsion* if it is killed on the right by some member of $S$;
a module is $S$-torsion if each of its elements is.

Let $\mathcal F$ be a family of ideals containing $R$, excluding the
zero ideal, and satisfying $IJ\in\mathcal F$ for every ordered pair
$I,J\in\mathcal F$. Let $\mathcal A\subseteq R$ be nonempty and satisfy
$\mathcal A S\subseteq\mathcal A$. These assumptions imply $R\ne0$.
For a module $V$, write
$\operatorname{Ann}_R(V)=\{r\in R:Vr=0\}$ for its ordinary annihilator.

**Theorem.** The following four conditions are equivalent.

1. For every $d\in S$ and $a\in\mathcal A$, some $H\in R$ and
   $I\in\mathcal F$ satisfy $I\subseteq dR+HadR$.
2. For every $d\in S$, $a\in\mathcal A$, and $B\in R$, some $H\in R$
   and $I\in\mathcal F$ satisfy $I\subseteq dR+(B+Ha)dR$.
3. For every finitely generated $S$-torsion module $C$, every $x\in C$,
   and every $a\in\mathcal A$, there is $h\in C$ such that
   $\operatorname{Ann}_R(C/(x+ha)R)$ contains a member of $\mathcal F$.
4. For every pair of $S$-torsion elements $c,u$ in a right module and
   every $a\in\mathcal A$, some $H\in R$ makes
   $\operatorname{Ann}_R((cR+uR)/(c+uHa)R)$ contain a member of
   $\mathcal F$.

No Noetherianity, field, dimension, primality, or fullness hypothesis is
imposed. The source class $\mathcal A$ may contain singular elements.

**Proof.** For every right ideal $L$, the ideal
$\operatorname{Ann}_R(R/L)$ is the largest two-sided ideal contained
in $L$. Indeed an annihilating ideal lies in $L$ by applying it to
$1+L$; conversely, $I\subseteq L$ and $RI\subseteq I$ give $(R/L)I=0$.

Right Ore gives a common right multiple in $S$ for any finite list
from $S$. For two elements $s,t\in S$, choose $v\in S$, $w\in R$
with $sv=tw$; then $sv\in sR\cap tR\cap S$. Consequently any finite
list of torsion elements has a common right annihilator in $S$.
Torsion elements form a submodule: sums use common annihilators, and
$cs=0$, $rv=sw$ imply $(cr)v=0$.

To prove $3\Rightarrow2$, fix $d,a,B$. The module $C=R/dR$ is
$S$-torsion, since right Ore gives, for every $r\in R$, an $s\in S$
with $rs\in dR$. Use the offset $Bd+dR$ and the tail
$ad\in\mathcal A$. A correction $h=H+dR$ gives the residual

$$
 C/[(Bd+dR)+(H+dR)ad]R\cong R/[dR+(B+Ha)dR].
$$

Its annihilating ideal from $\mathcal F$ lies in the displayed right
ideal. Thus condition 2 holds, and $B=0$ gives condition 1.

For $1\Rightarrow4$, choose $b\in S$ with $cb=ub=0$. Condition 1
gives $H\in R$ and $K\in\mathcal F$ with $K\subseteq bR+HabR$.
Put $z=c+uHa$. For $k=bv+Habw\in K$,

$$
 uk=uHabw=zbw\in zR.
$$

Since $K$ is two-sided, $Hak\in K$; hence $uHak\in zR$ and
$ck=zk-uHak\in zR$. Applying these statements to $rk\in K$ for
arbitrary $r\in R$ gives $(cR+uR)K\subseteq zR$, proving condition 4.

Conversely, condition 4 applied to $c=(1+dR,0)$ and $u=(0,1+dR)$
in $(R/dR)^2$ gives $K\in\mathcal F$ such that, for every $k\in K$,
$(0,k)=(r,Har)$ modulo $dR$ in each coordinate for some $r\in R$.
Thus $r\in dR$ and $k-Har\in dR$, so $K\subseteq dR+HadR$.
This proves $4\Rightarrow1$ directly.

For $4\Rightarrow3$, let $u_1,\ldots,u_m$ generate $C$ and set
$C_i=xR+\sum_{j\leq i}u_jR$. Start with $z_0=x$ and $I_0=R$.
Suppose $C_{i-1}I_{i-1}\subseteq z_{i-1}R$ with
$I_{i-1}\in\mathcal F$. Condition 4 gives $H_i\in R$, $K_i\in\mathcal F$,
and $z_i=z_{i-1}+u_iH_i a$ such that

$$
 (z_{i-1}R+u_iR)K_i\subseteq z_iR.
$$

Because $I_{i-1}$ is an ideal,

$$
 C_iI_{i-1}K_i\subseteq(z_{i-1}R+u_iR)K_i\subseteq z_iR.
$$

Take $I_i=I_{i-1}K_i$, in that order. Product closure gives
$I_i\in\mathcal F$, so in particular $I_i\ne0$. At the last step,
$C_m=C$ and $z_m=x+(\sum_{j=1}^m u_jH_j)a$, giving condition 3. ∎

The proof uses source stability $\mathcal A S\subseteq\mathcal A$
only for $3\Rightarrow2$, and product closure only in the finite-generator
induction. No upward or intersection closure of $\mathcal F$ is needed.
The zero module uses witness $R$, an empty generating list uses $I_0=R$,
and a unit $d$ has $dR=R$. The prescribed tail is never commuted past
another factor.

## 2. Regular tails and exact compression

When $\mathcal A=S$, the four conditions are equivalent to the
**fixed-anchor scalar law**

$$
 \text{for every }d\in S,\quad
 I\subseteq dR+HdR\text{ for some }H\in R, I\in\mathcal F.       \tag{1}
$$

Condition 1 implies (1) by taking $a=1$. Conversely, for $d,a\in S$,
right Ore gives $d'\in dR\cap adR\cap S$. A certificate at $d'$ gives
$I\subseteq d'R+Hd'R\subseteq dR+HadR$, proving condition 1 with
the same $H$.

Take now $\mathcal F=\{R\}$ and $\mathcal A=S$. The residual in
condition 3 must vanish, so the theorem gives **exact prescribed-coset
torsion compression**:

$$
 C=(x+ha)R
 \quad\text{for every finite }S\text{-torsion }C, x\in C, a\in S. \tag{2}
$$

Here and below finite means finitely generated. Equivalently, for every
$d\in S$ there are $H,U,V\in R$ with $1=dU+HdV$. This identity also
implies that every $d\in S$ is full, meaning $RdR=R$, since both
summands belong to $RdR$. Fullness is therefore a consequence of these
equivalent laws, rather than an extra hypothesis of their equivalence.

**Generator bound.** Assume these equivalent exact laws. Write $T=RS^{-1}$
for the right Ore localization and $\mu_B(N)$ for the minimum number of
generators of a finitely generated right $B$-module $N$. Every finite
right $R$-module $M$ satisfies

$$
 \mu_R(M)\leq\mu_T(M\otimes_R T)+1.                              \tag{3}
$$

Indeed, choose a minimum localized generating list and clear each right
denominator to an image of $m_i\in M$. Multiplication by an invertible
denominator preserves its generated $T$-submodule. Thus the quotient
$M/\sum_i m_iR$ has zero localization. The Ore kernel criterion makes
it $S$-torsion; it is finitely generated, hence cyclic by (2) at $x=0$,
$a=1$. One lift of that cyclic generator completes the $m_i$ to a
generating list in $M$.

## 3. Prime torsion absorption

Let $R$ be a nonzero prime right Goldie ring, let $S$ be its regular
elements, and write $Q=RS^{-1}$ for its classical right quotient ring.
Goldie's theorem supplies the required right Ore set. Take
$\mathcal A=R\setminus\{0\}$ and let $\mathcal F$ be all nonzero ideals.
Primality gives product closure, and regularity gives
$\mathcal A S\subseteq\mathcal A$. Elementwise $S$-torsion is equivalent
to $C\otimes_R Q=0$ by the Ore kernel criterion; call such modules
Goldie-torsion.

Thus **torsion absorption (TA)**, namely condition 3 for every finite
Goldie-torsion $C$, every offset $x\in C$, and every nonzero tail
$a\in R$, is equivalent to the **scalar criterion**

$$
 \forall d\in S\ \forall\,0\ne a\in R\ \exists H\in R:\quad
 dR+HadR\text{ contains a nonzero ideal}.                        \tag{SC}
$$

The tail $a$ may be singular, including in matrix rings. The reduction
in Section 2 applies only to regular tails and does not remove this
quantifier from (SC). No Noetherianity, field, or dimension hypothesis is
required for the equivalence.

Every nonzero ideal $K$ here contains a regular element. Indeed, for a
nonzero right ideal $V$, the equality $VK=0$ would imply $(RV)K=0$,
contrary to primality. Hence $VK\ne0$ and
$VK\subseteq V\cap K$. Thus $K$ meets every nonzero right ideal, and
Goldie's essential-right-ideal criterion supplies $K\cap S\ne\varnothing$.
The witnessing ideals or annihilators can therefore equivalently be
required to contain a regular element.

The pair calculation and ordered induction are those of
[prime affine generation, Section 2](prime-affine-generation.md#2-torsion-compression-in-a-prescribed-coset).
They are independent of the field-and-dimension hypotheses used there
to establish the scalar input. Exact compression in Section 2 is also
the elementary consumer in
[relative full-Ore compression](relative-full-ore-2026-10-30.md#6-relative-cyclicity-and-generator-lifting)
and the [bounded compression specializations](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example).

## 4. Closure under central spanning

The scalar criterion (SC), for all regular $d$ and all nonzero $a$,
makes sense over any nonzero unital ring. Let $R$ be such a ring.
Write $Z(R)$ for its centre, and let $C\subseteq Z(R)$ be a commutative
central subring. Suppose every pair $d,a\in R$ with $d$ regular and
$a\ne0$ lies in an embedded unital subring $R_i$ satisfying (SC),
and suppose $R=R_iC$: every element of $R$ is a finite sum of products
$r_\ell c_\ell$ with $r_\ell\in R_i$ and $c_\ell\in C$.
Then $R$ satisfies (SC).

**Proof.** Choose one such $R_i$ containing $d,a$. The injection reflects
regularity of $d$ and nonvanishing of $a$. Its scalar criterion gives
$H_i\in R_i$ and a nonzero ideal $K_i\subseteq R_i$ with
$K_i\subseteq dR_i+H_iadR_i$. The right ideal $K_iR$ is nonzero.
For $k\in K_i$ and $r=\sum_\ell r_\ell c_\ell\in R$, centrality gives
$rk=\sum_\ell(r_\ell k)c_\ell\in K_iR$, so $K_iR$ is two-sided.
Finally $K_iR\subseteq dR+H_iadR$, proving (SC). If the target $R$
is prime right Goldie, Section 3 gives (TA). ∎
