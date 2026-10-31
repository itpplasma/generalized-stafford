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

### 2.1. Full tails and torsion kernels

**Full-tail closure.** If $D$ is a multiplicative right Ore set of full
elements of a nonzero unital ring $R$, then $ad$ is full for every full
$a\in R$ and $d\in D$. Regularity is not needed for this assertion.

**Proof.** Suppose $J=RadR$ is proper and put $B=R/J$. Bars denote
images in $B$. Every member of $\overline D$ is full and hence nonzero,
and $\overline D$ retains the multiplicative and right Ore properties.
Choose $1=\sum_i u_iav_i$. For each $i$, choose $t_i\in\overline D$
and $b_i\in B$ with $\overline{v_i}t_i=\overline d b_i$.
A common right multiple $t\in\overline D$ of the $t_i$ then satisfies
$\overline a\,\overline{v_i}t=0$ for every $i$, since
$\overline a\,\overline d=0$. The fullness witness gives $t=0$, a
contradiction. Thus $J=R$. ∎

Assume again that $S$ is regular, and suppose every $s\in S$ is full.
The class $\mathcal A$ of full elements satisfies $\mathcal A S\subseteq
\mathcal A$. Section 1 with $\mathcal F=\{R\}$ therefore makes the
following two laws equivalent. For every $d\in S$, full $a\in R$ and
$B\in R$, there are $H,P,Q\in R$ with

$$
                     1=dP+(B+Ha)dQ.                         \tag{4}
$$

Equivalently, for every finite $S$-torsion module $C$, every $x\in C$
and full $a\in R$, there is $h\in C$ with

$$
                         C=(x+ha)R.                         \tag{5}
$$

The full tail $a$ may be singular. Existence of the scalar certificates
remains an additional hypothesis.

**Lifting across a torsion kernel.** Assume (4). Let $M$ be a finite
right $R$-module, $K\subseteq M$ an $S$-torsion submodule, $x\in M$,
and $a\in R$ full. Suppose $M/K$ has a generator $\overline x+
\overline h a$ with a lift $c=x+ha$ satisfying $cw=0$ for some $w$
in a multiplicative right Ore set $W$ of full elements. Then $M$ has
a generator in $x+Ma$.

**Proof.** Choose finitely many $k_i\in K$ such that
$M=cR+K_0$, where $K_0=\sum_i k_iR$. The module $K_0$ is finite
$S$-torsion, and $aw$ is full by full-tail closure. Apply (5) to $K_0$
with offset zero and tail $aw$ to get $K_0=(uaw)R$ for some $u\in K_0$.
For $z=c+ua$, we have $zw=uaw$, so $K_0\subseteq zR$ and
$c=z-ua\in zR$. Thus $M=zR$ and $z=x+(h+u)a$. ∎

The kernel $K$ need not be finitely generated. No Noetherianity, finite
presentation, splitting, regularity of $W$, or inclusion $S\subseteq W$
is required. For the pair $M=cR+uR$ with $u$ $S$-torsion, (5) gives
$uR=(uHaw)R$; if $u=uHawr$, then $z=c+uHa$ satisfies $u=zwr$,
recovering $u$ and then $c$ from $z$.

### 2.2. The remaining gap for nested localizations

Let $T=RS^{-1}$, let $V$ be a full regular right Ore set in $T$, and
put $U=TV^{-1}$. Assume the preimage $W\subseteq R$ of the units of
$U$ is itself full regular right Ore. In particular $S\subseteq W$.
Suppose (4) holds for $(R,S)$ and for $(T,V)$.

For any finite $W$-torsion $M$, let $K=\tau_S(M)$ be its submodule
of $S$-torsion elements. Then $N=M/K$ is finite, $S$-torsionfree and
$W$-torsion, and embeds in $N_T=N\otimes_R T\cong M\otimes_R T$.
Indeed, if $(m+K)s=0$ for $s\in S$, then $ms$ is killed by some
$t\in S$, so $m(st)=0$ and $m\in K$. Exact Ore localization gives
the embedding and identification. Since $M\otimes_R U=0$, the module
$N_T$ is finite $V$-torsion. By (5) over $T$, for every $x\in N$ and
full $a\in R$ there is $h_T\in N_T$ such that

$$
                     N_T=(x\otimes1+h_Ta)T.                 \tag{6}
$$

The unresolved descent assertion asks whether every such $N,x,a$ admits
$h\in N$ with $N=(x+ha)R$. Here $N$ is finitely generated and need not
be finitely presented. Equation (6) does not supply this integral affine
generator. If the assertion is proved, the torsion-kernel
lemma lifts the generator to $M$, and the equivalence in Section 1
gives (4) for $(R,W)$. Conversely, (4) for $(R,W)$ directly gives
the integral assertion by (5). Thus transitivity remains precisely
the affine generator-descent problem for these $S$-torsionfree,
$W$-torsion integral lattices; no transitivity theorem is asserted here.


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

## 5. Morita invariance

**Theorem.** Morita equivalent prime right Goldie rings satisfy (TA)
simultaneously. Here Morita equivalence means equivalence of the categories
of unital right modules. No Noetherianity, field, or dimension assumption
is required.

We first prove scalar descent to a full corner over any nonzero unital
ring $R$. Let $e^2=e$ with $ReR=R$, and put $B=eRe$, whose identity
is $e$. Suppose $R$ satisfies (SC). For regular $d\in B$ and nonzero
$a\in B$, set $D=d+(1-e)$. Choose a finite expression
$1=\sum_\ell u_\ell e v_\ell$. If $Dr=0$, multiplication by $1-e$
on the left gives $r=er$ and then $dr=0$. Now

