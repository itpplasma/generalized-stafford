# Structured places: avoidance by an arithmetic of endomorphisms

Mechanism from a blind Generator round (Codex, gpt-6.3-astra, low effort, 12 December 2026),
completed by the controller (Lemma 3). Applies to the
$\delta=1$ normal form of [RC8-G2](lane-RC8-G2-comaximal-first-gap.md).

**Question.** Which anchors $N$ have places that one choice of $n$ can avoid
all at once?

**Setting.** $R$ is a simple right Noetherian ring that is not Artinian.
Modules are right modules. $M$ is finitely generated, $N=cR\subseteq M$ is a
maximal submodule and $M/N$ is simple. Fix $y\in M\setminus N$,
$J=\{r:yr\in N\}$ and $\theta(j)=yj$. Then $y+n$ generates $M$ iff
$\theta_n(J)=N$, where $\theta_n(j)=yj+nj$
([RC8-G2 §0](lane-RC8-G2-comaximal-first-gap.md)). Put
$D=\operatorname{rad}N$, the intersection of the maximal submodules, and
$L=N/D$.

**Hypothesis (A).** There is a commutative Noetherian domain $A$ of Krull
dimension at most one (for example a principal ideal domain),
$A\subseteq\operatorname{End}_R(L)$, such that $L$ is a free $A$-module and
every maximal $R$-submodule of $L$ equals $\mathfrak mL$ for some maximal
ideal $\mathfrak m$ of $A$.

An element of $L$ is *primitive* if it lies in no $\mathfrak mL$. Under (A),
a primitive element lies in no maximal submodule of $L$. Since $N$ is cyclic,
every proper submodule of $L$ lies in a maximal one and $\operatorname{rad}N$
is superfluous in $N$, so any lift of a primitive element generates $N$.
The proofs below use only that a nonzero element of $A$ lies in finitely
many maximal ideals and the Chinese remainder theorem for finitely many of
them.

## 1. Affine avoidance

**Lemma 1.** Let $U\subseteq L$ be an $A$-submodule of infinite rank with
$U\not\subseteq\mathfrak mL$ for every maximal $\mathfrak m$. Then every
coset $b+U$ contains a primitive element.

*Proof.*
1. Choose $u\in U$ with $a=b+u\ne0$, and a finite coordinate summand $E\ni a$
   with $L=E\oplus F$. Let $\Sigma$ be the finite set of maximal ideals
   $\mathfrak m$ with $a\in\mathfrak mL$.
2. For $\mathfrak m\in\Sigma$ pick $v_{\mathfrak m}\in U\setminus\mathfrak mL$.
   Since $U/(\prod_\Sigma\mathfrak m)U\cong\bigoplus_\Sigma U/\mathfrak mU$,
   some $v_0\in U$ has $v_0\equiv v_{\mathfrak m}$ modulo
   $\mathfrak mU\subseteq\mathfrak mL$.
3. $U$ has infinite rank and $E$ finite rank, so some $h\in U$ has
   $\operatorname{pr}_F h\ne0$. For a suitable $c\in\prod_\Sigma\mathfrak m$,
   $v=v_0+ch$ satisfies $v\notin\mathfrak mL$ for $\mathfrak m\in\Sigma$ and
   $\operatorname{pr}_Fv\ne0$. Let $\Theta$ be the finite set of $\mathfrak m$
   with $\operatorname{pr}_Fv\in\mathfrak mF$.
4. Choose $s\in A$ with $s\equiv1$ modulo every $\mathfrak m\in\Sigma$ and
   $s\equiv0$ modulo every $\mathfrak m\in\Theta\setminus\Sigma$. Then
   $a+sv\in b+U$ is primitive:
   - $\mathfrak m\in\Sigma$: $a+sv\equiv v\not\equiv0$;
   - $\mathfrak m\in\Theta\setminus\Sigma$: $a+sv\equiv a\not\equiv0$;
   - otherwise, if $s\in\mathfrak m$ then $a+sv\equiv a\not\equiv0$, and if
     $s\notin\mathfrak m$ the $F$-component $s\operatorname{pr}_Fv$ is
     nonzero modulo $\mathfrak mF$. $\square$

