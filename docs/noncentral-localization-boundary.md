# A boundary for full Ore localization in noncentral rings

No right Ore localization of the enveloping algebra of
$\mathfrak{sl}_2$ in characteristic zero, using only full denominators,
can satisfy Goodearl's generic regularity condition on its $J$-spectrum.
The obstruction survives every choice of such denominators: all finite
matrix factors survive, and an infinite separating family makes an
element regular at zero singular in every factor of that family. Thus full localization
cannot universally supply the generic regularity hypothesis in the
classical generator bound discussed below.

Throughout, rings have identity, modules used for localization are right
modules, and fractions have the order $rs^{-1}$. An element $s$ of a ring
$R$ is **full** if $RsR=R$, and **regular** if it is neither a left nor a
right zero divisor. A full right Ore localization means $T=RS^{-1}$ for
a right Ore denominator set $S$ of full regular elements.

## Generic regularity and the classical generation hypothesis

Write $\operatorname{Spec}(T)$ for the two-sided prime spectrum and
$J\text{-}\operatorname{Spec}(T)$ for the primes that are intersections
of right primitive ideals. A right primitive ideal is the annihilator of
a simple right module. For a right Noetherian ring, a subset
$X\subseteq\operatorname{Spec}(T)$ satisfies **generic regularity** if,
for every prime $Q$ and every $x$ regular modulo $Q$, there is an ideal
$I\supsetneq Q$ such that

$$
 P\in X,\quad Q\subseteq P,\quad I\nsubseteq P
 \quad\Longrightarrow\quad x+P\text{ is regular in }T/P.
$$

