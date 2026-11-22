# Stable-submodule deviation over \(R[y]\): localization bounds, \(e=0\) collapse, and exact Nagata classification

## Notation and standing conventions

Throughout, \(R\) is a nonzero right Noetherian ring with an infinite central
field \(k\) (specialized to simple \(R\) where stated). All modules are right
modules, products are written in the displayed order, and \(\operatorname{Kdim}_R\)
is Gabriel–Rentschler Krull dimension (\(-1\) for the zero module). Given a
finitely generated right \(R\)-module \(X\) and an \(R\)-endomorphism
\(\varphi\in\operatorname{End}_R(X)\), we view \(X\) as a finitely generated
right module over the right Noetherian polynomial ring \(R[y]\) via
\(x\cdot y=\varphi(x)\), and write
\(\operatorname{dev}_\varphi(X):=\operatorname{Kdim}_{R[y]}(X)\)
(the deviation of the lattice of \(\varphi\)-stable \(R\)-submodules, as in
[W64-K §2](lane-W64-K-k0-filter.md)). Set \(S:=k[y]\setminus\{0\}\),
\(R(y):=S^{-1}R[y]=R\otimes_k k(y)\), and \(X(y):=S^{-1}X=X\otimes_{k[y]}k(y)\).
Let \(T_S(X):=\{x\in X:\exists\,0\neq p\in k[y],\,p(y)x=0\}\) be the
\(k[y]\)-torsion submodule of \(X\).

For a cyclic Goldie-torsion module \(M=R/I\) (with \(I\) containing a regular
element), we say the **fixed-\(I\) theorem** holds at \(I\) if for every
\(x\in R\) and every \(0\neq t\in R\) there exists \(H\in R\) with
\(I+(x+Ht)R=R\). For a finite list \(\mathcal T\) of integer-level epic-germ
tests in the sense of [core-theorem Lemma 3.6](core-theorem.md), a source
\(f=x+H_1t\) satisfying \(\mathcal T\) with \(J=I+fR\),
\(e=\operatorname{Kdim}_R(R/J)\ge0\), \(A_f=(I:f)\), and a good second source
\(g=H_2t\in Rt\) (meaning \(J+gA_f=R\)), we keep the exact notation
\((Q_\infty(f,g), X_g, \varphi_g)\) of
[bilateral-merge](bilateral-merge-2026-11-01.md) and \((X_g^{>e},\overline\varphi_g)\)
of [colon-transversality](colon-transversality-2026-11-01.md). Here
\(t_{\le0}(X)\) denotes the largest Artinian (Krull dimension at most \(0\))
right \(R\)-submodule of \(X\).

## 0. Summary of results

1. **Logical status of the stable-deviation closing lemma at \(\omega\)-critical \(R/I\) (Section 1).**
   At an \(\omega\)-critical \(R/I\), every good \(g\) already satisfies
   \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le\operatorname{Kdim}_R(X_g)<\omega\)
   (finiteness is automatic). The proposed closing lemma of
   [W64-K §2](lane-W64-K-k0-filter.md)
   (\(\exists\) good \(g\) with \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le e\))
   is logically equivalent to the fixed-\(I\) theorem at \(I\); in particular, it holds with
   \(X_g=0\) in the Nagata ring \(T\) (via [W25-T](lane-W25-T-differential-jets.md)), so no counterexample to it
   exists in \(T\). Conversely, proving the closing lemma only above a uniform integer
   threshold \(e>N(I)\) already implies the fixed-\(I\) theorem at \(I\) down to \(e=-1\) by the
   two-call induction.

2. **Exact localization sandwich for \(\operatorname{dev}_\varphi(X)\) (Theorem 2.2).**
   For \(k[y]\)-torsion-free \(X\), let \(\alpha:=\operatorname{Kdim}_{R(y)}(X(y))\)
   and let \(\beta^*\) be the least ordinal strictly exceeding
   \(\operatorname{Kdim}_{R[y]}(X/p(y)X)\) for every irreducible \(p\in k[y]\)
   (so \(\beta^*=0\) when \(X\) is \(k[y]\)-divisible). Then
   \[
     \max(\alpha,\beta^*)\;\le\;\operatorname{dev}_\varphi(X)\;\le\;\beta^*+\alpha.
   \]

3. **Exact characterization of \(\operatorname{dev}_\varphi(X)=0\) and \(e=0\) collapse (Theorem 3.2, Corollary 3.3).**
   For \(X\neq0\) with \(t_{\le0}(X)=0\) and injective \(\varphi\),
   \(\operatorname{dev}_\varphi(X)=0\) holds if and only if every
   \(0\neq p\in k[y]\) acts as an automorphism of \(X\) and
   \(\operatorname{Kdim}_{R(y)}(X)=0\). Consequently, whenever
   \(\dim_k R<|k|\) (for example, any countably-dimensional simple right
   Noetherian \(\mathbb C\)-algebra), no nonzero \(X^{>0}\) has
   \(\operatorname{dev}_\varphi(X^{>0})=0\): at \(e=0\), the closing lemma collapses
   identically to the old revised first gap \(\operatorname{Kdim}_R(R/Q_\infty(f,g))\le0\).
   The cardinality hypothesis is sharp: over \(R=\mathbb Q(t)[\partial;d/dt]\)
   (\(Z(R)=\mathbb Q\), \(\dim_{\mathbb Q}R=|\mathbb Q|\)), \(X=R\) has
   \(\operatorname{Kdim}_R(X)=1\) and \(t_{\le0}(X)=0\), yet left multiplication
   by \(t\) gives \(\operatorname{dev}_t(X)=0\) (Example 3.4).

4. **Fibre-to-generic Krull dimension drop for \(\dim_k R\le\aleph_0<|k|\) (Theorem 4.1, Corollary 4.2).**
   If \(k\) is uncountable, \(\dim_k R\le\aleph_0\), \(d<\omega_1\), and
   \(\operatorname{Kdim}_R(X/(y-c)X)\le d\) for uncountably many \(c\in k\),
   then \(\operatorname{Kdim}_{R(y)}(X(y))\le d\). Over an uncountable
   algebraically closed field \(k\) (e.g. \(\mathbb C\)) with
   \(\dim_k R\le\aleph_0\) and \(k[y]\)-torsion-free \(X\), this gives the
   partial converse to W64-K Lemma 3:
   \(\operatorname{dev}_\varphi(X)<\omega\) holds if and only if
   \(\sup_{c\in k}\operatorname{Kdim}_R(X/(y-c)X)<\omega\).