## 2. The evaluation images

For $j\in R$, $Lj$ is an $A$-submodule because $A$ commutes with the
$R$-action.

**Lemma 2.** For $j\ne0$ and every maximal $\mathfrak m$ with
$\mathfrak mL\ne L$, $Lj\not\subseteq\mathfrak mL$.

*Proof.* $L/\mathfrak mL$ is a nonzero module over the simple ring $R$, so
its annihilator, a proper two-sided ideal, is $0$. $\square$

**Lemma 3.** Under (A), $Lj$ has infinite $A$-rank for every $j\ne0$.

*Proof.* $L\ne0$ is faithful, because $\operatorname{ann}_R(L)$ is a proper
two-sided ideal. If $L\cong A^r$ with $r<\infty$, then $R$ embeds in
$\operatorname{End}_A(A^r)=M_r(A)$ and satisfies a polynomial identity. A
simple PI ring is finite-dimensional over its centre (Kaplansky), hence
Artinian, a contradiction. So $L$ has infinite rank. The set
$\{r:\operatorname{rank}_ALr<\infty\}$ is a two-sided ideal: it is closed
under sums, under $r\mapsto rs$ (right multiplication by $s$ is $A$-linear)
and under $r\mapsto sr$ (since $Lsr\subseteq Lr$). It does not contain $1$,
so it is $0$. $\square$

## 3. Theorem

**Theorem 4.** Under (A), $M$ is cyclic.

*Proof.* $J\ne0$, since $J$ is a maximal right ideal and $R$ is not a
division ring. Take any $j\in J\setminus0$, $b=\theta(j)+D$ and $U=Lj$. Lemmas 2
and 3 give the hypotheses of Lemma 1, so some $l\in L$ makes $b+lj$
primitive. Lift $l$ to $n\in N$. Then $\theta_n(j)=yj+nj$ generates $N$,
so $\theta_n(J)=N$ and $(y+n)R=M$. $\square$

The anchor's top needs to have structured places. No count of places, no
size of the centre and no Krull dimension enter.

## 3b. Noncommutative structure

Generator round (Codex, gpt-6.3-astra, low), checked line by line by the
controller. $N$ is cyclic and 1-critical, $B$ is a principal right ideal
domain of right Krull dimension 1 with division ring of fractions $Q$, and:

- (B1) $B$ acts on $N$ on the left by $R$-endomorphisms, $N=\bigoplus_iBe_i$ is
  free, and $I\mapsto IN$ is a lattice isomorphism from right ideals of $B$
  to $R$-submodules of $N$;
- (B2) for $j\ne0$, $Q\otimes_BNj$ has infinite $Q$-dimension;
- (B3) every simple right $B$-module $T$ is infinite-dimensional over
  $\operatorname{End}_B(T)$ (for example, $B$ simple).

Then $u=\sum u_ie_i$ generates $N$ iff $\sum u_iB=B$.

**Theorem 5.** Under (B1)–(B3), every coset $b+Nj$, $j\ne0$, contains a
generator of $N$.

*Proof.* We may take $b\ne0$ (otherwise replace $b$ by a nonzero element of
$Nj$).
1. $N/bR$ has finite length, so finite-top compression gives
   $v_0\in Nj$ with $bR+v_0R=N$. With $bR=d_0N$, the coset
   $v_0+d_0(Nj)$ has infinite $Q$-rank, so it contains $v\notin Qb$, and still
   $bR+vR=N$.
2. Take a left-linear functional over $Q$ killing $v$ but not $b$, and clear
   a right denominator. This gives $\lambda(u)=\sum u_ic_i$, $c_i\in B$, with
   $\lambda(v)=0$, $d=\lambda(b)\ne0$ and $\lambda(IN)\subseteq I$.
3. If $b+av\in\mathfrak MN$ for a maximal right ideal $\mathfrak M$, then
   $d=\lambda(b+av)\in\mathfrak M$. So $B/\mathfrak M$ is one of the
   finitely many simple classes $T$ in $B/dB$. Put $D=\operatorname{End}_B(T)$,
   $W=\{t\in T:td=0\}$ (finite $D$-dimension), $\beta(t)=(tb_i)_i$ and
   $\nu(t)=(tv_i)_i$.
