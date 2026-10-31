# Finite-data compression beyond global dimension bounds

31 October 2026. Complete written deductions from the compact scalar theorem,
with its evidence status unchanged. All ring maps are unital. Modules are
right modules unless specified. No historical-priority claim is made.

The affine identity descends through finite data. This removes global
Noetherianity and dimension hypotheses for a class of locally simple rings.
More substantially, it proves the arbitrary-anchor identity for the
repository's explicit simple Noetherian example with an intrinsically
infinite-dimensional anchor. That example was previously covered only at
coordinate anchors.

## 1. A local theorem and filtered colimits

Call a nonzero simple right Noetherian ring an eligible stage if it contains
an infinite central field and $R/dR$ has finite integer right
Gabriel--Rentschler dimension for every regular nonunit $d$. The
[direct-quotient theorem](direct-quotient-descent-2026-10-31.md) gives, in every
eligible stage,

$$
 1=dU+(B+Ha)dV                                           \tag{1}
$$

for every regular $d$, every nonzero $a$, and every $B$. The tail $a$ may
be singular. The case of an invertible $d$ is immediate.

**Local scalar theorem.** Suppose every finite subset of a nonzero ring
$R$ lies in a unital subring that is an eligible stage. Then $R$ is simple,
and (1) holds for every regular $d\in R$, nonzero $a\in R$, and $B\in R$.
There is no Noetherianity, Ore or dimension hypothesis on the whole ring.

**Proof.** Choose a stage containing $d,a,B$. Its embedding in $R$ implies
that $a$ is nonzero there and $d$ is regular there: a nonzero annihilator
in the stage would remain a nonzero annihilator in $R$. Apply the stage
theorem and retain its finite witnesses $H,U,V$. To prove simplicity, a
nonzero $x\in R$ belongs to a simple stage, in which
$1=\sum_j b_jxc_j$ for a finite list. The same equality holds in $R$. QED.

The assertion applies to every filtered colimit of eligible stages.
Every map between nonzero simple unital rings is injective, since its
kernel is a proper two-sided ideal. The canonical maps into their filtered
colimit are also injective: an element that becomes zero is already zero
at some later stage, whose transition map is injective. Every finite list
in the colimit has representatives in one common stage. Thus the
colimit is nonzero and has the local property just used. The central
fields of different stages need not be identified, and their images need
not be central in the whole colimit.

No preservation of stage-regular elements by the transition maps is
required for this scalar conclusion. The proof uses the opposite
implication: an element regular in the colimit is regular in the stage
containing it. Ore localization and rank assertions need their own
hypotheses, supplied below.

## 2. Module consequences with an Ore set

Suppose $R$ satisfies (1) and its regular elements form a right Ore set
$S$. Write $Q=RS^{-1}$. The following argument requires neither
Noetherianity nor a semisimple Artinian quotient ring.

**Torsion absorption.** If $x,y$ are $S$-torsion elements of a right
module and $t\ne0$, choose a common right annihilator $b\in S$.
Such a common annihilator exists by the right Ore property. Applying
(1) with anchor $b$, tail $t$ and offset zero gives
$1=bU+HtbV$. For $z=x+yHt$,

$$
 zbV=y,\qquad z(1-bVHt)=x.                               \tag{2}
$$

Indeed $xb=yb=0$, so $zbV=yHtbV=y$, and the second equality follows
by subtraction. Thus $xR+yR=zR$. Repetition proves that every finitely
generated $S$-torsion module is cyclic.

**Generation bound.** For every finitely generated $M$,

$$
 \mu_R(M)\ \leq\ \mu_Q(M\otimes_R Q)+1.                  \tag{3}
$$

Choose a minimal generating list in $M\otimes_R Q$, represent its members
by right fractions, and replace each by its numerator $m_i\in M$.
An invertible denominator does not change the generated $Q$-submodule.
For $N=\sum_i m_iR$, exact Ore localization gives
$(M/N)\otimes_R Q=0$. The quotient is finitely generated and $S$-torsion,
so (2) makes it cyclic. Lifting that generator proves (3).

If the stages in Section 1 are domains, their union is a domain and is
right Ore: any two nonzero elements belong to a common Noetherian domain
stage and have a nonzero common right multiple there. It remains nonzero
in the union. Therefore $Q$ is a division ring. For
$r=\dim_Q(M\otimes_R Q)$, (3) reads

$$
 r\leq\mu_R(M)\leq r+1.                                  \tag{4}
$$

