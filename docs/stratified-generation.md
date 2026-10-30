# Generation from the two-sided prime spectrum

A finite classical prime-chain dimension gives a generator bound for
Noetherian rings once regular principal quotients of every prime factor
have finite integer module Krull dimension. The local count is the exact
Goldie count at fully bounded factors and the least integer strictly
greater than normalized Goldie rank at the other factors.

## 1. The theorem

All rings are unital, all modules are unital right modules, and all ideals
are two-sided unless a side is specified. Let $R$ be left and right
Noetherian and contain an infinite field $k$ in its centre. Write
$X=\operatorname{Spec}_2(R)$ for its proper two-sided prime ideals.
Assume that the **classical dimension** $\operatorname{cldim}R$, the
supremum of the numbers of strict inclusions in finite chains in $X$,
is a finite integer. Assume also that, for every $P\in X$, with
$A_P=R/P$, every nonzero right module $A_P/cA_P$ has finite integer
Gabriel–Rentschler Krull dimension whenever $c\in A_P$ is regular.
Regular means that left and right multiplication by $c$ are injective.
Gabriel–Rentschler dimension is the module dimension defined by deviation
of the submodule lattice; it is distinct from classical prime-chain
dimension throughout this note.

A right ideal is **essential** if it meets every nonzero right ideal
nontrivially. A prime ring is **right bounded** if every essential right
ideal contains a nonzero two-sided ideal. A right Noetherian ring is
**right fully bounded Noetherian**, abbreviated **right FBN**, if each
of its prime factors is right bounded.

For a finitely generated right $R$-module $M$ and $P\in X$, define
its fibre $N_P(M)=M/MP$ and write the classical Goldie quotient as
$Q_P=Q(A_P)\cong M_{s_P}(D_P)$, where $D_P$ is a division ring and
$s_P$ is a positive integer. Put

$$
 \rho_P(M)=
 \frac{\operatorname{length}_{Q_P}
       (N_P(M)\otimes_{A_P}Q_P)}{s_P},\qquad
 \lambda_P(M)=
 \begin{cases}
  \lceil\rho_P(M)\rceil,& A_P\text{ is right FBN},\\
  \lfloor\rho_P(M)\rfloor+1,& A_P\text{ is not right FBN}.
 \end{cases}                                                     \tag{1}
$$

The length is composition length; $s_P$ is the length of the right
regular $Q_P$-module. Thus $\rho_P$ is normalized Goldie rank. Define
the **faithful-fibre spectrum** and its cost by

$$
 \Sigma(M)=\{P\in X:
       \operatorname{Ann}_{A_P}N_P(M)=0\},\qquad
 b(M)=\sup_{P\in\Sigma(M)}
             [\lambda_P(M)+\operatorname{cldim}(R/P)],             \tag{2}
$$

with empty supremum zero. Here
$\operatorname{Ann}_A N=\{a\in A:Na=0\}$ is the ordinary two-sided
annihilator. In particular, the zero module over a nonzero ring is
unfaithful. A nonzero fibre of rank zero may still be faithful and is
included in $\Sigma(M)$.

This spectrum differs from the simple-quotient support
$\Pi(M)=\{\operatorname{Ann}_R S:S\text{ is a simple quotient of }M\}$.
The latter records only annihilators of simple quotients; the proof uses
$\Sigma(M)$ to control all faithful fibres of successive quotients.

**Theorem.** Under these hypotheses, the least number $\mu_R(M)$ of
generators of every finitely generated right $R$-module $M$ satisfies

$$
                         \mu_R(M)\leq b(M).                       \tag{3}
$$

The supremum in (2) is a finite attained maximum when $M\ne0$.
In particular, for a nonzero ring,

$$
 \mu_R(M)\leq
 \sup_{P\in X}
       [\lfloor\rho_P(M)\rfloor+1+\operatorname{cldim}(R/P)].      \tag{4}
$$

The prime-factor hypothesis in the theorem is explicit: a hypothesis
only on regular principal quotients of $R$ has not been substituted for
it. A simpler sufficient hypothesis is given in Section 6.

## 2. Local affine selection