4. $bR+vR=N$ gives $\sum b_iB+\sum v_iB=B$, so
   $\ker\beta\cap\ker\nu=0$. By (B3), $\nu(T)$ has infinite $D$-dimension,
   because $\ker\nu$ embeds in $\operatorname{Hom}(B/v_iB,T)$. Take a
   complement $C$ of $U=W\cap\ker\beta$ in $W$ and a $D$-linear
   $A:W\to T$, zero on $C$, sending a basis of $U$ to elements with
   $\nu$-images independent modulo $\beta(C)$. Then $\beta+\nu A$ is
   injective on $W$.
5. Jacobson density on the finitely many classes gives one $a\in B$ with
   $ta=A(t)$ on each $W$. If $b+av\in\mathfrak MN$, the image $t\ne0$ of
   $1$ in $B/\mathfrak M\cong T$ satisfies $td=0$ and
   $\beta(t)+\nu(ta)=0$, a contradiction. Since $av\in Nj$, the element
   $b+av$ is the required generator. $\square$

Theorems 4 and 5 are complementary. In the commutative case (B3) fails,
because $A/\mathfrak m$ is one-dimensional over itself, and the Chinese
remainder theorem replaces density.

**Test.** $X=R_H/(z-1)R_H$ satisfies (B1)–(B3) with
$B=K[s^{\pm1};\theta]$, $s=wy^{-1}$ (DI-129). $B$ is simple because $\theta$
has infinite order. (B2) holds by the two-sided-ideal argument of Lemma 3.
The freeness of $X$ over $B$ is taken from the falsifier round and is
unchecked.

## 4. Test and scope

- In $R_H$, $N=P=R/(w-1)R$ satisfies (A) with $A=\mathbb F_p[T^{\pm1}]$,
  $T=q_1^{-1}z$, acting by $a\cdot es=e\,as$:
  - $\tau(T)=T$ makes this $R$-linear;
  - $P\cong S_H=K\otimes_{\mathbb F_p}A\otimes(\text{monomials }y^jx^i)$ is free;
  - the maximal submodules are $e\varphi(T)R$ ([RC14-P](lane-RC14-P-extensions-by-P.md), Lemma 5, Proposition 7 and Theorem 8, conditional on RC12-H §5 A1a step 2 and the Ore property of $C_z$);
  - $\operatorname{rad}P=\bigcap_\varphi e\varphi(T)R=0$.

  Under the same conditions, Theorem 4 recovers RC14-P Corollary 9 for
  simple tops without the shift $y^N$.
- **Counterexample template.** A non-cyclic $M$ of the normal form needs an
  anchor that admits no $A$ as in (A). In $\mathbb F_2[T]$ the coset
  $T+(T^2+T+1)\mathbb F_2[T]$ contains no unit, but there
  $U=(T^2+T+1)A$ lies in a place, which Lemma 2 excludes in a simple ring.
- **Relation to the function-field dichotomy** ([W23-C](lane-W23-C-function-field-dichotomy.md), CF-55).
  Its structured side uses pencils over a commutative subring of $D_N$.
  Theorem 4 instead uses the Chinese remainder theorem over a PID inside
  $\operatorname{End}_R(L)$ and needs no infinite field. Its rigid side,
  $N$ twin-rigid with $D_N=Z(R)$, is where (A) has no candidate $A$ beyond
  the centre, so it is the natural home of a counterexample.
