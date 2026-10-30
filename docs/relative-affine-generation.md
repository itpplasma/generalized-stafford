# Relative generation with prescribed affine constraints

An Ore localization admits prescribed affine generators with one additional
slot under either of two sets of assumptions. Unit approximation and
right torsion compression give a one-sided argument. Alternatively, left
torsion compression coordinates the prescribed slots, and right torsion
compression fills their remaining quotient. The second argument needs no
unit approximation. Both pack several corrections into each endomorphism
of a projective module when exact integral dual columns are available.

## 1. The abstract generation theorem

Let $R$ be a unital ring and $S$ a right Ore denominator set of regular
elements, where regular means that multiplication on either side is
injective. Identify $R$ with its image in the right localization
$T=RS^{-1}$. Modules are right modules unless stated otherwise.
For a right $R$-module $X$, write
$X_T=X\otimes_R T$; call $X$ **$S$-torsion** if $X_T=0$.
For a finitely generated module $N$ over a ring $B$, let $\mu_B(N)$ denote
its minimum number of generators, with $\mu_B(0)=0$.

Assume the following two properties.

- **Unit approximation (U).** For every $b\in T$ and $s\in S$, there is
  $a\in R$ such that $b+as$ is a unit of $T$.
- **Relative torsion compression (RTC).** For every finitely generated
  $S$-torsion $R$-module $C$, every $\beta\in C$ and every $s\in S$,
  there is $y\in C$ such that $C=(\beta+ys)R$.

**Theorem.** Let $M$ be a finitely generated $R$-module and put
$m=\mu_T(M_T)$. For any integer $q\ge m+1$, any offsets
$\beta_1,\ldots,\beta_q\in M$ and any right factors
$s_1,\ldots,s_q\in S$, there are $y_1,\ldots,y_q\in M$ such that

\[
M=\sum_{i=1}^q(\beta_i+y_i s_i)R.                         \tag{1}
\]

In particular $\mu_R(M)\le\mu_T(M_T)+1$. No Noetherian, field or
dimension hypothesis is imposed beyond (U) and (RTC). The additive set
$Ms_i$ need not be an $R$-submodule; formula (1) specifies actual elements
with the displayed multiplication order.

**Diagonal approximation lemma.** Assuming (U), for every integer
$n\ge1$, every matrix $B\in M_n(T)$ and every $s_1,\ldots,s_n\in S$,
there are $a_1,\ldots,a_n\in R$ such that

\[
B+\operatorname{diag}(a_1s_1,\ldots,a_ns_n)
\quad\text{is invertible over }T.                         \tag{2}
\]

**Proof.** Induct on $n$. The case $n=1$ is (U). For $n>1$, write
$B=\left(\begin{smallmatrix}b_{11}&b\\c&D\end{smallmatrix}\right)$,
where $b$ is a row, $c$ a column and $D$ an $(n-1)$-square matrix.
Choose $a_1\in R$ so that $\alpha=b_{11}+a_1s_1$ is a unit.
By induction, choose the remaining $a_i$ so that
$D-c\alpha^{-1}b+E$ is invertible, where
$E=\operatorname{diag}(a_2s_2,\ldots,a_ns_n)$. Then

\[
\begin{pmatrix}1&0\\-c\alpha^{-1}&I\end{pmatrix}
\begin{pmatrix}\alpha&b\\c&D+E\end{pmatrix}
\begin{pmatrix}1&-\alpha^{-1}b\\0&I\end{pmatrix}
=\begin{pmatrix}\alpha&0\\0&D-c\alpha^{-1}b+E\end{pmatrix}.
\]

The outer factors and the right-hand side are invertible, proving (2).
Every correction coefficient $a_i$ belongs to $R$, although the Schur
complement can have entries in $T$. ∎

**Proof of the theorem.** Choose actual elements $g_1,\ldots,g_m\in M$
whose images generate $M_T$. To do so, start with $m$ localized
generators and write each as $g_i u_i^{-1}$, with $g_i\in M$ and
$u_i\in S$. Each $u_i$ is a unit in $T$, so replacing the individual
generator by $g_i$ preserves its cyclic $T$-span.

