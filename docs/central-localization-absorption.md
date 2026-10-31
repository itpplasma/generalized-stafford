# Torsion absorption under central localization

Torsion absorption is invariant under central localization of a nonzero
prime right Noetherian ring. Ascent requires only a prime right Goldie
ring. Consequently, the finite-integer principal-quotient criterion for
torsion absorption holds over rings with infinite centre, without an
infinite central field already embedded in the ring.

All rings are unital, all modules are unital right modules, and ideals
are two-sided unless specified otherwise. An element is *regular* if
multiplication on either side is injective. For a prime right Goldie
ring $A$, write $Q(A)$ for its classical right quotient ring. A module
$C$ is *Goldie-torsion* if $C\otimes_AQ(A)=0$. Torsion absorption,
abbreviated (TA), is the assertion that

$$
 \forall\text{ finitely generated Goldie-torsion }C\quad
 \forall x\in C\quad\forall\,0\ne a\in A\quad\exists h\in C:
 \quad\operatorname{Ann}_A\bigl(C/(x+ha)A\bigr)\ne0.
$$

Here $\operatorname{Ann}_A(V)=\{r\in A:Vr=0\}$ is the ordinary
two-sided annihilator. The tail $a$ may be singular, and $C=0$ is
included. The [scalar equivalence](scalar-compression.md#3-prime-torsion-absorption)
identifies (TA) with the scalar criterion (SC):

$$
 \forall\text{ regular }d\in A\quad\forall\,0\ne a\in A\quad
 \exists H\in A\quad\exists\text{ nonzero ideal }I\subseteq A:
 \quad I\subseteq dA+HadA.                                      \tag{SC}
$$

## 1. Central localization and scalar ascent

Let $R$ be a nonzero prime ring, let $Z$ be a multiplicative set of
nonzero central elements containing $1$, and put $B=R[Z^{-1}]$.
Every $z\in Z$ is regular: if $zr=0$, centrality gives
$(zR)(RrR)=0$, and primality forces $r=0$. The other multiplication
direction is identical. Thus $R$ embeds in $B$, every element of $B$
is $r/z$ with $r\in R$ and $z\in Z$, and a fraction is zero exactly
when its numerator is zero. Clearing a central denominator on either
side proves

$$
 r/z\text{ is regular in }B
 \quad\Longleftrightarrow\quad r\text{ is regular in }R.          \tag{1}
$$

For a right ideal $J\subseteq B$, let $I=J\cap R$. If $r/z\in J$,
then $r=(r/z)z\in I$, so $J=IB$. Nonzero $J$ has nonzero
contraction, and the contraction of a two-sided ideal is two-sided.
Conversely, extending an ideal of $R$ gives an ideal of $B$, since
the denominators are central. Nonzero ideals $J,K$ of $B$ have
nonzero contractions whose nonzero product lies in $JK$. Hence $B$
is prime. Ascending chains of right ideals contract to such chains in
$R$ and are recovered by extension; thus $B$ is right Noetherian
whenever $R$ is.

If $R$ is right Goldie, so is $B$. Indeed, independent nonzero right
ideals of $B$ contract to independent nonzero right ideals of $R$,
so finite right uniform dimension passes to $B$. For a subset
$X\subseteq B$, choose numerators $r_x\in R$ with $x=r_x/z_x$.
Writing $\operatorname{ann}^{r}$ for a subset's right annihilator,
the fraction zero criterion gives

$$
 \operatorname{ann}^{r}_B(X)\cap R
   =\operatorname{ann}^{r}_R(\{r_x:x\in X\}),\qquad
 \operatorname{ann}^{r}_B(X)
   =\operatorname{ann}^{r}_R(\{r_x:x\in X\})B.
$$

Therefore the ascending chain condition on right annihilators also
passes to $B$.

**Ascent theorem.** If $R$ is prime right Goldie and satisfies (TA),
then $B$ satisfies (TA).

**Proof.** Use (SC) over $R$. Fix regular $D=d/t\in B$ and
nonzero $A=a/s\in B$, with $d,a\in R$ and $s,t\in Z$.
By (1), $d$ is regular and $a\ne0$. Choose $H\in R$ and a nonzero
ideal $I\subseteq dR+HadR$. Its extension $IB$ is nonzero. With
$H'=Hst$, centrality gives

$$
 H'AD=Had,\qquad DB=dB,\qquad
 IB\subseteq dB+HadB=DB+H'ADB.
$$

This is (SC) over $B$, hence (TA). The noncentral factors remain
in the order $H,a,d$. ∎

## 2. Scalar descent and invariance

**Invariance theorem.** If $R$ is nonzero, prime and right
Noetherian, then $R$ satisfies (TA) if and only if $B$ does.

**Proof.** Both rings are prime right Goldie, so the scalar equivalence
applies. Ascent was proved above. For descent, suppose $B$ satisfies
(SC), and fix regular $d\in R$ and nonzero $a\in R$. They remain
regular and nonzero in $B$. Choose $H\in R$, $t\in Z$ and a
nonzero ideal

$$
 J\subseteq dB+(H/t)adB.
$$

Its contraction $I=J\cap R$ is a nonzero ideal. Right Noetherianity
gives finite right ideal generators $i_1,\ldots,i_m$ of $I$.
Choose $u_j,v_j\in B$ with

$$
 i_j=du_j+(H/t)ad v_j\qquad(1\le j\le m).
$$

Write the finitely many elements $u_j$ and $v_j/t$ as central
fractions. The product $c\in Z$ of all their denominators satisfies
$cu_j\in R$ and $cv_j/t\in R$ for every $j$. Centrality gives,
as an identity in $R$,

$$
 ci_j=d(cu_j)+Had(cv_j/t).
$$

It follows that

$$
 cI=\sum_{j=1}^m(ci_j)R\subseteq dR+HadR.
$$

The same $H$ works for every generator. Since $c$ is central, $cI$
is a two-sided ideal; since $c$ is regular and $I\ne0$, it is
nonzero. This proves (SC) over $R$ and hence (TA). ∎

The descent uses one common denominator for the contracted ideal's
finite right generating list. It requires no localization formula for
ordinary annihilators of modules. The scalar equivalence retains every
offset and every nonzero tail, including singular tails.

## 3. Finite-integer dimension under central localization

Write $\operatorname{Kdim}$ for right Gabriel–Rentschler module Krull
dimension, with $\operatorname{Kdim}(0)=-\infty$. For a right
$R$-module $M$, put $M_Z=M\otimes_RB$. For every integer $n\ge0$,

$$
 \operatorname{Kdim}_R M\le n
 \quad\Longrightarrow\quad
 \operatorname{Kdim}_B M_Z\le n.                                \tag{2}
$$

We use the recursive descending-chain definition recorded in
M. L. Reyes, [*Noncommutative Generalizations of Theorems of Cohen and
Kaplansky*](https://www.math.uci.edu/~mreyes/cohenkaplansky.pdf),
Section 3, p. 8: a module has dimension at most $n$ if every descending
chain of its submodules has successive factors of dimension below $n$
except at finitely many indices. At $n=0$ the eventual factors must
be zero, so a nonzero module has dimension zero exactly when it is
Artinian. Reyes assigns dimension $-1$ to zero; our convention has the
same effect at every finite nonnegative bound. The localization
inequality (2) follows directly from this definition.

Central localization is exact. Indeed, its module fractions satisfy
$m/z=0$ if and only if $mw=0$ for some $w\in Z$. This criterion
shows that an injective map remains injective. For any map $f:M\to N$,
if $f(m)/z=0$, choose $w\in Z$ with $f(mw)=0$; then
$m/z=(mw)/(zw)$ comes from $(\ker f)_Z$. Thus kernels are
preserved, and surjections are preserved by lifting numerators.

Given a descending chain $N_0\supseteq N_1\supseteq\cdots$ of
$B$-submodules of $M_Z$, put
$L_i=\{m\in M:m/1\in N_i\}$. The $L_i$ form a descending chain
of $R$-submodules. Their localized images equal $N_i$: if
$m/z\in N_i$, then $m/1=(m/z)z\in N_i$. Exactness therefore gives

$$
 N_i/N_{i+1}\cong(L_i/L_{i+1})_Z.                               \tag{3}
$$

For $n=0$, the contracted chain stabilizes because $M$ is Artinian;
its localized chain stabilizes too. Suppose $n>0$ and (2) holds at
$n-1$ for every module. If $\operatorname{Kdim}_R M\le n$, the
recursive definition gives
$\operatorname{Kdim}_R(L_i/L_{i+1})\le n-1$ except at finitely many
indices. Induction and (3) give the same bound over $B$ for
$N_i/N_{i+1}$. The recursive definition proves (2) at $n$.
Zero modules localize to zero, so they satisfy every required bound. ∎

This argument uses only central localization, without a Noetherianity
hypothesis on $M$. It proves the finite-integer bound needed here;
no arbitrary-ordinal producer is asserted.

## 4. The infinite-centre producer

**Corollary.** Let $R$ be a nonzero prime right Noetherian ring with
infinite centre. Suppose that every nonzero $R/dR$, for regular
$d\in R$, has finite integer right Gabriel–Rentschler dimension.
Then $R$ satisfies (TA).

**Proof.** The centre $C=Z(R)$ is a domain, since its nonzero
elements are regular. Localize at $Z=C\setminus\{0\}$. The ring
$B=R[Z^{-1}]$ is prime right Noetherian and contains the infinite
central field $K=\operatorname{Frac}(C)$.

Every regular $D\in B$ is $d/t$ with $d\in R$ regular by (1).
Since $t$ is a central unit, exactness gives

$$
 B/DB=B/dB\cong(R/dR)_Z.
$$

If $R/dR=0$, its localization is zero. Otherwise (2) shows that every
nonzero $B/DB$ has finite integer dimension. The
[singular-tail compression lemma over an infinite central field](prime-affine-generation.md#1-compression-with-a-singular-affine-tail)
therefore applies to $B$. Taking its offset to be zero gives (SC),
and hence (TA), over $B$. The invariance theorem descends (TA) to
$R$. ∎

No common bound on the dimensions of the principal quotients, and no
finite bound on $\operatorname{Kdim}_R R$, is required. In characteristic
zero the central copy of the integers makes the centre infinite.
In positive characteristic an infinite centre is sufficient but need
not be present. For prime factors of a mixed-characteristic ambient
ring, the infinite-centre hypothesis must be checked on each factor;
it does not follow from the ambient ring's characteristic. This
corollary supplies no finite-centre conclusion.