5. **Complete classification of \(\operatorname{dev}_a(T/xT)\) in the Nagata ring (Theorem 5.1).**
   In the Nagata ring \(T=C[b;\eta][x;\epsilon]\) of
   [W25-T](lane-W25-T-differential-jets.md), the cyclic module \(Y=T/xT\) is
   \(\omega\)-critical with \(\operatorname{End}_T(T/xT)\cong D_0[b;\eta]\).
   For \(0\neq a\in D_0\), \(\operatorname{dev}_a(T/xT)=\omega\); in particular,
   for \(a=z_2\) (and identically in the complex Nagata ring \(T^{\mathbb C}\),
   where \(\dim_{\mathbb C}T^{\mathbb C}=|\mathbb C|\)), every fibre
   \(Y/(z_2-c)Y\) vanishes for \(c\neq0\) while
   \(\operatorname{Kdim}_{T(y)}(Y(y))=\operatorname{dev}_{z_2}(Y)=\omega\),
   proving sharpness of \(\dim_k R<|k|\) in Theorem 4.1 at dimension \(\omega\).
   Conversely, for \(a=b+c\) (\(c\in\mathbb Q\)), \(T/xT\) is \(1\)-critical
   over \(T[y]\), so \(\operatorname{dev}_a(T/xT)=1\) (an explicit drop from
   \(\omega\) to \(1\)). No \(0\neq a\in D_0[b;\eta]\) achieves
   \(\operatorname{dev}_a(T/xT)=0\).

Nothing here proves or refutes the stable-deviation closing lemma or the infinite-dimension frontier in general.

---

## 1. Status of the stable-deviation closing lemma at an \(\omega\)-critical module

We record three elementary structural observations clarifying the scope of the stable-deviation closing lemma of
[W64-K §2](lane-W64-K-k0-filter.md).

**Proposition 1.1.** Let \(R\) be simple right Noetherian with infinite central
field \(k\), and let \(M=R/I\) be \(\omega\)-critical with \(I\) containing a
regular element.

1. *(Automatic injectivity in W64-K Lemma 3.)* For any finitely generated right
   \(R\)-module \(X\) and any \(\varphi\in\operatorname{End}_R(X)\),
   \(1+\lambda\varphi\) is injective for all but finitely many
   \(\lambda\in k^\times\).
2. *(Automatic finiteness of \(\operatorname{dev}_{\overline\varphi_g}\)).* For every
   source \(f\) of residual \(e\ge0\) and every good second source \(g\in Rt\),
   \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le\operatorname{Kdim}_R(X_g)<\omega\).
3. *(Equivalence with the fixed-\(I\) theorem and threshold sufficiency.)*
   - If the fixed-\(I\) theorem holds at \(I\) (for offset \(0\) and every
     nonzero tail), then the closing lemma of [W64-K §2](lane-W64-K-k0-filter.md) holds at \(I\) with \(X_g=0\) (hence
     \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})=-1\le e\)). In
     particular, it holds at every nonzero principal right ideal \(dT\) of
     the Nagata ring \(T\) by [W25-T](lane-W25-T-differential-jets.md).
   - Conversely, if there exists a single integer \(N(I)\ge0\) such that for
     every \(x\in R\), every \(0\neq t\in R\), every finite list \(\mathcal T\)
     of integer-level epic-germ tests ([core-theorem Lemma 3.6](core-theorem.md)),
     and every \(\mathcal T\)-satisfying source
     \(f\in x+Rt\) of residual \(e>N(I)\), there exists a good \(g\in Rt\) with
     \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le e\), then the
     fixed-\(I\) theorem holds at \(I\).

*Proof.*
We use finite uniform dimension for (1), \(\omega\)-criticality for (2), and combine an initial finite-residual source with finite induction and the two-call descent for (3).

(1) Put \(K_c=\ker(\varphi-c)\) for \(c\in k\). For distinct
\(c_1,\dots,c_m\in k\), the operators \(P_i=\prod_{j\neq i}(\varphi-c_j)\) act
on \(K_{c_i}\) as nonzero scalars and annihilate \(K_{c_j}\) (\(j\neq i\)), so
the sum of the \(R\)-submodules \(K_c\) is direct. Since \(X\) is Noetherian
over \(R\), it has finite uniform dimension, so \(K_c=0\) for cofinitely many
\(c\in k\). Setting \(c=-\lambda^{-1}\) yields the claim.

(2) Since \(g\) is good, \(J+gA_f=R\) with \(J\neq R\), so
\(gA_f\not\subseteq I\). Thus \(Q_\infty(f,g)\supseteq I+gA_f\supsetneq I\).
Because \(R/I\) is \(\omega\)-critical, \(\operatorname{Kdim}_R(X_g)=
\operatorname{Kdim}_R(R/Q_\infty(f,g))<\omega\).

(3) If the fixed-\(I\) theorem holds at \(I\), choose a regular \(b\in A_f=(I:f)\) and apply it to
offset \(0\) and tail \(tb\) to get \(g=H_2t\in Rt\) with \(I+gbR=R\). Then
\(J+gA_f\supseteq I+gbR=R\) (good) and \(Q_\infty(f,g)\supseteq I+gA_f=R\), so
\(X_g=0\). Conversely, assume the threshold hypothesis. Given \((x,t,\mathcal T)\),
[core-theorem Lemma 3.6](core-theorem.md) supplies \(f_0\in x+Rt\) satisfying
\(\mathcal T\). If \(f_0\in I\), simplicity of \(R\) and \(t\neq0\) give
\(H_1\in R\) with \(H_1t\notin I\), and pencil stability in
[core-theorem Lemma 3.6](core-theorem.md) gives \(\lambda\in k^\times\) such
that \(f:=f_0+\lambda H_1t\in x+Rt\) still satisfies \(\mathcal T\) while
\(f\notin I\); if \(f_0\notin I\), set \(f:=f_0\). In either case
\(I+fR\supsetneq I\), so \(\omega\)-criticality of \(R/I\) forces
\(e=\operatorname{Kdim}_R(R/(I+fR))<\omega\). Whenever \(e>N(I)\), the
threshold hypothesis gives a good \(g\in Rt\) with
\(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le e\). By part (1),
[W64-K Lemma 3](lane-W64-K-k0-filter.md),
[colon-transversality Thm. 2.2(ii)](colon-transversality-2026-11-01.md) (for the
residual drop), and [core-theorem Lemma 3.6](core-theorem.md) (for pencil
stability of \(\mathcal T\)), cofinitely many \(\lambda\in k^\times\) give
\(\operatorname{Kdim}_R(R/(I+(f+\lambda g)R))<e\) with \(f+\lambda g\) still
satisfying \(\mathcal T\). Finite induction on \(e\) produces a uniform residual
bound \(N(I)\) across all \((x,t,\mathcal T)\). Then the two-call induction
([core-theorem §4](core-theorem.md) and [W25-T §5](lane-W25-T-differential-jets.md))
lowers the residual bound from \(N(I)\) to \(-1\). \(\square\)

---

## 2. Exact localization sandwich for \(\operatorname{dev}_\varphi(X)\)

The strategy is to saturate \(R[y]\)-submodules with respect to the central
multiplicative set \(S=k[y]\setminus\{0\}\) so that every \(S\)-torsion
subquotient embeds into a finite cyclic torsion quotient \(X/q(y)X\), and then
induct on the Krull dimension of the localization \(X(y)\).