We use the following established local input from
[affine generation over prime rings, Sections 1–3](prime-affine-generation.md).
If $A$ is prime and left and right Noetherian, contains an infinite
central field, and every nonzero regular principal quotient of $A$ has
finite integer right Gabriel–Rentschler dimension, then every finitely
generated $A$-module $N$ of normalized rank less than one has this
property: for every $a\in N$ and nonzero ideal $J\subseteq A$, there is

$$
 y\in a+NJ\quad\text{with}\quad
                 \operatorname{Ann}_A(N/yA)\ne0.                 \tag{5}
$$

The rank-zero case includes torsion compression; the positive-rank case
uses the singular-tail compression argument in that reference. We use
its ordinary-annihilator conclusion, including at rank zero, rather than
replace it by a statement only about Goldie localization. This is the
lower-rank input to the proof below.

We first prove the complementary selection statement. Let $A$ be prime
right Noetherian with an infinite central field, let
$Q=Q(A)\cong M_s(D)$, and let $N$ be finitely generated. Set
$V=N\otimes_AQ$. In every coset $a+NJ$, with $J\ne0$ an ideal, an
element $y$ can be chosen such that

$$
 \operatorname{length}_Q(yQ)=
                  \min\{s,\operatorname{length}_Q V\}.            \tag{6}
$$

Here $yQ$ means the cyclic submodule generated by the image of $y$ in
$V$; we assume no injectivity of $N\to V$.

Every nonzero ideal $J$ contains a regular element $j$. Indeed, for
any nonzero right ideal $B$, primality gives $BJ\ne0$: otherwise the
nonzero ideals $AB$ and $J$ would have zero product, since
$(AB)J=A(BJ)$. Also $BJ\subseteq B\cap J$. Thus $J$ is an
essential right ideal, and Goldie's theorem supplies $j$.

Suppose first that $\operatorname{length}_QV\geq s$. The semisimple
module $V$ contains a summand isomorphic to $Q_Q$; choose a cyclic
generator $v$ of that summand. Clearing a right denominator writes
$v=nc^{-1}$ for some $n\in N$ and regular $c\in A$, with equality
in $V$. Set $u=nj\in NJ$. In $V$ one has $u=vcj$, so $uQ=vQ$,
because $c$ and $j$ are units in $Q$. The map $Q\to uQ$ sending
$q$ to $uq$ is an isomorphism, since it is onto and both modules have
length $s$. Semisimplicity extends its inverse to a $Q$-linear map
$p:V\to Q$ with $p(u)=1$.

For $\alpha=p(a)$, the matrix $\alpha+t1_Q$ is invertible for all
but at most $s$ central scalars $t\in k$. To see this, a singular
matrix has a nonzero eigenvector with eigenvalue $-t$ in the right
$D$-vector space $D^s$. Eigenspaces for distinct central eigenvalues
are linearly independent: applying the operator minus one eigenvalue
to a shortest nontrivial dependence reduces the number of terms and
gives a contradiction. Their total dimension is at most $s$.
The field $k$ remains central in $Q$, so its infinitude supplies an
admissible $t$. For $y=a+ut$ we have $p(y)=\alpha+t1_Q$ invertible.
Thus $p(yQ)=Q$, whereas the cyclic module $yQ$ is a quotient of $Q$.
Its length is exactly $s$, proving (6) in this case.

If $0<\operatorname{length}_QV\leq s$, choose a cyclic generator
$v$ of all of $V$ and clear denominators as above to obtain
$u\in NJ$ with $uQ=V$. The surjection $f:Q\to V$, $f(1)=u$,
has some $\beta\in Q$ with $f(\beta)=a$. Choose a central scalar
$t$ such that $\beta+t1_Q$ is invertible. Then
$y=a+ut=f(\beta+t1_Q)$ generates $V$ over $Q$. This proves (6).
When $V=0$, every $y\in a+NJ$ satisfies (6).

There is an additional consequence at a right bounded prime ring $A$.
Every finitely generated Goldie-torsion module $C$ is unfaithful.
For each generator $c_i$, its right annihilator contains a regular
element and hence is essential. Right boundedness supplies a nonzero
ideal $I_i$ in that annihilator. The ordered finite product
$I_1\cdots I_r$ is nonzero by primality and is contained in each
$I_i$. It annihilates every generator, and its two-sidedness makes it
annihilate $C$. The assertion also holds for $C=0$. Consequently,
every faithful finitely generated module over $A$ has positive rank.

