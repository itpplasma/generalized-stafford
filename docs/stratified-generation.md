# Generation on a primitive-detecting prime spectrum

Generator number is bounded by normalized Goldie rank plus remaining
prime-chain height on any patch-closed prime spectrum detecting the
simple quotients of the given module. The local count is a ceiling at
fully bounded factors and at factors whose finite module Krull dimension
equals that height; elsewhere it is the least integer strictly greater than rank.
Right Noetherianity and local torsion absorption at selected factors
that are not right fully bounded Noetherian (FBN) suffice; no global
field or finite-height hypothesis is needed.
The bound is informative when its support cost is finite.

## 1. The theorem

All rings are unital, all modules are unital right modules, and all ideals
are two-sided unless a side is specified. Let $R$ be right Noetherian
and fix a finitely generated right $R$-module $M$. Put
$Y=\operatorname{Spec}_2(R)$, the set of proper two-sided prime ideals.
For an ideal $I$, write $V(I)=\{P\in Y:I\subseteq P\}$ and
$W(I)=Y\setminus V(I)$. Give $Y$ its patch topology, in which
Zariski-closed sets and compact Zariski-open sets are closed and open.
Let $\Pi(M)$ be the annihilators of simple quotient modules of $M$,
and let $X\subseteq Y$ be patch-closed with $\Pi(M)\subseteq X$.
A **right primitive ideal** is the annihilator of a simple right
$R$-module; containing all such ideals is sufficient but unnecessary.

For $P\in X$, let $d_X(P)\in\mathbb Z_{\geq0}\cup\{\infty\}$ be the
supremum of the numbers of strict inclusions in finite chains in $X$
starting at $P$. A finite value is a greatest chain length. Whenever
$d_X(P)<\infty$,

$$
 P\subsetneq Q,\quad P,Q\in X
       \quad\Longrightarrow\quad d_X(Q)\leq d_X(P)-1.               \tag{1}
$$

A right ideal is **essential** if it meets every nonzero right ideal
nontrivially. A prime ring is **right bounded** if every essential right
ideal contains a nonzero two-sided ideal. A right Noetherian ring is
**right fully bounded Noetherian**, abbreviated **right FBN**, if each
of its prime factors is right bounded.

Write $A_P=R/P$. Regular means that multiplication on either side is
injective. Write $\operatorname{Kdim}$ for right Gabriel–Rentschler module
dimension, defined by deviation of the submodule lattice, and set
$\operatorname{Kdim}(0)=-\infty$.
It is distinct from prime-chain dimension. No finite dimension of $R$
or of every selected prime factor is assumed.

For a finitely generated right $R$-module $M$ and $P\in Y$, put
$N_P(M)=M/MP$. Write its factor ring's classical Goldie quotient as
$Q_P=Q(A_P)\cong M_{s_P}(D_P)$, where $D_P$ is a division ring and
$s_P$ a positive integer, and define normalized Goldie rank by

$$
 \rho_P(M)=
 \frac{\operatorname{length}_{Q_P}
       (N_P(M)\otimes_{A_P}Q_P)}{s_P}.                              \tag{2}
$$

Length means composition length; the right regular $Q_P$-module has
length $s_P$. For $P\in X$, define the count

$$
 h_P(M)=
 \begin{cases}
  \lceil\rho_P(M)\rceil,
       &\text{if }A_P\text{ is right FBN, or if }
          \operatorname{Kdim}A_P=d_X(P)
          \text{ is a finite integer},\\
  \lfloor\rho_P(M)\rfloor+1,&\text{otherwise}.
 \end{cases}                                                       \tag{3}
$$

The finite-dimension test in (3) is a condition, not an assumption that
every $A_P$ has finite integer dimension. Define the
**faithful-fibre spectrum** and its cost by

$$
 \Sigma(M)=\{P\in Y:
                  \operatorname{Ann}_{A_P}N_P(M)=0\},\qquad
 b_X(M)=\sup_{P\in X\cap\Sigma(M)}
                         [h_P(M)+d_X(P)],                          \tag{4}
$$

with empty supremum zero and $n+\infty=\infty$ for nonnegative integers
$n$. Thus $b_X(M)\in\mathbb Z_{\geq0}\cup\{\infty\}$. Here
$\operatorname{Ann}_A N=\{a\in A:Na=0\}$ is the ordinary two-sided
annihilator. The zero module over a nonzero ring is unfaithful.
A nonzero rank-zero fibre may be faithful and belongs to $\Sigma(M)$.
This differs from the simple-quotient support $\Pi(M)$.

