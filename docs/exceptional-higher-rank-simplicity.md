# Canonical simplicity for the higher-rank exceptional reflection groups

**Theorem.** Let $W$ be a non-Coxeter exceptional irreducible complex
reflection group of rank $n\geq3$, in its reflection representation
$\mathfrak h$. Thus
\[
W\in\{G_{24},G_{25},G_{26},G_{27},G_{29},G_{31},G_{32},G_{33},G_{34}\}.
\]
Put $X=(\mathfrak h\oplus\mathfrak h^*)/W$ and $c_*(s)=-1/2$ on
**every** reflection class. The canonical zero-period quantization
\[
A_0\cong U=eH_{1,c_*}(W)e
\]
is simple and has no nonzero finite-dimensional unital modules.

## 1. Conventions and the canonical parameter

We use the algebra, PBW filtration, standard modules, and character
conventions of the [rank-two dossier, §§1–2](exceptional-rank-two-simplicity.md#1-algebra-and-character-conventions).
In particular, $\langle\alpha_s,\alpha_s^\vee\rangle=2$,
$[y,x]=\langle y,x\rangle-\sum_s c(s)\langle y,\alpha_s\rangle
\langle\alpha_s^\vee,x\rangle s$, and $e=|W|^{-1}\sum_{w\in W}w$.
The unit of $U$ is $e$. The eigenvalue $\lambda_s$ below is on
$\mathfrak h^*$, whereas the matrix generators used in the computations
act on $\mathfrak h$.

The canonical-parameter argument in that dossier is independent of rank.
Its symplectic-reflection coefficient is $c_D=-2c$, so $c_*$ gives
$c_D(s)=1$. On a hyperplane stabilizer $C_m=\langle s\rangle$, the
local period element is $(1+s+\cdots+s^{m-1})/m=e_m$.
Its traces in nontrivial characters vanish, and
$H^2(X^{\mathrm{reg}},\mathbb C)=0$ removes the remaining period coordinates.
Thus the parameter is zero period, including when reflections have order
three and their two nonidentity powers lie in different classes.
The precise references are [Losev, §3.6, Lemma 3.16 and Proposition 3.17,
pp.24–26](https://arxiv.org/abs/1605.00592v4), and
[Losev–Mason-Brown–Matvieievskyi (LMM), (4.14)–(4.16), p.56,
and Definition 5.1, p.68](https://arxiv.org/abs/2108.03453v4).

For $\tau\in\operatorname{Irr}W$, fix
\[
E=\sum_{i=1}^n x_i y_i+\frac n2+\sum_s\frac{s}{1-\lambda_s},\qquad
h_\tau=\frac n2+\frac1{\dim\tau}\sum_s\frac{\chi_\tau(s)}{1-\lambda_s}.
\]
Then $[E,x]=x$ and $[E,y]=-y$. For the invariant degrees $d_i$, set
\[
D_W(t)=\prod_{i=1}^n(1-t^{d_i}),\qquad
f_\tau(t)=\frac1{|W|}\sum_{g\in W}
\frac{\chi_\tau(g)D_W(t)}{\det(1-tg|_{\mathfrak h^*})},\qquad
P_\tau(t)=t^{h_\tau}f_\tau(t).
\]
Molien averaging gives $\operatorname{ch}_E(e\Delta(\tau);t)=P_\tau(t)/D_W(t)$.
There is no conjugation of $\chi_\tau$ in this formula and no arbitrary
grading shift of a module's fixed Euler character.

## 2. Repair of the degree obstruction

The integral-weight hypothesis of the rank-two degree lemma cannot be
carried over literally. In $G_{24}$, a dimension-eight standard has
$h_\tau=3/2$ and fake-degree valuation $4$, so $P_\tau$ starts at
$t^{11/2}$. Other lowest weights can be negative. The needed positivity
concerns the exponents of $P_\tau$, rather than $h_\tau$ alone.

**Lemma (rational Euler weights).** Suppose every $h_\tau\in\mathbb Q$,
every $f_\tau\in\mathbb Z[t]$, and every exponent of every $P_\tau$
lies in $[0,b]$, where $b<\sum_i d_i$. Then $eM=0$ for every
finite-dimensional $H_{1,c_*}(W)$-module $M$, and $U$ has no nonzero
finite-dimensional unital modules.

**Proof.** Choose $L\geq1$ clearing all denominators of the $h_\tau$.
The substitution $t=u^L$ gives
\[
Q_\tau(u)=u^{Lh_\tau}f_\tau(u^L)\in\mathbb Z[u],\qquad
D_L(u)=\prod_i(1-u^{Ld_i}),\qquad
\deg Q_\tau\leq Lb<\deg D_L.
\]
As proved in the [rank-two dossier, §3](exceptional-rank-two-simplicity.md#3-the-degree-obstruction),
a finite-dimensional $M$ belongs to category $\mathcal O$, and
$[M]=\sum_\tau a_\tau[\Delta(\tau)]$ with $a_\tau\in\mathbb Z$.
This uses [GGOR, Corollary 2.16 and Theorem 2.19, p.8](https://arxiv.org/abs/math/0212036v4),
without assuming a standard filtration or nonnegative coefficients.
Every simple is a quotient of a standard, so the generalized Euler spectrum
of $M$ lies in $L^{-1}\mathbb Z$. Exactness of $e$ and additivity give
\[
\operatorname{ch}_E(eM;u^L)=\frac{Q(u)}{D_L(u)},\qquad
Q=\sum_\tau a_\tau Q_\tau\in\mathbb Z[u].
\]
The left side is a Laurent polynomial. Since $D_L(0)=1$, it has no
negative exponents; consequently $D_L\mid Q$. The strict degree bound
forces $Q=0$. Actual character coefficients are generalized eigenspace
dimensions, hence $eM=0$, without any diagonalizability assumption.
The right-module finiteness of $He$ over $U$ and the induction
$He\otimes_U N$ from the same dossier then exclude a nonzero
finite-dimensional $U$-module $N$. No Morita equivalence is needed. $\square$

## 3. Full-group data

In the reflection column, $o[k]\times r$ means $r$ classes of order-$o$
reflections, each of size $k$. The interval $[a,b]$ bounds all exponents
of all Euler-shifted $P_\tau$. The last column counts proper **nontrivial**
parabolic conjugacy classes; it excludes both $1$ and $W$.

| Group; rank | Order | Degrees | Reflection classes | # standards | $L$ | $[a,b]$; decisive comparison | Proper classes |
|---|---:|---|---|---:|---:|---|---:|
| $G_{24}$; 3 | 336 | 4,6,14 | 2[21] | 12 | 2 | [11/2,37/2]; 37/2<24 | 3 |
| $G_{25}$; 3 | 648 | 6,9,12 | 3[12]×2 | 24 | 2 | [13/2,41/2]; 41/2<27 | 3 |
| $G_{26}$; 3 | 1296 | 6,12,18 | 2[9], 3[12]×2 | 48 | 2 | [15/2,57/2]; 57/2<36 | 5 |
| $G_{27}$; 3 | 2160 | 6,12,30 | 2[45] | 34 | 2 | [15/2,81/2]; 81/2<48 | 5 |
| $G_{29}$; 4 | 7680 | 4,8,12,20 | 2[40] | 37 | 1 | [8,36]; 36<44 | 9 |
| $G_{31}$; 4 | 46080 | 8,12,20,24 | 2[60] | 59 | 1 | [8,56]; 56<64 | 7 |
| $G_{32}$; 4 | 155520 | 12,18,24,30 | 3[40]×2 | 102 | 1 | [12,72]; 72<84 | 5 |
| $G_{33}$; 5 | 51840 | 4,6,10,12,18 | 2[45] | 40 | 2 | [21/2,79/2]; 79/2<50 | 11 |
| $G_{34}$; 6 | 39191040 | 6,12,18,24,30,42 | 2[126] | 169 | 2 | [18,114]; 114<132 | 22 |

All 525 standards satisfy the lemma. Exact cyclotomic calculations check
classwise divisibility of $D_W$ by the determinant denominator, integral
nonnegative fake-degree coefficients, $f_\tau(1)=\dim\tau$, character
orthogonality, and $\sum_\tau(\dim\tau)^2=|W|$.
Matrix determinants check every exterior-power coefficient, including the
middle powers in ranks at least four. These are exact polynomial identities,
rather than truncated power-series fits.

## 4. Repair by essential-slice induction

Proper parabolics need not have rank at most two: $G_{29}$ already has
$B_3$ and $G(4,4,3)$, while $G_{32}$ contains $G_{25}$ and $G_{34}$
contains $G_{33}$. Each slice is tested in its essential representation
$\mathfrak h/\mathfrak h^P$, with the fixed Weyl directions removed.
Otherwise the finite-dimensional test would be vacuous.
Its parameter is the literal restriction of $c_*$; splitting reflection
classes in a subgroup leaves the value $-1/2$ on each resulting class.

The following census comes from [Krishnasamy–Taylor, Tables 4,6,8–11,
pp.19–21](https://arxiv.org/abs/1712.09563v1).
Here $+$ and powers denote direct products, primes distinguish embeddings,
and $C_3=G(3,1,1)$. Their $L_1,L_2,L_3,K_5$ are respectively
$C_3,G_4,G_{25},G_{33}$ in this notation.

| Group | Rank-one and rank-two parabolics | Higher-rank proper parabolics |
|---|---|---|
| $G_{24}$ | $A_1,A_2,B_2$ | — |
| $G_{25}$ | $C_3,C_3^2,G_4$ | — |
| $G_{26}$ | $A_1,C_3,A_1+C_3,G_4,G(3,1,2)$ | — |
| $G_{27}$ | $A_1,A_2,A_2',B_2,I_2(5)$ | — |
| $G_{29}$ | $A_1,A_1^2,A_2,B_2$ | $A_1+A_2,A_3,A_3',B_3,G(4,4,3)$ |
| $G_{31}$ | $A_1,A_1^2,A_2,G(4,2,2)$ | $A_1+A_2,A_3,G(4,2,3)$ |
| $G_{32}$ | $C_3,C_3^2,G_4$ | $C_3+G_4,G_{25}$ |
| $G_{33}$ | $A_1,A_1^2,A_2$ | $A_1^3,A_1+A_2,A_3,G(3,3,3),A_1+A_3,A_4,D_4,G(3,3,4)$ |
| $G_{34}$ | $A_1,A_1^2,A_2$ | $A_1^3,A_1+A_2,A_3,G(3,3,3),A_1^2+A_2,A_2^2,A_1+A_3,A_4,D_4,A_1+G(3,3,3),G(3,3,4),A_1+A_4,A_2+A_3,A_5,A_5',D_5,G(3,3,5),A_1+G(3,3,4),G_{33}$ |

This gives 70 classes, retaining repeated embeddings. Essential ranks are
computed from fixed spaces, rather than inferred from a table bucket.
In particular, the $G_{34}$ subgroup generated by the indexed roots
$[2,3,4]$ has rank three and type $G(3,3,3)$.

Besides $G_4$ and the two lower-rank exceptional dependencies, 18 distinct
auxiliary groups suffice. Their complete-character bounds are:

| Auxiliary group | $[a,b]$; $\deg D$ | Auxiliary group | $[a,b]$; $\deg D$ |
|---|---|---|---|
| $A_1$ | [1,1]; 2 | $A_2$ | [2,3]; 5 |
| $A_3$ | [7/2,11/2]; 9 | $A_4$ | [5,9]; 14 |
| $A_5$ | [13/2,27/2]; 20 | $B_2$ | [2,4]; 6 |
| $B_3$ | [4,8]; 12 | $D_4$ | [5,11]; 16 |
| $D_5$ | [15/2,35/2]; 25 | $I_2(5)$ | [2,5]; 7 |
| $C_3$ | [3/2,3/2]; 3 | $G(3,1,2)$ | [3,6]; 9 |
| $G(4,2,2)$ | [2,6]; 8 | $G(4,2,3)$ | [5,13]; 18 |
| $G(4,4,3)$ | [9/2,21/2]; 15 | $G(3,3,3)$ | [4,8]; 12 |
| $G(3,3,4)$ | [6,16]; 22 | $G(3,3,5)$ | [17/2,53/2]; 35 |

Each row satisfies the rational-weight lemma. Cyclic factors also follow
directly from the [rank-two cyclic trace lemma, §5](exceptional-rank-two-simplicity.md#5-cyclic-slices-and-simplicity).
The same dossier supplies $G_4$. Section 3 supplies $G_{25}$ inside
$G_{32}$ and $G_{33}$ inside $G_{34}$ using only full-group invariant
vanishing, so these dependencies strictly decrease rank and are not circular.

For $P=\prod_iP_i$, the essential algebra is $\bigotimes_iH(P_i)$ and
$e_P=\prod_i e_{P_i}$. Restricting a finite-dimensional module to any
nontrivial factor gives $e_{P_i}M=0$, hence $e_PM=0$.
This handles every reducible entry without a tensor-product simplicity claim.

## 5. Losev's criterion and the conclusion

Every stabilizer of $(v,\phi)\in\mathfrak h\oplus\mathfrak h^*$ is
a vector parabolic: a $W$-invariant Hermitian form identifies it with the
common stabilizer of $v,w\in\mathfrak h$. For generic $z\in\mathbb C$,
this equals $\operatorname{Stab}_W(v+zw)$, because each element not fixing
both vectors excludes at most one $z$. Thus the census covers all symplectic
stabilizers. An essential rank-$r$ stabilizer gives leaf dimension $2(n-r)$.

[Losev, Proposition 2.6 and Lemmas 2.7–2.8, p.6](https://arxiv.org/abs/1409.3965v2)
identify spherical simplicity with total asphericity and with condition (*):
for **every** nontrivial parabolic $P$, **including $P=W$**, and every
finite-dimensional essential $H_{1,c_*|_P}(P)$-module $M$, one has $e_PM=0$.
Section 3 verifies $P=W$; Section 4 verifies every proper case.
The criterion proves simplicity of all nine $U$, and Section 2 proves
absence of nonzero finite-dimensional unital $U$-modules. These statements
do not assert simplicity or finite-dimensional-module vanishing for $H$.

## 6. Attribution and verification status

The period identification, highest-weight framework, parabolic census, and
support-to-simplicity criterion are imported results, with the references above.
The original character inputs are from GAP3/CHEVIE. The independent model
audit rebuilt all nine matrix groups from [Cohen, §4.15, pp.407–409,
and Corollary 4.16, p.412](https://www.numdam.org/item/10.24033/asens.1313.pdf),
computed fresh GAP4 character tables, and recovered all 525 multisets
$(\dim\tau,h_\tau,f_\tau)$ without CHEVIE constructors or row numbering.
It independently rebuilt the 18 auxiliary groups and checked the 70-class
census against a separate transcription of the published tables.

The published [Griffeth–Gusenbauer–Juteau–Lanini, §§5.15–5.20,
pp.2748–2752](https://doi.org/10.1007/s00029-017-0337-3) supplies prior
necessary finite-dimensionality tests for six of these groups. Those tests
leave candidates at $c=1/2$ and are not complete characters or universal
invariant-vanishing statements. The determinant twist to $c=-1/2$, restricted
$t=0$ calculations, and Hecke quotient data do not supply the missing conclusion.

The nine-group argument is written and independently model-audited, with
independently reconstructed groups and character tables. Human review remains
open; novelty is not certified. This is neither formal verification nor a
proof of the universal canonical-simplicity conjecture.
[PLAN.md](../PLAN.md) remains the sole live status authority.
The ignored scripts under `.lake/research/active/wave1-scripts/` in
`wave9-higher-rank/`, `wave9-higher-rank-audit/`, and
`wave9-higher-rank-priority/` are untracked supporting evidence only.

## 7. All exceptional groups

Together with the [rank-two theorem for $G_4,\ldots,G_{22}$](exceptional-rank-two-simplicity.md),
the theorem covers all 28 non-Coxeter exceptional groups. The other six
exceptional groups are $G_{23}=H_3$, $G_{28}=F_4$, $G_{30}=H_4$,
$G_{35}=E_6$, $G_{36}=E_7$, and $G_{37}=E_8$.
For their prior finite-dimensional classifications, cite precisely
[Losev–Shelley-Abrahamson, *On refined filtration by supports for rational
Cherednik categories $\mathcal O$*, §§4.7.1–4.8.2, Tables 2–6,
pp.48–55, and Corollary 4.9.1, p.61](https://arxiv.org/abs/1612.08211v2).
Their Theorem 4.2.14 is a Coxeter generalized-Hecke theorem; it does not
extend the nine-group result by itself, and counts alone do not prove simplicity.

The invariant-vanishing consequence can also be checked directly by Section 2,
using the real reflection representation and its exact fake degrees:

| Coxeter group | $[a,b]$ | $b<\sum_i d_i$ |
|---|---|---|
| $H_3$ | [9/2,27/2] | 27/2<18 |
| $F_4$ | [6,22] | 22<28 |
| $H_4$ | [8,56] | 56<64 |
| $E_6$ | [10,32] | 32<42 |
| $E_7$ | [29/2,111/2] | 111/2<70 |
| $E_8$ | [20,108] | 108<128 |

Their proper irreducible parabolics are among these smaller exceptional
Coxeter groups, $A_1,\ldots,A_7$, $B_2,B_3$, $D_4,\ldots,D_7$, and
$I_2(5)$. The auxiliary bounds above cover all but $A_6,A_7,D_6,D_7$;
for these the respective intervals and denominator degrees are
$[17/2,37/2];27$, $[21/2,49/2];35$, $[10,26];36$, and
$[25/2,73/2];49$. Exact CHEVIE fake degrees and reflection-character sums
give these comparisons with $L\leq2$. The product argument and Losev's
criterion therefore give the same simplicity and finite-dimensional-module
conclusion for the Coxeter cases, completing all 34 exceptional groups.

For the remaining irreducible complex reflection groups, the $G(m,1,n)$
branch is a prior affine-quiver consequence: [LMM, Example 5.17,
pp.76–77](https://arxiv.org/abs/2108.03453v4), with
[Losev, §3.2](https://arxiv.org/abs/1409.3965v2); fixed symplectic factors
are separated when necessary. What remains for a uniform complex-reflection
statement is the imprimitive family $G(m,p,n)$ with $p>1$, beyond already
covered cyclic or Coxeter overlaps. [LMM, Example 5.18, p.77](https://arxiv.org/abs/2108.03453v4)
anticipates an extension of that approach; it does not prove the blanket
claim. Ordinary asphericity and existence of a favorable integral-shift
representative do not establish total asphericity at this prescribed parameter.
