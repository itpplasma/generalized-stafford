# Centroid scalars and the integral source boundary

Extended-centroid scalars act canonically on the relevant quotient sections.
Once a scalar correction is integral, multiplying the colon ideal by a
denominator ideal repairs its integral comparison without changing the quotient
object. What remains is choosing a good correction in the original affine
source class. Neither finite denominator preparation nor exact interpolation
on a simple section supplies that choice in general.

## 1. Section scalars and the fractional colon repair

Let $R$ be prime right Noetherian, $S$ its regular elements, $Q=RS^{-1}$
its classical simple Artinian quotient ring, and $K=Z(Q)$ its extended
centroid. Regular means multiplication on either side is injective.
Let $\mathcal T$ be the category of right modules whose elements are killed
on the right by members of $S$. Let $\mathcal U$ consist of those objects
whose every finitely generated submodule has nonzero ordinary two-sided
annihilator. Primality and Noetherianity make this a localizing subcategory:
extensions use the ordered product of the two annihilating ideals, and
submodules, quotients and coproducts preserve the condition.

Take any localizing $\mathcal L\subseteq\mathcal T$ containing $\mathcal U$,
with exact quotient $F:\mathcal T\to\mathcal C=\mathcal T/\mathcal L$ and
fully faithful right-adjoint section $G$. This allows joined lower-dimension
kernels, without assuming ordinary Krull-dimension invariance.
Every section $N=G(V)$ has a canonical right action of $RK\subseteq Q$,
and every $R$-linear map of sections respects it. This is the right-module
application of [Wisbauer, Theorem 1.11, p.1466](https://www.math.uni-duesseldorf.de/~wisbauer/Localization-CC.pdf),
applied to the opposite ring. No perfect or tensor localization is required.

Here is the action explicitly. Every nonzero two-sided ideal $I$ contains
a regular element by Goldie's theorem, so $R/I\in\mathcal U$.
Any map $I\to N$ extends uniquely to $R\to N$: its ordinary pushout
is an extension of $R/I$ by $N$, hence lies in $\mathcal T$ and splits
by the section adjunction. Uniqueness follows from
$\operatorname{Hom}_R(R/I,N)=0$. In particular $nI=0$ forces $n=0$.
For $\lambda\in K$, the ideal $D_\lambda=\{r\in R:\lambda r\in R\}$
is two-sided; writing $\lambda=us^{-1}$ puts $s\in D_\lambda$, so it is nonzero.
Define $n\lambda$ uniquely by
$(n\lambda)i=n(\lambda i)$ for $i\in D_\lambda$.
Testing on common denominator ideals proves addition, commutation with $R$,
and compatibility with maps; products use the ordered ideal $D_\mu D_\lambda$,
since $\mu(D_\mu D_\lambda)\subseteq D_\lambda$.
These identities give the extending $RK$-action.
Full faithfulness makes $K$ a central natural scalar field on $\mathcal C$.

For a right ideal $J$ containing a regular element and a nonzero two-sided
ideal $D$, the exact sequence

$$
 0\longrightarrow J/JD\longrightarrow R/JD\longrightarrow R/J\longrightarrow0
$$

has finitely generated kernel annihilated by $D$, hence killed by $F$.
The ideal $JD$ contains a product of regular elements from $J$ and $D$,
so all displayed modules are in $\mathcal T$. Thus canonically

$$
                         F(R/JD)\cong F(R/J).                 \tag{1}
$$

Fix regular $d\in R$ and $f,g\in R$, and form the actual right ideals

$$
 K_g=\{s\in R:gds\in dR\},\qquad J=dR+fdK_g.
$$

If $\lambda\in K$, $\lambda g\in R$, and $0\ne D\lhd R$ satisfies
$\lambda D\subseteq R$, then

$$
                  JD\subseteq I'=dR+(f+\lambda g)dR.          \tag{2}
$$

For $s\in K_g$, write $gds=dc$. For $y\in R$, $k\in D$, expand in $Q$:

$$
 (dy+fds)k=d(yk-\lambda ck)+(f+\lambda g)d(sk).
$$

Every coefficient is integral because $ck\in D$ and $\lambda D\subseteq R$.
This proves (2), preserving the right order. Under (1), the section germ
of an integral element $x$ transports to the germ of that same $x$.
Here the canonical germ of $1+J$ is its image in $GF(R/J)$; a germ is
epic when its cyclic submodule maps onto the quotient object under $F$.
Consequently, if the germ at $x=(f+\lambda g)d$ is epic in $F(R/J)$,
it is epic after replacing $J$ by $JD$. Inclusion (2) then gives
$F(R/I')=0$. This compares quotient objects, not ordinary Krull dimensions.

## 2. Finite denominator preparation and its limitation

For finitely many $\lambda_i\in K$, the nonzero ideal
$D=\bigcap_iD_{\lambda_i}$ has $\lambda_iD\subseteq R$ for every $i$.
Retain regular $d$, and suppose a recursive construction has
$B,H_1,a,t,r\in R$ and data

$$
 f=B+H_1a,\qquad a'=adtra\ne0,\qquad L=trad,\qquad fdL\in dR.
$$

If its recursive premise requires regular tails, assume also that $a'$ is regular.
Choose a **regular** $j\in D$. Conditional on availability of its recursive
call with zero offset, tail $ja'$ and all required carried tests, let the
output be $F_2=H_2'ja'$. Set $H_2=H_2'j\in D$ and $g=H_2a$.
Then, in exactly this order,

$$
 gdL=H_2adtrad=H_2a'd=F_2d,\qquad
 f+\lambda_i g=B+(H_1+\lambda_iH_2)a\in B+Ra.
$$

The regular choice makes $ja'\ne0$ and preserves a regular-tail requirement
if $a'$ was regular. No recursive theorem for an otherwise inadmissible tail
is supplied here. The preparation makes every selected scalar integral, but
the new colon target depends on the resulting $g$. Its exceptional scalar
set need not be controlled by the old quotient alone.

## 3. An exact Weyl colon with arbitrarily many bad scalars

Let $k$ be a field of characteristic zero and $R=A_1(k)$, with
$\partial x-x\partial=1$. Ordered monomials give associated graded ring
$k[x,\xi]$, where $\xi$ is the graded symbol of $\partial$, hence a
Noetherian domain. Minimal-degree commutators with
$x,\partial$ put a nonzero scalar in every nonzero ideal, proving simplicity.
The right module $S_0=R/xR$ is $k[p]$, where $x$ differentiates and
$\partial$ multiplies by $p$. Differentiation to a constant proves simplicity.
Put $E=x\partial$, so $p^jE=jp^j$.

Fix $m\geq2$, set $d=x^m$, and put $q=(1,p,\ldots,p^{m-1})\in S_0^m$.
For $0\leq j<m$ let

$$
 P_j(E)=\prod_{\substack{0\leq l<m\\l\ne j}}\frac{E-l}{j-l},\qquad
 F_j=P_j(E)x^j\partial^{j+m}/(j+m)!.
$$

Number coordinates $0,\ldots,m-1$, and let $e_j$ be the constant tuple
with one in coordinate $j$ and zero elsewhere. The operators
$P_j(E)x^j/j!$ send $q$ to $e_j$, so $qR=S_0^m$. The $x$-power filtration
of $R/x^mR$ has $m$ factors
isomorphic to $R/xR$, by cancellation. Since $qd=0$, equal lengths give
$R/dR\cong S_0^m$ via $1+dR\mapsto q$, and $\operatorname{ann}_R(q)=dR$.
Right multiplication first by $F_j$ and then by $d$ gives
$qF_jd=e_jp^j$: the factor $x^j$ contributes $j!$, and the final
$m$ derivatives cancel the factor $(j+m)!/j!$.

Choose distinct nonzero $\mu_1,\ldots,\mu_{m-1}\in k$ and set

$$
 f=\sum_{j=0}^{m-2}F_j,\qquad
 g=\sum_{j=0}^{m-2}\mu_{j+1}F_j+F_{m-1},\qquad
 L=\prod_{j=0}^{m-2}(E-j).
$$

The leading symbol $(x\xi)^{m-1}$ makes $L$ nonzero and regular.
Then $v=qfd=(1,p,\ldots,p^{m-2},0)$ and
$u=qgd=(\mu_1,\mu_2p,\ldots,\mu_{m-1}p^{m-2},p^{m-1})$ satisfy
$vL=0$, while $uL$ has only its nonzero last coordinate.
Thus $fdL\in dR$ and $vR+uLR=S_0^m$.
The tuple $u$ is an invertible constant diagonal transform of $q$, so
$K_g=\operatorname{ann}_R(u)=dR$. Also $vd=0$, giving $fd^2\in dR$.
The exact colon recipe therefore yields $J=dR+fdK_g=dR$.
Its quotient has length $m$, whereas

$$
 \operatorname{length}R/(dR+fdR)=1,\qquad
 \operatorname{length}R/(dR+gdLR)=m-1.
$$

These are actual finite-length Goldie-torsion modules. Ordinary unfaithfulness
vanishes because $R$ is simple. For $\lambda\in k$, coordinate extraction gives exactly

$$
 dR+(f+\lambda g)dR=R
 \iff\lambda\notin\{0,-\mu_1^{-1},\ldots,-\mu_{m-1}^{-1}\}.
$$

Thus there are $m$ bad scalars with old quotient length one. The anchor
$d=x^m$ and auxiliary quotient grow with $m$. This excludes an
old-quotient-length-only bound; it excludes neither a fixed-anchor bound
nor a bound for outputs constrained by an additional recursive selection rule.

## 4. A simple section need not permit exact integral interpolation

Let $k=\mathbb Q$, $R=A_1(k)[z]$ with central $z$, and
$P=k[z]\setminus\{0\}$. This is a prime Noetherian domain by its
polynomial associated graded ring. Every nonzero two-sided ideal meets $P$:
choose an element of minimum degree in $x,\partial$; its commutators with
both generators vanish, forcing it to be a nonzero polynomial in $z$.
Hence $\mathcal U$ is exactly elementwise $P$-torsion: finitely generated
modules use a common central annihilator, and the localizing classes agree.

Central localization gives $R_P=A_1(k(z))$ and identifies
$\mathcal T_R/\mathcal U$ with the Goldie-torsion category over $R_P$;
the section is restriction. Indeed localization is exact, its unit has
$P$-torsion kernel and cokernel, and maps of localized modules commute with
the inverses of $P$. Torsion restricts correctly by clearing one central
denominator from a nonzero annihilator.

Take $W=k(z)[t]$, with right $\partial$ multiplying by $t$, right $x$
differentiating, and $z$ multiplying coefficients. These actions satisfy
$(tw)'-tw'=w$, the right Weyl relation. Each polynomial is killed by
a power of $x$, so $W$ is Goldie-torsion. Differentiation and coefficient
inversion make it simple over $R_P$, hence the section of a simple object
in $\mathcal T_R/\mathcal U$. Its endomorphism field is $k(z)$: a map
commutes with $R_P$ and is determined by its value at $1$, a constant.
The natural centroid action of $1/z$ is precisely coefficient multiplication.

But for $q=1$, one has $qR=k[z,t]$, so $q/z\notin qR$.
The difference $1/z-qr$ is a nonzero section germ for every $r\in R$,
since no nonzero polynomial in $z$ kills it. Thus exact interpolation
of even one prescribed centroid value can fail. The section is not a
simple ordinary $R$-module; applying ordinary Jacobson density would omit
that hypothesis. This does not refute absorption: $\mathbb Q$ already
provides infinitely many integral scalar choices in this example.

The separate [exact completion-defect criterion](controlled-lifting-frontier.md#44-the-exact-length-defect-gives-a-conditional-descent-criterion)
explains why completion after adding a colon ideal need not give strict
descent. The remaining selection condition is an integral affine family
rich enough to avoid the exceptional set after its target is fixed, or a
bound fixed before denominator preparation. No unrestricted torsion
absorption or failure of a particular recursive output is established here.

## 5. Cyclicity after a field extension need not descend

Finite generation over a finite-centre prime Noetherian ring does not make
cyclicity descend from a field extension. The module below already has a
nonzero ordinary two-sided annihilator: it refutes neither torsion absorption nor descent
restricted to faithful residual modules. Write $\mu_S(N)$ for the least
number of generators of a right $S$-module $N$.

Let $k=\mathbb F_3$, $P=k[x^{\pm1},y^{\pm1}]$, and define

$$
 \sigma(x)=x^2y,\quad \sigma(y)=xy,\qquad
 R=P[t;\sigma][s;\tau],\quad \tau|_P=\sigma,\quad\tau(t)=t.
$$

The convention is $ta=\sigma(a)t$ and $sb=\tau(b)s$; in particular
$st=ts$. The exponent matrix $B=\begin{pmatrix}2&1\\1&1\end{pmatrix}$
has determinant one, so both twists are automorphisms. Leading terms and
the skew-polynomial Noetherian theorem make $R$ a right Noetherian domain,
hence prime. Its right Gabriel–Rentschler Krull dimension is at most four:
[Goodearl–Lenagan (1984), printed p.112](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf)
bounds each automorphic skew-polynomial extension by the coefficient-ring
dimension plus one, starting here with $\operatorname{Kdim}P=2$.
Thus every nonzero regular principal quotient has finite integer dimension.

To compute the centre, write an element uniquely as
$\sum_{i,j\ge0}p_{ij}t^is^j$, with $p_{ij}\in P$. Commutation with $x$
gives $p_{ij}(\sigma^{i+j}(x)-x)=0$. The eigenvalues of $B$ are
$(3\pm\sqrt5)/2$, so no nonzero power fixes a nonzero exponent vector.
Only $i=j=0$ remains. A central element in $P$ is $\sigma$-invariant;
its finite exponent support must be permuted by $B$, hence is contained
in zero. Therefore $Z(R)=k$. Exponents here are integers, not residues
modulo three.

Membership in $E=(x-1)R$ is coefficientwise divisibility by $x-1$, so
$E$ is proper. It is essential: any two nonzero right ideals in a right
Noetherian domain meet. Indeed, $aR\cap bR=0$ would
make $bR,abR,a^2bR,\ldots$ an infinite direct sum, a contradiction.
If a two-sided ideal $I\subseteq E$ contains $\sum p_{ij}t^is^j$, then
$t^nI\subseteq E$ forces $\sigma^{-n}(x-1)\mid p_{ij}$ for every $n\ge0$.
These binomials are irreducible in the Laurent unique-factorization domain
$P$, because their exponent vectors are primitive. They are pairwise
nonassociate: association would give $B^m(1,0)=\pm(1,0)$ for some $m\ne0$,
which the eigenvalues exclude. Thus all $p_{ij}=0$ and $I=0$.
So $R$ is not right bounded, hence not right fully bounded Noetherian
(right FBN). The same construction over any field extension remains a
prime right Noetherian domain of dimension at most four; in particular
this holds over $\mathbb F_9$ and $\overline{\mathbb F}_3$.

There is a surjection $\pi:R\to A=k[u,v]/(u^2+v^2-1)$ sending
$x,y$ to $1$ and $t,s$ to $u,v$: augmentation $P\to k$ is
$\sigma$-invariant. Put $M=(u-1,v)\subseteq A$, with action through $\pi$.
The nonzero regular element $x-1$ annihilates $M$, so
$M\otimes_R Q(R)=0$, where $Q(R)$ is the classical quotient division ring:
$m\otimes q=m(x-1)\otimes(x-1)^{-1}q=0$. Thus $M$ is Goldie-torsion.

Put $K=\mathbb F_9=k(i)$ with $i^2=-1$, and use subscripts $K$ for
extension of scalars from $k$ to $K$. For $z=u+iv$ one has

$$
 A_K=K[z,z^{-1}],\qquad
 u=\frac{z+z^{-1}}2,\quad v=\frac{z-z^{-1}}{2i},\qquad M_K=(z-1).
$$

The inverse formulas follow from $(u+iv)(u-iv)=1$. For the ideal equality,
$z-1=(u-1)+iv$, while $u-1=(z-1)^2/(2z)$ and
$v=(z-1)(z+1)/(2iz)$. Faithful field extension embeds $A$ in this Laurent
domain, so $A$ is a domain. If $M=gA$, then over $K$ necessarily
$g=cz^n(z-1)$ for $c\in K^\times$, $n\in\mathbb Z$. The nontrivial
Galois automorphism sends $c$ to $c^3$ and $z$ to $z^{-1}$, but fixes $g$.
Cancelling $z-1$ gives $z^{2n+1}=-c^2$, impossible in a Laurent polynomial
ring. Hence $M$ is not principal. Since $\pi$ is onto,
$\mu_R(M)=2$, whereas $\mu_{R_K}(M_K)=1$, also after further extension
to the algebraic closure.

This nonzero ideal is faithful over the domain $A$, so
$\operatorname{Ann}_R M=\ker\pi\ne0$. Its two-generator cost lies on the
proper commutative prime quotient $A$, despite $Z(R)=\mathbb F_3$.
Every quotient of $M$ is already annihilated by $\ker\pi$; torsion absorption
therefore asks for no further reduction here. Generation over that quotient
is a separate part of [stratified generation](stratified-generation.md#1-the-theorem).

[Lenstra, Section 5, printed pp.16–19](https://arxiv.org/pdf/1703.07273)
assumes finite-dimensional modules over the base field on p.16; descending
cyclicity is on p.17, and Noether–Deuring summand descent on pp.18–19.
For right modules apply the source to the opposite algebra. Here $A$ is
infinite-dimensional over $k$, as its extension is a Laurent polynomial ring,
and multiplication by a nonzero element of $M$ embeds $A$ in $M$.
Finite generation over $R$ does not supply that missing dimension hypothesis.
Likewise [central excision for a fixed lift](projection-lifting-descent.md#4-central-local-global-lifting-for-one-fixed-endomorphism)
solves a fixed linear equation; it does not descend the nonlinear choice of
a module generator under a field extension.
