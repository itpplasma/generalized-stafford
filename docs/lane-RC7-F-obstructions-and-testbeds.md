# Obstructions to perforated $K_0$-cone embeddings and finite-centre polycyclic crossed-product testbeds

We establish three obstructions narrowing the search for counterexamples to universal two-generation, torsion cyclicity, and the affine Stafford identity, and construct two explicit finite-centre polycyclic field crossed products outside existing producers:

1. **Ultraproduct stability obstruction (Theorem 1).** Although
   Villadsen-type $K_0$-perforation at rank one is compatible with
   eventual positivity of large multiples (Proposition 1), no unital
   embedding of a simple right Noetherian ring $R$ into an ultraproduct
   $S=\prod_{\mathcal U} M_{n_i}(C_i)$ of matrix rings over commutative
   rings $C_i$ of dimension $d_i$ with $\lim_{\mathcal U} d_i/n_i < 2-\rho(P)$
   can detect $2[R]-[P]\notin K_0(R)^+$.
2. **Banach-algebra non-embedding (Theorem 2).** No simple differential
   Ore extension $A[\theta;\delta]$ (or simple ring of differential
   operators $\mathcal D(A)$ with $A$ commutative and $\mathcal D(A)$-simple)
   admits a unital ring homomorphism into any nonzero Banach algebra
   (in particular, any Villadsen or Giol--Kerr $C^*$-algebra). Combined
   with strong-grading coverage of skew Laurent rings, this closes the
   obvious $C^*$-embedding routes. Nagata-type localizations and
   $2$-torsion in $K_0(R)$ are likewise obstructed (Proposition 3).
3. **Complete Hirsch-length-3 coverage (Theorem 4).** Every simple
   crossed-product domain $R=K*G$ with $K$ a field and $G$
   polycyclic-by-finite of Hirsch length at most three satisfies the
   unrestricted affine Stafford identity (hence torsion cyclicity and
   two-generation of right ideals). In particular, no simple
   $K*H_3(\mathbb Z)$ (discrete Heisenberg group) can refute it.
4. **Uncovered finite-centre testbeds (Theorems 5 and 6).** Two
   explicit simple Noetherian domains $R_H$ (Hirsch length $4$,
   non-abelian kernel $H_3(\mathbb Z)$) and $R_2$ (Hirsch length $5$,
   $\operatorname{Kdim}(R_2)\ge2$) have centre $\mathbb F_p$ and lie
   outside the existing crossed-product and graded-ring producers in
   their defining presentations. In $R_2$, two explicit $1$-critical
   Goldie-torsion cyclic modules of infinite length, $N_0=R_2/(u_1-1)R_2$
   and $N_v=R_2/(v-1)R_2$, satisfy $c(t)=0$ (hence $C(N,t)$) for every
   nonzero $t\in R_2$, and $y-1$ has two-term fullness.

## 1. Notation

All rings are unital and nonzero; all modules and ideals are right
modules and right ideals unless stated otherwise. An element of a ring
is **regular** if it is neither a left nor a right zero divisor. A right
$R$-module is **Goldie-torsion** if every element is annihilated on the
right by a regular element of $R$. Write $\operatorname{Kdim}(M)$ for
the right Gabriel--Rentschler Krull dimension of $M$ (with
$\operatorname{Kdim}(0)=-1$); a nonzero module $N$ is **$1$-critical**
if $\operatorname{Kdim}(N)=1$ and $\operatorname{Kdim}(N/L)\le0$
(finite length) for every nonzero submodule $L\subseteq N$.

For a simple right Noetherian ring $R$:
- **G1** denotes that every right ideal of $R$ has at most two
  generators; **G2** that every finitely generated Goldie-torsion right
  $R$-module is cyclic; **G3** (the affine Stafford identity) that for
  every regular $d\in R$, nonzero $a\in R$, and arbitrary $B\in R$ there
  exist $H,U,V\in R$ with $1=dU+(B+Ha)dV$; and **G0** denotes Theorem A
  of [core-theorem](core-theorem.md) (infinite centre and finite
  $\operatorname{Kdim}(R/dR)$ give G3 at $d$).
- An element $s\in R$ satisfies **two-term fullness** if
  $1=f_1 s v_1+f_2 s v_2$ for some $f_1,f_2,v_1,v_2\in R$.
- For a cyclic $1$-critical Goldie-torsion module $N$ and $0\ne t\in R$,
  **$C(N,t)$** denotes that $N=yR$ for some $y\in Nt$, and
  $c(t)=\min\{\operatorname{length}(N/yR):0\ne y\in Nt\}$ (so
  $c(t)=0\iff C(N,t)$).
- $\rho:K_0(R)\to\mathbb Q$ denotes reduced Goldie rank normalized by
  $\rho([R])=1$, $K_0(R)^+$ is the cone of classes of finitely generated
  projective right $R$-modules, $G_0(A)$ is the Grothendieck group of
  finitely generated right $A$-modules, and $\mu_R(M)$ is the least
  number of generators of a finitely generated right $R$-module $M$.

For a commutative ring $C$ and prime ideal
$\mathfrak p\in\operatorname{Spec}(C)$, $\operatorname{rk}_{\mathfrak p}(E)$
is the rank of a finitely generated projective $C$-module $E$ localized
at $\mathfrak p$. For a polycyclic-by-finite group $G$, $h(G)$ denotes
its Hirsch length. In a crossed product $K*G$, elements are written
$\sum_{g\in G} c_g \bar g$ ($c_g\in K$) with $\bar g c=\sigma_g(c)\bar g$;
in characteristic $p>0$, a **Frobenius element** of $G$ is an element
$g\in G$ whose induced automorphism $\sigma_g$ on $K$ equals a
nontrivial Frobenius power $c\mapsto c^{p^r}$ ($r\ge1$). In a skew
Laurent ring $S[y^{\pm1};\tau]$, $y s=\tau(s) y$ for $s\in S$.

## 2. Perforated $K_0$-cone embeddings (Cell W64-K0)

### 2.1 Compatibility of Villadsen perforation with RC3-K

**Proposition 1 (Villadsen consistency).** Let $A=\varinjlim(M_{n_k}(C(X_k)),\phi_k)$
be a Villadsen $C^*$-algebra (Villadsen 1998) built from
$X_0=\mathbb CP^d$ ($d\ge2$), $X_k=X_0^{R_k}$, matrix sizes $n_k$, and
composite connecting maps $\phi_{0,k}:C(X_0)\to M_{n_k}(C(X_k))$ having
$R_k$ coordinate projections and $n_k-R_k$ point evaluations such that
$\gamma=\lim_{k\to\infty} R_k/n_k > 1/d$. Let $P$ be the projective
$A$-module induced from the tautological line bundle $L$ on $X_0$, and
put $x=2[A]-[P]\in K_0(A)$. Then:

1. $x\notin K_0(A)^+$.
2. $Nx\in K_0(A)^+$ for every integer $N\ge d$.
3. $\lim_{N\to\infty}\mu_A(P^N)/N=1$.