Every finitely generated right ideal then has at most two generators.
Arbitrary right ideals need not be finitely generated in this setting.
For general matrix stages, Section 1 still includes singular nonzero
tails, but no normalized Goldie-rank formula is asserted without a
specified suitable quotient ring. The opposite-handed statements follow
when the stages satisfy the corresponding left hypotheses.

### 2.1 Further Ore localization in the domain case

Let $R$ be a right Ore domain satisfying (1), let $\Sigma$ be a right
Ore set of nonzero elements, and put $T=R\Sigma^{-1}$. Then $T$ also
satisfies (1). It is an Ore domain inside the quotient division ring
of $R$: every fraction in that division ring already has a numerator
in $R\subseteq T$ and a nonzero denominator in $R\subseteq T$.

Fix nonzero $d,a\in T$ and $B\in T$. In $M=T/dT$ put
$x=Bd+dT$, $y=1+dT$ and $t=ad\ne0$. Write
$t=cs^{-1}$ with $0\ne c\in R$ and $s\in\Sigma$.
Every element of $M$ is torsion over $T$, by its Ore property.
If a nonzero annihilator is written $rs'^{-1}$, multiplying its
annihilation equation on the right by $s'$ gives the nonzero
$R$-annihilator $r$. Thus $xs,y$ are $R$-torsion.

Apply (2) over $R$ with tail $c$ to obtain $H\in R$ such that
$z'=xs+yHc$ generates $xsR+yR$. That submodule generates $M$ over
$T$, since it contains $y$. Hence

$$
 z=z's^{-1}=x+yHcs^{-1}=x+yHt=(B+Ha)d+dT
$$

generates $M$ over $T$. This gives
$1=dU+(B+Ha)dV$ with $U,V\in T$, as required. The tail, offset
and repeated divisor retain their displayed order.

## 3. All anchors in the intrinsically infinite Nagata example

