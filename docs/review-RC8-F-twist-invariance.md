# Proof audit RC8-RF2 of the twist-invariance candidate for $R_2$

```text
TASK / MODE: RC8-RF2 / REVIEW
AUDIT KIND: proof
VERDICT: REPAIR
REVIEWED SCOPE: docs/lane-RC8-F-twist-invariance.md and
  research/lane_RC8_F_twist_matrix.py at commit
  e6b7395b3da113b2092266695d1514b9acada9b8; the cited parts of
  docs/lane-RC7-F-obstructions-and-testbeds.md (Sections 1, 4.2, Theorem 5,
  Theorem 6(2)) and docs/lane-W34-L-skew-laurent.md (whole note).
FIRST BAD BRIDGE: Lemma 4(3), equation (4): from the isomorphism
  sigma^ : S^_{C^T omega} -> S^_omega the proof concludes
  P^sigma (x) S^_omega = P (x) S^_{C^T omega}, hence
  Delta(P^sigma) = C^{-T} Delta(P). The map p (x) x -> p (x) sigma^^{-1}(x)
  is not balanced for P^sigma. The correct rule is
  Delta(P^sigma) = C^T Delta(P).
EVIDENCE: Sections 1-8 below.
REPLACEMENT ARGUMENT: Section 3 below (complete).
CONDITIONAL SUFFIX THAT SURVIVES: everything. Theorem 1 uses the rule only
  through invariance of Gamma under a matrix, and A^T Gamma = Gamma is
  equivalent to A^{-T} Gamma = Gamma. Theorem 1 and Corollary 2 hold after the
  repair, conditional on the Krull-dimension premise of Lemma 6.
UNNECESSARY DEPENDENCIES: Section 9.
NON-CLAIMS: W34-L was read for the three cited passages only. Its finite-list
  part and the implication G3 => G2 => G1 were not audited. The
  McConnell-Pettit theorem was not checked against the source.
REOPENING CONDITION: none for the route. The verdict becomes PASS when the
  repairs of Sections 3 and 8 are applied and the premise of Lemma 6 is
  checked at its source (Section 10).
```

Notation as in the candidate: $A=M_3$, $\tau(u^a)\in K^\times u^{Aa}$,
$P^\sigma$ is $P$ with $p\cdot_\sigma s=p\,\sigma(s)$, $\hat S_\omega$ the
completion, $\Delta(P)$ the set of $\omega\ne0$ with
$P\otimes_{S_L}\hat S_\omega\ne0$.

| Scope | Verdict |
| --- | --- |
| 1. Lemma 3 | PASS |
| 2. Lemma 4 | parts (1), (2), (4) PASS, part (3) REPAIR |
| 3. Transformation rule | REPAIR |
| 4. Lemma 5 | PASS |
| 5. Theorem 1 | PASS after the repair of scope 3, conditional on Lemma 6 |
| 6. Corollary 2 | PASS for G3 and both displayed statements, REPAIR for the G2, G1 sentence of the introduction |
| 7. Sidedness, conventions, indices | PASS apart from scope 3 |
| 8. Reader pass | REPAIR |

## 1. Lemma 3: PASS

- Product: for $a+b=w$ with supports bounded above by $M_1,M_2$,
  $\langle\omega,a\rangle\ge\langle\omega,w\rangle-M_2$ leaves finitely many
  $a$. For level $c$, $\langle\omega,a\rangle\ge c-M_2$ and
  $\langle\omega,b\rangle\ge c-M_1$ leave finitely many pairs. Both bounds
  hold, and a support that is finite above every level is bounded above.
- Unit: $g\in S_L$ is a finite sum, so $h=-(cu^a)^{-1}(g-cu^a)$ is finite with
  weights at most $-\delta<0$. Only $n\le|c|/\delta$ contribute above level
  $c$, so $\sum_n h^n\in\hat S_\omega$.
- The note claims and uses no flatness. Lemma 4(1) needs only right exactness
  of the tensor product, and Theorem 1 never applies $\Delta$ to a submodule.

## 2. Lemma 4: (1), (2), (4) PASS, (3) REPAIR