- **(A) is not necessary** (falsifier round, Codex gpt-6.3-astra, low; unchecked except the first point).
  - $N=P\oplus P$ is cyclic, with generator $(e,ex)$: $(e,ex)(w-1)=(0,e(\tau^{-1}(x)-x))$
    generates $0\oplus P$ by RC14-P Lemma 5, because the content of
    $\tau^{-1}(x)-x$ is 1.
  - Its places are the kernels of $(a,b)\mapsto\alpha a+\beta b$ modulo
    $\varphi$, with $[\alpha:\beta]\in\mathbb P^1(\mathbb F_p[T]/\varphi)$, so
    no $A$ satisfies (A).
  - Avoidance still holds, by separating supports with $(ey^n,ey^{2n})$.
  - The natural extension (A$_r$) has $L/\mathfrak mL$ of finite length and every
    place containing some $\mathfrak mL$. It needs an element whose image
    generates every $L/\mathfrak mL$, which the rank-one Chinese remainder
    step does not give.
  - The same round found no counterexample at the anchors $x+z-1$ ($R/dR$
    simple), $w-(1+x)$ (simple, given finite length over $S_H$) and
    $w-z-1$ ((A) with $A=\mathbb F_p[T^{\pm1}]$). All three are unchecked.
- **Rigid side** (blind Generator round 2, Codex gpt-6.3-astra, low; controller-checked). Let $N$ be cyclic and 1-critical.
  - If $\operatorname{rad}N\ne0$, then (G) holds by finite-top compression: $N/\operatorname{rad}N$ has finite length, and $St$
    has infinite $\operatorname{End}(S)$-rank for each simple $S$. This is already
    in [finite-top compression](intrinsic-finite-top.md) and DI-52, so it is not new.
  - If $\operatorname{rad}N=0$, the bad set $\{h:htR\ne N\}$ is *thick*: it contains a
    translate of every finite subset of every nonzero submodule $L$. Choose
    maximal $M_i\not\supseteq L\cap M_1\cap\dots\cap M_{i-1}$. Then
    $L\to\bigoplus_iN/M_i$ is onto, and one $l$ puts each $a+l+f_i$ into
    $M_i$. By an invariant mean on $(N,+)$, a thick set lies in no finite
    union of cosets of infinite-index subgroups (DI-128). So no
    finite-union bound on bad choices exists, with or without twin-rigidity.
  - The gap is therefore the anchors with $\operatorname{rad}N=0$ that admit
    no $A$ as in (A). In $R_H$, every $R/(w-\lambda m)R$ with $m$ a monomial
    and $\lambda\in K^\times$ admits $A=\mathbb F_p[(\kappa z)^{\pm1}]$. Here
    $\sigma=(\text{conjugation by }m)\circ\tau^{-1}$ fixes $\kappa z$ for a
    monomial $\kappa$, because $M-I$ is unimodular. Whether $A$ also gives
    freeness and places $\mathfrak mL$ is unchecked.
- **(A$_r$): a determinantal criterion** (Generator round, Codex gpt-6.3-astra, low; controller-checked in outline).
  - Suppose a free $A$-module $Q$ with commuting $R$-action and $F$-independent
    $A$-linear $R$-maps $f_1,\dots,f_r:L\to Q$, $F=\operatorname{Frac}A$, satisfy the
    following outside finitely many $\mathfrak m$: independence of the
    $f_i(x)$ modulo $\mathfrak m$ implies that $x$ generates $L/\mathfrak mL$.
    Then $b+Lj$ contains a generator.
  - Proof sketch:
    - every nonzero $F$-combination $f$ has $\dim_F\operatorname{span}f(Lj)=\infty$,
      since otherwise $R$ would act faithfully on a finite-dimensional $F$-space;
    - a wedge-derivative argument then gives $r$ fresh coordinates with
      nonzero maximal minor $\Delta$;
    - the finitely many places containing the minor ideal of $x$ are
      generated by finite-top compression, and the Chinese remainder
      theorem with $s$ makes $s^r\Delta$ nonzero at all other places.
  - This covers $L=P^r$, with the projections as $f_i$ and minors
    $a_ib_j-a_jb_i$ for $r=2$.
  - First gap: producing the fixed $f_i$ from fibrewise isotypic tops alone.