Suppose first that $m>0$. The surjection $T^m\to M_T$ supplied by
these elements expresses the first $m$ offsets as

\[
(\beta_1,\ldots,\beta_m)_T=(g_1,\ldots,g_m)_T B,
\qquad B\in M_m(T).
\]

Choose $a_i\in R$ by (2), and set
$\gamma_i=\beta_i+g_i a_i s_i$ for $1\le i\le m$. Their images generate
$M_T$, because their generating matrix is obtained from that of the
$g_i$ by right multiplication by the invertible matrix in (2).
Consequently, for $L=\sum_{i=1}^m\gamma_i R$, the finitely generated
quotient $C=M/L$ satisfies $C_T=0$. Here localization is right exact;
no freeness or projectivity of $M_T$ is needed.

Apply (RTC) in $C$ to the image of $\beta_{m+1}$ and the factor
$s_{m+1}$. Lift its correction to $y_{m+1}\in M$. This gives

\[
M=L+(\beta_{m+1}+y_{m+1}s_{m+1})R.
\]

Taking $y_i=g_i a_i$ for $i\le m$ proves (1) with $m+1$ slots.
If $m=0$, use $L=0$ and apply (RTC) directly to $M$, giving the same
one-slot conclusion. For $q>m+1$, take $y_i=0$ in the extra slots;
the first $m+1$ elements already generate. ∎

### 1.1. A bilateral alternative without unit approximation

Suppose now that $S$ is also left Ore, so that
$T=RS^{-1}=S^{-1}R$. Retain (RTC), but replace (U) by the following
left-module property.

- **Left torsion compression (LTC).** For every finitely generated left
  $R$-module $C$ with $T\otimes_R C=0$ and every $s\in S$, there is
  $y\in C$ such that $C=R(sy)$.

There is no prescribed offset on the left. The expression $sy$ denotes
the left action on $C$; multiplication by $s$ need not be an $R$-linear
map.

**Theorem.** Under bilateral regular Ore, (RTC) and (LTC), conclusion
(1) holds for every finitely generated right module $M$, every
$q\ge\mu_T(M_T)+1$, and every prescribed list of offsets and right
factors. No Noetherian, field or dimension hypothesis enters this
abstract statement.

**Proof.** Put $m=\mu_T(M_T)$. For $m>0$, first take $q=m+1$ and let
$D=\operatorname{diag}(s_1,\ldots,s_q)$. The finitely generated left module

\[
C_{\mathrm{left}}=\bigoplus_{i=1}^m R/(Rs_i)
\]

becomes zero over $T$. By (LTC), it has a generator represented by
$(s_qu_1,\ldots,s_qu_m)$ for some $u_i\in R$. Consequently the rows
of $DU$ generate the free left row module $R^{1\times m}$, where

\[
U=\begin{pmatrix}I_m\\u_1\ \cdots\ u_m\end{pmatrix}.
\]

Indeed, those rows are the $m$ diagonal rows with entries $s_i$ and
the displayed representative of the left torsion generator. Expressing
each standard row as their left linear combination gives an actual
matrix $W\in M_{m,q}(R)$ with

\[
WDU=I_m.                                                   \tag{B1}
\]

Choose actual $g_1,\ldots,g_m\in M$ generating $M_T$, as in the
first proof, and write $G=(g_1,\ldots,g_m)$ and
$B=(\beta_1,\ldots,\beta_q)$. Rows of elements of the right module
$M$ can be multiplied on the right by matrices over $R$. Set

\[
Y_0=(G-BU)W,\qquad \Gamma_0=B+Y_0D.
\]

Equation (B1) gives the integral identity
$\Gamma_0U=BU+(G-BU)WDU=G$. Thus the entries of $\Gamma_0$ already
generate a submodule containing $L=\sum_i g_iR$, and $C=M/L$ is
finitely generated right $S$-torsion.

The row over $T$