**Lemma 2.1 (Saturation lemma).** Let \(X\) be a finitely generated
\(k[y]\)-torsion-free right \(R[y]\)-module.
1. If \(U\subseteq X\) is \(S\)-saturated (i.e., \(X/U\) is
   \(k[y]\)-torsion-free), then \(U\cap q(y)X=q(y)U\) and the natural map
   \(U/q(y)U\to X/q(y)X\) is injective for every \(q\in S\).
2. If \(Y_2\subseteq Y_1\subseteq X\) are \(R[y]\)-submodules with
   \(S^{-1}(Y_1/Y_2)=0\), then \(Y_1/Y_2\) is an \(R[y]\)-subquotient of
   \(X/q(y)X\) for some \(q\in S\).

*Proof.*
(1) If \(x=q(y)w\in U\) with \(w\in X\), then \(q(y)(w+U)=0\) in the
\(k[y]\)-torsion-free module \(X/U\), so \(w\in U\) and \(x\in q(y)U\).

(2) Let \(\widetilde Y_2:=\{x\in X:\exists s\in S,\,sx\in Y_2\}\) be the
\(S\)-saturation of \(Y_2\) in \(X\). Since \(S^{-1}(Y_1/Y_2)=0\), we have
\(Y_1\subseteq\widetilde Y_2\). Because \(R[y]\) is right Noetherian,
\(\widetilde Y_2\) is finitely generated over \(R[y]\), so \(q(y)\widetilde Y_2
\subseteq Y_2\) for some \(q\in S\). Thus \(Y_1/Y_2\) is a subquotient of
\(\widetilde Y_2/q(y)\widetilde Y_2\), which embeds into \(X/q(y)X\) by (1).
\(\square\)

**Theorem 2.2 (Localization sandwich).** Let \(X\) be a nonzero finitely
generated \(k[y]\)-torsion-free right \(R[y]\)-module, with \(\varphi\in\operatorname{End}_R(X)\)
denoting right multiplication by \(y\). Set
\(\alpha:=\operatorname{Kdim}_{R(y)}(X(y))\ge0\), and let \(\beta^*\) be the
least ordinal strictly greater than \(\operatorname{Kdim}_{R[y]}(X/p(y)X)\) for
every irreducible \(p\in k[y]\) (so \(\beta^*=0\) if \(X=p(y)X\) for all
irreducible \(p\)). Then
\[
  \max(\alpha,\beta^*)\;\le\;\operatorname{dev}_\varphi(X)
  \;\le\;\beta^*+\alpha,
\]
where \(+\) is ordinal addition. In particular, if \(X\) is
\(k[y]\)-divisible (\(\beta^*=0\)), then \(\operatorname{dev}_\varphi(X)=\alpha\).

*Proof.*
We bound every \(S\)-torsion subquotient strictly below \(\beta^*\) via Lemma 2.1, then induct on \(\alpha\) by splitting each link of a descending chain into its \(S\)-torsion part and a saturated \(k[y]\)-torsion-free quotient.

First, every \(S\)-torsion subquotient \(Y_1/Y_2\) of \(X\) satisfies
\(\operatorname{Kdim}_{R[y]}(Y_1/Y_2)<\beta^*\): by Lemma 2.1(2) it is a
subquotient of \(X/q(y)X\) for some \(q\in S\), and factoring
\(q=c\,p_1\cdots p_r\) into irreducibles gives a finite filtration
\(X\supseteq p_1 X\supseteq p_1 p_2 X\supseteq\cdots\supseteq qX\) of
\(X/q(y)X\) whose \(i\)-th factor satisfies
\(p_1\cdots p_{i-1}X/p_1\cdots p_i X\cong X/p_i(y)X\) (using injectivity of
\(p_1\cdots p_{i-1}\) on the \(k[y]\)-torsion-free module \(X\)),
each of \(R[y]\)-dimension \(<\beta^*\); the max formula gives
\(\operatorname{Kdim}_{R[y]}(X/q(y)X)<\beta^*\) (and \(-1<\beta^*\) when
\(r=0\)).

*Upper bound.* We induct on \(\alpha\ge0\). Let
\(X=Y_0\supseteq Y_1\supseteq\cdots\) be any descending chain of
\(R[y]\)-submodules. If \(\alpha=0\), \(X(y)\) has finite length over \(R(y)\),
so \(S^{-1}(Y_n/Y_{n+1})=0\) for all \(n\ge N\). Hence
\(\operatorname{Kdim}_{R[y]}(Y_n/Y_{n+1})<\beta^*\) for all \(n\ge N\),
giving \(\operatorname{dev}_\varphi(X)\le\beta^*=\beta^*+0\).

For \(\alpha>0\), choose \(N\) such that
\(\alpha_n:=\operatorname{Kdim}_{R(y)}(S^{-1}(Y_n/Y_{n+1}))<\alpha\) for all
\(n\ge N\). Fix \(n\ge N\) and let \(\widetilde Y_n\supseteq\widetilde Y_{n+1}\)
be the \(S\)-saturations in \(X\). Consider the short exact sequence
\[
  0\to (Y_n\cap\widetilde Y_{n+1})/Y_{n+1}\to Y_n/Y_{n+1}
   \to Y_n/(Y_n\cap\widetilde Y_{n+1})\to 0.
\]
The left term is \(S\)-torsion, hence has \(R[y]\)-dimension
\(<\beta^*<\beta^*+\alpha\). If \(\alpha_n=-1\), then \(Y_n\subseteq
\widetilde Y_{n+1}\) and the right term vanishes. If \(\alpha_n\ge0\), the
right term embeds into the \(k[y]\)-torsion-free module
\(W_n:=\widetilde Y_n/\widetilde Y_{n+1}\), which has
\(S^{-1}W_n\cong S^{-1}(Y_n/Y_{n+1})\) of \(R(y)\)-dimension
\(\alpha_n<\alpha\). Moreover, for every irreducible \(p\in k[y]\),
\(W_n/pW_n\) is a quotient of \(\widetilde Y_n/p\widetilde Y_n\hookrightarrow
X/pX\) (Lemma 2.1(1)), so \(\beta^*(W_n)\le\beta^*\). By the induction
hypothesis,
\(\operatorname{Kdim}_{R[y]}(W_n)\le\beta^*(W_n)+\alpha_n\le\beta^*+\alpha_n
<\beta^*+\alpha\). Thus \(\operatorname{Kdim}_{R[y]}(Y_n/Y_{n+1})<\beta^*+\alpha\)
for all \(n\ge N\), whence \(\operatorname{dev}_\varphi(X)\le\beta^*+\alpha\).