These facts give precisely the following local operations at a prime
$P\in\Sigma(M)$, each achievable in every prescribed coset
$a+N_P(M)J$ for $J\ne0$:

* If $A_P$ is not right FBN and $\rho_P(M)<1$, (5) makes the
  quotient by the selected cyclic submodule unfaithful.
* If $A_P$ is not right FBN and $\rho_P(M)\geq1$, (6) removes
  length $s_P$ after localization. Its normalized rank decreases by
  one, and its strict count in (1) decreases by one.
* If $A_P$ is right FBN and $0<\rho_P(M)\leq1$, (6) leaves a
  Goldie-torsion quotient, which is unfaithful by right boundedness.
* If $A_P$ is right FBN and $\rho_P(M)>1$, (6) decreases normalized
  rank by one and hence decreases its ceiling count by one.

The rank identities use exact localization over the prime ring $A_P$;
in the two decreasing cases they use, respectively,
$\lfloor r-1\rfloor+1=\lfloor r\rfloor$ and
$\lceil r-1\rceil=\lceil r\rceil-1$. No faithful FBN fibre has
rank zero, so the four cases exhaust $\Sigma(M)$. Each prime factor
inherits bilateral Noetherianity and the same infinite central field:
a proper ideal meets the field only in zero. Thus (5) applies with
exactly the hypotheses imposed in Section 1.

## 3. The finite set of maximum-cost primes

For an ideal $I$ write $V(I)=\{P\in X:I\subseteq P\}$ and
$W(I)=X\setminus V(I)$. We use the patch topology generated by the
Zariski-closed sets and the compact Zariski-open sets.
[Goodearl, pp. 84–85 and Theorem 1.4](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf)
gives compactness of this topology, the neighbourhood basis
$V(P)\cap W(I)$ with $I\supsetneq P$, and patch continuity of
$P\mapsto\rho_P(M)$ for finitely generated modules over right
Noetherian rings.

The subset $\Sigma(M)$ is patch-closed. For $P\notin\Sigma(M)$,
let $J\supsetneq P$ be the preimage of the annihilator of $M/MP$.
Then $MJ\subseteq MP$. If $Q\in V(P)\cap W(J)$, the ideal
$(J+Q)/Q$ of $R/Q$ is nonzero and

$$
                 M(J+Q)=MJ+MQ\subseteq MP+MQ=MQ.
$$

It therefore annihilates $M/MQ$, so $Q\notin\Sigma(M)$.
This gives a neighbourhood of every point of the complement. In
particular, $\Sigma(M)$ is patch-compact. When $M=MP$, the same
argument works with $J=R$.

At each $P\in\Sigma(M)$ there is a neighbourhood
$U_P=V(P)\cap W(I_P)$ on which

$$
                         \lambda_Q(M)\leq\lambda_P(M).            \tag{7}
$$

If $A_P$ is not right FBN, the positive difference
$\lambda_P(M)-\rho_P(M)$ and continuity give
$\rho_Q(M)<\lambda_P(M)$ on a sufficiently small such neighbourhood.
In either branch of (1),
$\lambda_Q(M)\leq\lfloor\rho_Q(M)\rfloor+1\leq\lambda_P(M)$.