*Proof.* The strategy is to compute the top nonzero Chern degree of
$N x_k$ on $X_k=(\mathbb CP^d)^{R_k}$ and observe that it is independent
of $N$. Write $h_i\in H^2(X_k;\mathbb Z)$ for the pullback of $c_1(L)$
from the $i$-th factor ($h_i^{d+1}=0$). At stage $k$, $x_k=(\phi_{0,k})_*(2-[L])$
has virtual complex rank $n_k$ and total Chern class
\[
   c(x_k)=\prod_{i=1}^{R_k}(1+h_i)^{-1}
         =\prod_{i=1}^{R_k}\Bigl(1-h_i+\cdots+(-1)^d h_i^d\Bigr).      \tag{1}
\]
Its top nonzero Chern class lies in complex degree $d R_k$, with
$c_{d R_k}(x_k)=\prod_i (-1)^d h_i^d\ne0$. Since
$\lim_{k\to\infty} R_k/n_k=\gamma>1/d$, we have
$d R_k>n_k=\operatorname{rk}(x_k)$ for all sufficiently large $k$, so
$x_k$ is not represented by a genuine vector bundle for large $k$ and
$x\notin K_0(A)^+$.
For any $N\ge1$,
\[
   c(N x_k)=\prod_{i=1}^{R_k}(1+h_i)^{-N}
           =\prod_{i=1}^{R_k}\sum_{j=0}^d(-1)^j\binom{N+j-1}{j}h_i^j    \tag{2}
\]
still has top nonzero Chern degree $d R_k$, whereas
$\operatorname{rk}(N x_k)=N n_k\ge d R_k$ whenever $N\ge d$ (since
$R_k\le n_k$). By complex vector-bundle stability on the
$2d R_k$-dimensional finite CW complex $X_k$ (Husemoller, *Fibre
Bundles*, 3rd ed., 1994, Ch.\ 9), $N x_k$ is represented by a genuine
bundle for all $N\ge d$, so $N x\in K_0(A)^+$. For (3), if
$P^N\oplus Q\cong A^M$, lifting to a sufficiently large stage $k$ gives
$M n_k-N n_k=\operatorname{rk}(Q_k)\ge d R_k$ from (2), whence
$M\ge N+d\gamma$ on letting $k\to\infty$. Conversely, on $X_0=\mathbb CP^d$
the bundle $L^{\oplus N}$ is a quotient of $\mathbb C^{N+d}$ (since
$L$ is generated by $d+1$ sections, or by stability/cancellation on
$\mathbb CP^d$, $\mu_{C(X_0)}(L^{\oplus N})\le N+d$); pushing forward
along $\phi_{0,\infty}:C(X_0)\to A$ yields $\mu_A(P^N)\le N+d$, so
$\lim_{N\to\infty}\mu_A(P^N)/N=1$. $\square$

Thus RC3-K (eventual positivity of large multiples) and FA-27
(asymptotic generator slope) do not by themselves rule out detecting
$2[R]-[P]\notin K_0(R)^+$ via an embedding $R\hookrightarrow S$ into a
perforated target. The actual obstructions come from dimension growth
and Banach-algebra rigidity.

### 2.2 Ultraproduct stability obstruction

**Theorem 1 (Ultraproduct stability obstruction).** Let $R$ be a simple
right Noetherian ring and $P$ a finitely generated projective right
$R$-module with $\rho(P)<2$ (in particular, any projective right ideal).
Let $\mathcal U$ be an ultrafilter on an index set $I$, and let
$\varphi:R\hookrightarrow S=\prod_{i\in I}M_{n_i}(C_i)/\mathcal U$ be a
unital ring homomorphism where either:

- (a) each $C_i$ is commutative Noetherian with
  $d_i=\dim\operatorname{MaxSpec}(C_i)<\infty$, and
  $\lim_{\mathcal U} d_i/n_i < 2-\rho(P)$; or
- (b) each $C_i=C(X_i,\mathbb R)$ (resp. $C(X_i,\mathbb C)$) for a
  compact Hausdorff space $X_i$ of covering dimension $d_i<\infty$, and
  $\lim_{\mathcal U} d_i/n_i < 2-\rho(P)$
  (resp. $\lim_{\mathcal U}\lfloor d_i/2\rfloor/n_i < 2-\rho(P)$).

Then $2[S]-[P\otimes_R S]\in K_0(S)^+$.

*Proof.* The strategy is to force uniform rank convergence across
disconnected spectra via RC3-K Proposition 2, apply Serre splitting and
Forster--Swan (or topological stability/cancellation) at $\mathcal U$-almost
every coordinate to obtain complements of uniformly bounded generator
number, and pass to the ultraproduct by \L o\'s's theorem.

Write $P\cong e R^m$ for an idempotent $e\in M_m(R)$. Its image in
$M_m(S)=\prod_{\mathcal U}M_m(S_i)$ (where $S_i=M_{n_i}(C_i)$) is
represented by idempotents $e_i\in M_m(S_i)$ for $\mathcal U$-a.e.\ $i$,
defining projective right $S_i$-modules $P_i=e_i S_i^m$. Under the
Morita equivalence $\mathcal F:\operatorname{Mod}\text{-}C_i\xrightarrow{\sim}\operatorname{Mod}\text{-}S_i$,
$M\mapsto M^{\oplus n_i}$ (row vectors), $S_i$ corresponds to $C_i^{n_i}$
and $P_i$ corresponds to a finitely generated projective $C_i$-module
$E_i$ that is a direct summand of $C_i^{m n_i}$, say
$E_i\oplus B_i'\cong C_i^{m n_i}$.

Since $\operatorname{rk}_{\mathfrak p}(E_i)\in\{0,1,\dots,m n_i\}$ takes
finitely many values on $\operatorname{Spec}(C_i)$ (resp.\ $X_i$), for
each $i$ choose $\mathfrak p_i$ attaining
$r_i^{\max}=\max_{\mathfrak p}\operatorname{rk}_{\mathfrak p}(E_i)$.
For every finitely generated projective right $R$-module $Q\cong e_Q R^k$,
its coordinate $C_i$-modules $E_{Q,i}$ satisfy
$0\le \operatorname{rk}_{\mathfrak p_i}(E_{Q,i})/n_i\le k$, so the ultralimit
\[
   f([Q])=\lim_{\mathcal U}\frac{\operatorname{rk}_{\mathfrak p_i}(E_{Q,i})}{n_i}
\]
defines an additive homomorphism $f:K_0(R)\to\mathbb R$ nonnegative on
$K_0(R)^+$ with $f([R])=1$. By Proposition 2 of
[RC3-K](lane-RC3-K-projective-positive-multiples.md), $f([Q])=\rho(Q)$
for all $Q$. In particular,
$\lim_{\mathcal U} r_i^{\max}/n_i=\rho(P)$.

Set $\delta_i=d_i$ in case (a) and real case (b), and
$\delta_i=\lfloor d_i/2\rfloor$ in complex case (b). By hypothesis, for
$\mathcal U$-a.e.\ $i$ and **every** $\mathfrak p\in\operatorname{MaxSpec}(C_i)$
(resp.\ $x\in X_i$),
\[
   2 n_i-\operatorname{rk}_{\mathfrak p}(E_i)\ge 2 n_i-r_i^{\max}\ge \delta_i+1.
                                                                       \tag{3}
\]
Hence the projective $C_i$-module $M_i=C_i^{2 n_i}\oplus B_i'$ has rank
$m n_i+(2 n_i-\operatorname{rk}_{\mathfrak p}(E_i))\ge m n_i+\delta_i+1$
at every $\mathfrak p$.