\[
z=(-s_qu_1s_1^{-1},\ldots,-s_qu_ms_m^{-1},1)
\]

satisfies $zDU=0$. A common left denominator $c\in S$ makes
$Z=cz$ integral. Regularity embeds $R$ in $T$, so

\[
ZDU=0,\qquad Z_q=c                                      \tag{B2}
\]

are equalities in $R$. For any $y\in M$, put
$Y=Y_0+yZ$ and $\Gamma=B+YD$. Equations (B1)--(B2) give
$\Gamma U=G$, while

\[
\Gamma_q=(\Gamma_0)_q+ycs_q.
\]

Apply (RTC) to $C=M/L$, the offset given by $(\Gamma_0)_q$, and
the regular factor $cs_q\in S$. Lift its correction to $y\in M$.
Then $\Gamma_q$ generates $C$, and $\Gamma U=G$ retains $L$.
Hence the entries of $\Gamma$ generate $M$, each in its prescribed
form $\beta_i+Y_i s_i$. If $m=0$, apply (RTC) directly. If $q>m+1$,
use the first $m+1$ slots and set corrections in surplus slots to zero. ∎

Only a restricted part of (LTC) is used: every displayed finite direct
sum must have a generator in $s_qC_{\mathrm{left}}$. Left Ore is
used only to clear the finite row $z$. Thus the same proof works under
right Ore if that restricted left generator property and a common left
denominator for the chosen row are supplied separately.

For a concrete sufficient hypothesis, let $R$ be left and right
Noetherian with an infinite central field, and let $S$ be regular, full
and bilateral Ore. Suppose every nonzero $R/sR$ has finite integer
right Gabriel--Rentschler Krull dimension and every nonzero $R/(Rs)$
has finite integer left dimension. The
[full-source prescribed-coset theorem](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example)
applies to $R$ to give (RTC), and to $R^{\mathrm{op}}$ to give (LTC)
with zero offset. The left and right principal-quotient hypotheses are
separate. This gives (1) for such full-Ore localizations without a tensor
presentation, a polynomial direction, division-ring fibres or (U).

## 2. A polynomial direction supplies unit approximation

The [tensor-content localization theorem](tensor-content-generation.md)
provides a concrete class satisfying these hypotheses. Let $k$ be an
infinite field, $A$ a unital simple domain with centre $k$ containing an
element $\tau$ transcendental over $k$, and $C$ a nonzero commutative
Noetherian $k$-algebra. Suppose that $R=A\otimes_k C$ is right Noetherian
and every closed fibre $A\otimes_k(C/\mathfrak m)$ is a domain, for
$\mathfrak m$ a maximal ideal of $C$.

For $r\in R$, let $c(r)$ be the ideal of $C$ generated by its
coefficients in any $k$-basis of $A$. Content is independent of this
basis. The set $S=\{s\in R:c(s)=C\}$ consists of regular full elements
and is right Ore; full means $RsR=R$. Put $T=RS^{-1}$.

For $b\in T$ and $s\in S$, choose a right fraction $b=ru^{-1}$ with
$r\in R$ and $u\in S$. Then $su\in S$. Let $G$ be a finite-dimensional
$k$-subspace of $A$ containing the supports of $r$ and $su$. The left
$k[\tau]$-module $k[\tau]G$ is finitely generated and torsion-free:
$p(\tau)x=0$ with $p\ne0$ forces $x=0$, since $A$ is a domain and
$\tau$ is transcendental. It is therefore free over the principal ideal
domain $k[\tau]$.

Choose a finite free left basis $v_1,\ldots,v_h$. The elements
$\tau^jv_i$, with $j\ge0$, form a $k$-basis of $k[\tau]G$ and extend
to a basis of $A$. In these coordinates choose an integer $N\ge0$
larger than every degree appearing in $r$. The supports of $r$ and
$\tau^Nsu$ are disjoint, so

\[
c(r+\tau^Nsu)=c(r)+c(su)=C.
\]

If $r=0$, any sufficiently large $N$ has the same property. Thus
$v=r+\tau^Nsu\in S$, and