If $A_P$ is right FBN, every factor $R/Q$ with $Q\supseteq P$
is right FBN as well. Apply
[Goodearl's generic regularity statement and Theorem 2.3, pp. 90–91](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf)
to the right FBN ring $A_P$ and its module $N_P(M)$: their normalized
ranks are locally constant in the patch topology of
$\operatorname{Spec}_2(A_P)$. At its zero prime, choose a neighbourhood
$W_{A_P}(I_P/P)$ on which the rank is constant. Under
$\operatorname{Spec}_2(A_P)=V_R(P)$ this is $U_P$ as above.
The rank there is exactly $\rho_Q(M)$, since the iterated fibre and
localization identify with $M\otimes_RQ_Q$. All these factors use the
ceiling branch, so (7) follows. This applies local constancy to the
quotient ring; no generic regularity of the entire spectrum of $R$ is
assumed.

Put $d(P)=\operatorname{cldim}(R/P)$ and $c=\operatorname{cldim}R$.
If $M$ has $n$ generators, then $0\leq\rho_P(M)\leq n$ by
localizing a surjection $R^n\to M$. The local counts on $\Sigma(M)$
are positive integers: this is immediate in the strict branch and
follows from positivity of faithful FBN rank in the ceiling branch.
Their costs therefore lie in $\{1,\ldots,n+1+c\}$. Thus, when the
support is nonempty, $b(M)$ is a finite attained maximum.

Let $E(M)$ be the set of primes in $\Sigma(M)$ at which this maximum
is attained. If $Q\supsetneq P$, adjoining $P$ to a prime chain
above $Q$ gives $d(Q)\leq d(P)-1$. Consequently, for
$Q\in\Sigma(M)\cap(U_P\setminus\{P\})$, (7) implies

$$
 \lambda_Q(M)+d(Q)
       \leq\lambda_P(M)+d(P)-1\leq b(M)-1.                         \tag{8}
$$

Each $U_P$ therefore meets $E(M)$ in at most $P$. A finite subcover
of the compact space $\Sigma(M)$ proves that $E(M)$ is finite.
If the support is empty, set $E(M)=\varnothing$.

This is the classical finite-cover mechanism used for generation by
Warfield and described by
[Goodearl, Section 3(a), pp. 92–93](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf).
The strict count allows continuity to supply (7) outside the FBN
branch; the ceiling count uses the classical local-constancy result.

## 4. Fusion and descent

Suppose $M\ne0$ and $b(M)\geq1$. At every prime in the finite set
$E(M)$ select the corresponding local operation from Section 2.
We now construct one element $x\in M$ satisfying all those operations,
using the finite-prime fusion argument from
[affine generation, Section 6](prime-affine-generation.md#6-finite-prime-fusion-and-generation-with-finite-support).

Order the distinct selected primes $P_1,\ldots,P_\ell$ in reverse
containment, so $P_j\subsetneq P_i$ implies $i<j$. At stage $h$ put

$$
 J_h=P_1\cap\cdots\cap P_{h-1},\qquad J_1=R,
 \qquad I_h=(J_h+P_h)/P_h.
$$

For $j<h$ the ideal $P_j$ is not contained in $P_h$. Thus its image
in the prime ring $R/P_h$ is nonzero. The ordered product of these
images is nonzero by primality, and
$P_1\cdots P_{h-1}\subseteq J_h$. Hence $I_h\ne0$; for $h=1$
it is the whole nonzero ring $R/P_1$. This argument requires no
comaximality of the selected primes.

Start with $z_0=0$. Apply the selected local operation at $P_h$ to
the coset of $z_{h-1}+MP_h$ modulo $N_{P_h}(M)I_h$. The exact identity

$$
        N_{P_h}(M)I_h=(MJ_h+MP_h)/MP_h
$$

lifts its correction to $a_h\in MJ_h$. Put $z_h=z_{h-1}+a_h$.
For every $j<h$, one has $a_h\in MP_j$, and therefore

$$
                         z_h+MP_j=z_{h-1}+MP_j.                  \tag{9}
$$

The earlier fibre elements themselves remain equal. Hence both an
earlier quotient-annihilator requirement and an earlier localized
cyclic-length requirement are preserved exactly. After $\ell$ stages,
$x=z_\ell$ satisfies every selected operation. Comparable primes and
different operation types cause no additional condition.

For $C=M/xR$, ordinary quotient identities give

$$
 C/CP\cong M/(MP+xR)
          \cong N_P(M)/(x+MP)A_P.                                \tag{10}
$$

More generally, every quotient $C$ of $M$ gives a surjection of their
$P$-fibres. Consequently

$$
 \operatorname{Ann}_{A_P}N_P(M)
       \subseteq\operatorname{Ann}_{A_P}N_P(C),\qquad
 \Sigma(C)\subseteq\Sigma(M),\qquad
 \rho_P(C)\leq\rho_P(M),\quad
 \lambda_P(C)\leq\lambda_P(M).                                  \tag{11}
$$

Rank monotonicity uses exact Goldie localization over $A_P$, and the
last inequality uses monotonicity of floor and ceiling with a branch
depending only on $A_P$. In particular, quotienting introduces no new
faithful-fibre prime.

At each $P\in E(M)$, the chosen operation either removes $P$ from
$\Sigma(C)$ or decreases its local count by one. Its new cost, if
present, is therefore at most $b(M)-1$. A prime of $\Sigma(C)$
outside $E(M)$ already had integer cost at most $b(M)-1$, and (11)
cannot increase it. Taking the supremum gives the one-step descent

$$
                 b(M/xR)\leq b(M)-1\qquad(b(M)\geq1).             \tag{12}
$$

Only maximum-cost primes were treated. The point of (11) is that this
suffices for the global invariant, even when the remaining spectrum is
infinite.

## 5. The zero case and completion of the proof

We have $b(0)=0$. Conversely, a nonzero finitely generated module $M$
has a simple quotient $S$: a chain of proper submodules has proper
union, since otherwise one member contains a finite generating set,
so Zorn's lemma supplies a maximal submodule. Put
$P=\operatorname{Ann}_R S$. This is a proper prime ideal, and $S$
is faithful over $R/P$. The map $M\to S$ factors through $M/MP$,
whose annihilator must therefore be zero. Thus $P\in\Sigma(M)$
and its cost is at least one. We have proved

$$
                            b(M)=0\iff M=0.                       \tag{13}
$$

Induct on the nonnegative integer $b(M)$. The base case is (13).
For $b(M)\geq1$, (12) gives $x\in M$ for which $C=M/xR$ has
$b(C)\leq b(M)-1$. All the preceding arguments apply to this
finitely generated quotient with the same ring hypotheses. By induction
$C$ has at most $b(M)-1$ generators. Lift them to $M$ and adjoin
$x$. These at most $b(M)$ elements generate $M$, proving (3).
Finally, $\lambda_P(M)\leq\lfloor\rho_P(M)\rfloor+1$ in both
branches, which gives (4). The zero ring has only the zero unital
module and satisfies (3) with empty spectrum. ∎

## 6. A sufficient finite module-dimension hypothesis

**Corollary.** Let $R$ be left and right Noetherian, contain an infinite
central field, and have finite integer right Gabriel–Rentschler
dimension. Then the theorem applies.

Write $\operatorname{Kdim}$ for this module dimension and put
$n=\operatorname{Kdim}R$ when $R\ne0$. Every module
$(R/P)/c(R/P)$ is a quotient of $R$ as a right module, so its dimension
is at most $n$ and is a finite integer when nonzero. Its submodule
lattice is the same over $R$ and $R/P$. This verifies all the
prime-factor principal-quotient hypotheses.

To verify finite classical dimension, let $A$ be a prime right
Noetherian quotient of $R$ with $\operatorname{Kdim}A=m$, and let
$I$ be a nonzero proper ideal of $A$. Choose a regular $c\in I$.
The descending chain $A\supsetneq cA\supsetneq c^2A\supsetneq\cdots$
is strict: cancellation by powers of $c$ reduces equality of two
successive terms to $A=cA$, impossible because $cA\subseteq I$.
Left multiplication by $c^i$ identifies each successive quotient with
$A/cA$. The defining descending-chain property of finite integer
Gabriel–Rentschler dimension forces
$\operatorname{Kdim}(A/cA)<m$; otherwise this chain would have
infinitely many successive factors of dimension $m$. Since $A/I$ is
a quotient of $A/cA$, it also has dimension less than $m$.

For a chain $P_0\subsetneq\cdots\subsetneq P_r$ of prime ideals
of $R$, apply this strict drop to $A=R/P_i$ and
$I=P_{i+1}/P_i$. The nonnegative integer module dimensions of the
successive prime quotients decrease strictly, starting at most $n$.
Thus $r\leq n$, proving $\operatorname{cldim}R\leq n$. The zero
ring again has only the zero module. ∎

In particular, the corollary applies to a filtered $k$-algebra $R$
whose exhaustive nonnegative multiplicative filtration has commutative
Noetherian associated graded ring $\operatorname{gr}R$ of finite
integer module Krull dimension, provided $k$ is infinite and central.
Indeed, leading-symbol lifting makes $R$ Noetherian on both sides, and
the [filtered dimension comparison](intrinsic-finite-krull.md#5-a-direct-filtered-dimension-bridge)
gives $\operatorname{Kdim}_R R\leq
\operatorname{Kdim}_{\operatorname{gr}R}\operatorname{gr}R$.
Consequently the universal enveloping algebra $U(\mathfrak g)$ of every
finite-dimensional Lie algebra $\mathfrak g$ over a field of
characteristic zero satisfies the corollary: its standard degree
filtration has polynomial associated graded ring by the
Poincaré–Birkhoff–Witt theorem. This includes
$U(\mathfrak{sl}_2)$, where $\mathfrak{sl}_2$ is the Lie algebra of
trace-zero two-by-two matrices. Neither simplicity nor a domain
hypothesis is required for this filtered consequence.

## 7. Specializations and scope

The ceiling branch here applies to right FBN prime factors. No ceiling
bound is claimed solely from the numerical equality
$\operatorname{Kdim}(R/P)=\operatorname{cldim}(R/P)$ when the factor
is not right FBN.

For a commutative Noetherian ring under the theorem's field and finite
dimension hypotheses, every prime factor is right FBN and $Q_P$ is
the residue field $\kappa(P)=\operatorname{Frac}(R/P)$. Its normalized
rank is the integer
$\dim_{\kappa(P)}(M\otimes_R\kappa(P))$. A finitely generated
module over the domain $R/P$ is faithful exactly when it has positive
rank: a rank-zero module has a nonzero common annihilator for a finite
generating set, while an annihilator of a positive-rank module must
vanish after passage to the fraction field. By Nakayama's lemma,
positive fibre rank is also equivalent to $M_P\ne0$. Thus (3) is
exactly the usual Forster–Swan bound on the usual support:

$$
 \mu_R(M)\leq
 \sup_{P:\,M_P\ne0}
 [\dim_{\kappa(P)}(M\otimes_R\kappa(P))+\dim(R/P)].
$$

For a simple non-Artinian Noetherian domain satisfying the
principal-quotient hypothesis, the spectrum consists of zero and the
ring is not right FBN. Indeed, a nonzero nonunit $c$ gives the proper
essential right ideal $cR$, which cannot contain a nonzero ideal of a
simple ring. Normalized rank is ordinary integer division-ring rank.
For $M\ne0$, (3) consequently gives the Stafford-type rank-plus-one
bound $\mu_R(M)\leq\rho_0(M)+1$, including cyclicity at rank zero.
For a division ring, the FBN branch instead gives the exact rank.

More generally, for a simple non-Artinian matrix ring the same formula
is the strict normalized count $\lfloor\rho_0(M)\rfloor+1$; the
normalized rank can be fractional. A simple right Noetherian FBN ring
is Artinian: every regular element generates an essential right ideal,
which must be the whole ring, so every regular element is a unit and
the ring equals its simple Artinian Goldie quotient. For a simple
Artinian ring $R=M_s(D)$ and a module of composition length $t$, (3)
gives the exact answer $\mu_R(M)=\lceil t/s\rceil$. The lower bound
follows because a cyclic module has length at most $s$; grouping simple
summands into blocks of at most $s$ supplies that many generators.

The theorem also includes scalar extensions $R=A\otimes_k C$ that
satisfy its explicit ring hypotheses. In the
[tensor-content setting](tensor-content-generation.md), where $A$ is a
simple algebra with centre $k$ and $C$ is commutative, coefficient
extraction identifies every two-sided ideal with an extended ideal of
$C$. Thus $\operatorname{Spec}_2(R)$ identifies with
$\operatorname{Spec}(C)$ and $\operatorname{cldim}(R/pR)=\dim(C/p)$.
For these tensor rings, bilateral Noetherianity together with finite
integer right module dimension is one sufficient way to apply the
corollary. This recovers a two-sided-spectrum generator bound for such
rings without the tensor-localization hypotheses on maximal fibres.
It does not recover restrictions requiring generators to retain a
prescribed power of a particular element on their right; those are
separate affine assertions.

The finite-cover and FBN local-constancy ingredients are classical, as
attributed above. The proof uses the lower-rank affine input (5) to
handle faithful torsion and fractional ranks at the other prime factors.
It does not identify module Krull dimension with classical dimension,
prove a generator formula for arbitrary ordinal dimensions or finite
central fields, remove left Noetherianity from that input, or prove a
marked projective-comparison statement. Human review, formal
verification, agreement between formal and written statements, and
questions of originality are separate from this written argument.
