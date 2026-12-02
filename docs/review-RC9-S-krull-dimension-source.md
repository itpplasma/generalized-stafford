# Review RC9-S: source of $\operatorname{Kdim}S_L=1$ (Lemma 6 of RC8-F)

TASK / MODE / RESULT: RC9-S / REVIEW / UNVERIFIED AT PRIMARY SOURCE.
Secondary source names the item and its hypotheses hold for $S_L$.

## Verdict

The premise $\operatorname{Kdim}S_L=1$ of
[RC8-F Lemma 6](lane-RC8-F-twist-invariance.md) is not verified at source.
The primary paper was not read: it is not in `literature/`, not on the
storage mirror, not in the local Zotero database, and the publisher pages
(`doi.org/10.1112/jlms/s2-38.1.47`, Wiley) returned HTTP 403. No independent
proof was found.

Missing piece: the text of McConnell-Pettit 1988, Corollary 3.10 (or its
proof), to confirm (i) no restriction on the base field (characteristic,
cardinality) and (ii) which Krull dimension is meant. Equivalent
replacement: Brookes, "Crossed products and finitely presented groups",
J. Group Theory 3 (2000) 433-444, Theorem A, read at source.

## Locator from a secondary source

A. Gupta, *The Krull and global dimension of the tensor product of
n-dimensional quantum tori*, [arXiv:1409.6434v2](https://arxiv.org/abs/1409.6434v2),
read in full where cited:

- Section 1, setting: "Let $F$ be a field." Quantum torus $P(\Lambda)$
  with $X_iX_j=\lambda_{ij}X_jX_i$, and modules are right modules (Section 3).
- Section 1, citing [MP]: "the Krull and global dimensions of these algebras
  coincide and if $d$ denotes this common value then $1\le d\le n$."
- Section 1: for $\Lambda$ "such that the subset
  $\{\lambda_{ij}\mid 1\le i<j\le n\}$ of $F$ is multiplicatively
  independent. By [MP, Corollary 3.10], $\dim(P_\Lambda)=1$."
- Theorem 5.1, attributed to Brookes [B, Theorem A], conjectured in
  [MP, Section 3.3]: "The dimension of an algebra $F*A$ equals the supremum
  of the ranks of subgroups $B\le A$ so that $F*B$ is commutative."

This is Gupta's paraphrase. Whether MP Corollary 3.10 says exactly this,
for every field, has not been checked.

## Hypotheses for $S_L$

$L=K(v)$ with $K=\mathbb F_p(q_1,q_2,q_3)$ a rational function field
([RC7-F](lane-RC7-F-obstructions-and-testbeds.md) Section 4.2, (9)).
$S_L$ has $u_2u_3=q_1u_3u_2$, $u_3u_1=q_2u_1u_3$, $u_1u_2=q_3u_2u_1$, so

$$
\lambda_{12}=q_3,\qquad \lambda_{13}=q_2^{-1},\qquad \lambda_{23}=q_1. \tag{1}
$$

1. Multiplicative independence. A relation $q_1^{c_1}q_2^{c_2}q_3^{c_3}=1$
   with $c\ne0$ is a nontrivial monomial identity among independent
   indeterminates, impossible in $L$. So $\{q_3,q_2^{-1},q_1\}$ is
   independent, and Gupta's reading of MP Corollary 3.10 applies.
2. Brookes criterion. The commutator pairing is
   $\chi(a,b)=q^{a\times b}$, bimultiplicative, and on basis vectors
   $e_2\times e_3=e_1$, $e_3\times e_1=e_2$, $e_1\times e_2=e_3$ reproduce
   (1). $L*B$ is commutative iff $a\times b=0$ for all $a,b\in B$, iff
   $\operatorname{rank}B\le1$. The supremum is $1$, consistent with item 1.
3. Base field. $L$ is infinite of characteristic $p$. Gupta states the
   setting for an arbitrary field. MP's own hypothesis on $F$ is unread.
4. Sidedness. Not needed from the source: $u_i\mapsto u_i$ identifies
   $S_L^{\mathrm{op}}$ with the quantum torus with parameters
   $\lambda_{ij}^{-1}$, again independent. Whichever side MP prove, applying
   it to $S_L^{\mathrm{op}}$ gives the other side, so right
   $\operatorname{Kdim}S_L=1$ follows from either version.
5. Step from $\operatorname{Kdim}S_L=1$ to finite length (Lemma 6 proof):
   verified at source. McConnell-Robson, *Noncommutative Noetherian Rings*,
   Lemma 6.3.9: for $c$ regular, $K(R/cR)<K(R)$, proof by the chain
   $c^nR$ with factors $\cong R/cR$. So $S_L/gS_L$ is Noetherian of Kdim 0,
   hence of finite length, and a finitely generated Goldie-torsion module is
   a quotient of a finite sum of such.

## Independent proof

Not found. Known routes need Brookes-Groves GK-dimension theory for
crossed products $D*\mathbb Z^n$ (Gupta Proposition 3.1, Theorem 5.4) or
the MP partial-localization criterion (MP Corollary 3.8 per Gupta). The
Bernstein/Joseph injectivity trick does not transfer: removing one monomial
of $a\in F_k$ via $u_i a u_i^{-1}-\chi(e_i,b)a$ costs one filtration step
per support element, i.e. order $k^3$ steps.

## Remains unverified

- MP 1988 Corollary 3.10: wording, base-field hypothesis, Krull-dimension
  side. Page within pp. 47-55 unknown.
- Brookes 2000 Theorem A as an alternative source.

FIRST GAP: MP Corollary 3.10 not read, so Lemma 6 rests on a secondary
attribution. SURVIVING CONDITIONAL SUFFIX: RC8-F Theorem 1 and Corollary 2,
given $\operatorname{Kdim}S_L=1$. NON-CLAIMS: no claim about the content of
MP or Brookes beyond Gupta's quotes. NEXT DISTINCT ACTION: obtain the MP
PDF (library access) and check Corollary 3.10 and its field hypothesis.