The prime $Q$ need not belong to $X$. Equivalently, regularity persists
on $X$ in a patch neighbourhood of $Q$; these neighbourhoods have a basis
$V(Q)\cap W(I)$, where $V(Q)=\{P:Q\subseteq P\}$ and
$W(I)=\{P:I\nsubseteq P\}$. This is
[Goodearl's definition, Section 2, p.89](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf#page=8).

Goodearl states Warfield's generator bounds for right Noetherian rings
with Artinian right primitive factors and generic regularity on
$J\text{-}\operatorname{Spec}(T)$
([Section 3(b), p.93](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf#page=12)).
The theorem below blocks this route even if the primitive-factor
condition could be achieved. It makes no assertion that arbitrary full
Ore localizations have Artinian primitive factors.

## Full denominators preserve every simple Artinian factor

**Lemma.** Let $R$ be a ring, $S$ a right denominator set of full
elements, and $T=RS^{-1}$. If $P$ is a two-sided ideal and
$B=R/P$ is simple Artinian, then each image of $S$ in $B$ is a unit.
The quotient map extends to a surjection $T\to B$, with kernel $PT$.
In particular, $PT$ is two-sided and $T/PT\cong B$.

**Proof.** Fullness implies $S\cap P=\varnothing$. Form the
$(B,T)$-bimodule $N=B\otimes_R T$ and the map
$\eta:B\to N$, $b\mapsto b\otimes1$. The zero criterion for right
Ore module localization says that $\eta(1)=0$ only if $1s=0$ in $B$
for some $s\in S$. That would put $s$ in $P$, so $\eta\ne0$.

The map $\eta$ is left $B$-linear and right $R$-linear. Surjectivity of
$R\to B$ therefore makes its kernel a two-sided ideal of $B$.
Simplicity of $B$ makes $\eta$ injective. If the image $\bar s$ of a
denominator were singular in $B$, simple Artinian linear algebra would
give $0\ne b\in B$ with $b\bar s=0$. Then
$\eta(b)s=\eta(b\bar s)=0$. As $s$ is a unit acting on the right
$T$-module $N$, this contradicts injectivity.

The localization universal property now gives $T\to B$. It is
surjective because $R\to B$ is. A fixed fraction $rs^{-1}$ maps to
zero exactly when $r\in P$, since $\bar s$ is invertible. Its kernel
is consequently the right ideal $PT$, which is therefore two-sided.
No ideal structure on $PT$ was assumed before establishing preservation
of units. $\square$

In particular, a factor $M_d(D)$, with $D$ a division ring, retains its
matrix size $d$ and all its right module generator counts after full
Ore localization. Such localization cannot discard or reduce these
finite matrix capacities.

## The enveloping-algebra obstruction

Let $k$ be a field of characteristic zero and put

$$
 R=U(\mathfrak{sl}_2(k)),\qquad
 [e,f]=h,\quad [h,e]=2e,\quad [h,f]=-2f,
$$

where $[a,b]=ab-ba$. The Poincaré–Birkhoff–Witt theorem (PBW) gives the
basis $f^ah^be^c$, for nonnegative integers $a,b,c$, and the associated
graded ring $k[f,h,e]$; see
[Etingof, Section 11.1, Theorems 11.1–11.2, pp.59–60](https://math.mit.edu/~etingof/lnlg.pdf#page=60).
The graded domain property gives that $R$ is a domain. Lifting generators
of graded right ideals gives right Noetherianity from the Noetherian
polynomial ring.

**Theorem.** For every full right Ore denominator set $S\subset R$,
the ring $T=RS^{-1}$ is a right Noetherian domain and
$J\text{-}\operatorname{Spec}(T)$ fails generic regularity.

**Proof.** For each integer $n\ge0$, let $V_n$ have basis
$v_0,\ldots,v_n$ and define

$$
 f v_j=v_{j+1},\qquad
 e v_j=j(n-j+1)v_{j-1},\qquad
 h v_j=(n-2j)v_j,
$$

with out-of-range vectors zero. The displayed operators satisfy the
three Lie relations and define a representation
$\pi_n:R\to\operatorname{End}_k(V_n)$. The eigenvalues of $h$ are
distinct. Lagrange polynomials in $h$ therefore give every diagonal
matrix unit, while $e$ and $f$ give the adjacent off-diagonal units,
with nonzero coefficients. Products yield all matrix units, so
$\pi_n$ is onto $M_{n+1}(k)$. Set $P_n=\ker\pi_n$.

We first prove the separating identity

$$
 \bigcap_{m\ge1}P_{2m}=0. \tag{1}
$$

These modules have **even highest weight** $2m$ and **odd dimension**
$2m+1$. Write a nonzero element in its unique PBW expansion
$r=\sum_{a,b,c}\alpha_{abc}f^ah^be^c$. Choose an integer shift
$\ell=a-c$ occurring with a nonzero coefficient, and define

$$
 F_\ell(N,J)=
 \sum_{a-c=\ell}\alpha_{abc}
 (J)_c\,(N-J+1)^{\overline c}\,(N-2J+2c)^b.
 \tag{2}
$$

Here $N,J$ are independent indeterminates,
$(J)_c=J(J-1)\cdots(J-c+1)$ is the falling factorial, and
$X^{\overline c}=X(X+1)\cdots(X+c-1)$ is the rising factorial;
both empty products are one. Applying the rightmost operator $e^c$
first shows that (2), at $N=n,J=j$, is the coefficient of
$v_{j+\ell}$ in $rv_j$ whenever the indices avoid the endpoints.

The polynomial $F_\ell$ is nonzero. Indeed, set
$p=N-2J$ and $q=J(N-J)$. The terms of greatest total degree in (2)
are the corresponding nonzero linear combination of $q^cp^b$,
with degree $2c+b$. The polynomials $p,q$ are algebraically independent:
after substituting $N=p+2J$, we have $q=J(p+J)$, so a polynomial
of degree $d$ in $q$ over $k[p]$ has a nonzero coefficient at
$J^{2d}$. At fixed $\ell$, distinct PBW terms have distinct pairs
$(b,c)$, since $a=\ell+c$. The greatest-degree combination therefore
cannot vanish.

Let $A$ and $C$ be the largest exponents $a$ and $c$ in the support
of $r$. If $r$ annihilated every $V_{2m}$, then for every sufficiently
large even $n$ and every integer $C\le j\le n-A$, all the indices
in (2) would be in range. Distinct shifts yield distinct basis
vectors, hence $F_\ell(n,j)=0$. Once this interval contains more
than $\deg_J F_\ell$ points, $F_\ell(n,J)$ is identically zero.
Each coefficient, viewed as a polynomial in $N$, then vanishes at
infinitely many even integers and is zero. Characteristic zero
ensures these evaluation points are distinct. This contradicts
$F_\ell\ne0$ and proves (1).

The lemma extends each $\pi_n$ to a surjection
$T\to M_{n+1}(k)$ with kernel $P_nT$. These kernels are maximal
two-sided ideals and right primitive ideals. For an element of $T$,
choose one fraction $rs^{-1}$. Since the image of $s$ is invertible,

$$
 rs^{-1}\in P_{2m}T\quad\Longleftrightarrow\quad r\in P_{2m}.
$$

Using this same numerator for every $m$, (1) gives

$$
 \bigcap_{m\ge1}P_{2m}T=0. \tag{3}
$$

The regular Ore localization $T$ is a domain. It is right Noetherian:
every right ideal $L\subseteq T$ equals $(L\cap R)T$, since
$rs^{-1}\in L$ implies $r=(rs^{-1})s\in L\cap R$.
Thus zero is prime and, by (3), is an intersection of right primitive
ideals, so $0\in J\text{-}\operatorname{Spec}(T)$.

The nonzero element $h$ is regular modulo zero. But in $V_{2m}$ it
annihilates $v_m$, so its image is singular modulo every $P_{2m}T$.
Generic regularity at $Q=0$, with $x=h$ and
$X=J\text{-}\operatorname{Spec}(T)$, would supply a nonzero ideal
$I$ contained in every one of these bad primes. Equation (3) makes
this impossible. $\square$

## The denominator set itself already has a boundary

Even the set of all full regular elements of $R$ need not be
multiplicative. For $c\in k\setminus\{0\}$, put $s_c=h-c$.
The identity

$$
 1=\frac{[[s_c,e],f]-2s_c}{2c}
$$

shows that $s_c$ is full, and the domain property makes it regular.
But $\pi_1(h)=\operatorname{diag}(1,-1)$, so
$\pi_1(s_1s_{-1})=0$. Thus the nonzero regular element
$s_1s_{-1}=h^2-1$ lies in the proper ideal $P_1$ and is not full.
Moreover, $\pi_1(s_1)=\operatorname{diag}(0,-2)$ is singular, so
the capacity lemma shows that $s_1$ cannot belong to any full right
Ore denominator set. Individual fullness is insufficient for
membership in such a set.

## Normalized rank diagnoses the remaining distinction

Let $A=T/hT$. For a prime $P$, let $Q_P$ be the right Goldie
quotient ring of $T/P$, and define its normalized rank by

$$
 r_P(A)=
 \frac{\operatorname{length}_{Q_P}(A\otimes_T Q_P)}
      {\operatorname{length}_{Q_P}(Q_P)}.
$$

At zero, $Q_0$ is a division ring and $h$ is invertible in it,
so $r_0(A)=0$. At $P_{2m}T$, the quotient is
$B=M_{2m+1}(k)$ and the image of $h$ has matrix rank $2m$.
Consequently $B/hB$ has right composition length one, while
$B$ has length $2m+1$, giving

$$
 r_{P_{2m}T}(A)=\frac{1}{2m+1}>0.
$$

Every patch neighbourhood of zero meets this family by (3), so
this rank function is not locally constant at zero on the
$J$-spectrum. Its positive values along the family tend to zero;
[Goodearl's Theorem 1.4, p.88](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf#page=7)
still gives patch continuity. The obstruction is therefore compatible
with rank continuity.

The [strict-count conjecture C1](two-sided-dimension-frontier.md#1-fixing-the-local-count)
concerns a global generator bound using normalized local ranks and
two-sided prime-chain dimension. The theorem above neither refutes C1
nor the [relative compression theorem](relative-full-ore-2026-10-30.md).
It rules out universally obtaining Goodearl's generic regularity by
full Ore localization. A different argument must control the retained
matrix capacities and the non-Artinian strata together; no sufficient
gluing theorem is asserted here.