\[
b+\tau^Ns=vu^{-1}
\]

is a unit of $T$, with inverse $uv^{-1}$. This proves (U) with the
actual correction $a=\tau^N\in R$. Polynomial coordinates are on the
left throughout: no commutation of $\tau$ with $r$, $s$ or $u$ is used.
This step requires neither left Noetherianity nor a finite dimension for
$C$.

For (RTC), assume additionally that every nonzero principal quotient
$R/sR$, with $s\in S$, has finite integer right Gabriel--Rentschler
Krull dimension, the one-sided module dimension defined by deviation of
the submodule lattice. The prescribed-coset conclusion in
[bounded torsion compression, Section 5](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example),
equation (9), gives exactly (RTC) for this full source class. Ordinary
cyclicity without the prescribed offset and right factor would not
suffice.

For each maximal ideal $\mathfrak m$ of $C$, let $D_{\mathfrak m}$ be
the right quotient division ring of $A\otimes_k(C/\mathfrak m)$.
The [free matrix pivot and presentation reduction](tensor-content-generation.md#31-a-free-matrix-pivot-and-generator-equality)
give $T/\mathfrak mT=D_{\mathfrak m}$ and

\[
\mu_T(M_T)=
\max_{\mathfrak m\in\operatorname{MaxSpec}C}
\dim_{D_{\mathfrak m}}(M\otimes_R D_{\mathfrak m}).          \tag{3}
\]

The maximum exists and is finite because a finite generating tuple bounds
these nonnegative integers. Combining (1) and (3) gives prescribed affine
generators with one additional slot over arbitrary nonlocal, singular or
nonreduced coefficient rings satisfying the stated hypotheses. No finite
central-spectrum dimension is required separately from the selected
principal-quotient hypothesis. The proof does not remove that hypothesis.

## 3. Packing corrections on a projective module

Assume either (U) and (RTC) under regular right Ore, or (RTC) and (LTC)
under regular bilateral Ore. Let $P$ be a finitely generated projective
$R$-module, let $a,d\in\operatorname{End}_R(P)$,
and put $M=P/dP$. Products of endomorphisms denote composition, with the
right-hand factor applied first. Suppose there are an integer $t\ge1$,
elements $x_1,\ldots,x_t\in dP$, maps
$Z_i\in\operatorname{Hom}_R(P,R)$ and elements $c_i\in S$ satisfying

\[
Z_i(a(x_l))=c_i\delta_{il}\qquad(1\le i,l\le t),           \tag{4}
\]

where $\delta_{il}$ is the Kronecker delta. These are exact integral
column and dual data, rather than a condition on localized ranks alone.

**Corollary.** For any integer
$\ell\ge\lceil(\mu_T(M_T)+1)/t\rceil$ and any prescribed
$B_1,\ldots,B_\ell\in\operatorname{End}_R(P)$, there are
$H_1,\ldots,H_\ell,U_0,\ldots,U_\ell\in\operatorname{End}_R(P)$ with

\[
\operatorname{id}_P
=dU_0+\sum_{j=1}^{\ell}(B_j+H_j a)dU_j.                   \tag{5}
\]

**Proof.** Let $\pi:P\to M$ be the quotient map. Apply (1) to the
$\ell t$ offsets $\beta_{jl}=\pi(B_jx_l)$ with right factors $c_l$.
Choose corrections $y_{jl}\in M$, lift each to $P$, and let
$Y_{jl}:R\to P$ send $1$ to this lift. Set

\[
H_j=\sum_{i=1}^tY_{ji}Z_i.
\]

Equation (4) gives

\[
\pi((B_j+H_j a)x_l)=\beta_{jl}+y_{jl}c_l.
\]

These elements generate $M$. Since each $x_l$ lies in $dP$, the map
$P^{\ell+1}\to P$ with components $d$ and $(B_j+H_j a)d$ is
surjective. Projectivity of its target $P$ supplies a section. Its
components $U_0,\ldots,U_\ell$ give (5). ∎

No injectivity of $a$ or $d$, projectivity of $dP$, or freeness of $P_T$
is assumed. If $M=0$, the map $d:P\to P$ alone is surjective and has a
section; the displayed positive bound is valid and need not be minimal.
Producing the exact data (4) is a separate comparison problem; see
[global projective comparison](global-projective-comparison.md).
In particular the regular factors in (RTC) do not by themselves justify
singular right factors or primitive rank-deficient matrix directions.
The [semilocal matrix comparison theorem](semilocal-projective-comparison.md)
retains its own hypotheses for those directions.

## 4. Attribution and scope

Support separation by polynomial powers follows the Kronecker method.
In the commutative setting, [Ferrand, Theorem 3.1, pp.262--263](https://doi.org/10.1016/0022-4049(82)90043-3)
uses separated powers to obtain a primitive pairing and split a free
projective summand. [Estes--Guralnick, Corollary 2.7, p.142](https://doi.org/10.1016/0021-8693(82)90282-4)
already gives generator equality and extension of prescribed generators
over a commutative local-global base for algebras that are direct limits
of module-finite algebras over that base. Those hypotheses remain in
their Proposition 2.2 and Theorem 2.6, including for noncommuting
polynomial variables. Neither an arbitrary coefficient algebra $C$ nor
the tensor localization above is assumed to satisfy those hypotheses;
the unit and matrix arguments here establish their own applicability.
The [source comparison](../literature/SOURCES.md#primitive-matrix-pivots-and-global-weyl-generation-inspected-30-october-2026)
records these boundaries, including the distinction between central
localizations and the division fibres in (3).

The abstract arguments separate scalar approximation or left torsion
compression, right torsion compression and integral dual-column
construction. They do not assert
that arbitrary local generating maps glue, that ranks determine marked
projective complements, or that finite principal-quotient descent extends
to arbitrary ordinals. These are additional mathematical questions.

### Unit approximation is an additional hypothesis

Property (U) does not follow from (RTC). Let $k$ have characteristic
zero, let $R=A_1(k)$ have generators $x,\partial$ with
$\partial x-x\partial=1$, and take $S=\{x^n:n\ge0\}$. The Bernstein
filtration makes $R$ a Noetherian domain. Iterating the commutator with
$\partial$ sends $x^n$ to $n!$, so each denominator is full.
Leibniz's formula gives $rx^m\in x^nR$ when $m$ exceeds $n$ by at
least the $\partial$-order of $r$. This proves right Ore; the
anti-involution fixing $x$ and negating $\partial$ gives left Ore.
The right module $R/xR$ is $k[\partial]$, with right multiplication
by $x$ acting as differentiation, and is simple. Its copies
$x^iR/x^{i+1}R$ give $R/x^nR$ length $n$. Hence the established
full-Ore theorem supplies (RTC).

Nevertheless,

\[
T=R[x^{-1}]=k[x,x^{-1}][\partial;d/dx]
\]

has additive $\partial$-order on nonzero products, so every unit has
order zero. For every $a\in R$, the element $\partial+ax$ has positive
order: if $a$ has order one with leading coefficient $f_1(x)$, the
sum has coefficient $1+xf_1(x)\ne0$; higher orders survive, and
$a\in k[x]$ cannot cancel $\partial$. Thus (U) fails for
$b=\partial$ and $s=x$.

This obstructs the first proof's requirement that the first $m$
admissible slots generate after localization. It does not obstruct the
bilateral alternative: the same anti-involution gives length $n$ to
the left quotients $R/(Rx^n)$, so the opposite full-Ore theorem supplies
(LTC). Section 1.1 therefore proves the affine conclusion for this
localization despite failure of (U).
For $C=k$, the tensor construction uses the larger denominator set
$R\setminus\{0\}$ and is also unaffected. Under regular right Ore and
(RTC) alone, without (U) or the left generator and clearing properties
used in Section 1.1, the prescribed-slot conclusion remains open here.
The example does not refute that conclusion or prove (U) necessary.
