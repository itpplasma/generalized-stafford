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