$$
 r=\sum_\ell(ru_\ell e)v_\ell,
$$

where $ru_\ell e\in B$ and $d(ru_\ell e)=0$. Regularity of $d$ in
$B$ gives $r=0$. If $rD=0$, similarly $r=re$ and $rd=0$; use
$r=\sum_\ell u_\ell(ev_\ell r)$ and $(ev_\ell r)d=0$ in $B$.
Thus $D$ is regular in $R$ on both sides.

Apply (SC) at $D,a$ to obtain $H\in R$ and a nonzero ideal
$I\subseteq DR+HaDR$. Since $eD=De=d$ and $aD=ad$,

$$
 eIe\subseteq dB+(eHe)adB.
$$

Indeed $eDre=d(ere)$ and $eHaDre=(eHe)ad(ere)$. The ideal $eIe$
of $B$ is nonzero: otherwise fullness would give
$I=(ReR)I(ReR)=R(eRIR e)R=0$. Hence $B$ satisfies (SC).

We next prove matrix ascent. Let $A$ be prime right Goldie with (TA),
let $s\geq1$ be an integer, and put $R=M_s(A)$. Write $Q$ for the
classical right quotient of $A$.
Write $I_s$ for the identity matrix and $E_{ij}$ for the matrix units.
The ring $R$ is prime, as follows by inserting a suitable single-entry
matrix between two nonzero matrices. Its classical right quotient is
$M_s(Q)$. To check this directly, common regular right denominators
write every matrix over $Q$ as $U(dI_s)^{-1}$, with $U\in R$ and
$d\in A$ regular. Moreover, every regular $b\in R$ is invertible in
$M_s(Q)$. Otherwise its action on the finite-length right $Q$-module
$Q^s$ has a nonzero kernel column. Clearing that column's right
denominator gives a nonzero column over $A$ killed by $b$, contradicting
regularity. Thus $R$ is a right order in the simple Artinian ring
$M_s(Q)$, and Goldie's characterization makes it right Goldie.

For a finitely generated Goldie-torsion right $R$-module $C$, put
$N=CE_{11}$ and identify $E_{11}RE_{11}$ with $A$. Matrix units give
the row-module identification

$$
 C\cong N^{1\times s},\qquad
 c\longmapsto(cE_{i1})_{i=1}^s,
 \qquad(n_i)_{i=1}^s\longmapsto\sum_i n_iE_{1i}.
$$

The action is row-by-matrix multiplication. A finite generating list
of $C$ generates $N$ through the right $A$-module $RE_{11}$, which
is free of rank $s$, so $N$ is finitely generated. If a row $c$ is
killed by a regular matrix $b$, clear the entries of $b^{-1}$ on the
right to obtain $v\in R$ and regular $d\in A$ with $bv=dI_s$.
Then $c(dI_s)=0$, so each coordinate is killed by $d$. In particular
$N$ is Goldie-torsion over $A$.

Fix $x=(x_1,\ldots,x_s)\in C$ and a nonzero matrix $a=(a_{ij})$.
Choose $a_{ij}\ne0$. Torsion absorption over $A$ gives $t\in N$ and
a nonzero ideal $J\subseteq A$ such that
$NJ\subseteq(x_j+ta_{ij})A$. Let $h$ have coordinate $i$ equal to
$t$ and all others zero, and put $y=x+ha$. Then $y_j=x_j+ta_{ij}$.
Right multiplication by single-entry matrices shows
$(y_jA)^{1\times s}\subseteq yR$. Therefore

$$
 C M_s(J)\subseteq(y_jA)^{1\times s}\subseteq yR.
$$

The nonzero ordinary ideal $M_s(J)$ annihilates $C/yR$. This proves
matrix ascent with every nonzero matrix tail, including singular ones.

Every Morita partner of $A$ is isomorphic to a full corner of $M_s(A)$
for some finite $s\geq1$. Matrix ascent, scalar corner descent, and
Section 3 therefore transfer (TA) to a partner already assumed prime
right Goldie. Symmetry proves the theorem.

A full corner of a prime right Goldie ring is itself prime right Goldie.
For primality, $b(eRe)c=bRc$ for $b,c\in eRe$. The Goldie assertion is
the corner theorem of [Poole–Stewart, Theorem 2.4](https://emis.muni.cz/journals/HOA/IJMMS/Volume18_2/710610.pdf),
DOI 10.1155/S0161171295000391. This additional ring-class fact applies
when the partner's Goldie hypothesis is not already given.

In particular, let $A$ be a right Ore domain satisfying the exact
fixed-anchor law $1=dU+HdV$ for every $0\ne d\in A$ and suitable
$H,U,V\in A$. A right Ore domain is prime right Goldie: its nonzero
right ideals meet, and its right annihilators are only $0$ and $A$.
Section 2, with $S=A\setminus\{0\}$, gives (TA) and makes every
nonzero $d$ full; hence $A$ is simple. Simplicity passes to matrices
and full corners, so every Morita partner $B$ is simple prime right
Goldie and satisfies (TA). Its nonzero
residual annihilators equal $B$, so for every finite Goldie-torsion
$B$-module $C$, every $x\in C$, and every $0\ne a\in B$, some $h\in C$
satisfies $C=(x+ha)B$, including when $a$ is singular.