A prime right Noetherian ring $A$ has **torsion absorption (TA)** if,
for every finitely generated right $A$-module $C$ with
$C\otimes_AQ(A)=0$, every offset $x\in C$ and every $0\ne e\in A$,
there is $h\in C$ such that
$\operatorname{Ann}_A(C/(x+he)A)\ne0$. The tail $e$ may be singular;
the annihilator is the ordinary two-sided annihilator, not a localized
annihilator. Assume (TA) for each $A_P$ with $P\in X$ that is not
right FBN. A sufficient field-and-dimension producer is given in Section 7.
Equivalently, [the scalar criterion](scalar-compression.md#3-prime-torsion-absorption)
requires, for every regular $d\in A_P$ and every $0\ne a\in A_P$,
some $H\in A_P$ such that $dA_P+HadA_P$ contains a nonzero ideal.
The quantifier on $a$ includes singular elements.

**Theorem.** With these hypotheses, the least number $\mu_R(M)$ of
generators of the fixed module $M$ satisfies

$$
                             \mu_R(M)\leq b_X(M).                   \tag{5}
$$

If $b_X(M)=\infty$, (5) is immediate from finite generation. If
$M\ne0$ and $b_X(M)<\infty$, the supremum in (4) is a positive
attained maximum. An equality-branch faithful fibre can have count
zero, but its total cost is positive. The zero ring, if considered
separately, has only its zero unital module and requires zero generators.

The theorem consumes (TA) only for local compression, and uses module
dimension only at the finite equality factors in (3). The field and
principal-quotient conditions giving a concrete producer of (TA), and
the all-prime and right Jacobson specializations, follow below.

## 2. The local affine operations are right-sided

Let $A$ be prime right Noetherian and write $Q=Q(A)\cong M_s(D)$.
For a finitely generated $A$-module $N$ put
$V=N\otimes_AQ$ and $\rho_A(N)=\operatorname{length}_Q(V)/s$.
A module with $V=0$ is called **Goldie-torsion**.
No injectivity of $N\to V$ is assumed.

Every nonzero ideal $J$ of $A$ contains a regular element. Indeed,
for a nonzero right ideal $B$, the equality $BJ=0$ would imply
$(AB)J=0$, contradicting primality of the nonzero ideals $AB$ and
$J$. Since $BJ\subseteq B\cap J$, the ideal $J$ is essential as a
right ideal. Goldie's essential-right-ideal criterion supplies a regular
element $j\in J$. In particular, $JQ=Q$.

The sole compression input is (TA): every finitely generated
Goldie-torsion module $C$, every $a\in C$, and every $0\ne e\in A$
admit $h\in C$ such that

$$
                 \operatorname{Ann}_A(C/(a+he)A)\ne0.               \tag{6}
$$

We derive its positive-rank affine consequence using only right
denominators. The concrete singular-tail theorem supplying (6) under
additional hypotheses is stated separately in Section 7.

Suppose $0<t=\operatorname{length}_Q V<s$, fix $a\in N$ and a
nonzero ideal $J$, and choose $j\in J$ regular. Choose orthogonal
primitive idempotents $E_1,\ldots,E_s$ of $Q$ summing to one.
Any finite list of right fractions has a common regular right
denominator: right Ore gives a common right multiple
$bu=dv$ in the regular set for two regular denominators $b,d$,
with $u\in A$ and $v$ regular; induction clears a finite list.
Choose a regular $c$ with $E_ic\in A$ for every $i$ and set
$f_i=jE_ic\in J$. For each $\ell$, clear a right denominator of
$c^{-1}E_\ell$ to obtain a regular $t_\ell$ and elements

$$
 r_\ell=c^{-1}E_\ell t_\ell\in A,\qquad
 e_\ell=f_\ell r_\ell=jE_\ell t_\ell\in A.
$$

Their exact products and right spans satisfy

$$
 f_i r_\ell=
 \begin{cases}e_\ell,&i=\ell,\\0,&i\ne\ell,\end{cases}
 \qquad
 r_\ell Q=c^{-1}E_\ell Q,\quad e_\ell Q=jE_\ell Q.                   \tag{7}
$$

Both spans are nonzero simple right $Q$-modules, since left
multiplication by a unit of $Q$ is right linear. Neither membership
$r_\ell\in E_\ell Q$ nor regularity of $r_\ell,e_\ell$ is required.

Choose $m_1,\ldots,m_t\in N$ successively so that the elements
$g_\ell=(a+m_\ell f_\ell)r_\ell=ar_\ell+m_\ell e_\ell$
have independent simple spans in $V$. If every possible value of
$g_\ell$ lay in the proper span $U$ of the preceding choices, taking
$m_\ell=0$ and subtracting would give $Ne_\ell\subseteq U$.
As $NA=N$ and $U$ is a $Q$-submodule, this implies
$N(Ae_\ell A)\subseteq U$. The nonzero ideal $Ae_\ell A$ contains
a regular element, so its image generates $V$ after localization,
a contradiction. Some value escapes $U$. Its span is simple because
it is a nonzero image of $r_\ell Q$, and $t$ choices fill $V$.

Put $p=a+\sum_{\ell=1}^t m_\ell f_\ell$ and
$L=\sum_{\ell=1}^t pr_\ell A$. Equation (7) gives
$pr_\ell=g_\ell$ for $\ell\leq t$, so $N/L$ is Goldie-torsion.
There is an unused index $t+1$. Apply (6) in $N/L$ to
$pr_{t+1}+L$ with tail $e_{t+1}$, and lift the correction to $h\in N$.
The module
$N/[L+(pr_{t+1}+he_{t+1})A]$ is unfaithful. Set $y=p+hf_{t+1}$.
Then $y\in a+NJ$, and (7) gives
$yr_\ell=pr_\ell$ for $\ell\leq t$ and
$yr_{t+1}=pr_{t+1}+he_{t+1}$. Thus $yA$ contains the denominator
submodule of that unfaithful quotient. Its quotient $N/yA$ is
unfaithful as well. When $t=0$, apply (6) directly with a regular
$e\in J$. We have proved the local affine statement

$$
 \rho_A(N)<1
 \quad\Longrightarrow\quad
 \text{every }a+NJ\text{ contains }y
       \text{ with }\operatorname{Ann}_A(N/yA)\ne0.                 \tag{8}
$$

This is the single-element case of
[prime affine generation](prime-affine-generation.md#3-one-affine-element-at-normalized-rank-below-one).
The argument shows explicitly why left Noetherianity is unnecessary.

We also need selection of maximal localized cyclic length:
in every coset $a+NJ$ one can choose $y$ with the following length
for the cyclic span $yQ$ of its image in $V$:

$$
 \operatorname{length}_Q(yQ)=
                    \min\{s,\operatorname{length}_Q V\}.           \tag{9}
$$

In fact (9) holds in every additive coset $a+(NJ)\sigma$ for a
prescribed regular $\sigma\in A$, without (TA), a field, or a dimension
hypothesis. Write $\bar n$ for the image of $n\in N$ in $V$.
Every nonzero $A$-submodule $T$ of a $Q$-module is faithful: a nonzero
ideal annihilating it would contain a regular element, which acts
invertibly on the ambient module.

We first construct a rank-one separator. Given $0\ne v$ in a
$Q$-module and $0\ne q\in Q$, there is $c\in A$ such that $cQ$ is
simple and $vcq\ne0$. Right-clear a primitive idempotent to obtain
$c_0=E_1t\in A$ with $t$ regular. The module $T=vAc_0A$ is nonzero,
since otherwise the nonzero ideal $Ac_0A$ would kill $vA$. It is
faithful. If $vac_0bq=0$ for all $a,b\in A$, right-clearing $q$ to
$0\ne qd\in A$ would give a nonzero annihilator of $T$. Hence some
$c=ac_0b$ works. The module $(ac_0)Q$ is a nonzero simple image of
$c_0Q$, and $cQ$ is its nonzero submodule, so $cQ$ is simple.

Start with any actual $y\in a+(NJ)\sigma$. Put $W=\bar yQ$ and
$F:Q\to V$, $F(q)=\bar yq$. If
$\operatorname{length}_QW<\min\{s,\operatorname{length}_QV\}$,
choose $0\ne v_0\in\ker F$ and $u\in NJ$ with $\bar u\notin W$;
such $u$ exists because $(NJ)Q=V$. Apply the separator in $V/W$
to $\bar u+W$ and $q=\sigma v_0\ne0$. Set $b=uc\sigma\in(NJ)\sigma$
and $B(q)=\bar bq$. Its image is simple, meets $W$ trivially, and
$B(\ker F)=\bar bQ$, since $B(v_0)\notin W$. Thus
$\bar bQ=(F+B)(\ker F)\subseteq\operatorname{im}(F+B)$ and
$W\subseteq\operatorname{im}(F+B)$, giving
$\operatorname{im}(F+B)=W\oplus\bar bQ$.
Replacing $y$ by $y+b$ increases its cyclic length by one and stays
in the prescribed coset. Finite repetition proves (9); if $V=0$ it
is immediate. No injectivity of $N\to V$ or fractional lift is used.

Finally, over a right bounded prime ring, every finitely generated
Goldie-torsion module $C$ is unfaithful. The right annihilator of
each generator contains a regular element, is therefore essential,
and contains a nonzero ideal $I_i$. The ordered product
$I_1\cdots I_r$ is nonzero by primality and lies in every $I_i$.
It kills all generators, and two-sidedness makes it kill $C$.
The assertion includes $C=0$ and supplies (TA) with $h=0$.
In particular, faithful finitely generated modules over such a ring have
positive rank.

## 3. Finite-dimensional factors and finite top-rank support

We use exactness of finite integer Gabriel–Rentschler dimension:
in $0\to U\to V\to W\to0$, the dimension of $V$ is the maximum
of the dimensions of $U$ and $W$. Submodules and quotients cannot
increase dimension. These facts, with their finite-dimensional
deviation proofs, are recorded in
[the intrinsic dimension argument, Section 1](intrinsic-finite-krull.md#1-finite-dimension-and-exact-sequences).

Let $A$ be prime right Noetherian with
$\operatorname{Kdim}A=m$ a finite integer. For a regular nonunit
$a$, the chain
$A\supsetneq aA\supsetneq a^2A\supsetneq\cdots$ is strict:
cancellation by powers of $a$ reduces equality of successive terms
to $A=aA$, which would make $a$ a unit in $Q$ with its inverse
already in $A$. Each successive quotient is isomorphic to $A/aA$.
The defining descending-chain condition for dimension $m$ therefore
forces $\operatorname{Kdim}(A/aA)<m$. If $I$ is a nonzero proper
ideal, choose regular $a\in I$; then

$$
                 \operatorname{Kdim}(A/I)
                 \leq\operatorname{Kdim}(A/aA)<m.                  \tag{10}
$$

Every nonzero right ideal $B$ of $A$ has dimension $m$.
The nonzero ideal $AB$ contains a regular element and hence a copy
of $A$, so it has dimension $m$. Right Noetherianity writes $AB$
as a finite sum $\sum_i a_iB$: take finitely many right generators
of $AB$ and the finitely many summands expressing them as elements
of $AB$. Each $a_iB$ is an image of $B$ under a right-linear map.
Exactness of dimension for finite sums and images gives
$m=\operatorname{Kdim}(AB)\leq\operatorname{Kdim}B\leq m$.

If a finitely generated $A$-module $L$ has positive Goldie rank,
choose $\ell\in L$ with nonzero localized image. Its right
annihilator contains no regular element and hence is not essential.
A nonzero right ideal disjoint from that annihilator embeds in $L$
by $b\mapsto\ell b$. The preceding homogeneity proves

$$
 \rho_A(L)>0\quad\Longrightarrow\quad\operatorname{Kdim}L\geq m.
                                                                    \tag{11}
$$

If $L$ is finitely generated Goldie-torsion, each nonzero cyclic
generator module is a quotient of $A/aA$ for a regular nonunit
annihilator $a$. The strict principal-quotient bound and finite
generation instead give

$$
                    \operatorname{Kdim}L\leq m-1.                  \tag{12}
$$

For $m=0$, this means that $L=0$. These dimension statements do
not assert ordinary unfaithfulness of torsion modules.

All prime descendants of a finite-dimensional prime factor have
finite integer module dimension. Repeated use of (10) along any
chain proves, for $P,Q\in X$ with $P\subseteq Q$ and
$\operatorname{Kdim}(R/P)=m$ finite, that

$$
                  d_X(Q)\leq\operatorname{Kdim}(R/Q),
 \qquad
 P\subsetneq Q\ \Longrightarrow\
                  \operatorname{Kdim}(R/Q)\leq m-1.                \tag{13}
$$

The first inequality counts strict dimension drops along chains
above $Q$; no ambient finite dimension is used.

**Finite top-rank support lemma.** Let $B$ be right Noetherian,
$T$ finitely generated with $\operatorname{Kdim}T\leq e$, and $e$
a nonnegative integer. There are only finitely many primes $Q$ of
$B$ such that $\operatorname{Kdim}(B/Q)=e$ is finite and
$\rho_Q(T)>0$.

If $\operatorname{Kdim}T<e$, (11), applied to $T/TQ$ over $B/Q$,
excludes every such prime. Otherwise construct a descending filtration

$$
 T=T_0\supsetneq T_1\supsetneq\cdots\supsetneq T_\ell,\qquad
 C_i=T_{i-1}/T_i,\qquad
 \operatorname{Kdim}T_\ell<e,                                    \tag{14}
$$

where each $C_i$ is $e$-critical: it has dimension $e$ and every
quotient by a nonzero submodule has smaller dimension. To construct
one factor from an $e$-dimensional $T_i$, choose a maximal submodule
$U$ with $\operatorname{Kdim}(T_i/U)=e$. Such a maximal member exists
by the ascending chain condition, and maximality makes $T_i/U$
critical. Continue with $U$ if its dimension is $e$; otherwise stop.
Infinite continuation would give a descending chain with infinitely
many successive factors of dimension $e$, contrary to
$\operatorname{Kdim}T=e$. Thus (14) is finite.

Normalized rank is subadditive in short exact sequences of $B$-modules:
tensoring a right exact sequence with $Q(B/Q)$ and taking lengths
gives $\rho_Q(V)\leq\rho_Q(U)+\rho_Q(W)$ for
$U\to V\to W\to0$. Positive rank of $T$ is therefore carried by
some $C_i$ or by $T_\ell$; (11) excludes the latter. For that $C_i$,
the quotient $C_i/C_iQ$ has dimension at least $e$ by (11), and at
most $e$ by monotonicity. Criticality forces $C_iQ=0$. Put
$H=\operatorname{Ann}_B C_i$, so $Q\subseteq H$. If the inclusion
were proper, (10) over $B/Q$ would give
$\operatorname{Kdim}(B/H)<e$, and finite generation of $C_i$ over
$B/H$ would force $\operatorname{Kdim}C_i<e$. Hence $Q=H$.
There are only finitely many $C_i$, proving the lemma. All changes
of ring to a quotient preserve the submodule lattices used here. ∎

## 4. Neighbourhoods with strict cost drop

[Goodearl, pp. 84–85 and Theorem 1.4](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf)
gives patch compactness of $Y$, a neighbourhood basis
$V(P)\cap W(I)$ with $I\supsetneq P$, and patch continuity of
$P\mapsto\rho_P(M)$ for finitely generated modules over right
Noetherian rings. We prove that each $P\in X\cap\Sigma(M)$ with
$d_X(P)<\infty$ has a patch neighbourhood $U_P\subseteq V(P)$ satisfying

$$
 Q\in (U_P\cap X)\setminus\{P\}
 \quad\Longrightarrow\quad
 h_Q(M)+d_X(Q)\leq h_P(M)+d_X(P)-1.                                \tag{15}
$$

First suppose $A_P$ is right FBN. Its prime factors remain right FBN.
By [Goodearl's generic regularity observation and Theorem 2.3,
pp. 90–91](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf),
the ranks of $N_P(M)$ are locally constant on
$\operatorname{Spec}_2(A_P)$. A neighbourhood of its zero prime
transfers to one inside $V_R(P)$ on which $\rho_Q(M)=\rho_P(M)$.
The iterated fibre and localization agree with $M\otimes_RQ_Q$,
and every descendant uses the ceiling in (3). Thus $h_Q=h_P$
there, and (1) proves (15). Local constancy is applied to $R/P$,
without any generic regularity assumption on the whole spectrum of $R$.

Next suppose $A_P$ is not right FBN and either the strict branch
applies or the equality branch has nonintegral rank. Then
$h_P(M)>\rho_P(M)$. Continuity supplies a neighbourhood inside
$V(P)$ on which $\rho_Q(M)<h_P(M)$. In every branch,
$h_Q(M)\leq\lfloor\rho_Q(M)\rfloor+1\leq h_P(M)$.
Again (1) proves (15).

It remains to treat an integral-rank equality prime:

$$
 A=R/P,\quad N=M/MP,\quad
 \operatorname{Kdim}A=d_X(P)=d,\quad \rho_P(M)=r\in\mathbb Z_{\geq0}.
$$

The localized module $N\otimes_AQ(A)$ is $Q(A)^r$. Clear a right
denominator separately in each free basis vector to lift it to $N$.
Multiplication by those units preserves the localized basis. The
resulting map $A^r\to N$ has torsion kernel, which is zero inside
the torsion-free module $A^r$. Its cokernel $T$ is torsion; (12) gives

$$
          0\longrightarrow A^r\longrightarrow N\longrightarrow T
          \longrightarrow0,\qquad\operatorname{Kdim}T\leq d-1.
                                                                    \tag{16}
$$

When $r=0$, use $T=N$. If $d=0$, the prime right Artinian ring $A$
is simple Artinian, so $V(P)=\{P\}$ already proves (15).

Let $d\geq1$. For $Q\in X$ properly containing $P$ and having
$d_X(Q)=d-1$, (13) forces

$$
              d-1=d_X(Q)=\operatorname{Kdim}(R/Q).                  \tag{17}
$$

Thus every such descendant itself uses the equality ceiling.
Apply the finite top-rank support lemma over $A$ with $e=d-1$
and the module $T$. Only finitely many of these $Q$ have
$\rho_{Q/P}(T)>0$. Their nonzero prime ideals in $A$ have nonzero
ordered product $J$ contained in each of them. If there are none,
take $J=A$. The neighbourhood $W_A(J)$ of zero excludes them all.
Transfer it to $V_R(P)$ and intersect with a neighbourhood on which
continuity gives $\rho_Q(M)<r+1$.

For a proper $Q\in U_P\cap X$, if $d_X(Q)\leq d-2$, either count
is at most $r+1$, so its cost is at most $r+d-1$. Otherwise
$d_X(Q)=d-1$, (17) gives the ceiling branch, and
$\rho_{Q/P}(T)=0$. Right exactness after tensoring (16) with
$Q(R/Q)$ gives $\rho_Q(M)\leq r+\rho_{Q/P}(T)=r$, so the cost
is again at most $r+d-1$. This proves (15), including $r=0,d=1$.
It uses right exactness over $A$, not flatness of $Q(R/Q)$ over $A$.
No general ceiling semicontinuity or torsion-annihilator assertion
has been assumed.

## 5. Compactness, finite fusion, and generation

The faithful-fibre spectrum $\Sigma(M)$ is patch-closed. For
$P\notin\Sigma(M)$, let $H\supsetneq P$ be the preimage of the
annihilator of $M/MP$. Then $MH\subseteq MP$. For
$Q\in V(P)\cap W(H)$, the nonzero ideal $(H+Q)/Q$ annihilates
$M/MQ$, since $M(H+Q)\subseteq MP+MQ=MQ$. Thus the neighbourhood
misses $\Sigma(M)$. This includes $H=R$ when $M=MP$.
Since $X$ is closed, $X\cap\Sigma(M)$ is patch-compact.

If $b_X(M)=\infty$, (5) is immediate. Assume henceforth that
$B=b_X(M)<\infty$. Every support height is then finite, so Section 4
applies at every support centre. For each quotient $C$ of $M$, fibre
surjections give $\Sigma(C)\subseteq\Sigma(M)$ and
$h_P(C)\leq h_P(M)$, as in (19). Thus $b_X(C)\leq B$ with the same
fixed $X$ and count branches; all its support costs lie in
$\{0,\ldots,B\}$. Every cost on $X\cap\Sigma(M)$ is positive.
The strict branch has positive count. Faithful FBN fibres have
positive rank by Section 2. A remaining equality-branch cost zero
would force $d_X(P)=0=\operatorname{Kdim}A_P$ and $\rho_P(M)=0$.
The ring $A_P$ is then simple Artinian and has no nonzero rank-zero
module, contradicting faithfulness. Thus nonempty support has a
positive attained maximum $b_X(M)$. The same holds for every nonzero
quotient with nonempty faithful support.

Let $E(M)$ be its maximum-cost primes. Every neighbourhood in (15)
meets $E(M)$ in at most its centre $P$. A finite subcover of the
compact support shows that $E(M)$ is finite. This is the classical
finite-cover mechanism used by Warfield and described by
[Goodearl, Section 3(a), pp. 92–93](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf).
The integral equality case uses the finite exceptional set proved
above, rather than an assumption of ceiling continuity.

Suppose $b_X(M)\geq1$. At every prime $P\in E(M)$ prescribe one
of the following operations on an element of $N_P(M)$. Each is
possible in every coset modulo a nonzero ideal times that module.
For a non-FBN factor of rank less than one, use (8) to make the
cyclic quotient unfaithful, including equality fibres with count zero.
For an FBN factor of rank at most one, (9) leaves torsion, hence
an unfaithful quotient. Its faithful starting fibre has positive rank.
In every remaining case, (9) removes exactly $s_P$ localized
composition factors and decreases normalized rank by one. Both
$\lceil u-1\rceil=\lceil u\rceil-1$ and
$\lfloor u-1\rfloor+1=\lfloor u\rfloor$ decrease the selected
count by one. Prime factors inherit right Noetherianity. Assumption
(TA), needed for (8), was imposed on every selected non-FBN factor;
the FBN operation uses only (9) and right boundedness.
Thus all local hypotheses hold.

For completeness, fuse these operations into one $x\in M$.
Order $E(M)=\{P_1,\ldots,P_\ell\}$ in reverse containment:
$P_j\subsetneq P_i$ implies $i<j$. At stage $h$ put

$$
 J_h=P_1\cap\cdots\cap P_{h-1},\quad J_1=R,\qquad
 I_h=(J_h+P_h)/P_h.
$$

For $j<h$, $P_j$ is not contained in $P_h$. Its image in
the prime ring $R/P_h$ is nonzero. The ordered product of the
earlier images is nonzero and is contained in the image of $J_h$,
so $I_h\ne0$; for $h=1$ it is the whole nonzero ring $R/P_1$.
Start with $z_0=0$. Apply the local operation at $P_h$ to the
coset of $z_{h-1}+MP_h$ modulo

$$
                  N_{P_h}(M)I_h=(MJ_h+MP_h)/MP_h.
$$

Lift the correction to $a_h\in MJ_h$ and set $z_h=z_{h-1}+a_h$.
For $j<h$ we have $a_h\in MP_j$, hence
$z_h+MP_j=z_{h-1}+MP_j$ exactly. Earlier fibre elements, their
localized cyclic spans, and their quotient annihilators are all
preserved. After the last stage, $x=z_\ell$ satisfies every
operation. This is the
[finite-prime fusion argument](prime-affine-generation.md#6-finite-prime-fusion-and-generation-with-finite-support);
it requires no comaximality, even for comparable primes.

For $C=M/xR$, ordinary quotient identities give

$$
 C/CP\cong M/(MP+xR)\cong N_P(M)/(x+MP)A_P.                          \tag{18}
$$

For any quotient $C$ of $M$, the fibre surjection gives

$$
 \operatorname{Ann}_{A_P}N_P(M)
       \subseteq\operatorname{Ann}_{A_P}N_P(C),\quad
 \Sigma(C)\subseteq\Sigma(M),\quad
 \rho_P(C)\leq\rho_P(M),\quad h_P(C)\leq h_P(M).                     \tag{19}
$$

Rank monotonicity uses exact Goldie localization over $A_P$;
monotonicity of $h_P$ uses a branch depending only on $A_P$ and $X$.
At each prime of $E(M)$, (18) removes it from the faithful support
or decreases its count by one. Outside $E(M)$ the old integer
cost was already at most $b_X(M)-1$ and cannot increase. Thus

$$
                  b_X(M/xR)\leq b_X(M)-1
                       \quad\text{if }1\leq b_X(M)<\infty.         \tag{20}
$$

Only maximum-cost primes were treated. The support inclusion in (19)
excludes new faithful primes, so this lowers the global invariant
even when the rest of the spectrum is infinite.

Finally, a nonzero finitely generated module has a simple quotient $S$.
A chain of proper submodules has proper union, since otherwise
one member contains a finite generating set; Zorn's lemma supplies
a maximal submodule. Its primitive annihilator
$P=\operatorname{Ann}_R S$ belongs to $\Pi(M)\subseteq X$. The map
$M\to S$ factors through $M/MP$, whose annihilator is zero over $R/P$
because its quotient $S$ is faithful. Thus $P\in X\cap\Sigma(M)$
and its cost is positive. We have

$$
                         b_X(M)=0\quad\Longleftrightarrow\quad M=0.
                                                                    \tag{21}
$$

Every quotient $C$ of the fixed $M$ satisfies
$\Pi(C)\subseteq\Pi(M)\subseteq X$, so the same nonzero detection
applies to $C$. Induct on the nonnegative integer cost within this
quotient family, keeping $X$ fixed. The base case is (21).
For positive $b_X(M)$, use (20), generate $M/xR$ with at most
$b_X(M)-1$ elements by induction, lift them, and adjoin $x$.
Every quotient is finitely generated, and all preceding arguments
apply with the same ring and spectrum. This proves (5). ∎

### Prescribed offsets and regular right tails

The same bound permits prescribed offsets and right factors. Retain all
hypotheses of Section 1, let $q\geq b_X(M)$ be an integer, and prescribe
$\beta_1,\ldots,\beta_q\in M$ and $s_1,\ldots,s_q\in R$ whose
images are regular in every $R/P$ with $P\in X$. Then there are
$y_1,\ldots,y_q\in M$ such that

$$
                 M=\sum_{j=1}^q(\beta_j+y_js_j)R.                 \tag{T1}
$$

For $q=0$ the assertion is $M=0$. The additive set $Ms_j$ need not
be an $R$-submodule. We prove the stronger one-step assertion that, if
$0<b_X(M)<\infty$, every $\beta\in M$ and such $s$ admit

$$
 x\in\beta+Ms,\qquad b_X(M/xR)\leq b_X(M)-1.                       \tag{T2}
$$

Only the local selection and finite fusion in Section 5 change.
Use the notation $A,Q,N,V$ of Section 2, a nonzero ideal $J$ of $A$,
a regular $j\in J$, and the image $s$ of the prescribed factor.
The rank-one exchange proving (9) already selects maximal localized
cyclic length in every additive coset $\beta+(NJ)s$.

For a non-FBN factor with $0<t=\operatorname{length}_QV<s_Q$,
write $Q=M_{s_Q}(D)$ and choose orthogonal primitive idempotents
$E_1,\ldots,E_{s_Q}$. Choose a regular $c$ with $E_ic\in A$ for
every $i$, and set

$$
 f_i=jE_ics\in Js.
$$

For each $l$, right-clear $s^{-1}c^{-1}E_l$ to obtain a regular
$u_l$ with

$$
 r_l=s^{-1}c^{-1}E_lu_l\in A,\qquad
 e_l=f_lr_l=jE_lu_l\in A.
$$

Then $f_ir_l=0$ for $i\ne l$ and $f_lr_l=e_l$; both $r_lQ$ and
$e_lQ$ are nonzero simple modules. The construction leading to (8)
now chooses $m_1,\ldots,m_t$ so that
$(\beta+m_lf_l)r_l$ have independent spans filling $V$. With
$p=\beta+\sum_{l=1}^tm_lf_l$ and
$L=\sum_{l=1}^tpr_lA$, the quotient $N/L$ is Goldie-torsion.
Apply (6) to $pr_{t+1}+L$ with the nonzero tail $e_{t+1}$, lift its
correction to $z\in N$, and put $x=p+zf_{t+1}$.
Orthogonality preserves every earlier $pr_l$ and realizes the final
torsion correction. Thus $N/xA$ is unfaithful, while
$x\in\beta+(NJ)s$ because every $f_l\in Js$. If $t=0$, apply (6)
directly with the regular tail $js$. This uses only right denominator
clearing, in the displayed multiplication order. At FBN factors,
maximal cyclic length leaves an unfaithful torsion quotient when rank
is at most one, as before. These constructions supply all local
operations of Section 5 with the right factor retained.

For fusion, order the finite maximum-cost primes as in Section 5 and
start with $z_0=\beta$. At stage $h$ select the local correction as
$z_h=z_{h-1}+v_hs$, with $v_h\in MJ_h$. For $j<h$, two-sidedness
gives $v_hs\in MP_j$, so the actual earlier fibre elements remain
unchanged. Hence the final element lies in $\beta+Ms$ and performs
all maximum-cost operations. Equations (18)--(20) prove (T2).
Applying it successively in the quotients, with the images of the
prescribed $\beta_j$ and their respective $s_j$, proves (T1).
After the quotient becomes zero, additional slots are arbitrary.

## 6. All primes and right Jacobson primes

The **classical dimension** $\operatorname{cldim}R$ is the supremum
of the lengths of finite chains in $Y$, allowing infinity. Take $X=Y$;
then $d_Y(P)=\operatorname{cldim}(R/P)$. Under (TA) at every non-FBN
prime factor, (5) gives the all-prime
bound with a ceiling whenever $R/P$ is right FBN or has finite
integer module dimension equal to $\operatorname{cldim}(R/P)$,
and the strict count otherwise.

In particular, define $h^F_P(M)=\lceil\rho_P(M)\rceil$ at right FBN
factors and $\lfloor\rho_P(M)\rfloor+1$ elsewhere. The bound using a
ceiling only at FBN factors is an immediate corollary:

$$
 \mu_R(M)\leq
 \sup_{P\in\Sigma(M)}
       [h^F_P(M)+\operatorname{cldim}(R/P)]
 \leq
 \sup_{P\in Y}
       [\lfloor\rho_P(M)\rfloor+1+\operatorname{cldim}(R/P)].        \tag{22}
$$

Thus the numerical-equality branch does not require FBN. Its proof
is the integral-rank argument in Section 4, without identifying the
two conditions or assuming unrestricted ceiling semicontinuity.

There is also a generally smaller canonical test spectrum. For a
proper prime $P$, let $J_r(P)$ be the intersection of all right
primitive ideals containing $P$, with empty intersection $R$.
The **right Jacobson spectrum** is
$\operatorname{JSpec}_r(R)=\{P\in Y:J_r(P)=P\}$.
It is exactly the patch closure of the right primitive spectrum.
Indeed, if $J_r(P)\supsetneq P$, the neighbourhood
$V(P)\cap W(J_r(P))$ misses every right Jacobson prime: a Jacobson
prime $Q\supseteq P$ is the intersection of primitive ideals each
containing $J_r(P)$, so it contains $J_r(P)$. This proves that the
Jacobson spectrum is patch-closed, and it contains all primitive
ideals. Conversely, if $J_r(P)=P$, every basic neighbourhood
$V(P)\cap W(I)$ about $P$ contains a primitive ideal above $P$
avoiding $I$; otherwise $I$ would lie in their intersection $P$.
This proves the closure assertion.

Simple-module quotient correspondence identifies the right primitive
ideals of $R/P$ with those of $R$ containing $P$. Taking their
intersections therefore identifies

$$
 \operatorname{JSpec}_r(R/P)=
 \{Q/P:Q\in\operatorname{JSpec}_r(R),\ P\subseteq Q\}.                \tag{23}
$$

Write $\operatorname{Jdim}_r$ for chain dimension on this spectrum.
Then $X=\operatorname{JSpec}_r(R)$ is admissible and
$d_X(P)=\operatorname{Jdim}_r(R/P)$ for $P\in X$. Subject only to
(TA) at its non-FBN factors, (5) gives

$$
 \mu_R(M)\leq
 \sup_{P\in\operatorname{JSpec}_r(R)\cap\Sigma(M)}
              [h_P(M)+\operatorname{Jdim}_r(R/P)],                 \tag{24}
$$

with the ceiling when the factor is right FBN or has finite integer
$\operatorname{Kdim}(R/P)=\operatorname{Jdim}_r(R/P)$. Right primitive
ideals have not been replaced by maximal two-sided ideals, and no
identification with a central Jacobson spectrum is assumed.

More generally, compare two patch-closed detectors $X\subseteq Z$ of
$\Pi(M)$. Put $\delta(P)=d_Z(P)$ and let $H_P$ be the count in (3)
computed with $Z$. At $P\in X$,
$d_X(P)\leq\delta(P)$. If these heights agree, their counts agree.
If $\delta(P)=\infty$, the cost comparison is immediate. Otherwise,
if $d_X(P)<\delta(P)$, the integer height gap is at least one,
whereas $h_P-H_P\leq1$, since both counts lie between
$\lceil\rho_P\rceil$ and $\lceil\rho_P\rceil+1$. Therefore

$$
                    h_P(M)+d_X(P)\leq H_P(M)+\delta(P).             \tag{25}
$$

Taking suprema gives $b_X(M)\leq b_Z(M)$. For $Z=Y$, this shows
that (24), or any other admissible detector bound, is at least as
strong as the all-prime bound. It also improves the bound in (22):
for that comparison both the selected count and the height can only
decrease.

In particular the canonical module detector
$X_M=\overline{\Pi(M)}^{\mathrm{patch}}$ lies in $X\cap\Sigma(M)$:
every simple quotient is faithful over its prime factor, so
$\Pi(M)\subseteq\Sigma(M)$, and both containing sets are patch-closed.
Thus $\mu_R(M)\leq b_{X_M}(M)\leq b_X(M)$. The theorem on $X_M$
needs (TA) only at its own non-FBN factors. This detector stays fixed
through the quotient induction; no hypotheses are inferred outside it.

## 7. Finite ambient dimension and filtered applications

**Concrete local producer corollary.** The theorem holds if each selected
non-FBN factor $A_P$ has infinite centre and each nonzero regular principal
quotient $A_P/aA_P$ has finite integer right Gabriel–Rentschler dimension.
The [infinite-centre criterion](central-localization-absorption.md#4-the-infinite-centre-producer)
supplies (TA): localize the centre to its fraction field, apply the original
[singular-tail theorem over an infinite central field](prime-affine-generation.md#1-compression-with-a-singular-affine-tail),
and descend by central-localization invariance. No common dimension bound
or central field already embedded in $A_P$ is required. Characteristic-zero
prime factors automatically have infinite centre; factors of a
mixed-characteristic ambient ring require their own check. Selected FBN
factors impose no condition on their centres or principal quotients.

Another sufficient producer is a prime right Goldie factor $A_P$ whose
every regular principal quotient $A_P/dA_P$ has finite composition
length. This condition already forces right Noetherianity. The
[field-free finite-length absorption theorem](finite-length-prime-absorption.md#3-principal-quotients-and-the-uniform-producer)
then supplies (TA), including every nonzero singular tail. Neither a
field nor a domain assumption is needed. In particular, if the global
ring $R$ is right Noetherian with
$\operatorname{Kdim}(R_R)\le1$, every prime factor meets this producer.
Thus the theorem holds for every finitely generated $M$ and every
patch-closed $X$ containing $\Pi(M)$, with its existing count branches;
no primality or semiprimeness of $R$ is assumed. The
[dimension-one argument](finite-length-prime-absorption.md#4-rings-of-module-dimension-at-most-one)
also bounds its prime-chain heights by one. Higher-dimensional field-free
activated descent and unrestricted (TA) remain open.

**Corollary.** A right Noetherian ring containing an infinite central
field and having finite integer right Gabriel–Rentschler dimension
satisfies the theorem for every patch-closed $X$ containing all right
primitive ideals.

For nonzero $R$, put $n=\operatorname{Kdim}R$. Every module
$(R/P)/a(R/P)$ is a quotient of $R$ and has dimension at most $n$,
finite when nonzero. Its submodule lattice is unchanged over $R/P$.
This verifies the selected-factor principal-quotient hypotheses.
For any strict prime chain $P_0\subsetneq\cdots\subsetneq P_r$,
(10) makes the nonnegative integer dimensions of $R/P_i$ strictly
decrease, starting at most $n$. Hence $r\leq n$ and
$\operatorname{cldim}R\leq n$. This bounds the height in every $X$
and proves the corollary. ∎

In particular, let a $k$-algebra $R$ have an exhaustive nonnegative
multiplicative filtration with commutative Noetherian associated
graded ring $\operatorname{gr}R$ of finite integer module Krull
dimension, where $k$ is infinite and central. Leading-symbol lifting
makes $R$ Noetherian on both sides, and
[filtered dimension comparison](intrinsic-finite-krull.md#5-a-direct-filtered-dimension-bridge)
gives $\operatorname{Kdim}_R R\leq
\operatorname{Kdim}_{\operatorname{gr}R}\operatorname{gr}R$.
Thus the corollary applies. The universal enveloping algebra
$U(\mathfrak g)$ of every finite-dimensional Lie algebra $\mathfrak g$
over a field of characteristic zero is an example: its standard degree
filtration has polynomial associated graded ring by the
Poincaré–Birkhoff–Witt theorem. This includes $U(\mathfrak{sl}_2)$,
where $\mathfrak{sl}_2$ is the Lie algebra of trace-zero two-by-two
matrices. No simplicity or domain hypothesis is required.

Scalar extensions $R=A\otimes_k C$ satisfying the explicit hypotheses
of the theorem are included as well. In the
[tensor-content setting](tensor-content-generation.md), $A$ is simple
with centre $k$ and $C$ is commutative. Coefficient extraction
identifies every two-sided ideal with an extended ideal of $C$,
so $\operatorname{Spec}_2(R)$ identifies with $\operatorname{Spec}(C)$
and $\operatorname{cldim}(R/pR)=\dim(C/p)$. Right Noetherianity and
finite integer right module dimension are sufficient to apply the
corollary to these tensor rings. This supplies a two-sided-spectrum
bound without maximal-fibre domain hypotheses. The separate
tensor-content localization theorem retains its own bilateral and
fibre hypotheses, its reconstruction generator, and its sharpness
examples. Prescribed powers of a particular right tail remain separate
affine requirements.

## 8. Classical formula comparisons and simple factors

For any commutative Noetherian ring, take $X=Y$. Every prime factor is
right FBN, so the local absorption assumptions are vacuous in arbitrary
characteristic, including finite and mixed characteristic. The Goldie
quotient is $\kappa(P)=\operatorname{Frac}(R/P)$ and the normalized
rank is the integer $\dim_{\kappa(P)}(M\otimes_R\kappa(P))$.
A finite module over the domain $R/P$ is faithful exactly when
its rank is positive: rank zero gives a common nonzero annihilator
for finitely many generators, whereas an annihilator at positive
rank must vanish in the fraction field. By Nakayama's lemma this
is also equivalent to $M_P\ne0$, where $M_P=M\otimes_RR_P$.
Thus the all-prime specialization has exactly the usual Forster–Swan
expression on the usual support:

$$
 \mu_R(M)\leq
 \sup_{P:\,M_P\ne0}
 [\dim_{\kappa(P)}(M\otimes_R\kappa(P))+\dim(R/P)].                   \tag{26}
$$

The right Jacobson specialization uses its chain height and the same
local count. Neither formula needs bounded height outside the support:
a finite value of its displayed supremum suffices for a finite bound,
even if the ambient prime spectrum has unbounded height. An infinite
supremum gives only the trivial bound.

Under the theorem's local hypotheses, when $R$ has finite integer right
module dimension, put
$m_P=\operatorname{Kdim}(R/P)$ and $\delta(P)=\operatorname{cldim}(R/P)$.
Then $\delta(P)\leq m_P$. If they agree, the all-prime count is a
ceiling. If they differ, the integer difference pays for the possible
extra one in the strict count. Consequently (25) also gives

$$
 \mu_R(M)\leq b_X(M)\leq
       \sup_{P\in Y}[\lceil\rho_P(M)\rceil+m_P].                    \tag{27}
$$

The right-hand side is the ordinary-generator consequence of the
module-dimension formula in
[Stafford, Theorem 1.6, printed p. 76 (1982)](https://doi.org/10.1007/BFb0092926).
That theorem states a stable-generator bound; (5) concerns the minimum
number of generators and asserts no corresponding stable refinement.
Classical prime-chain height has not been substituted for module
Krull dimension in Stafford's theorem.

For a simple non-Artinian right Noetherian ring satisfying (TA), for
example under the concrete producer hypotheses of Section 7, the only
prime is zero and its height is zero. Such a ring is not right FBN:
otherwise each regular element would generate an essential right ideal
containing a nonzero ideal,
hence the whole simple ring. All regular elements would be units,
making the ring equal to its simple Artinian Goldie quotient.
Nor can its module dimension be zero, since dimension zero is
Artinian. Thus the strict count applies, and

$$
                 \mu_R(M)\leq\lfloor\rho_0(M)\rfloor+1
                           \qquad(M\ne0).                         \tag{28}
$$

In particular every finitely generated torsion module is cyclic.
For a simple non-Artinian domain, normalized rank is ordinary integer
division-ring rank, giving the Stafford-type rank-plus-one bound.
For a simple non-Artinian matrix ring, rank may be fractional; (28)
then equals the localized lower bound $\lceil\rho_0(M)\rceil$
when rank is nonintegral. A division ring gives the exact rank.

For a simple Artinian ring $R=M_s(D)$ and a module of composition
length $t$, the ceiling branch instead gives the exact answer
$\mu_R(M)=\lceil t/s\rceil$. A cyclic module has length at most $s$,
giving the lower bound; grouping simple summands into blocks of at
most $s$ gives that many generators.

The finite-cover method, the FBN local-constancy input, and their
generation applications are classical and attributed above.
The lower-rank ordinary-annihilator compression in (6)–(8) and
the finite top-rank support argument supply the additional local
operations used here. The abstract theorem assumes (TA); it does not
prove it for arbitrary non-FBN factors or remove the field and
regular-principal-quotient hypotheses from the singular-tail producer.
Extended chain suprema do not constitute an induction on arbitrary
ordinal heights. No fixed-last-source deletion or marked projective
comparison is proved. Human review, formal verification,
agreement between a formal and written statement, and historical
originality remain separate questions.