In case (a), applying Serre's splitting theorem
([Bass 1964, Theorem 8.2]) $m n_i$ times to $M_i$ yields a projective
$C_i$-module $F_i$ such that
\[
   F_i\oplus C_i^{m n_i}\cong C_i^{2 n_i}\oplus B_i'.                  \tag{4}
\]
Adding $E_i$ to both sides gives
$E_i\oplus F_i\oplus C_i^{m n_i}\cong C_i^{(2+m)n_i}$. Furthermore
$\operatorname{rk}_{\mathfrak p}(F_i)=2 n_i-\operatorname{rk}_{\mathfrak p}(E_i)\le 2 n_i$,
so by the Forster--Swan theorem ([Swan 1967, Theorem 2]),
$\mu_{C_i}(F_i)\le 2 n_i+d_i$.

In case (b), write $X_i=\varprojlim Y_\alpha$ as an inverse limit of
compact polyhedra of covering dimension at most $d_i$ (Marde\v si\'c 1960,
Theorem 1), so $C(X_i)$ is the norm closure of $\varinjlim C(Y_\alpha)$.
Approximating the idempotent $e_i\in M_{m n_i}(C(X_i))$ closely in norm
by a matrix $a\in M_{m n_i}(C(Y_\alpha))$ (so the spectrum of $a$ stays
separated from $1/2$) and applying Riesz functional calculus around $1$
yields an idempotent $\tilde e_i\in M_{m n_i}(C(Y_\alpha))$ whose
pullback $\pi_\alpha^*(\tilde e_i)$ is sufficiently close to $e_i$ to be
similar to $e_i$ in $M_{m n_i}(C(X_i))$. Restricting $Y_\alpha$ to the
clopen union $Y_i\subseteq Y_\alpha$ of connected components meeting
$\pi_\alpha(X_i)$ preserves $\dim Y_i\le d_i$ and ensures that the
vector bundle $\tilde E_i$ defined by $\tilde e_i$ (and its complement
$\tilde B_i'$ defined by $I-\tilde e_i$, using the Serre--Swan
correspondence, Swan 1962) satisfies $\operatorname{rk}_y(\tilde E_i)\le r_i^{\max}$
at every $y\in Y_i$. Applying topological bundle stability (Husemoller,
*Fibre Bundles*, 3rd ed., 1994, Ch.\ 9) $m n_i$ times yields (4) on
$Y_i$, hence on $X_i$ by pullback. To bound $\mu_{C_i}(F_i)$ on each
connected component of $Y_i$: write $F_i\oplus G\cong \mathbb F^K$
($\mathbb F=\mathbb R$ or $\mathbb C$); if $\operatorname{rk}(F_i)=0$
then $F_i=0$; if $\operatorname{rk}(F_i)\ge1$ and
$\operatorname{rk}(G)\ge\delta_i+1$, split $G\cong G'\oplus\mathbb F$,
note $\operatorname{rk}(F_i\oplus G')\ge\delta_i+1$, and cancel
$\mathbb F$ (Husemoller, 3rd ed., 1994, Ch.\ 9) until
$\operatorname{rk}(G)\le\delta_i$, leaving
$K\le\operatorname{rk}(F_i)+\delta_i\le 2 n_i+\delta_i$. Thus
$\mu_{C_i}(F_i)\le 2 n_i+\delta_i$ globally on $X_i$.

In both cases, put $Q_i=\mathcal F(F_i)$. Since
$\delta_i/n_i<2-\rho(P)\le 2$ for $\mathcal U$-a.e.\ $i$, a surjection
$C_i^{4 n_i}\twoheadrightarrow C_i^{2 n_i+\delta_i}\twoheadrightarrow F_i$
transforms under $\mathcal F$ into a surjection
$S_i^4\twoheadrightarrow Q_i$. Hence $Q_i=f_i S_i^4$ for an idempotent
$f_i\in M_4(S_i)$, and applying $\mathcal F$ to
$E_i\oplus F_i\oplus C_i^{m n_i}\cong C_i^{(2+m)n_i}$ gives
\[
   P_i\oplus Q_i\oplus S_i^m\cong S_i^{2+m}.                           \tag{5}
\]
Because the matrix sizes $4$ and $m$ are independent of $i$, the tuple
$f=(f_i)_{\mathcal U}\in M_4(S)$ is an idempotent defining $Q=f S^4$
with $(P\otimes_R S)\oplus Q\oplus S^m\cong S^{2+m}$ by \L o\'s's
theorem. Therefore $2[S]-[P\otimes_R S]=[Q]\in K_0(S)^+$. $\square$

*Scope note.* Every bounded-dimension or slow-dimension-growth
ultraproduct ($d_i=o(n_i)$), including all characteristic-$p$ Azumaya
ultraproducts of $\mathcal D(X)$ ($d_i=2\dim X$, $n_i=p^{\dim X}$), is
excluded by Theorem 1. Only fast dimension growth
$\lim_{\mathcal U} d_i/n_i\ge 2-\rho(P)$ (which is at least $1$ when $P$
is a projective right ideal, since $\rho(P)\le1$) escapes it.

### 2.3 Banach-algebra non-embedding and Nagata / torsion obstructions

**Theorem 2 (No Banach-algebra embedding of simple differential rings).**
Let $A$ be a commutative unital ring. Suppose $R$ is a simple ring of
either form:

1. $R=A[\theta;\delta]$ with $\delta$ a nonzero derivation of $A$; or
2. $R=\mathcal D(A)$ (generated by $A$ and a family of derivations
   $\{\delta_\alpha\}$ of $A$, at least one nonzero) acting faithfully
   on $A$ such that $A$ has no proper nonzero ideal stable under all
   $\delta_\alpha$.

Then $R$ admits no unital ring homomorphism into any nonzero Banach
algebra $S$ over $\mathbb R$ or $\mathbb C$ (in particular, into any
nonzero $C^*$-algebra).

*Proof.* The strategy is to apply the Kleinecke--Shirokov theorem to the
ideal $I$ generated by the images of the derivations. Let $\varphi:R\to S$
be a unital ring homomorphism into a nonzero Banach algebra (complexify
if $S$ is real). Put $I=\sum_\alpha A\cdot\delta_\alpha(A)\subseteq A$.
Then $I\ne0$, and for every $\beta$,
$\delta_\beta(b\,\delta_\alpha(a))=\delta_\beta(b)\delta_\alpha(a)+b\,\delta_\beta(\delta_\alpha(a))\in I$,
so $I$ is stable under all $\delta_\beta$. In case (1), $IR=\bigoplus_{k\ge0}I\theta^k$
is a nonzero two-sided ideal of the simple ring $R$, so $IR=R$ and
comparing $\theta$-degree $0$ gives $1\in I$. In case (2), $I$ is a
nonzero ideal of $A$ stable under all $\delta_\beta$, so $I=A$ and
$1\in I$.

Let $B\subseteq S$ be the closed commutative unital $\mathbb C$-subalgebra
generated by $\varphi(A)$ (after complexifying $S$ if $S$ is real). For
every $a\in A$ and every derivation generator $\theta_\alpha$, the
commutator
$[\varphi(\theta_\alpha),\varphi(a)]=\varphi(\delta_\alpha(a))\in B$
commutes with $\varphi(a)$. By the Kleinecke--Shirokov theorem
(Kleinecke 1957, Theorem 1, p.\ 535; Shirokov 1956, p.\ 167),
$\varphi(\delta_\alpha(a))$ is
quasinilpotent in $S$, hence lies in the Jacobson radical $J(B)$ of the
commutative Banach algebra $B$. Because $J(B)$ is an ideal of $B$,
$\varphi(I)\subseteq J(B)$, so $1_S=\varphi(1)\in J(B)$, contradicting
$S\ne0$. $\square$

**Proposition 3 (Additional $K_0$-cone obstructions).**

1. *Nagata finite-character localization.* Let $k$ be a field of
   characteristic zero, let $\{A_m\}_{m\ge1}$ be positive-dimensional
   smooth geometrically integral affine $k$-domains with $k$-rational
   maximal ideals $\mathfrak m_m\in\operatorname{MaxSpec}(A_m)$
   ($A_m/\mathfrak m_m=k$), set
   $B=\bigotimes_{m\ge1}A_m$ (tensor product over $k$, a domain), let
   $P_m=\mathfrak m_m B$ be the resulting prime ideals of $B$, and put
   $S=B\setminus\bigcup_{m\ge1}P_m$ and $A=S^{-1}B$. Then every line
   bundle $L_m$ on $\operatorname{Spec}(A_m)$ becomes free over $A$,
   every invertible ideal of $A$ is at most $2$-generated over $A$, and
   the finite-support differential operator ring
   $\mathcal D_{\mathrm{fin}}(A)=A\langle\partial_{m,j}:m\ge1,\,1\le j\le d_m\rangle$
   (generated by $A$ and the local coordinate derivations of the
   factors) is not right Noetherian.
2. *Torsion-free realization in $G_0(A)$.* If $A$ is a regular
   Noetherian commutative domain of finite global dimension (so
   $K_0(A)\xrightarrow{\sim}G_0(A)$) and $L$ is a rank-$1$ projective
   $A$-module admitting a regular sequence
   $s_1,s_2\in L^*=\operatorname{Hom}_A(L,A)$ defining a codimension-$2$
   ideal $I_Z\subseteq A$, then the Koszul sequence
   $0\to L\xrightarrow{(-s_2,s_1)}A^2\xrightarrow{(s_1,s_2)}I_Z\otimes_A L^*\to0$
   realizes $2[A]-[L]=[I_Z\otimes_A L^*]$ in $K_0(A)=G_0(A)$ by a
   rank-$1$ torsion-free module.
3. *$2$-torsion in $K_0(R)$.* If $R$ is any ring and $P$ is a projective
   right $R$-module with $[P]=[R]+\tau$ where $2\tau=0$ in $K_0(R)$,
   then $2[R]-[P]=[R]-\tau=[R]+\tau=[P]\in K_0(R)^+$.

*Proof.* The strategy is to use the fact that elements of $A_m\setminus\mathfrak m_m$ become units in $A$ to simultaneously trivialize factor line bundles and produce local free coordinate bases of derivations, then read off (2) and (3) directly from the displayed formulas.

(1) Since $B/P_j\cong (A_j/\mathfrak m_j)\otimes_k\bigotimes_{r\ne j}A_r$
contains $A_m$ for every $j\ne m$, every $f_m\in A_m\setminus\mathfrak m_m$
lies outside $\bigcup_{j\ge1}P_j$ and is therefore a unit in $A$. For any
line bundle $L_m$ on $\operatorname{Spec}(A_m)$, choosing
$f_m\in A_m\setminus\mathfrak m_m$ trivializing $L_m$ gives
$L_m\otimes_{A_m}A\cong A$. Every nonzero element of $B$ lies in a finite
subtensor product and hence in at most finitely many $P_m$, so
$\operatorname{MaxSpec}(A)=\{S^{-1}P_m:m\ge1\}$ and every nonzero
$g\in A$ lies in only finitely many maximal ideals of $A$. Thus for any
nonzero invertible ideal $J\subseteq A$ and $0\ne g\in J$, $A/gA$ is
semilocal and $J/gA$ is locally cyclic, hence cyclic by the Chinese
Remainder Theorem and Nakayama's lemma, giving $\mu_A(J)\le2$. Finally,
because $A_m$ is smooth over $k$ at $\mathfrak m_m$, there exists
$f_m\in A_m\setminus\mathfrak m_m$ such that $\Omega^1_{(A_m)_{f_m}/k}$
is free on $dx_{m,1},\dots,dx_{m,d_m}$ ($d_m=\dim A_m\ge1$), with dual
pairwise commuting derivations $\partial_{m,1},\dots,\partial_{m,d_m}$
satisfying $\partial_{m,i}(x_{m,j})=\delta_{ij}$. Because every $f_m$ is
invertible in $A$, the derivations $\{\partial_{m,j}\}$ form a free
$A$-basis of the finite-support Lie--Rinehart algebra
$\operatorname{Der}_k^{\mathrm{fin}}(A)=\bigoplus_{m\ge1}\bigoplus_{j=1}^{d_m}A\partial_{m,j}$
and pairwise commute. Since $\operatorname{char}k=0$ and ordered
monomials in $\{\partial_{m,j}\}$ act faithfully on $A$ (comparing on
products of powers of $x_{m,j}$), the subring
$\mathcal D_{\mathrm{fin}}(A)=A\langle\partial_{m,j}\rangle\subseteq\operatorname{End}_k(A)$
is isomorphic to the universal enveloping algebra
$U(A,\operatorname{Der}_k^{\mathrm{fin}}(A))$. Consequently, the
formal transpose $a\mapsto a$, $\partial_{m,j}\mapsto-\partial_{m,j}$ is
a well-defined anti-automorphism of $\mathcal D_{\mathrm{fin}}(A)$,
making $f\cdot a=fa$, $f\cdot\partial_{m,j}=-\partial_{m,j}(f)$ a
well-defined right $\mathcal D_{\mathrm{fin}}(A)$-module action on $A$.
Under this right action,
$x_{N+1,1}\cdot\bigl(\sum_{m=1}^N\partial_{m,1}\mathcal D_{\mathrm{fin}}(A)\bigr)=0$
while $x_{N+1,1}\cdot\partial_{N+1,1}=-1\ne0$, giving an infinite
strictly ascending chain of right ideals of $\mathcal D_{\mathrm{fin}}(A)$. (2) and (3)
are immediate from the displayed formulas. $\square$

*Remark.* For $A=A_0\otimes_k A_{\mathrm{Nag}}$ with $A_0$ smooth affine
carrying $L_0$ with $c_1(L_0)^2\ne0$, $A$ is regular Noetherian of
infinite Krull dimension and $2[A]-[L_0\otimes_k A_{\mathrm{Nag}}]\notin K_0(A)^+$.
However, if $\delta=\delta_0\otimes1+1\otimes\delta_1$ on $A[\theta;\delta]$
with $A_0$ $\delta_0$-simple (which forces $\operatorname{char}k=0$, so
$k$ is infinite), then $A_0[\theta;\delta_0]\subseteq A[\theta;\delta]$
is a simple Noetherian subring of finite Krull dimension over the
infinite field $k$ (covered by G0), so
$L_0\otimes_{A_0}A_0[\theta;\delta_0]$ already has a rank-$1$ projective
complement in $R_0^2$, which extends to $R^2$. And every simple skew
Laurent ring $A[t^{\pm1};\alpha]$ over any commutative Noetherian ring
$A$ (even infinite-dimensional) is already covered by
[W62-K](lane-W62-K-commutative-neutral.md) (PR-139), blocking the use of
embeddings of $A[t^{\pm1};\alpha]$ into Giol--Kerr $C^*$-algebras
$C(X)\rtimes_\alpha\mathbb Z$ to refute G1--G3.

## 3. Complete Hirsch-length-3 coverage for field crossed products (Cell FA-40)

**Theorem 4 (Hirsch length $\le3$ coverage).** Let $K$ be a field and
$G$ a polycyclic-by-finite group with $h(G)\le3$ such that the crossed
product $R=K*G$ is a simple domain. Then $R$ satisfies the affine
Stafford identity G3 (hence G2 and G1).

*Proof.* The strategy is to pass to a normal poly-$\mathbb Z$ subgroup
of finite index via PR-146 (`W64-F3` Lemma 3) and exhaust the four
possible Hirsch lengths $h(N)\in\{0,1,2,3\}$ of the action kernel
$N=\ker(G_0\to\operatorname{Aut}(K))$.

By standard structure theory for polycyclic-by-finite groups (Segal,
*Polycyclic Groups*, 1983), $G$ has a normal subgroup
$G_0\trianglelefteq G$ of finite index that is torsion-free and
poly-$\mathbb Z$ of Hirsch length $h(G_0)=h(G)\le3$. Since
$R=(K*G_0)*(G/G_0)$ is a simple
domain and $G/G_0$ is finite, $R_0=K*G_0$ is a simple Noetherian domain
(left and right, as an iterated skew Laurent ring of at most $3$ steps
over $K$), with $\operatorname{Kdim}(R_0)\le h(G_0)\le3$. By Lemma 3 of
[W64-F3](lane-W64-F3-colength-sequence.md) (PR-146), it suffices to
prove G3 (which implies cyclicity of finitely generated torsion modules)
for $R_0$. If $h(G_0)\le2$, this is Proposition 4(4) of W64-F3; assume
$h(G_0)=3$.

Put $N=\ker(G_0\to\operatorname{Aut}(K))\trianglelefteq G_0$.

- **$h(N)=0$.** Since $G_0$ is torsion-free, $N=\{1\}$. PR-68 gives G3
  for $R_0$.
- **$h(N)=1$.** Then $N\cong\mathbb Z$, so $K*N\cong K[z^{\pm1}]$ is a
  commutative Noetherian domain. The quotient $G_0/N$ is
  polycyclic-by-finite of Hirsch length $2$, hence contains a normal
  subgroup $H/N\trianglelefteq G_0/N$ of finite index isomorphic to
  $\mathbb Z^2$. By PR-146, $K*H$ is a simple domain strongly
  $\mathbb Z^2$-graded over $K*N$, so PR-139 gives G3 for $K*H$ and
  PR-146 transfers G3 to $R_0$.
- **$h(N)=2$.** The torsion-free polycyclic group $N$ is either
  $\mathbb Z^2$ or the Klein bottle group
  $K_2=\langle a,b\mid bab^{-1}=a^{-1}\rangle$. In the latter case,
  $\langle a,b^2\rangle\cong\mathbb Z^2$ is abelian of index $2$, while
  $K_2$ is not nilpotent ($[b,\dots,[b,a]\dots]=a^{(-2)^k}\ne1$), so
  $\langle a,b^2\rangle$ is the Fitting subgroup of $N$. In both cases,
  $N$ has a **characteristic** subgroup $A=\langle u,v\rangle\cong\mathbb Z^2$
  of index at most $2$, hence $A\trianglelefteq G_0$. Since
  $A\subseteq N$ acts trivially on $K$, choosing homogeneous units
  $\bar u,\bar v\in K*A$ gives $\bar u\bar v=q\bar v\bar u$ for a unique
  $q\in K^\times$ independent of the chosen units.
  - *Subcase 2a ($q$ has finite order $m$).* Then
    $\bar u^m,\bar v^m\in Z(K*A)$, so $K*A$ is module-finite over its
    Noetherian centre. The group $G_0/A$ has Hirsch length $1$, hence
    contains a normal subgroup $H/A\trianglelefteq G_0/A$ of finite
    index isomorphic to $\mathbb Z$. By PR-146, $K*H$ is a simple domain
    strongly $\mathbb Z$-graded over $K*A$, so PR-140 gives G3 for
    $K*H$ and PR-146 transfers G3 to $R_0$.
  - *Subcase 2b ($q$ has infinite multiplicative order).* For every
    $g\in G_0$, conjugation on $A\cong\mathbb Z^2$ is given by a matrix
    $M_g=(m_{ij})\in GL_2(\mathbb Z)$, so
    $\bar g\bar u\bar g^{-1}=\lambda_1\bar u^{m_{11}}\bar v^{m_{21}}$
    and $\bar g\bar v\bar g^{-1}=\lambda_2\bar u^{m_{12}}\bar v^{m_{22}}$
    with $\lambda_1,\lambda_2\in K^\times$. Because $K$ commutes with
    $\bar u$ and $\bar v$, conjugating $\bar u\bar v=q\bar v\bar u$ by
    $\bar g$ and cancelling $\lambda_1\lambda_2\bar u^{m_{11}+m_{12}}\bar v^{m_{21}+m_{22}}$
    gives
    \[
       \sigma_g(q)=q^{m_{11}m_{22}-m_{21}m_{12}}=q^{\det(M_g)}=q^{\pm1}.
                                                                       \tag{6}
    \]
    Hence $q+q^{-1}\in K^{G_0}\subseteq Z(R_0)$. If
    $\operatorname{char}K=0$, then $\mathbb Q\subseteq Z(R_0)$ is
    infinite. If $\operatorname{char}K=p>0$, then $q$ is transcendental
    over $\mathbb F_p$ (any algebraic element over $\mathbb F_p$ lies in
    a finite field and has finite order), and $q^2-(q+q^{-1})q+1=0$
    forces $q+q^{-1}$ to be transcendental over $\mathbb F_p$, so
    $\mathbb F_p(q+q^{-1})\subseteq Z(R_0)$ is infinite. Together with
    $\operatorname{Kdim}(R_0)\le3$, G0 gives G3 for $R_0$.
- **$h(N)=3$.** Then $G_0/N$ is finite and $K*N$ is a simple domain by
  PR-146. If $K$ is infinite, Artin's theorem gives
  $[K:K^{G_0}]\le|G_0/N|<\infty$, so $K^{G_0}\subseteq Z(R_0)$ is
  infinite and G0 gives G3 for $R_0$. If $K=\mathbb F_{p^r}$ is finite,
  then $K*N=\mathbb F_{p^r}^\alpha[N]$ is a twisted group ring over a
  finite field, hence a homomorphic image of the ordinary group ring
  $\mathbb F_{p^r}[\widetilde N]$ of the central extension
  $1\to\mathbb F_{p^r}^\times\to\widetilde N\to N\to1$ defined by the
  $2$-cocycle $\alpha$. Since $\widetilde N$ is polycyclic-by-finite,
  Roseblade's theorem ([Roseblade 1973, Theorem A]) implies that every
  simple $\mathbb F_{p^r}[\widetilde N]$-module is finite-dimensional
  over $\mathbb F_{p^r}$. Acting faithfully on a simple module would
  make the simple ring $K*N$ finite, contradicting $h(N)=3>0$. $\square$

## 4. Explicit uncovered finite-centre polycyclic testbeds ($h(G)=4,5$)

Fix a prime $p$.

### 4.1 Hirsch length $4$ with non-abelian kernel $H_3(\mathbb Z)$

Let $K_H=\mathbb F_p(q_1,q_2)$ and let $S_H=K_H*H_3(\mathbb Z)$ be the
twisted crossed product of the discrete Heisenberg group
$H_3(\mathbb Z)=\langle x,y,z\mid [x,y]=z, z\text{ central}\rangle$
acting trivially on $K_H$ with relations
\[
   x z=q_1 z x,\qquad y z=q_2 z y,\qquad x y=z y x.                    \tag{7}
\]
Define $\tau_H\in\operatorname{Aut}(S_H)$ by
\[
   \tau_H(x)=y x^2,\quad \tau_H(y)=y x,\quad \tau_H(z)=q_1 q_2 z,\quad
   \tau_H(q_1)=q_1^2 q_2,\quad \tau_H(q_2)=q_1 q_2,                    \tag{8}
\]
and set $R_H=S_H[w^{\pm1};\tau_H]=K_H*(H_3(\mathbb Z)\rtimes_M\mathbb Z)$
with $M=\bigl(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\bigr)\in SL_2(\mathbb Z)$.

### 4.2 Hirsch length $5$ with $\operatorname{Kdim}(R_2)\ge2$

Let $K=\mathbb F_p(q_1,q_2,q_3)$, let
$S=K_{\mathbf q}[u_1^{\pm1},u_2^{\pm1},u_3^{\pm1}]$ be the quantum
$3$-torus with $K$ central and
\[
   u_2 u_3=q_1 u_3 u_2,\qquad u_3 u_1=q_2 u_1 u_3,\qquad
   u_1 u_2=q_3 u_2 u_1,                                                \tag{9}
\]
and put $S_2=S[v^{\pm1}]$ ($v$ central in $S_2$). Define
$\tau\in\operatorname{Aut}(S_2)$ by
\[
   \tau(u_1)=u_2,\quad \tau(u_2)=u_3,\quad \tau(u_3)=u_1 u_2,\quad
   \tau(v)=(1+q_1)v,                                                   \tag{10}
\]
\[
   \tau(q_1)=q_1^{-1}q_2,\qquad \tau(q_2)=q_3,\qquad \tau(q_3)=q_1,    \tag{11}
\]
and set
$R_2=S_2[y^{\pm1};\tau]=K*((\mathbb Z^3\times\mathbb Z)\rtimes_{M_3}\mathbb Z)$,
where $M_3=\left(\begin{smallmatrix}0&0&1\\1&0&1\\0&1&0\end{smallmatrix}\right)\in SL_3(\mathbb Z)$.

**Theorem 5 (Structure of $R_H$ and $R_2$).**

1. $R_H$ and $R_2$ are nonzero unital simple Noetherian domains (both
   right and left) with finite centre $Z(R_H)=Z(R_2)=\mathbb F_p$.
2. Both rings have non-virtually-abelian polycyclic groups, infinite
   torsion-free kernels on $K$ ($H_3(\mathbb Z)$ and $\mathbb Z^4$),
   degree-zero rings of infinite dimension over their centres, and no
   Frobenius element. In their defining crossed-product and skew-Laurent
   presentations (as well as all group-induced abelian gradings, since
   $G_H^{\mathrm{ab}}\cong\mathbb Z$ and $G_2^{\mathrm{ab}}\cong\mathbb Z^2$
   have infinite-dimensional neutral rings over their centres), neither
   is covered by G0, PR-68, PR-78, PR-81, PR-83, PR-84, PR-135--140,
   PR-145, PR-146, or FA-21.
3. $\operatorname{Kdim}(R_2)\ge2$, so $R_2$ is also outside PR-16.

*Proof.* The strategy is to verify the automorphism relations, use
distinct conjugation characters to determine $Z(S_H),Z(S_2)$ and their
two-sided ideals, and use hyperbolic eigenvalues and prime valuations in
$\mathbb F_p[q_i^{\pm1}]$ to exclude $\tau^m$-invariant ideals and
non-constant fixed rational functions.

Both rings are iterated skew Laurent rings over fields ($S_H$ via
$K_H[z^{\pm1}]\to K_H[z^{\pm1}][y^{\pm1}]\to S_H$, then $w$; $S_2$ via
$u_1,u_2,u_3,v$, then $y$), hence left and right Noetherian domains.
Compatibility of (8) with (7) and of (10)--(11) with (9), together with
invertibility ($\tau_H^{-1}(x)=y^{-1}x$, $\tau_H^{-1}(y)=y x^{-1}y$,
$\tau_H^{-1}(z)=q_2^{-1}z$, $\tau_H^{-1}(q_1)=q_1 q_2^{-1}$,
$\tau_H^{-1}(q_2)=q_1^{-1}q_2^2$; and $\tau^{-1}(u_1)=u_3 u_1^{-1}$,
$\tau^{-1}(u_2)=u_1$, $\tau^{-1}(u_3)=u_2$, $\tau^{-1}(v)=(1+q_3)^{-1}v$,
$\tau^{-1}(q_1)=q_3$, $\tau^{-1}(q_2)=q_3 q_1$, $\tau^{-1}(q_3)=q_2$),
follows by direct verification.

For $R_H$: in $S_H$, $z y^j x^i z^{-1}=q_2^{-j}q_1^{-i}y^j x^i$ has
pairwise distinct eigenvalues for distinct $(i,j)\in\mathbb Z^2$. An
element of minimal $(y,x)$-support in a nonzero ideal $J\trianglelefteq S_H$
is forced into $K_H[z^{\pm1}]$, and conjugation by $x$ ($z\mapsto q_1 z$,
$q_1$ not a root of unity) forces $1\in J$. Thus $S_H$ is simple with
$Z(S_H)=K_H$. The matrix $M$ on $\mathbb Z^2$ (exponents of $q_1,q_2$)
has characteristic polynomial $t^2-3t+1$ (eigenvalues $(3\pm\sqrt5)/2$,
no roots of unity), so no nonzero vector has a finite orbit under $M$.
For any $f/g\in K_H^{\tau_H}$ ($\gcd(f,g)=1$ in the UFD
$\mathbb F_p[q_1^{\pm1},q_2^{\pm1}]$), $\tau_H(f)=c q^v f$ implies
$M$ permutes differences in $\operatorname{supp}(f)$, forcing
$|\operatorname{supp}(f)|=|\operatorname{supp}(g)|=1$ and
$f/g\in\mathbb F_p$. Thus $K_H^{\tau_H}=\mathbb F_p$ and no $\tau_H^k$
($k\ne0$) fixes $Z(S_H)=K_H$, so no $\tau_H^k$ ($k\ne0$) is inner on
$S_H$. Hence $R_H=S_H[w^{\pm1};\tau_H]$ is simple with
$Z(R_H)=K_H^{\tau_H}=\mathbb F_p$.

For $R_2$: in $S$, conjugation by $u_1,u_2$ multiplies
$u_1^a u_2^b u_3^c$ by $q_3^b q_2^{-c}$ and $q_3^{-a}q_1^c$, which are
simultaneously $1$ only at $(a,b,c)=(0,0,0)$. Hence $S$ is simple with
$Z(S)=K$, $Z(S_2)=K[v^{\pm1}]$, and every nonzero ideal of $S_2$ meets
$K[v^{\pm1}]$ (isolating a term of minimal $u$-support by $u_1,u_2$
conjugation). On $K=\mathbb F_p(q_1,q_2,q_3)$, $\tau(q^w)=q^{B^T w}$
where $B^T=\left(\begin{smallmatrix}-1&0&1\\1&0&0\\0&1&0\end{smallmatrix}\right)\in SL_3(\mathbb Z)$
has irreducible characteristic polynomial $t^3+t^2-1$ with a real root
in $(0,1)$, hence no roots of unity as eigenvalues. The same support
argument gives $K^\tau=\mathbb F_p$ and $\tau^k|_K\ne\mathrm{id}_K$ for
$k\ne0$.

Moreover, $w_k=(B^T)^k e_1\in\mathbb Z^3$ ($k\in\mathbb Z$) is primitive
and satisfies $w_k\ne\pm w_\ell$ for $k\ne\ell$ (otherwise $\pm1$ is an
eigenvalue of $(B^T)^{k-\ell}$). Thus the elements
$p_k=1+\tau^k(q_1)=1+q^{w_k}$ are pairwise non-associate irreducibles in
the UFD $A=\mathbb F_p[q_1^{\pm1},q_2^{\pm1},q_3^{\pm1}]$. Let
$v_k:K^\times\to\mathbb Z$ be the $p_k$-adic valuation; then
$v_k(\tau^m(a))=v_{k-m}(a)$. For any $m\ge1$,
$\tau^m(v)=\mu_m v$ with $\mu_m=\prod_{j=0}^{m-1}p_j$. If $K[v^{\pm1}]$
had a proper nonzero $\tau^m$-invariant ideal $f(v)K[v^{\pm1}]$ with
monic $f(v)=v^d+\cdots+a_0$ ($d\ge1$, $a_0\in K^\times$), comparing
leading and constant terms would give $\tau^m(a_0)/a_0=\mu_m^d$.
Summing $v_{rm}(\tau^m(a_0)/a_0)=v_{(r-1)m}(a_0)-v_{rm}(a_0)$ over all
$r\in\mathbb Z$ yields $0$, whereas
$\sum_{r\in\mathbb Z}v_{rm}(\mu_m^d)=v_0(\mu_m^d)=d\ne0$, contradiction.
Hence $K[v^{\pm1}]$ has **no** proper nonzero $\tau^m$-invariant ideal
for any $m\ge1$. In particular, $S_2$ has no proper nonzero
$\tau$-invariant ideal, and no $\tau^k$ ($k\ne0$) is inner on the
classical quotient division ring $Q_{\mathrm{cl}}(S_2)$ because
$K\subseteq Z(S_2)\subseteq Z(Q_{\mathrm{cl}}(S_2))$ while
$\tau^k|_K\ne\mathrm{id}_K$. Hence $R_2$ is simple; and commuting
$z=\sum_k s_k y^k\in Z(R_2)$ with $K$ forces
$z=\sum_j a_j v^j\in K[v^{\pm1}]$ with $\tau(a_j)/a_j=(1+q_1)^{-j}$,
forcing $a_j=0$ for $j\ne0$ and $a_0\in K^\tau=\mathbb F_p$. Moreover,
neither group contains a Frobenius element: a nontrivial Frobenius power
$q_i\mapsto q_i^{p^r}$ ($r\ge1$) acts on the exponent lattice of $K$ by
the scalar matrix $p^r I_d$ of determinant $p^{dr}\ne1$, whereas every
element of $G_H$ or $G_2$ acts on that lattice by a power of $M$ or
$B^T$ of determinant $1$.

Finally, for $m\ge1$, the $y^0$-coefficient of any element of
$(u_1-1)R_2+(v-1)^m R_2$ lies in $(u_1-1)S_2+(v-1)^m S_2$, which does
not contain $(v-1)^{m-1}$ (modulo $(u_1-1)S_2$,
$S_2/(u_1-1)S_2\cong K_{q_1}[u_2^{\pm1},u_3^{\pm1}][v^{\pm1}]$). Hence
$(u_1-1)R_2+(v-1)^m R_2$ is an infinite strictly descending chain above
$(u_1-1)R_2$, so $R_2/(u_1-1)R_2$ has infinite length and
$\operatorname{Kdim}(R_2)\ge2$. $\square$

### 4.3 EQ-19 and two-term fullness audit on $R_2$

**Theorem 6 (1-critical modules $N_0,N_v$ and two-term fullness in $R_2$).**
In $R_2$:

1. $y-1$ satisfies two-term fullness:
   \[
      (y-1)(-q_3(q_3-q_1)^{-1}) + q_1(y-1)(q_3-q_1)^{-1} = 1.          \tag{12}
   \]
2. Put $N_0=R_2/(u_1-1)R_2$ and $N_v=R_2/(v-1)R_2$. Both are cyclic,
   Goldie-torsion, $1$-critical right $R_2$-modules of infinite length:
   the nonzero $R_2$-submodules of $N_0$ are precisely $f(v)N_0$ for
   monic $f(v)\in K[v]$ with $f(0)\ne0$, and the nonzero $R_2$-submodules
   of $N_v$ are precisely $I N_v$ for nonzero right ideals $I\subseteq S$
   (a non-distributive lattice).
3. On both $N_0$ and $N_v$, every nonzero tail $t\in R_2\setminus\{0\}$
   satisfies $c(t)=0$, i.e., $C(N_0,t)$ and $C(N_v,t)$ hold.

*Proof.* The strategy is to decompose both modules into pairwise
non-isomorphic $S$-isotypic or $v$-eigenspace summands indexed by
$k\in\mathbb Z$, and then use spaced-out $y$-powers to achieve
coprimality in $K[v^{\pm1}]$ (for $N_0$) or in $S$ via G3 for $S$
(for $N_v$).

(1) Since $\tau(q_3)=q_1$, we have $q_1(y-1)-(y-1)q_3=q_3-q_1\in K^\times$,
giving (12).

(2) Let $V_0=S/(u_1-1)S\cong K_{q_1}[u_2^{\pm1},u_3^{\pm1}]$. On $V_0$,
right multiplication by $u_1$ acts on $u_2^r u_3^s$ by the scalar
$q_3^{-r}q_2^s$, which are pairwise distinct for $(r,s)\in\mathbb Z^2$.
Hence every nonzero $S$-submodule of $V_0$ contains a unit $u_2^r u_3^s$,
so $V_0$ is simple with $\operatorname{End}_S(V_0)=K$. Write
$N_0=\bigoplus_{k\in\mathbb Z}W_k$ with $W_k=(V_0\otimes_K K[v^{\pm1}])y^k$;
right multiplication by $s\in S_2$ acts on $W_k$ via $\tau^k(s)$, so
$W_k\cong V_0^{\tau^k}\otimes_K K[v^{\pm1}]$ over $S$. For $\ell\ne k$, $\tau^{\ell-k}(u_1)=\lambda\,u_1^a u_2^b u_3^c$ with
$\lambda\in K^\times$ and $(a,b,c)=M_3^{\ell-k}e_1$ having $(b,c)\ne(0,0)$ (as
$M_3$ has no roots of unity as eigenvalues). Right multiplication by
$\tau^{-k}(u_1)-1$ kills $1\cdot y^k$ in $W_k$, whereas on $W_\ell$ it
acts on $V_0$ as right multiplication by $\lambda\,u_1^a u_2^b u_3^c-1$, which
shifts $(u_2,u_3)$-support by $(b,c)\ne(0,0)$ and is therefore
injective. Hence the simple $S$-modules $V_0^{\tau^k}$ are pairwise
non-isomorphic. Every $R_2$-submodule
$U\subseteq N_0$ therefore splits as $U=\bigoplus_k(V_0\otimes_K E_k)y^k$,
with each $E_k$ an ideal of $K[v^{\pm1}]$ (by $v^{\pm1}$-invariance) and
$E_{k+1}=E_k$ (by $y^{\pm1}$-invariance). Since $K[v^{\pm1}]$ is a PID,
$N_0$ is $1$-critical of infinite length.

For $N_v=\bigoplus_{k\in\mathbb Z}S y^k$, right multiplication by $v$
acts on $S y^k$ by the scalar $\mu_k\in K^\times$ defined by
$\tau^k(v)=\mu_k v$ (since $v$ and $K$ are central in $S_2$,
$(a_k y^k)v = a_k \mu_k v y^k \equiv a_k \mu_k y^k \pmod{(v-1)R_2}$).
For any $k,\ell\in\mathbb Z$, the cocycle identity
$\mu_k v=\tau^k(v)=\tau^{k-\ell}(\mu_\ell v)=\tau^{k-\ell}(\mu_\ell)\mu_{k-\ell}v$
gives $\mu_k-\tau^{k-\ell}(\mu_\ell)=\tau^{k-\ell}(\mu_\ell)(\mu_{k-\ell}-1)$,
which vanishes for $k=\ell$ and is a nonzero element of $K^\times$ for
$k\ne\ell$ (since $\tau^m(v)\ne v$ for $m\ne0$). Given any
$x=\sum_{k\in F}a_k y^k\in U$ (with $F\subset\mathbb Z$ finite) and
$k_0\in F$, right multiplication of $x$ by
$\prod_{\ell\in F\setminus\{k_0\}}(v-\tau^{-\ell}(\mu_\ell))\in K[v]$
kills every summand $k\ne k_0$ and scales $a_{k_0}y^{k_0}$ by a nonzero
element $\gamma\in K^\times$; multiplying on the right by
$\tau^{-k_0}(\gamma^{-1})\in K^\times$ isolates $a_{k_0}y^{k_0}\in U$.
Thus every $R_2$-submodule $U\subseteq N_v$ splits as
$U=\bigoplus_k I_k y^k$ with right ideals $I_k\subseteq S$ (since
$\tau^k(S)=S$) and $I_{k+1}=I_k$ (by $y^{\pm1}$-invariance). Because
$\operatorname{Kdim}(S)=1$ for the generic quantum $3$-torus with
multiplicatively independent $q_1,q_2,q_3$ (McConnell--Pettit 1988,
J.\ London Math.\ Soc.\ 38, 47--55), every nonzero $I\subseteq S$
has finite colength $\operatorname{length}_S(S/I)<\infty$, so $N_v$ is
$1$-critical of infinite length.

(3) Write $0\ne t=\sum_{j=d_1}^{d_2} s_j y^j\in R_2$ ($s_j\in S_2$, $s_{d_2}\ne0$).

*On $N_0$:* by (2) and Jacobson density on $V_0$, an element
$m=\sum_k w_k(v)y^k\in N_0$ generates $N_0$ iff the $K[v^{\pm1}]$-gcd of
all $(u_2,u_3)$-coefficients of all $w_k(v)$ is $1$. Let
$h(v)\in K[v^{\pm1}]$ be the $K[v^{\pm1}]$-content of $s_{d_2}\in S[v^{\pm1}]$.
For any irreducible $p(v)\in K[v]$ not dividing $\tau^k(h(v))$, the
image of $\tau^k(s_{d_2})$ in $S[v^{\pm1}]/(p(v))\cong S\otimes_K(K[v]/(p(v)))$
is nonzero; because $V_0\otimes_K(K[v]/(p(v)))$ is a faithful module
over this simple ring, there exists $w\in V_0$ with
$p(v)\nmid w\cdot\tau^k(s_{d_2})$. Pick $k_0=0$ and $w_0\in V_0$ with
$w_0\cdot s_{d_2}\ne0$, and let $p_1,\dots,p_L\in K[v]$ be the finitely many
irreducible factors of its content. For each $i$, since $K[v^{\pm1}]$
has no proper nonzero $\tau^m$-invariant ideal ($m\ge1$), at most
finitely many $k$ have $p_i\mid\tau^k(h(v))$ (otherwise two translates
$\tau^{-k}(p_i)$ divide $h(v)$ and are associates). Choose
$k_1,\dots,k_L\in\mathbb Z$ with $|k_r-k_{r'}|>d_2-d_1$ for $r\ne r'$
($0\le r,r'\le L$) and $p_i\nmid\tau^{k_i}(h(v))$, and pick $w_i\in V_0$
with $p_i\nmid w_i\cdot\tau^{k_i}(s_{d_2})$. Then the $y^{k_r+d_2}$-components
of $(\sum_{r=0}^L w_r y^{k_r})\cdot t$ are $w_r\cdot\tau^{k_r}(s_{d_2})$
($0\le r\le L$), whose global gcd is $1$. Hence $c(t)=0$ on $N_0$.

*On $N_v$:* write $s_{d_2}=\sum_i c_i v^i$ ($c_i\in S$, not all $0$). For
$a\in S$, the $y^{k+d_2}$-component of $(a y^k)\cdot t$ is
$a\tilde s_{d_2}(k)$, where $\tilde s_{d_2}(k)=\sum_i\tau^k(c_i)\mu_k^i\in S$.
Picking a monomial $u^w$ in the support of some $c_{i_0}\ne0$, writing
$\tau^k(u^w)=\lambda_{k,w} u^{M_3^k w}$ with $\lambda_{k,w}\in K^\times$,
its $u^{M_3^k w}$-coefficient in $\tilde s_{d_2}(k)$ is
$\lambda_{k,w}\,\tau^k(\sum_i\gamma_{i,w}v^i)|_{v=1}$, which vanishes
for at most finitely many $k$ because $K[v^{\pm1}]$ has no proper
$\tau^m$-invariant ideals. Choose $k_1,k_2$ with $|k_2-k_1|>d_2-d_1$ and
$\tilde s_{d_2}(k_1),\tilde s_{d_2}(k_2)\ne0$. Since $S$ is a simple
Noetherian domain with infinite centre $K$ and $\operatorname{Kdim}(S)=1$,
G0 gives $a_2\in S$ such that
$\tilde s_{d_2}(k_1)S+a_2\tilde s_{d_2}(k_2)S=S$.
Then $(y^{k_1}+a_2 y^{k_2})\cdot t$ has $y^{k_1+d_2}$- and
$y^{k_2+d_2}$-components generating $S$ as a right ideal, so it generates
$N_v$ by (2). Hence $c(t)=0$ on $N_v$. $\square$

## 5. Scope and non-claims

These results narrow the falsification landscape without producing a
counterexample to G1, G2, or G3, and without proving G3 for $R_H$ or
$R_2$ (verified only on $N_0$, $N_v$, and $y-1$). We do not prove
$\operatorname{Kdim}(R_H)\ge2$, and Theorem 4 assumes that $K*G$ is a
domain and uses finite-index ascent/descent from Lemma 3 of
[W64-F3](lane-W64-F3-colength-sequence.md). Exact symbolic verification
of equations (1)--(2), the automorphism relations and inverses of $R_H$
and $R_2$, conjugation characters, two-term fullness (12), the twisted
separator on $N_v$, and the witness for $C(N_0,(v-1)^2)$ is recorded in
[`research/lane_RC7_F_verify.py`](../research/lane_RC7_F_verify.py).