- **(A) is too narrow even at a radical-zero 1-critical anchor** (falsifier round 3, Codex gpt-6.3-astra, low; unchecked).
  - $X=R/(z-1)R$ has $\operatorname{End}_R(X)=B=K[s^{\pm1};\theta]$ with
    $s=wy^{-1}$, which matches the lattice of [RC12-H §2](lane-RC12-H-heisenberg-modules.md#2-the-cyclic-module-xr_hz-1r_h).
  - Its places are the $fB$, $f$ irreducible, and $\operatorname{rad}X=0$.
  - No commutative $A$ satisfies (A) or (A$_r$): every $a\in A$ would act locally
    algebraically over $\mathbb F_p$ on $B/(s-1)B\cong K$, which a pole-tracking
    argument excludes.
  - Yet $X$ is avoidable: RC12-H §3, and directly with $H=y^N$, where
    $z$-interpolation extracts one monomial term.
  - So the structure at $R_H$ anchors is a principal right ideal domain of
    endomorphisms, commutative for $P$ and skew Laurent for $X$. A
    noncommutative form of Theorem 4 is the natural next statement.
  - The same round found that $R/((w-1)R+(x-1)R)=0$, that
    $R/((w-1)R\cap(w-y)R)\cong P\oplus P$, and that every nonzero submodule
    of $P$ is $e\psi(T)R\cong P$.
  - $w^2-y$ has the fixed element $q_1^3q_2T^5$, with its places unclassified.
    $w-(1+x+y)$ and $(w-1)(z-1)-x$ remain open.
- **Remaining $R_H$ anchors** (falsifier round 4, Codex gpt-6.3-astra, low; unchecked except the RC12-H inputs).
  - $R/(w^2-y)R$ has radical 0, places $e\varphi(U)R$ with $U=q_1^3q_2T^5$, and
    $\operatorname{End}=\mathbb F_p[U^{\pm1}]$, so it is structured.
  - $R/(w-(1+x+y))R$ and $R/((w-1)(z-1)-x)R$ are simple, with
    $\operatorname{End}=\mathbb F_p$ (a height argument with the irrational
    eigenvaluation of $M$). Simple anchors are trivially avoidable.
  - The conjecture that every cyclic 1-critical $R_H$-module has infinite
    $D_N$ stays open. Its first gap is a uniform finite support for the
    twisted iterates of one dual vector. No twin-rigid 1-critical anchor in
    $R_H$ is known.
- **Rigid anchors are structured by subrings of $R$** (Generator and falsifier rounds 5, Codex gpt-6.3-astra, low; controller-checked in outline).
  - $\operatorname{rad}X'=0$ for the rigid module $X'$ of
    [W23-C Theorem 3](lane-W23-C-function-field-dichotomy.md#3-a-rigid-1-critical-module).
    It has infinitely many pairwise non-isomorphic simple quotients, while
    $\operatorname{rad}\ne0$ would make them factor through one finite-length
    quotient. So $X'$ is a radical-zero anchor with $D_{X'}=\mathbb F_p$ at
    which (G) holds, and endomorphism structure is not necessary.
  - (S4): suppose a commutative domain $\Lambda\subseteq R$ is normalised by a
    group $U$ of units with $R=\sum_{u\in U}u\Lambda$, every simple quotient
    of $N$ has positive generic $\Lambda$-rank, the orbit lines are
    preserved by an element acting with infinite order, and
    $\operatorname{Frac}\Lambda$ is imperfect. Then (G) holds, by Zariski
    density of twisted coefficient vectors and one nonzero minor. This is
    the chart and orbit-separation mechanism of PR-26 and PR-49 in another
    form, so it is not new.
  - Further facts:
    - $R/(I\cap J)$ is never 1-critical for incomparable 1-critical $R/I$,
      $R/J$;
    - every 1-critical quotient of $X\oplus X$ is $\cong X$ when $D_X$ is the
      prime field.
  - Conclusion: at $\delta=1$, G2 is settled at every anchor whose places are
    organised by an endomorphism PID (UM-31, UM-33) or by a chart (PR-26,
    PR-49), and at every anchor with nonzero radical. The universal gap is
    a radical-zero 1-critical anchor in a ring with neither structure
    (DI-131).
- **Open (first gap).** A dichotomy: either $L$ satisfies (A), or (A) fails
  in a way that admits counting or generic avoidance. No implication from
  the failure of (A) to sparse places is known. The relaxations to $L$
  projective but not free, and to places $\mathfrak mL$ only up to a
  finite-length correction, are open.