Use the notation of the
[integral coefficient note, Appendix](integral-coefficient-compression.md#appendix-an-intrinsic-anchor-of-nonfinite-ordinal-dimension):

$$
\begin{aligned}
 k&=\mathbb Q(\lambda_{m,j}:m\geq1,\ 1\leq j\leq m),\\
 P&=k[z_{m,j}:m\geq1,\ 1\leq j\leq m],\\
 \mathfrak p_m&=(z_{m,1},\ldots,z_{m,m}),\\
 E&=P\setminus\bigcup_m\mathfrak p_m,\qquad C=E^{-1}P,\\
 y_{m,j}&=1+z_{m,j},\qquad
 \delta(y_{m,j})=\lambda_{m,j}y_{m,j},\\
 S&=C[\theta;\delta],\qquad R=A_1(S).
\end{aligned}
$$

The parameters $\lambda_{m,j}$ are algebraically independent. The earlier
appendix proves that $C$ is Noetherian of nonfinite dimension and that
$S,R$ are simple bilateral Noetherian domains. It also identifies the
submodule lattice of $R/xR$ with the right-ideal lattice of $S$, giving

$$
 \operatorname{Kdim}_R(R/xR)=\operatorname{Kdim}_S S
 \ \geq\ \omega.                                         \tag{5}
$$

Since $R$ is simple, quotienting its Goldie-torsion category by local
ordinary unfaithfulness changes nothing. Thus the anchor in (5) really
has nonfinite intrinsic dimension. The following construction handles
every nonzero anchor of $S$ and $R$, not just $x$.

### 3.1 The finite coefficient stages

Each $y_{m,j}$ belongs to $E$ and is a unit of $C$: modulo its own block
ideal it is $1$, and modulo any other block ideal it remains the nonzero
polynomial $1+z_{m,j}$.

Let $F$ be a finite set of indices containing the distinguished index
$(1,1)$, and let $E_0$ be a finite subset of $E$ whose polynomials use
only indices in $F$. Define the actual subring

$$
 C_{F,E_0}
   =k[y_i^{\pm1}:i\in F][e^{-1}:e\in E_0]\ \subseteq C.    \tag{6}
$$

It is a finitely generated commutative $k$-domain of finite Krull
dimension. It is stable under $\delta$, because
$\delta(y_i^{\pm1})=\pm\lambda_i y_i^{\pm1}$ and
$\delta(e^{-1})=-e^{-2}\delta(e)$.

It is also $\delta$-simple. First consider
$L_F=k[y_i^{\pm1}:i\in F]$. Distinct Laurent monomials $y^\alpha$
have distinct eigenvalues
$\nu_\alpha=\sum_i\alpha_i\lambda_i$ under $\delta$, including negative
integer exponents. In a nonzero $\delta$-stable ideal, apply a polynomial
in $\delta$ that isolates one monomial of a chosen nonzero Laurent
polynomial. Its eigenvalue denominators are nonzero elements of the field
$k$. The isolated monomial is a unit, so the ideal is all of $L_F$.

If $J$ is a nonzero $\delta$-stable ideal of (6), clearing the finitely
many denominator factors gives a nonzero member of $J\cap L_F$.
That contraction is $\delta$-stable, so it contains $1$. This proves
$\delta$-simplicity after the additional localization.

### 3.2 The finite operator stages

Put

$$
 S_{F,E_0}=C_{F,E_0}[\theta;\delta],
 \qquad R_{F,E_0}=A_1(S_{F,E_0}).                         \tag{7}
$$

Their normal forms embed them in $S$ and $R$. The $\theta$-degree
filtration gives
$\operatorname{gr}S_{F,E_0}=C_{F,E_0}[u]$; the total
$\theta,x,p$ filtration gives
$\operatorname{gr}R_{F,E_0}=C_{F,E_0}[u,v,w]$.
These are the actual symbol rings, commutative Noetherian domains of
finite dimension. Thus both operator rings are bilateral Noetherian
domains.

For simplicity of $S_{F,E_0}$, choose in a nonzero two-sided ideal an
element of minimum $\theta$-degree $n$. If $n>0$, its commutator with
$y_{1,1}$ has degree $n-1$ and nonzero leading coefficient
$n a_n\delta(y_{1,1})$, contradicting minimality. The ideal therefore
meets $C_{F,E_0}$ nontrivially; the intersection is $\delta$-stable, hence
contains $1$. For $R_{F,E_0}$, commutators with $x$ and $p$ successively
extract a nonzero coefficient in $S_{F,E_0}$ from a nonzero ideal.
Its intersection with that simple coefficient ring then contains $1$.

The index pairs $(F,E_0)$ form a directed family. Every finite set in
$C$, $S$ or $R$ uses only finitely many variables and denominator
polynomials, so lies in one corresponding stage. Consequently

$$
 S=\bigcup_{F,E_0} S_{F,E_0},\qquad
 R=\bigcup_{F,E_0} R_{F,E_0}.                             \tag{8}
$$

All stages are eligible. Section 1 proves (1) for **all** nonzero
$d,a$ and every $B$ in $S$ or $R$, on both sides. Section 2 gives
cyclicity of every finitely generated Goldie-torsion module and (4).
Since these two global rings are Noetherian, every right ideal and every
left ideal has at most two generators.

This is a complete arbitrary-anchor result on a ring with the nonfinite
intrinsic anchor (5). It does not prove that an arbitrary simple
Noetherian ring is such a union.

## 4. Arbitrarily many Weyl pairs

Let $k$ have characteristic zero and let $I$ be any nonempty index set.
Define $A_I(k)$ by Weyl pairs $(x_i,p_i)$, with
$[p_i,x_j]=\delta_{ij}$ and all other coordinate commutators zero;
elements are finite sums of finite words. Its PBW basis gives

$$
 A_I(k)=\bigcup_{\substack{F\subseteq I\\F\text{ finite}}} A_F(k).
$$

Every nonempty finite stage is an eligible bilateral Noetherian domain.
Thus $A_I(k)$ is a simple bilateral Ore domain, satisfies (1), has
cyclic finitely generated torsion modules, and satisfies (4).
Every finitely generated one-sided ideal has at most two generators.

If $I$ is infinite, the ring is not right Noetherian. For distinct
indices $i_1,i_2,\ldots$, the right ideals
$x_{i_1}R+\cdots+x_{i_m}R$ form a strictly increasing chain:
PBW normal forms put every monomial in the $m$th ideal among those
divisible on the left by some $x_{i_j}$, whereas $x_{i_{m+1}}$ has
none of those factors. The analogous left-ideal argument gives failure
of left Noetherianity.

The two following finite-data consequences are useful:

* The left and right algebraic Bass stable ranges are exactly two.
  For the upper bound, a unimodular triple and its unit-ideal witness
  lie in one finite Weyl stage, where stable range two supplies the
  reduction. For the lower bound, fix one pair and use the right
  unimodular row $(x,px)$, since $x(-p)+(px)1=1$. For nonzero $h$,
  total PBW degree gives $\deg(x+pxh)=2+\deg h>0$; for $h=0$ it is
  one. No such element is right invertible, because degrees add in
  this filtered domain. Thus the row cannot be reduced at stable
  range one. The opposite ring has the same argument.
* Every finitely generated projective of rank at least two is free.
  Represent it by an idempotent matrix. Its finite entries lie in
  some $A_F(k)$ and give a projective there. The quotient division
  ring of that stage embeds in the quotient division ring of
  $A_I(k)$, so its rank is unchanged. The classical finite-Weyl
  projective theorem gives freeness at that stage and hence in the
  union. Likewise every finitely generated projective is stably
  free, by the finite-stage theorem, and its rank identifies
  $K_0(A_I(k))$ with $\mathbb Z$.

The finite-Weyl projective and stable-range statements retain their
classical attribution; see
[compact corollaries](compact-corollaries-2026-10-31.md) and
[the source ledger](../literature/SOURCES.md). This is their finite-data
transfer, not a new proof of those classical inputs.

## 5. Ultraproducts of the domain theorem

There is a second closure mechanism, which can include elements with
unbounded operator complexity. Let $(R_i)$ be nonzero bilateral Ore
domains satisfying (1) for all nonzero $d,a$ and arbitrary $B$, and let
$\mathcal V$ be an ultrafilter. Their ultraproduct $R$ is again a
bilateral Ore domain satisfying (1).

Here is a direct verification of the relevant instance of Łoś's theorem.
A product of two nonzero classes is nonzero because both representative
sequences are nonzero on sets in $\mathcal V$ and every $R_i$ is a
domain. For two nonzero classes, choose componentwise nonzero common
right multiples wherever both representatives are nonzero; their
witness sequences prove right Ore. Do the same on the left.
Given nonzero classes $d,a$ and any $B$, choose the witnesses $H_i,U_i,V_i$
to (1) on that same large set. Their classes satisfy (1). Values outside
the large set do not affect any of these assertions.

The ultraproduct is simple as well: with $a=1$, $B=0$, equation (1)
puts $1$ in $RdR$ for every nonzero $d$. The module conclusions of
Section 2 apply.

For example, take $R_n=A_n(k)$ and a nonprincipal ultrafilter on the
positive integers. This ultraproduct is not right Noetherian.
Define $x_j$ by the sequence of the $j$th coordinates for $n\ge j$
and zero otherwise. The ideals $(x_1,\ldots,x_m)R$ form a strictly
increasing chain. A claimed expression for $x_{m+1}$ in the $m$th
ideal would give such an expression in almost every $A_n(k)$,
contradicting its PBW normal form for $n\ge m+1$.

This example satisfies the full scalar identity and the torsion
conclusions despite global failure of Noetherianity. No claim is made
that arbitrary rings arise from either closure construction.

## 6. Why a pencil on the whole module does not finish ordinal descent

The finite-data theorem does not repair the general limit-attainment
step. In particular, finite-length strata cannot simply be replaced by
the whole Noetherian module in an activated-pencil argument.

Let $R=A_2(k)$ in characteristic zero and put
$M_0=R/x_1R$, $M_1=R/(x_1-1)R$. Write their unit classes as $q_0,q_1$.
The module $X=M_0\oplus M_1$ is cyclic:
$(q_0,q_1)x_1=(0,q_1)$, which also recovers $(q_0,0)$ by subtraction.
It is Noetherian and torsion. PBW normal forms also identify it with
$R/[x_1(x_1-1)R]$.

Take

$$
 v=(q_0,0),\qquad u=(q_0x_2,q_1),\qquad L=x_1.
$$

Then $vL=0$ and $uL=(0,q_1)$, so $v,uL$ jointly generate $X$.
Nevertheless $v+\lambda u$ generates $X$ for no $\lambda\in k$.
At $\lambda=0$ it misses $M_1$. At $\lambda\ne0$, its projection
to $M_0$ is $q_0(1+\lambda x_2)$, a nongenerator: writing
$M_0=k[p_1]\otimes_k A_1(k)$, its cyclic submodule is
$k[p_1]\otimes_k(1+\lambda x_2)A_1(k)$, which is proper because
$1+\lambda x_2$ is a nonunit of the second Weyl algebra.

This excludes that whole-module shortcut even over an infinite central
field and for a cyclic principal torsion quotient. It does not contradict
finite-stratum pencils or the scalar theorem. It also diagnoses the finite
length requirement in the direct-quotient proof: modulo uLR=(0,M_1), the
ordinary pencil q_0(1+lambda x_2) generates only for lambda=0, whereas the
direct-quotient inclusion requires lambda!=0. Mere Noetherianity therefore
cannot replace the finite-length stratum. The arbitrary ordinal
problem still requires either an independent controlled improvement or
attainment of the uniform residual bound; the local theorem above
bypasses it for the stated rings by producing a finite stage.