*Lower bound.* Standard localization gives
\(\alpha=\operatorname{Kdim}_{R(y)}(S^{-1}X)\le\operatorname{Kdim}_{R[y]}(X)\)
(matching any descending chain \(V_n\subseteq X(y)\) to \(V_n\cap X\), whose
quotients localize to \(V_n/V_{n+1}\)). For every irreducible \(p\in k[y]\)
with \(X/pX\neq0\), injectivity of \(p\) gives the strictly descending chain
\(X\supset pX\supset p^2X\supset\cdots\) with factors \(X/pX\), so
\(\operatorname{Kdim}_{R[y]}(X/pX)+1\le\operatorname{dev}_\varphi(X)\). Taking
the supremum over all irreducible \(p\) gives \(\beta^*\le\operatorname{dev}_\varphi(X)\)
(trivially so when \(\beta^*=0\) since \(X\neq0\)). \(\square\)

---

## 3. Characterization of \(\operatorname{dev}_\varphi(X)=0\) and \(e=0\) collapse

We first record the elementary finite-field-extension lemma needed to rule out
\(k[y]\)-torsion simple \(R[y]\)-subquotients on \(X^{>0}\).

**Lemma 3.1.** Let \(k'/k\) be a finite field extension of degree \(d\), and
let \(V\) be a simple right module over \(R':=R\otimes_k k'\). Then \(V\) is
semisimple of length at most \(d\) as a right \(R\)-module (in particular,
\(\operatorname{Kdim}_R(V)=0\)).

*Proof.* Since \(V\) is cyclic over \(R'\), it is finitely generated over \(R\),
so it admits a maximal \(R\)-submodule \(W\subsetneq V\). Fix a \(k\)-basis
\(e_1,\dots,e_d\) of \(k'\) and define an \(R\)-module homomorphism
\(\Phi:V\to(V/W)^d\) by \(\Phi(v)=(ve_1+W,\dots,ve_d+W)\). Its kernel is
\(\{v\in V:vk'\subseteq W\}\), which is an \(R'\)-submodule contained in
\(W\subsetneq V\). By simplicity of \(V\) over \(R'\), \(\ker\Phi=0\), so
\(V\) embeds into the semisimple \(R\)-module \((V/W)^d\) of length \(d\).
\(\square\)

**Theorem 3.2 (Characterization of \(\operatorname{dev}_\varphi(X)=0\)).**
Let \(X\neq0\) be a finitely generated right \(R\)-module with
\(t_{\le0}(X)=0\) (no nonzero Artinian \(R\)-submodule), and let
\(\varphi\in\operatorname{End}_R(X)\) be injective. The following are
equivalent:
1. \(\operatorname{dev}_\varphi(X)=0\) (i.e., \(X\) has finite length over \(R[y]\)).
2. Every \(0\neq p\in k[y]\) acts as an automorphism of \(X\), and
   \(\operatorname{Kdim}_{R(y)}(X)=0\).

*Proof.*
Noetherianity over \(R\) identifies the \(R[y]\)- and \(R(y)\)-submodule lattices once every nonzero \(p\in k[y]\) is invertible on \(X\), while \(t_{\le0}(X)=0\) and Lemma 3.1 rule out \(k[y]\)-torsion composition factors in the converse direction.

\((2)\Rightarrow(1)\). Since \(p(\varphi)\) is an automorphism of \(X\) for
every \(0\neq p\in k[y]\), \(X\) is an \(R(y)\)-module with \(X=X(y)\). Let
\(N\subseteq X\) be any \(R[y]\)-submodule. For any \(0\neq p\in k[y]\),
\(p(\varphi)(N)\subseteq N\) yields an ascending chain of \(R\)-submodules
\(N\subseteq p(\varphi)^{-1}(N)\subseteq p(\varphi)^{-2}(N)\subseteq\cdots\subseteq X\).
Because \(X\) is Noetherian over \(R\), \(p(\varphi)^{-n}(N)=p(\varphi)^{-n-1}(N)\)
for some \(n\), so \(p(\varphi)^{-1}(N)=N\). Thus every \(R[y]\)-submodule of
\(X\) is an \(R(y)\)-submodule, and \(\operatorname{dev}_\varphi(X)=
\operatorname{Kdim}_{R(y)}(X)=0\).

\((1)\Rightarrow(2)\). Since \(X\) is both Noetherian and Artinian over
\(R[y]\), it has a finite \(R[y]\)-composition series
\(0=X_0\subset X_1\subset\cdots\subset X_m=X\) with simple factors
\(V_i=X_i/X_{i-1}\). We show by induction on \(i\) that every \(0\neq p\in k[y]\)
acts as an automorphism on \(X_i\). This is vacuous for \(i=0\). Assume it holds
for \(X_{i-1}\), and let \(p\in k[y]\) be irreducible. Since \(V_i\) is simple
over \(R[y]\), either \(p(y)V_i=V_i\) (and \(\ker(p|_{V_i})=0\), so \(p\) is
an automorphism of \(V_i\) and hence of \(X_i\)), or \(p(y)V_i=0\). Suppose for
contradiction that \(p(y)V_i=0\). Then \(p(y)X_i\subseteq X_{i-1}=p(y)X_{i-1}\)
(by the induction hypothesis on \(X_{i-1}\)). For every \(x\in X_i\), there
exists a unique \(w\in X_{i-1}\) with \(p(y)x=p(y)w\), so
\(X_i=X_{i-1}\oplus\ker(p(y)|_{X_i})\). Thus
\(\ker(p(y)|_{X_i})\cong V_i\) is an \(R\)-submodule of \(X\). Because \(V_i\)
is a simple module over \(R[y]/(p(y))\cong R\otimes_k k'\) with
\(k'=k[y]/(p(y))\), Lemma 3.1 implies \(\operatorname{Kdim}_R(V_i)=0\),
contradicting \(t_{\le0}(X)=0\) and \(V_i\neq0\). Hence every irreducible (and
thus every nonzero) \(p\in k[y]\) is an automorphism of \(X=X_m\). By the
converse direction, the \(R[y]\)- and \(R(y)\)-submodule lattices of \(X\)
coincide, so \(\operatorname{Kdim}_{R(y)}(X)=\operatorname{dev}_\varphi(X)=0\).
\(\square\)

**Corollary 3.3 (\(e=0\) collapse when \(\dim_k R<|k|\)).**
Suppose \(\dim_k R<|k|\) (in particular, \(R\) is any countably-dimensional
right Noetherian algebra over an uncountable central field \(k\), such as
\(\mathbb C\)).
1. No nonzero finitely generated right \(R\)-module \(X\) with
   \(t_{\le0}(X)=0\) admits an injective \(\varphi\in\operatorname{End}_R(X)\)
   with \(\operatorname{dev}_\varphi(X)=0\).
2. Consequently, at residual \(e=0\), for every good second source \(g\),
   \[
     \operatorname{dev}_{\overline\varphi_g}(X_g^{>0})\le 0
     \quad\Longleftrightarrow\quad
     X_g^{>0}=0
     \quad\Longleftrightarrow\quad
     \operatorname{Kdim}_R(R/Q_\infty(f,g))\le 0.
   \]
   Thus at \(e=0\) over such rings, the stable-deviation closing lemma provides no relaxation beyond the
   original revised first gap of [bilateral-merge §5](bilateral-merge-2026-11-01.md).

*Proof.* For (1), if \(X\neq0\) had \(\operatorname{dev}_\varphi(X)=0\),
Theorem 3.2 would make \(X\) a nonzero \(k(y)\)-vector space. Because
\(\{(y-c)^{-1}:c\in k\}\) is \(k\)-linearly independent in \(k(y)\),
\(\dim_k X\ge\dim_k k(y)=|k|\). On the other hand, \(X\) is a quotient of
\(R^m\) for some \(m<\infty\), so \(\dim_k X\le m\cdot\dim_k R<|k|\) (since
\(|k|\) is infinite), a contradiction. (2) follows immediately by applying (1)
to \(X=X_g^{>0}\). \(\square\)

**Example 3.4 (Sharpness of \(\dim_k R<|k|\) at \(e=0\)).**
Let \(R=\mathbb Q(t)[\partial;d/dt]\) with \([\partial,t]=1\). Then \(R\) is a
simple right (and left) Noetherian domain (in fact a PID) with full centre
\(Z(R)=\mathbb Q\), \(\dim_{\mathbb Q}R=\aleph_0=|\mathbb Q|\), and
\(\operatorname{Kdim}_R(R)=1\). Take \(X=R\) (so \(t_{\le0}(X)=0\)) and
\(\varphi(r)=tr\). Every \(0\neq p\in\mathbb Q[y]\) acts as left
multiplication by the unit \(p(t)\in\mathbb Q(t)^\times\). Moreover, any
nonzero \(\varphi\)-stable right ideal \(L\subseteq R\) is stable under
\(\operatorname{ad}_t=[t,-]\). For any nonzero
\(u=\sum_{i=0}^n\partial^i c_i\in L\) with \(c_i\in\mathbb Q(t)\) and
\(c_n\neq0\), \([t,\partial^i]=-i\partial^{i-1}\) yields
\(\operatorname{ad}_t^n(u)=(-1)^n n!\,c_n\in L\). Since \(c_n\) is a unit in \(R\), \(L=R\). Hence
\(X\) is simple over \(R[y]\), giving \(\operatorname{dev}_\varphi(X)=0<1=
\operatorname{Kdim}_R(X)\).

---

## 4. Fibre-to-generic Krull dimension drop for \(\dim_k R\le\aleph_0<|k|\)

The cardinality argument of Corollary 3.3 extends by transfinite induction to
all countable ordinals \(d<\omega_1\), yielding a partial converse to W64-K
Lemma 3.

**Theorem 4.1 (Fibre-to-generic Krull dimension bound).**
Let \(k\) be an uncountable central field and \(R\) a right Noetherian
\(k\)-algebra with \(\dim_k R\le\aleph_0\). Let \(X\) be a finitely generated
right \(R\)-module with \(\varphi\in\operatorname{End}_R(X)\), and let
\(d<\omega_1\) be a countable ordinal (or \(d=-1\)). If there exists an
uncountable subset \(U\subseteq k\) such that
\[
  \operatorname{Kdim}_R(X/(y-c)X)\le d\qquad\text{for all }c\in U,
\]
then \(\operatorname{Kdim}_{R(y)}(X(y))\le d\).

*Proof.* We induct on \(d\) by saturating any descending chain in \(X(y)\) back to \(X\), reducing to \(X/(y-c)X\) via Lemma 2.1(1), and using uncountability of \(U\) to extract a uniform step index and ordinal across uncountably many fibres. Replacing \(X\) by \(\overline X=X/T_S(X)\) does
not change \(X(y)\) and only replaces \(X/(y-c)X\) by a quotient, so we may
assume \(X\) is \(k[y]\)-torsion-free. Notice \(\dim_k X\le\aleph_0\).

*Base case \(d=-1\).* For every \(c\in U\), \(y-c\) is both injective and
surjective on \(X\), hence an automorphism of \(X\). If \(0\neq x\in X\), the
uncountable family \(\{(y-c)^{-1}x:c\in U\}\) in \(X\) must satisfy a
nontrivial finite \(k\)-linear relation \(\sum_{j=1}^m a_j(y-c_j)^{-1}x=0\)
with distinct \(c_j\in U\) and some \(a_{j_0}\neq0\). Applying
\(Q(y)=\prod_{l=1}^m(y-c_l)\) (which commutes with all \((y-c_j)^{-1}\)) gives
\(P(y)x=0\), where \(P(y)=\sum_{j=1}^m a_j\prod_{l\neq j}(y-c_l)\in k[y]\)
satisfies \(P(c_{j_0})=a_{j_0}\prod_{l\neq j_0}(c_{j_0}-c_l)\neq0\). Thus \(P\neq0\), contradicting that \(X\) is
\(k[y]\)-torsion-free. Hence \(X=0\) and \(\operatorname{Kdim}_{R(y)}(X(y))=-1\).

*Induction step \(0\le d<\omega_1\).* Let \(V_0\supseteq V_1\supseteq\cdots\)
be any descending chain of \(R(y)\)-submodules of \(X(y)\). Identify \(X\) with
its image in \(X(y)\) and put \(X_n:=V_n\cap X\). Each \(X_n\) is
\(S\)-saturated in \(X\) with \(S^{-1}X_n=V_n\). For every \(c\in k\),
Lemma 2.1(1) gives \(X_n\cap(y-c)X=(y-c)X_n\), so the chain
\(W_n(c):=(X_n+(y-c)X)/(y-c)X\subseteq X/(y-c)X\) satisfies, by the modular law,
\[
  W_n(c)/W_{n+1}(c)
  \;\cong\; X_n/\bigl(X_n\cap(X_{n+1}+(y-c)X)\bigr)
  \;=\; X_n/(X_{n+1}+(y-c)X_n)
  \;\cong\; (X_n/X_{n+1})/(y-c)(X_n/X_{n+1}).
\]
For each \(c\in U\), since \(\operatorname{Kdim}_R(X/(y-c)X)\le d\), there is
\(N(c)\in\mathbb N\) such that
\(\operatorname{Kdim}_R\bigl((X_n/X_{n+1})/(y-c)(X_n/X_{n+1})\bigr)<d\) for
all \(n\ge N(c)\). Since \(U=\bigcup_{N=0}^\infty\{c\in U:N(c)\le N\}\) is
uncountable, some \(N_0\) has \(U_0:=\{c\in U:N(c)\le N_0\}\) uncountable.

Fix any \(n\ge N_0\). Because \(d<\omega_1\), the set
\(\{\alpha:-1\le\alpha<d\}\) is countable. Partitioning \(U_0\) according to
the value of \(\operatorname{Kdim}_R\bigl((X_n/X_{n+1})/(y-c)(X_n/X_{n+1})\bigr)\)
yields an ordinal \(\alpha_n<d\) and an uncountable subset
\(U_{0,n}\subseteq U_0\) on which this dimension equals \(\alpha_n\). Since
\(X_n/X_{n+1}\) is a finitely generated right \(R\)-module with
\(S^{-1}(X_n/X_{n+1})\cong V_n/V_{n+1}\), the induction hypothesis gives
\(\operatorname{Kdim}_{R(y)}(V_n/V_{n+1})\le\alpha_n<d\). As this holds for all
\(n\ge N_0\), we conclude \(\operatorname{Kdim}_{R(y)}(X(y))\le d\). \(\square\)

**Corollary 4.2 (Exact finiteness criterion over algebraically closed \(k\)).**
Let \(k\) be an uncountable algebraically closed central field (e.g.
\(\mathbb C\)), \(R\) a right Noetherian \(k\)-algebra with
\(\dim_k R\le\aleph_0\), and \(X\) a nonzero finitely generated right
\(R\)-module with \(\varphi\in\operatorname{End}_R(X)\) such that \(X\) is
\(k[y]\)-torsion-free. Put
\[
  \beta:=\sup_{c\in k}\operatorname{Kdim}_R(X/(y-c)X),
  \qquad
  \beta_{\mathrm{gen}}:=\min\{d:\operatorname{Kdim}_R(X/(y-c)X)\le d
    \text{ for uncountably many }c\in k\},
\]
and let \(\beta^*\) be as in Theorem 2.2 (the least ordinal strictly exceeding
\(\operatorname{Kdim}_R(X/(y-c)X)\) for all \(c\in k\)). Then \(\beta_{\mathrm{gen}}\ge0\) and, whenever \(\beta<\omega_1\),
\[
  \beta^*\;\le\;\operatorname{dev}_\varphi(X)\;\le\;\beta^*+\beta_{\mathrm{gen}}.
\]
In particular:
1. \(\operatorname{dev}_\varphi(X)<\omega\) if and only if
   \(\sup_{c\in k}\operatorname{Kdim}_R(X/(y-c)X)<\omega\).
2. At level \(e=1\): \(\operatorname{dev}_\varphi(X)\le 1\) if and only if
   \(\operatorname{Kdim}_R(X/(y-c)X)\le0\) for all \(c\in k\).

*Proof.* Since \(k\) is algebraically closed, the monic irreducibles of
\(k[y]\) are precisely \(y-c\) (\(c\in k\)), on which \(R[y]\)- and
\(R\)-submodules of \(X/(y-c)X\) coincide. Since \(X\neq0\) is
\(k[y]\)-torsion-free, \(X(y)\neq0\), so the \(d=-1\) case of Theorem 4.1
forces \(\beta_{\mathrm{gen}}\ge0\) (and hence \(\beta\ge0\) and \(\beta^*\ge1\),
so the ordinal sum \(\beta^*+\beta_{\mathrm{gen}}\) is well-defined). When
\(\beta<\omega_1\), we have \(\beta_{\mathrm{gen}}\le\beta<\omega_1\), so
Theorem 4.1 gives \(\alpha=\operatorname{Kdim}_{R(y)}(X(y))\le\beta_{\mathrm{gen}}\),
and Theorem 2.2 gives \(\beta^*\le\operatorname{dev}_\varphi(X)\le
\beta^*+\alpha\le\beta^*+\beta_{\mathrm{gen}}\). For (1), if
\(\beta<\omega\) then \(\beta^*=\beta+1<\omega\) and
\(\beta_{\mathrm{gen}}\le\beta<\omega\), so
\(\operatorname{dev}_\varphi(X)\le 2\beta+1<\omega\); conversely,
\(\beta^*\le\operatorname{dev}_\varphi(X)\) (from Theorem 2.2, with no prior
bound on \(\beta\)) yields \(\beta<\omega\) whenever
\(\operatorname{dev}_\varphi(X)<\omega\). For (2), if
\(\beta\le0\) then \(\beta^*\le1\) and \(\beta_{\mathrm{gen}}\le0\), so
\(\operatorname{dev}_\varphi(X)\le1+0=1\); conversely
\(\operatorname{dev}_\varphi(X)\le1\) gives \(\beta^*\le1\) by Theorem 2.2,
hence \(\beta\le0\). \(\square\)

---

## 5. Complete classification of \(\operatorname{dev}_a(T/xT)\) in the Nagata ring

Let \(T=C[b;\eta][x;\epsilon]\) be the simple right Noetherian Nagata domain
of [W25-T](lane-W25-T-differential-jets.md): \(P=\mathbb Q[z_1,z_2,\dots]\)
with variables partitioned into consecutive blocks of sizes \(1,2,\dots\),
\(\mathfrak p_m\) the ideal generated by block \(m\),
\(S_P=P\setminus\bigcup_{m\ge1}\mathfrak p_m\), \(C=S_P^{-1}P\),
\(\epsilon=\partial/\partial z_1\), \(\eta(z_1)=0\),
\(\eta(z_i)=1+z_{i+1}\) (\(i\ge2\)), and \([b,c]=\eta(c)\),
\([x,c]=\epsilon(c)\), \([x,b]=0\). Let
\(D_0=S_0^{-1}\mathbb Q[z_2,z_3,\dots]\subset C\), where
\(S_0=\mathbb Q[z_2,z_3,\dots]\setminus\bigcup_{m\ge2}(\mathfrak p_m\cap\mathbb Q[z_2,z_3,\dots])\),
be the tail coefficient ring of [W25-T §4](lane-W25-T-differential-jets.md),
which has no nonzero proper \(\eta\)-stable ideal (tail simplicity).

Every element of \(T\) writes uniquely as \(\sum_{i\ge0} x^i r_i\) with
\(r_i\in C[b;\eta]\), identifying \(Y:=T/xT\) with \(C[b;\eta]\) as a right
\(C[b;\eta]\)-module. On \(Y=C[b;\eta]\), right multiplication by \(x\) acts as
\(-\epsilon\) coefficientwise in either normal form \(\sum b^j c_j\) or
\(\sum c_j b^j\), since \([x,b]=0\) and \(cx=xc-\epsilon(c)\).

**Theorem 5.1 (Nagata \(\omega\)-critical module \(Y=T/xT\)).**
1. \(Y=T/xT\) is \(\omega\)-critical as a right \(T\)-module.
2. \(\operatorname{End}_T(Y)\cong D_0[b;\eta]\) (acting on \(Y=C[b;\eta]\) by
   left multiplication).
3. For every \(0\neq a\in D_0\), \(\operatorname{dev}_a(Y)=\omega\). Moreover,
   for \(a=z_2\), \(Y/(z_2-c)Y=0\) for every \(c\in\mathbb Q^\times\), while
   \(\operatorname{Kdim}_{T(y)}(Y(y))=\operatorname{dev}_{z_2}(Y)=\omega\).
   (The identical computation holds over the complex Nagata ring
   \(T^{\mathbb C}=C^{\mathbb C}[b;\eta][x;\epsilon]\), where
   \(C^{\mathbb C}\) localizes \(\mathbb C[z_1,z_2,\dots]\) outside
   \(\bigcup_{m\ge1}\mathfrak p_m^{\mathbb C}\) and
   \(\dim_{\mathbb C}T^{\mathbb C}=|\mathbb C|\), showing that
   \(\dim_k R\le\aleph_0<|k|\) cannot be omitted in Theorem 4.1 or
   Corollary 4.2.)
4. For every \(c\in\mathbb Q\), \(Y\) is \(1\)-critical over \(T[y]\) for
   \(\varphi=b+c\), so \(\operatorname{dev}_{b+c}(Y)=1<\omega\).
5. For every \(0\neq a\in D_0[b;\eta]\), \(\operatorname{dev}_a(Y)\ge1\) (no
   injective \(T\)-endomorphism achieves \(\operatorname{dev}=0\) on \(Y\)).

*Proof.*
We verify \(\omega\)-criticality by inverting the finite exceptional block set of a leading coefficient, identify \(\operatorname{End}_T(Y)\) via the right-\(x\) kernel, embed local ideal lattices of \(D_0\) for \(a\in D_0\), and use \(z_1\)-elimination plus tail simplicity of \(D_0\) to classify all \(b\)-stable submodules.

(1) \(\operatorname{Kdim}_T(Y)=\omega\) is [W25-T, line 31](lane-W25-T-differential-jets.md).
Let \(0\neq N\subseteq Y\) be any right \(T\)-submodule, and pick
\(0\neq u=\sum_{j=0}^n b^j c_j\in N\subseteq C[b;\eta]\) with \(c_n\neq0\).
Then \(J_0:=\{m\ge1:c_n\in\mathfrak p_m C\}\) is finite. Localizing at
\(S_{J_0}\) as in [W25-T §3](lane-W25-T-differential-jets.md) makes \(c_n\) a
unit in \(C_{J_0}\), so left division (\(f=gq+r\)) in \(C_{J_0}[b;\eta]\) by
\(u c_n^{-1}\) shows that \(T_{J_0}/(xT_{J_0}+uT_{J_0})\) is finitely
generated over \(C_{J_0}\) (hence over \(C_{J_0}[x;\epsilon]\)). By
[W25-T Lemma 4 and §4](lane-W25-T-differential-jets.md),
\(\operatorname{Kdim}_T(Y/N)\le\operatorname{Kdim}_T(T/(xT+uT))\le
\max(J_0\cup\{0\})+5<\omega\). Thus \(Y\) is \(\omega\)-critical.

(2) Any \(\varphi\in\operatorname{End}_T(Y)\) is determined by
\(\varphi(1+xT)=a+xT\) with unique \(a=\sum_{j=0}^n b^j c_j\in C[b;\eta]\)
satisfying \(ax\in xT\). Since \(ax=xa-\sum b^j\epsilon(c_j)\), this holds
iff \(\epsilon(c_j)=0\) for all \(j\). In the UFD \(P=\mathbb Q[z_1,z_2,\dots]\),
if \(c=p/s\in C\) (\(\gcd(p,s)=1\), \(s\in S_P\)) satisfies \(\epsilon(c)=0\),
then \(p/s\in\mathbb Q(z_2,z_3,\dots)\), so coprimality in
\(\mathbb Q[z_2,z_3,\dots][z_1]\) forces \(p,s\in\mathbb Q[z_2,z_3,\dots]\)
with \(s\in S_0\), hence \(c\in D_0\). Conversely, every \(a\in D_0[b;\eta]\)
commutes with \(x\), giving \(\operatorname{End}_T(Y)\cong D_0[b;\eta]\).

(3) Let \(0\neq a\in D_0\). For every ideal \(J\subseteq D_0\), set
\(M_J:=J\cdot C[b;\eta]=\bigoplus_{j\ge0}(JC)b^j\subseteq C[b;\eta]=Y\).
Then \(M_J\) is a right \(C[b;\eta]\)-submodule, is stable under right \(x\)
(since \((ucb^j)x\equiv -u\epsilon(c)b^j\pmod{xT}\) for \(u\in J\subseteq D_0\)
and \(c\in C\)), and is stable under left multiplication by \(a\) (since
\(a\in D_0\) commutes with \(J\)). Because \(C=S_P^{-1}(D_0[z_1])\) is flat
over \(D_0\) and every maximal ideal \(\mathfrak m_m=\mathfrak p_m D_0\)
(\(m\ge2\)) extends to the proper ideal \(\mathfrak m_m C=\mathfrak p_m C\),
\(C\) is faithfully flat over \(D_0\), so \(JC\cap D_0=J\). Thus
\(J\mapsto M_J\) strictly embeds the ideal lattice of \(D_0\) into the lattice
of \(a\)-stable \(T\)-submodules of \(Y\). Since \(\operatorname{Kdim}(D_0)=\omega\)
(as the local rings \((D_0)_{\mathfrak m_m}\) are regular of Krull dimension
\(m\) for all \(m\ge2\)),
\(\omega\le\operatorname{dev}_a(Y)\le\operatorname{Kdim}_T(Y)=\omega\).

When \(a=z_2\): for every \(c\in\mathbb Q^\times\), \(z_2-c\) has nonzero
constant term \(-c\), so \(z_2-c\notin\mathfrak p_m\) for all \(m\ge1\); thus
\(z_2-c\in C^\times\) and \(Y/(z_2-c)Y=0\). Fix any \(m\ge3\), and consider the
\(m\)-dimensional regular local ring \((D_0)_{\mathfrak m_m}\). Every nonzero
polynomial \(p(z_2)\in\mathbb Q[z_2]\) lies outside \(\mathfrak m_m\) (setting
the block-\(m\) variables to \(0\) fixes \(p(z_2)\) because \(z_2\) lies in
block \(2\)), so \(p(z_2)\) is a unit in \((D_0)_{\mathfrak m_m}\). For any
ideals \(\mathfrak a_1\subsetneq\mathfrak a_2\) of \((D_0)_{\mathfrak m_m}\),
put \(J_i:=\mathfrak a_i\cap D_0\) (so \(J_1\subsetneq J_2\)) and choose
\(u\in J_2\setminus J_1\). If \(p(z_2)u\in M_{J_1}\) for some nonzero
\(p\in\mathbb Q[y]\), comparing \(b^0\)-coefficients gives
\(p(z_2)u\in J_1 C\cap D_0=J_1\subseteq\mathfrak a_1\); since \(p(z_2)\) is a
unit in \((D_0)_{\mathfrak m_m}\), this forces \(u\in\mathfrak a_1\cap D_0=J_1\),
a contradiction. Thus \(\mathfrak a\mapsto S^{-1}M_{\mathfrak a\cap D_0}\)
strictly embeds the entire ideal lattice of \((D_0)_{\mathfrak m_m}\) into the
\(T(y)\)-submodule lattice of \(Y(y)\), yielding
\(\operatorname{Kdim}_{T(y)}(Y(y))\ge\operatorname{Kdim}((D_0)_{\mathfrak m_m})=m\)
for every \(m\ge3\), hence \(\operatorname{Kdim}_{T(y)}(Y(y))=\omega\). Over the
complex Nagata ring \(T^{\mathbb C}\), Nagata's criterion gives Noetherianity
of \(C^{\mathbb C}\) over \(\mathbb C\) identically, the family
\(\{(z_2-c)^{-1}:c\in\mathbb C^\times\}\subset C^{\mathbb C}\) is
\(\mathbb C\)-linearly independent while \(|T^{\mathbb C}|=|\mathbb C|\) (so
\(\dim_{\mathbb C}T^{\mathbb C}=|\mathbb C|\)), the same embedding yields
\(Y^{\mathbb C}/(z_2-c)Y^{\mathbb C}=0\) for all \(c\in\mathbb C^\times\) with
\(\operatorname{Kdim}_{T^{\mathbb C}(y)}(Y^{\mathbb C}(y))=\omega\), and
\(\omega\)-criticality of \(Y^{\mathbb C}\) gives
\(\operatorname{Kdim}_{T^{\mathbb C}}(Y^{\mathbb C}/z_2 Y^{\mathbb C})<\omega\),
establishing sharpness of \(\dim_k R\le\aleph_0<|k|\) in both Theorem 4.1 and
Corollary 4.2(1).

(4) Replacing \(b\) by \(b+c\) changes nothing (shifting \(y\mapsto y+c\)), so
take \(a=b\). Let \(L\subseteq Y=C[b;\eta]\) be any nonzero \(T[y]\)-submodule
(\(bL\subseteq L\)).
- *Eliminating \(z_1\):* Pick \(0\neq u=\sum_{j=0}^n b^j c_j\in L\), multiply
  on the right by a common denominator \(s\in S_P\) so \(p_j:=c_j s\in P\),
  and apply right multiplication by \((-x)\) exactly \(N=\max_j\deg_{z_1}(p_j)\)
  times. This gives \(0\neq v=\sum_{j=0}^n b^j\epsilon^N(p_j)\in L\cap D_0[b;\eta]\).
- *Extracting a monic element:* Let \(m\ge0\) be the minimal \(b\)-degree of a
  nonzero element of \(L\cap D_0[b;\eta]\), and put
  \(J_m:=\{d\in D_0:\exists\,w=b^m d+\sum_{j<m}b^j d_j\in L\cap D_0[b;\eta]\}\cup\{0\}\).
  Then \(J_m\) is a nonzero ideal of \(D_0\). For any
  \(w=\sum_{j=0}^m b^j d_j\in L\cap D_0[b;\eta]\), we have \(bw\in L\) and
  \(wb\in L\), hence \(bw-wb=\sum_{j=0}^m b^j\eta(d_j)\in L\cap D_0[b;\eta]\).
  Thus \(\eta(J_m)\subseteq J_m\). By
  tail simplicity of \(D_0\), \(J_m=D_0\), so \(L\cap D_0[b;\eta]\) contains a
  monic element \(w_0=b^m+\sum_{j=0}^{m-1}b^j d_j\).
- *Forcing rational coefficients:* Then
  \(bw_0-w_0b=\sum_{j=0}^{m-1}b^j\eta(d_j)\in L\cap D_0[b;\eta]\) has
  \(b\)-degree \(<m\), so \(bw_0-w_0b=0\), hence \(\eta(d_j)=0\) for all \(j\).
  If \(d=p/s\in D_0\setminus\mathbb Q\) (in reduced form, \(\gcd(p,s)=1\)) has
  largest variable index \(r\ge2\) appearing in \(p\) or \(s\), then
  \(\eta(d)=(\partial d/\partial z_r)z_{r+1}+(\text{terms in }z_2,\dots,z_r)\neq0\).
  Hence \(d_j\in\mathbb Q\) for all \(j\), so \(p(b):=w_0\in\mathbb Q[b]\setminus\{0\}\)
  satisfies \(p(b)Y\subseteq L\).
- *Finite length of \(Y/p(b)Y\):* Factor \(p\) into monic irreducibles in
  \(\mathbb Q[b]\). For any monic irreducible \(q(b)\in\mathbb Q[b]\) of degree
  \(d\), any \(T[y]\)-submodule \(\widetilde N\supsetneq q(b)Y\) contains a
  nonzero remainder \(r\) of \(b\)-degree \(<d\) (by left division by \(q(b)\));
  applying the \(z_1\)-elimination and monic-extraction steps (neither of which
  increases \(b\)-degree) produces a nonzero \(h(b)\in\mathbb Q[b]\cap\widetilde N\)
  with \(\deg h<d\). Since \(\gcd(h,q)=1\), Bezout gives \(1\in\widetilde N\),
  so \(Y/q(b)Y\) is simple over \(T[y]\).

Thus every nonzero \(T[y]\)-submodule \(L\subseteq Y\) has \(Y/L\) of finite
length over \(T[y]\). Meanwhile \(Y\supset bY\supset b^2Y\supset\cdots\) is a
strictly descending chain (comparing minimal \(b\)-degrees), so \(Y\) is
\(1\)-critical over \(T[y]\) and \(\operatorname{dev}_b(Y)=1\).

(5) If \(a\in D_0\), part (3) gives \(\operatorname{dev}_a(Y)=\omega\ge1\).
If \(a\in D_0[b;\eta]\setminus D_0\), then \(\deg_b(a)\ge1\), so every nonzero
element of \(aY=aC[b;\eta]\) has \(b\)-degree \(\ge\deg_b(a)\ge1\). Hence
\(1\notin aY\), so \(Y/aY\neq0\). Since \(C[b;\eta]\) is a domain, left
multiplication by \(a\) is injective on \(Y\), so
\(Y\supset aY\supset a^2Y\supset\cdots\) is a strictly descending chain of
\(T[y]\)-submodules with nonzero factors \(a^i Y/a^{i+1}Y\cong Y/aY\), giving
\(\operatorname{dev}_a(Y)\ge\operatorname{Kdim}_T(Y/aY)+1\ge1\) (equivalently,
Theorem 2.2 at the irreducible \(p(y)=y\)). \(\square\)

---

## 6. Scope and non-claims

These results clarify the stable-submodule deviation invariant \(\operatorname{dev}_\varphi(X)=\operatorname{Kdim}_{R[y]}(X)\) over arbitrary infinite-centre right Noetherian rings and establish sharp controls in \(\mathbb Q(t)[\partial;d/dt]\) and the Nagata rings \(T\) and \(T^{\mathbb C}\). They do not prove or refute the stable-deviation closing lemma or the unrestricted fixed-\(I\) theorem at limit-ordinal Krull dimension, and they do not construct a counterexample to universal affine generation. In particular, constructing a good second source \(g\in Rt\) with \(\operatorname{dev}_{\overline\varphi_g}(X_g^{>e})\le e\) (or above a uniform finite integer threshold \(N(I)\ge1\)) at an arbitrary \(\omega\)-critical cyclic Goldie-torsion module \(R/I\) remains open.