- (1), (2): correct. The planes are $(a-a')^\perp$ with
  $a-a'\in\mathbb Z^3\setminus0$, finitely many because the $g_i$ are finitely
  many finite sums. In Theorem 1 the generators of $P$ are killed by nonzero
  elements because $S_L$ is a domain.
- (4), truncation: $r=1-g=\sum_ig_i(\hat s_i-s_i)$ is an element of $S_L$
  whose terms all have weight below $\max_i\operatorname{wt}(g_i)-N<0$. Valid.
- (4), compactness: each $g_\omega$ has a finite support, so the gap is
  continuous in $\omega$, and finitely many neighbourhoods cover the sphere.
  $\delta$ is half the least gap and $D$ the largest support diameter. Valid.
- (4), norm reduction: $\langle w,a-a'\rangle\ge\delta|w|$ and $|a-a'|\le D$
  give (5). The induction runs over the nonnegative integers $|w|^2$, the
  base set $|w|\le D^2/(2\delta)$ contains $w=0$, and the coefficients lie in
  the central field $L$. Valid.
- (4), contradiction: $\operatorname{ann}(E)$ is a proper two-sided ideal of
  the simple ring $S_L$, so $S_L$ embeds in $\operatorname{End}_L(E)$. Valid.
  Simplicity of $S_L$ follows from the character argument of RC7-F Theorem 5
  because $q_1,q_2,q_3$ stay multiplicatively independent in $L=K(v)$.
- (3): false as stated, see Section 3.

## 3. Transformation rule: REPAIR

Independent computation. $\sigma$ maps a series supported on $X$ to one
supported on $CX$, and $\langle\eta,Ca\rangle=\langle C^T\eta,a\rangle$, so
$\hat\sigma:\hat S_{C^T\eta}\to\hat S_\eta$ is a ring isomorphism (as in the
candidate). A map $P^\sigma\otimes\hat S_\omega\to P\otimes\hat S_{\omega'}$,
$p\otimes x\mapsto p\otimes\psi(x)$, is balanced only if

$$
p\,\sigma(s)\otimes\psi(x)=p\otimes\psi(sx),\quad\text{that is }\psi|_{S_L}=\sigma .
$$

Hence $\psi=\hat\sigma$ with domain $\hat S_\omega$, so $C^T\eta=\omega$ and
$\omega'=\eta=C^{-T}\omega$. The candidate uses $\psi=\hat\sigma^{-1}$, which
is balanced for $P^{\sigma^{-1}}$.

Replacement text for Lemma 4(3) and its proof:

> 3. For $\sigma\in\operatorname{Aut}(S_L)$ with $\sigma(L)=L$ and
>    $\sigma(u^a)\in L^\times u^{Ca}$, $C\in GL_3(\mathbb Z)$:
>    $\Delta(P^\sigma)=C^{T}\Delta(P)$.
>
> (3) $\sigma$ maps a series supported on $X$ to one supported on $CX$, and
> $\langle\eta,Ca\rangle=\langle C^T\eta,a\rangle$, so $\sigma$ extends to a
> ring isomorphism $\hat\sigma:\hat S_{\omega}\to\hat S_{C^{-T}\omega}$. The
> maps $p\otimes x\mapsto p\otimes\hat\sigma(x)$ and
> $p\otimes x'\mapsto p\otimes\hat\sigma^{-1}(x')$ are balanced, since
> $p\sigma(s)\otimes\hat\sigma(x)=p\otimes\hat\sigma(sx)$, and inverse to each
> other. Hence
> $P^\sigma\otimes_{S_L}\hat S_\omega\cong P\otimes_{S_L}\hat S_{C^{-T}\omega}$
> and $\omega\in\Delta(P^\sigma)\iff C^{-T}\omega\in\Delta(P)$.

Replacement text for Theorem 1, step 4:

> 4. By Lemma 4(1),(3) with $C=A$, $\Gamma=\Delta(P)$ satisfies
>    $A^{T}\Gamma=\Gamma$. By Lemma 4(2),(4) it is nonempty and lies in
>    finitely many rational planes. $A^{T}$ has characteristic polynomial
>    $t^3-t-1$, irreducible with discriminant $-23$. Lemma 5 gives a
>    contradiction.

Exact instance against the candidate's rule. $P=S_L/(1+u_1)S_L$,
$\omega=e_3$. In $\hat S_{e_3}$ the top $u_3$-degree component of $(1+u_1)x$
is $(1+u_1)$ times that of $x$, and $1+u_1$ is not a unit of the quantum torus
in $u_1,u_2$, so $e_3\in\Delta(P)$. $P^\tau\cong S_L/\tau^{-1}(1+u_1)S_L$ with
$\tau^{-1}(u_1)=u_3u_1^{-1}$, so
$\Delta(P^\tau)\subseteq(-1,0,1)^\perp$ by Lemma 4(2). $A^{-T}e_3=(1,0,0)$ is
not in that plane. $A^{T}e_3=(0,1,0)$ is.

Computer-algebra spot check (sympy, exact): for the support
$\{0,e_1,e_3,(1,2,0),(-1,1,3)\}$ of $g$ and 100 integer
$\omega\in\operatorname{Trop}(g)$, $A^T\omega\in\operatorname{Trop}(\tau^{-1}g)$
in 100 cases and $A^{-T}\omega\in\operatorname{Trop}(\tau^{-1}g)$ in 9.

Comparison with the script. The script runs and passes. It checks
$T=A^{-T}$ for the exponent action $T$ of $\tau$ on $(q_1,q_2,q_3)$, recomputed
here from (9)-(11): $u^au^b=q^{a\times b}u^bu^a$ and
$(Aa)\times(Ab)=\det(A)A^{-T}(a\times b)$. That statement is correct and is a
different one: it is not the transformation rule of $\Delta$, which the script
does not test. The Scope section of the candidate describes the script
correctly. $A^T$ and $A^{-T}$ both have irreducible characteristic polynomial
with discriminant $-23$ ($t^3-t-1$ and $t^3+t^2-1$).

## 4. Lemma 5: PASS

- (1): a rational $n$ orthogonal to one eigenvector is orthogonal to its
  Galois conjugates, a basis of $\mathbb C^3$.
- (2): $\rho^k$ is a unit algebraic integer, so rational forces
  $\rho^k=\pm1$ and $\rho=\pm1$. Then $[\mathbb Q(\rho^k):\mathbb Q]=3$, the
  roots $\rho^k,\mu^k,\bar\mu^k$ are distinct, and $B^k|_W$ has nonreal
  eigenvalues. Negative $k$ follow from positive $k$.
- (3): $|\rho||\mu|^2=1$ and $|\rho|\ne1$. $\Gamma$ and the planes are
  unchanged under $B\mapsto B^{-1}$. Planes are closed cones, so the limit
  $\alpha e_\rho$ lies in $n_i^\perp$.
- (4): $W\not\subseteq n_i^\perp$ by (1), infinitely many indices
  $k\in\mathbb Z$ and finitely many lines give $k\ne k'$ with
  $B^{k'}\omega=cB^k\omega$. Distinctness of the points is not needed.

The argument covers every iterate and every finite family of rational planes.

## 5. Theorem 1: PASS after Section 3, conditional on Lemma 6

- Step 1: $\tau^{-1}(f(v))$ is a nonzero element of $K[v^{\pm1}]$ since
  $\tau^{-1}(v)=(1+q_3)^{-1}v$ and $\tau^{-1}(K)=K$.
- Step 2: $\varphi(n)h=\varphi(n\tau(h))$ is the stated rule. The extension to
  $P$ is well defined, injective because $N/T$ is torsion-free over
  $K[v^{\pm1}]$, and semilinear over $S_L$.
- Step 3, surjectivity: $\varphi(P)$ is an $S_L$-submodule,
  $\varphi:P^\tau\to\varphi(P)$ is $S_L$-linear and bijective, twisting
  preserves the submodule lattice, and a submodule of full finite length is
  the whole module. The count is a length over $S_L$, not a dimension over a
  field on which $\tau$ acts, so it is valid.
- Step 4: valid with $A^T$ (Section 3).
- Last assertion: a nonzero $f(v)\in S_2$ with $Nf=0$ contradicts
  $\operatorname{ann}_{S_2}(N)=0$. "Faithful" must be read over $S_2$.
- Lemma 6: the chain argument is correct. Its premise
  $\operatorname{Kdim}S_L=1$ is unverified (Section 10).

## 6. Corollary 2: PASS for the displayed statements

Checked in W34-L for $C=S_2$, a noncommutative Noetherian domain:

- "Leading coefficients" uses right Noetherian $R$ and $C$, right Ore for
  regular elements of $R$, and simplicity of $R$ for (2). $J$ is a right
  ideal, and $b\sigma^k(a)\notin J$ exists because $J\ne C$.
- "A regular coefficient in the ideal" uses the right quotient ring $Q$ of
  $C$, common right denominators, $Q$-length, simplicity of $R$ in
  $1=\sum_jp_jtq_j$, and Jacobson density. No commutation of coefficients and
  no two-sided ideal of $C$ inside an essential right ideal is used.
- The descent paragraph up to (7) and the section "A faithful torsion
  module" give: if $I\ne R_2$, then $N=\sum_{0\le j<m}\bar1y^jS_2$ is nonzero,
  finitely generated, Goldie-torsion (generators killed by $\tau^{-j}(c)$,
  right Ore), $Ny\subseteq N$, and any nonzero two-sided ideal
  $J\subseteq\operatorname{ann}_{S_2}(N)$ gives $\bar1\,\tau^j(J)=0$ for
  $j\ge0$ and $\bar1=0$ by simplicity of $R_2$. Theorem 1 supplies
  $J=f(v)S_2$, two-sided because $f(v)$ is central.
- Quantifiers: W34-L fixes an arbitrary single input $d,f,t$ with $d$ regular
  and $t\ne0$. $t=ad\ne0$ because $d$ is regular. $f=0$ gives the last
  statement.

REPAIR: the introduction claims "no counterexample to G3, G2 or G1". The note
proves G3 only. Replace by "so $R_2$ satisfies G3, hence G2 and G1 by
[the implications cited in W34-L, with item]" or cut "G2 or G1".

## 7. Sidedness, conventions, indices: PASS apart from Section 3

- $ys=\tau(s)y$ gives $sy=y\tau^{-1}(s)$ and $(ns)y=(ny)\tau^{-1}(s)$.
- $P^\sigma$ is a right module: $p\sigma(st)=p\sigma(s)\sigma(t)$.
- All modules, ideals, Ore conditions and Krull dimensions are right-sided
  throughout, in the candidate and in the cited steps of W34-L. $R_2$ and
  $S_2$ are Noetherian domains on both sides (RC7-F Theorem 5).
- $A$ has the exponent vectors of $\tau(u_i)$ as columns, recomputed from
  (10). $\det(tI-A)=t^3-t-1$, discriminant $-23$.
- $\sum_{j<m}$ means $0\le j<m$.

## 8. Reader pass: REPAIR

1. Corollary 2 proof: $v$ denotes both the central variable and $1+I$.
   Write $\bar1$ for $1+I$.
2. Lemma 4(2) proof: "The inclusion in planes is (2)" refers to equation (2)
   inside part (2). Write "is the inclusion in equation (2)".
3. Notation: add "regular, Goldie-torsion, $1$-critical, G1-G3 and Kdim are
   as in RC7-F Section 1. A module is faithful over $S_2$ if its annihilator
   in $S_2$ is zero." Theorem 1: "faithful" to "faithful over $S_2$".
4. Corollary 2 proof: replace "Theorem 1 with $\varphi(n)=ny$ excludes it" by
   "Theorem 1 with $\varphi(n)=ny$ gives a nonzero central $f(v)$ with
   $Nf=0$, contradicting $\operatorname{ann}_{S_2}(N)=0$".
5. Process wording: cut "as recorded in the inputs" and "The falsification
   target recorded for the testbed".
6. Lemma 4 strategy sentence: "which simplicity forbids" to "which simplicity
   of $S_L$ forbids".

Strategy sentences are present for Lemma 4, Lemma 5 and Theorem 1. The other
proofs are a few lines.

## 9. Unnecessary dependencies

- Lemma 4(4): $E$ need not be simple. Any nonzero cyclic quotient works.
- The script's check $T=A^{-T}$ and the irreducibility of the characteristic
  polynomial of $A^k$ for $k\le60$ are not used by the proof.
- The "in particular" of Theorem 1 is not used by Corollary 2, which applies
  the main statement to an $S_2$-module that is not an $R_2$-module.

## 10. Unverified external premises

- **McConnell-Pettit 1988** (J. London Math. Soc. 38, 47-55), used in
  Lemma 6 and cited in RC7-F Theorem 6(2) without an item number. Not checked
  against the source. To check: (a) the item stating that the right Krull
  dimension of a quantum torus $k_\lambda[\mathbb Z^n]$ equals the largest
  rank of a subgroup $H\le\mathbb Z^n$ with $k_\lambda H$ commutative,
  (b) that it holds for an arbitrary base field, here $L=K(v)$ of
  characteristic $p$, (c) the item number for the citation ledger. The
  hypothesis itself holds: $u^au^b=q^{a\times b}u^bu^a$ and
  $q^{a\times b}=1$ only for $a\times b=0$, so no rank-two subgroup is
  commutative and the value is $1$.
- **G3 implies G2 and G1** for simple right Noetherian rings (W34-L theorem
  statement and its linked notes): not audited here, needed only for the
  sentence in the introduction.
