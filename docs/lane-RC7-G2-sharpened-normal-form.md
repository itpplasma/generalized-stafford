# A sharpened universal counterexample normal form for torsion cyclicity

## Setting and notation

Let \(R\) be a nonzero simple unital right Noetherian ring. All modules and
ideals are right modules and right ideals unless stated otherwise. An element
of \(R\) is **regular** if it is neither a left nor a right zero divisor. A
module is **Goldie-torsion** if every element is annihilated on the right by a
regular element of \(R\). Write \(\mu(X)\) for the minimum number of generators
of a finitely generated module \(X\), \(\operatorname{Kdim}X\) for its right
Gabriel--Rentschler Krull dimension (with \(\operatorname{Kdim}0=-1\)),
\(\operatorname{rad}X\) for the intersection of its maximal proper submodules,
and \(\operatorname{Soc}X\) for the sum of its simple submodules. For an ordinal
\(\beta\ge0\), a nonzero module \(K\) is **\(\beta\)-critical** if
\(\operatorname{Kdim}K=\beta\) and \(\operatorname{Kdim}(K/L)<\beta\) for every
nonzero submodule \(L\subseteq K\), and a nonzero module \(Y\) is
**\(\beta\)-pure** if every nonzero submodule \(L\subseteq Y\) satisfies
\(\operatorname{Kdim}L=\beta\). A submodule \(C\subseteq M\) is
**essential** if \(C\cap L\ne0\) for every nonzero submodule \(L\subseteq M\).
For \(x\in X\), write \(\operatorname{ann}_R(x)=\{r\in R:xr=0\}\).

As in [the universal cyclicity note](lane-RC6-B-universal-cyclicity.md), we use
the right-module ordinal dimension-drop input (Jaikin-Zapirain--Lopez-Alvarez,
*On the space of Sylvester matrix rank functions*, arXiv:2012.15844v1, Lemma
4.1 applied to \(R^{\mathrm{op}}\)): every nonzero finitely generated
Goldie-torsion right \(R\)-module \(X\) contains a cyclic submodule
\(C\subseteq X\) with \(\operatorname{Kdim}(X/C)<\operatorname{Kdim}X\). No
hypothesis on the centre, finiteness of \(\operatorname{Kdim}R_R\), absence of
zero divisors, or left Noetherianity is assumed.

## Exact split-drop for direct sums with a critical summand

**Lemma 1 (Exact split-drop).** Let \(\beta\ge0\) be an ordinal, let \(X\) be a
Goldie-torsion right \(R\)-module containing an element \(u'\in X\) with
\(\operatorname{Kdim}(X/u'R)<\beta\), and let \(K\) be a nonzero
\(\gamma\)-critical right \(R\)-module with \(\gamma\le\beta\). Then there
exists \(w\in K\) such that for \(u=(u',w)\in X\oplus K\),
\[
\operatorname{Kdim}\big((X\oplus K)/uR\big)<\beta.
\]

**Proof.** Annihilating \(u'\) by a regular element isolates a nonzero cyclic
submodule of \(K\) inside \(uR\), and its transporter back to \(w\) forces
\(u'R\) to be recovered up to codimension strictly below \(\beta\).

Since \(X\) is Goldie-torsion, choose a regular element \(b\in R\) with
\(u'b=0\). The annihilator of \(K\) in \(R\) is a proper two-sided ideal of the
simple ring \(R\), hence zero. Because \(b\) is regular in a nonzero ring,
\(b\ne0\), so there exists \(w\in K\) with \(wb\ne0\). Set \(u=(u',w)\in
X\oplus K\). Then \(ub=(u'b,wb)=(0,wb)\in uR\), so \(0\oplus wbR\subseteq uR\).

Because \(K\) is \(\gamma\)-critical and \(wbR\ne0\), we have
\(\operatorname{Kdim}(K/wbR)<\gamma\le\beta\). Define the right ideal
\[
E=\{r\in R:wr\in wbR\}.
\]
The right \(R\)-linear map \(R\to K/wbR\), \(r\mapsto wr+wbR\), has kernel
\(E\), so \(R/E\) embeds into \(K/wbR\) and hence
\(\operatorname{Kdim}(R/E)\le\operatorname{Kdim}(K/wbR)<\beta\). For every
\(r\in E\), choose \(q\in R\) with \(wr=wbq\); then
\[
ur-ubq=(u'r,wr)-(0,wbq)=(u'r,0)\in uR\cap(X\oplus0).
\]
Hence \(u'E\oplus0\subseteq uR\cap(X\oplus0)\). In the chain
\(u'E\subseteq u'R\subseteq X\), the quotient \(u'R/u'E\) is a homomorphic
image of \(R/E\) (via \(r+E\mapsto u'r+u'E\)), so
\(\operatorname{Kdim}(u'R/u'E)\le\operatorname{Kdim}(R/E)<\beta\). Since
\(\operatorname{Kdim}(X/u'R)<\beta\) by hypothesis, exactness of Krull
dimension on the short exact sequence
\(0\to u'R/u'E\to X/u'E\to X/u'R\to0\) gives
\(\operatorname{Kdim}(X/u'E)<\beta\).

Finally, consider the short exact sequence
\[
0\longrightarrow \frac{X\oplus0}{uR\cap(X\oplus0)}
 \longrightarrow \frac{X\oplus K}{uR}
 \longrightarrow \frac{X\oplus K}{(X\oplus0)+uR}
 \longrightarrow 0.
\]
The left term is a quotient of \(X/u'E\) and therefore has Krull dimension
strictly less than \(\beta\). The right term is isomorphic to \(K/wR\), which
is a quotient of \(K/wbR\) because \(wbR\subseteq wR\), and thus also has Krull
dimension strictly less than \(\beta\). Taking the maximum of the two
dimensions gives \(\operatorname{Kdim}((X\oplus K)/uR)<\beta\). \(\square\)

Applying Lemma 1 with \(X=C\) cyclic (taking \(u'\) to be a generator, so
\(\operatorname{Kdim}(C/u'R)=-1<\beta\)) gives, for every cyclic Goldie-torsion
\(C\) and every \(\beta\)-critical \(K\), an element \(u\in C\oplus K\) with
\(\operatorname{Kdim}((C\oplus K)/uR)<\beta\), without using the imported
dimension-drop lemma.

## Top-stratum critical length

For any Noetherian right \(R\)-module \(X\) and any ordinal \(\delta\ge0\) with
\(\operatorname{Kdim}X\le\delta\), we recall the top-stratum critical length
\(\ell_\delta(X)\) and verify its additivity directly for arbitrary ordinals.

**Lemma 2 (Critical filtrations and additivity of \(\ell_\delta\)).** Let
\(\delta\ge0\) be an ordinal.
1. Every Noetherian right \(R\)-module \(X\) admits a finite critical
   filtration \(0=X_0<X_1<\cdots<X_s=X\) in which each factor \(X_i/X_{i-1}\)
   is \(\gamma_i\)-critical for some ordinal \(\gamma_i\le\operatorname{Kdim}X\).
2. For \(X\) Noetherian with \(\operatorname{Kdim}X\le\delta\), the number
   \(\ell_\delta(X)\) of indices \(i\in\{1,\dots,s\}\) with
   \(\gamma_i=\delta\) is independent of the choice of critical filtration.
3. \(\ell_\delta(X)=0\) if and only if \(\operatorname{Kdim}X<\delta\),
   \(\ell_\delta(K)=1\) for every \(\delta\)-critical \(K\), and
   \(\ell_\delta(B)=\ell_\delta(A)+\ell_\delta(C)\) for every short exact
   sequence \(0\to A\to B\to C\to0\) of Noetherian modules of Krull dimension
   at most \(\delta\).

**Proof.** Existence of a critical submodule inside every nonzero Noetherian
module produces the filtration by ascending chain condition, and Schreier
refinement reduces invariance and additivity to the case of a single critical
factor.

Let \(Y\ne0\) be Noetherian, let \(\gamma\) be the least Krull dimension of a
nonzero submodule of \(Y\), and choose \(0\ne N_0\subseteq Y\) with
\(\operatorname{Kdim}N_0=\gamma\). If \(N_0\) is not \(\gamma\)-critical, there
is a nonzero \(N_1\subsetneq N_0\) with \(\operatorname{Kdim}(N_0/N_1)=\gamma\),
and \(\operatorname{Kdim}N_1=\gamma\) by minimality of \(\gamma\). Iterating
produces a strictly descending chain \(N_0\supsetneq N_1\supsetneq\cdots\) with
\(\operatorname{Kdim}(N_i/N_{i+1})=\gamma\); by definition of
\(\operatorname{Kdim}N_0=\gamma\), this chain terminates at a
\(\gamma\)-critical submodule \(N_k\subseteq Y\). Building
\(0=X_0<X_1<\cdots\) by taking \(X_i/X_{i-1}\) to be a critical submodule of
\(X/X_{i-1}\) terminates at \(X_s=X\) by the ascending chain condition on
\(X\), proving (1).

For any finite filtration \(0=K_0\le K_1\le\cdots\le K_p=K\) of a \(\gamma\)-critical
module \(K\): if \(\gamma<\delta\), every factor \(K_i/K_{i-1}\) has Krull
dimension at most \(\gamma<\delta\); if \(\gamma=\delta\), let \(j\ge1\) be the
least index with \(K_j\ne0\). Then \(K_i/K_{i-1}=0\) for \(i<j\) and
\(K_j/K_{j-1}=K_j\) is a nonzero submodule
of \(K\), hence \(\delta\)-critical, while for every \(i>j\) the factor
\(K_i/K_{i-1}\) is a subquotient of \(K/K_j\) and therefore has Krull dimension
strictly less than \(\delta\). Thus every finite refinement of a critical
filtration of \(X\) has the exact same number of factors of Krull dimension
\(\delta\) (each of which is \(\delta\)-critical) as the original filtration.
By the Schreier refinement theorem, any two critical filtrations of \(X\) have
equivalent refinements and therefore have the same count \(\ell_\delta(X)\),
proving (2).

In (3), \(\operatorname{Kdim}X=\max_i\gamma_i\) (with the empty maximum taken to
be \(-1=\operatorname{Kdim}0\) when \(X=0\)), so
\(\ell_\delta(X)=0\iff\operatorname{Kdim}X<\delta\), and \(\ell_\delta(K)=1\)
for \(\delta\)-critical \(K\) using the one-step filtration \(0<K\). Given
\(0\to A\to B\to C\to0\), concatenating a critical filtration of \(A\) with the
preimage of a critical filtration of \(C\) gives a critical filtration of \(B\),
yielding \(\ell_\delta(B)=\ell_\delta(A)+\ell_\delta(C)\). \(\square\)

## Sharpened counterexample normal form

**Theorem 3 (Minimal-codimension counterexample normal form).** Suppose that
some finitely generated Goldie-torsion right \(R\)-module is not cyclic. Let
\(\delta\ge1\) be the least Krull dimension of a noncyclic finitely generated
Goldie-torsion right \(R\)-module, let \(m\ge1\) be the least value of
\(\ell_\delta(T)\) among all noncyclic finitely generated Goldie-torsion
modules \(T\) with \(\operatorname{Kdim}T=\delta\), and let \(\alpha\) be the
least ordinal such that there exist a noncyclic finitely generated
Goldie-torsion module \(T\) with \(\operatorname{Kdim}T=\delta\),
\(\ell_\delta(T)=m\), and a cyclic submodule \(C_0\subseteq T\) with
\(\operatorname{Kdim}(T/C_0)=\alpha\). Then \(0\le\alpha<\delta\), and the
following hold:

1. **Small-kernel absorption.** Let \(X\) be a finitely generated
   Goldie-torsion right \(R\)-module with \(\operatorname{Kdim}X\le\delta\) and
   \(\ell_\delta(X)\le m\) (understanding \(\ell_\delta(X)=0\) when
   \(\operatorname{Kdim}X<\delta\)), and let \(L\subseteq X\) be a submodule
   with \(\operatorname{Kdim}L\le\alpha\). If \(X/L\) is cyclic, then \(X\) is
   cyclic.
2. **Purity above \(\alpha\).** If \(M\) is any noncyclic finitely generated
   Goldie-torsion right \(R\)-module with \(\operatorname{Kdim}M=\delta\),
   \(\ell_\delta(M)=m\), and \(M/L\) cyclic for every nonzero submodule
   \(L\subseteq M\), then every nonzero submodule \(L\subseteq M\) satisfies
   \(\operatorname{Kdim}L>\alpha\).
3. **Critical essential extension normal form.** There exist a finitely
   generated Goldie-torsion right \(R\)-module \(M\) and a cyclic submodule
   \(C\subsetneq M\) such that:
   - \(\operatorname{Kdim}M=\delta\), \(\ell_\delta(M)=m\), \(M\) is
     noncyclic, and \(M/L\) is cyclic for every nonzero submodule
     \(L\subseteq M\);
   - \(\operatorname{rad}M=0\), \(\operatorname{Soc}M=0\), and every nonzero
     submodule \(L\subseteq M\) satisfies \(\operatorname{Kdim}L>\alpha\);
   - \(C\subseteq M\) is an **essential** cyclic submodule, \(M/C\) is
     **\(\alpha\)-critical**, and every submodule \(N\) with
     \(C\subsetneq N\subseteq M\) is noncyclic;
   - every submodule \(L\subseteq M\) with \(\ell_\delta(L)<m\) is cyclic;
   - for every integer \(r\ge1\), \(\mu(M^{\oplus r})=2\); moreover, for any
     cyclic submodule \(C_r=(c_1,\dots,c_r)R\subseteq M^{\oplus r}\) with
     \(\operatorname{Kdim}(M^{\oplus r}/C_r)<\delta\) (which exists by the
     imported dimension-drop input), setting
     \(A_k=\bigcap_{i=1}^k\operatorname{ann}_R(c_i)\) with \(A_0=R\), the
     cyclic quotient \(M^{\oplus r}/C_r\) has a finite filtration whose
     successive quotients for \(k=1,\dots,r\) are \(M/c_k A_{k-1}\), each of
     Krull dimension strictly less than \(\delta\).

In particular, when \(\delta=1\), we have \(\alpha=0\), every nonzero
submodule of \(M\) has Krull dimension \(1\), and \(C\subsetneq M\) is a
cyclic essential maximal submodule (so \(0\to C\to M\to S\to0\) is a non-split
short exact sequence in which \(C\) is a cyclic essential \(1\)-pure submodule
of \(M\) and \(S\) is simple). If in addition \(m=1\), then \(M\) is \(1\)-critical.

**Proof.** We first establish small-kernel absorption from Lemma 1 by induction
on a critical filtration of \(L\), deduce purity above \(\alpha\), and then
minimize \(\ell_\alpha(T/C_0)\) and pass to a maximal noncyclic quotient to
obtain the critical essential extension \((M,C)\).

By the imported dimension-drop input, every noncyclic \(T\) of dimension
\(\delta\) and \(\ell_\delta(T)=m\) contains a cyclic submodule \(C_0\) with
\(\operatorname{Kdim}(T/C_0)<\delta\), and \(T/C_0\ne0\) because \(T\) is
noncyclic; hence \(0\le\alpha<\delta\). Since \(\operatorname{Soc}=0\) for a
minimal noncyclic quotient (as in
[the universal cyclicity note](lane-RC6-B-universal-cyclicity.md)),
\(\delta\ge1\).

*Proof of (1).* By Lemma 2(1), \(L\) has a finite critical filtration
\(0=L_0<L_1<\cdots<L_t=L\) with each \(L_i/L_{i-1}\) being \(\beta_i\)-critical
for some \(\beta_i\le\operatorname{Kdim}L\le\alpha\). We induct on \(t\ge0\).
The case \(t=0\) is immediate. For \(t\ge1\), put \(K=L_1\subseteq L\), so
\(K\) is \(\beta_1\)-critical with \(\beta_1\le\alpha<\delta\). Then
\(\operatorname{Kdim}(X/K)\le\delta\) and, by Lemma 2(3),
\(\ell_\delta(X/K)=\ell_\delta(X)-\ell_\delta(K)=\ell_\delta(X)\le m\)
(since \(\operatorname{Kdim}K<\delta\implies\ell_\delta(K)=0\)). Moreover,
\((X/K)/(L/K)\cong X/L\) is cyclic and \(L/K\) has a critical filtration of
length \(t-1\) with factors of dimension at most \(\alpha\). By the induction
hypothesis, \(X/K\) is cyclic.

Lift a generator of \(X/K\) to \(c\in X\), so \(X=cR+K\), and set
\(T=cR\oplus K\). The addition map \(T\to X\) is surjective, so it suffices to
show that \(T\) is cyclic. We have \(\operatorname{Kdim}T\le\delta\) and
\[
\ell_\delta(T)=\ell_\delta(cR)+\ell_\delta(K)=\ell_\delta(cR)\le\ell_\delta(X)\le m.
\]
If \(\operatorname{Kdim}T<\delta\) or \(\ell_\delta(T)<m\), then \(T\) is
cyclic by minimality of \((\delta,m)\). Otherwise \(\operatorname{Kdim}T=\delta\)
and \(\ell_\delta(T)=m\). Applying Lemma 1 to the cyclic Goldie-torsion
module \(cR\) and the \(\beta_1\)-critical module \(K\) gives \(u\in T\) with
\(\operatorname{Kdim}(T/uR)<\beta_1\le\alpha\). By the minimality of
\(\alpha\), \(T\) cannot be noncyclic. Hence \(T\) and its quotient \(X\) are
cyclic.

*Proof of (2).* If \(L\subseteq M\) is a nonzero submodule with
\(\operatorname{Kdim}L\le\alpha\), then \(M/L\) is cyclic by hypothesis, so
(1) forces \(M\) to be cyclic, a contradiction.

*Proof of (3).* Among all pairs \((T,C_0)\) where \(T\) is noncyclic finitely
generated Goldie-torsion with \(\operatorname{Kdim}T=\delta\),
\(\ell_\delta(T)=m\), and \(C_0\subseteq T\) is cyclic with
\(\operatorname{Kdim}(T/C_0)=\alpha\), choose one minimizing the positive
integer \(q=\ell_\alpha(T/C_0)\). Since \(T\) is Noetherian, choose a
submodule \(N_0\) with \(C_0\subseteq N_0\subseteq T\) maximal subject to
\(\operatorname{Kdim}(T/N_0)=\alpha\). Then \(T/N_0\) is
\(\alpha\)-critical (so \(\ell_\alpha(T/N_0)=1\)). From the short exact
sequence \(0\to N_0/C_0\to T/C_0\to T/N_0\to0\) and Lemma 2(3),
\(\ell_\alpha(N_0/C_0)=q-1\). Since \(N_0\subseteq T\), we have
\(\operatorname{Kdim}N_0\le\delta\) and \(\ell_\delta(N_0)\le m\). If \(N_0\)
were noncyclic, then minimality of \((\delta,m)\) would force
\(\operatorname{Kdim}N_0=\delta\) and \(\ell_\delta(N_0)=m\), and the pair
\((N_0,C_0)\) would violate the minimality of \((\alpha,q)\) (having either
\(\operatorname{Kdim}(N_0/C_0)<\alpha\) if \(q=1\), or
\(\ell_\alpha(N_0/C_0)=q-1<q\) if \(q\ge2\)). Therefore \(N_0\) is cyclic.

Next, by the ascending chain condition on \(T\), choose \(K\subseteq T\)
maximal subject to \(M:=T/K\) being noncyclic. Since \(M\) is a noncyclic
quotient of \(T\), minimality of \((\delta,m)\) forces
\(\operatorname{Kdim}M=\delta\) and \(\ell_\delta(M)=m\); maximality of \(K\)
ensures that \(M/L\) is cyclic for every nonzero \(L\subseteq M\). Set
\(C=(N_0+K)/K\subseteq M\). Then \(C\) is a quotient of the cyclic module
\(N_0\), hence cyclic, and \(C\subsetneq M\) because \(M\) is noncyclic. Thus
\(M/C\cong T/(N_0+K)\) is a nonzero quotient of the \(\alpha\)-critical module
\(T/N_0\). If \(K\not\subseteq N_0\), then \(N_0+K\supsetneq N_0\), so
\(\operatorname{Kdim}(M/C)<\alpha\), contradicting the minimality of \(\alpha\)
at \((M,C)\). Hence \(K\subseteq N_0\) and \(M/C\cong T/N_0\) is
\(\alpha\)-critical.

The radical, socle, and \(\mu(M^{\oplus r})=2\) assertions follow from
[the universal cyclicity note](lane-RC6-B-universal-cyclicity.md). Property (2)
gives \(\operatorname{Kdim}L>\alpha\) for every nonzero submodule
\(L\subseteq M\). In particular, if \(L\cap C=0\), then \(L\) embeds into
\(M/C\), so \(\operatorname{Kdim}L\le\alpha\) and hence \(L=0\); thus
\(C\subseteq M\) is essential. If \(N\) is any submodule with
\(C\subsetneq N\subseteq M\), then \(N/C\ne0\) inside the \(\alpha\)-critical
module \(M/C\), so \(\operatorname{Kdim}(M/N)<\alpha\); by the minimality of
\(\alpha\), \(N\) cannot be cyclic. Any submodule \(L\subseteq M\) with
\(\ell_\delta(L)<m\) is cyclic by minimality of \((\delta,m)\).

For the filtration of \(M^{\oplus r}/C_r\), define
\(W_k=\{0\}^{\oplus k}\oplus M^{\oplus(r-k)}\subseteq M^{\oplus r}\) for
\(0\le k\le r\), so \(M^{\oplus r}=W_0\supset W_1\supset\cdots\supset W_r=0\).
The induced filtration \((W_k+C_r)/C_r\) of \(M^{\oplus r}/C_r\) has \(k\)-th
successive quotient (\(1\le k\le r\))
\[
\frac{W_{k-1}+C_r}{W_k+C_r}\cong \frac{W_{k-1}}{W_k+(W_{k-1}\cap C_r)}.
\]
An element \((c_1 a,\dots,c_r a)\in C_r\) lies in \(W_{k-1}\) if and only if
\(a\in A_{k-1}\), and projection onto the \(k\)-th coordinate identifies
\(W_{k-1}/W_k\) with \(M\) and the image of \(W_{k-1}\cap C_r\) with
\(c_k A_{k-1}\). Thus the \(k\)-th successive quotient is isomorphic to
\(M/c_k A_{k-1}\), and monotonicity of Krull dimension gives
\(\operatorname{Kdim}(M/c_k A_{k-1})\le\operatorname{Kdim}(M^{\oplus r}/C_r)<\delta\).

Finally, when \(\delta=1\), the inequality \(0\le\alpha<1\) forces
\(\alpha=0\), so \(M/C\) is \(0\)-critical (simple) and every nonzero submodule
of \(M\) has Krull dimension \(1\). If also \(m=1\), then every nonzero
submodule \(L\subseteq M\) has \(\ell_1(L)\ge1\), hence \(\ell_1(L)=1\) and
\(\ell_1(M/L)=0\), so \(\operatorname{Kdim}(M/L)<1\); thus \(M\) is
\(1\)-critical. \(\square\)

**Remark (global variant without fixing \(m\)).** Defining \(\alpha_{\mathrm{glob}}\)
to be the minimum of \(\operatorname{Kdim}(T/C_0)\) over all noncyclic
finitely generated Goldie-torsion \(T\) of dimension \(\delta\) (without
restricting \(\ell_\delta(T)=m\)) yields \(\alpha_{\mathrm{glob}}\le\alpha\)
and small-kernel absorption for all \(X\) of dimension at most \(\delta\) with
\(\operatorname{Kdim}L\le\alpha_{\mathrm{glob}}\), by the same proof.

## Scope and non-claims

Theorem 3 sharpens [the universal cyclicity normal form](lane-RC6-B-universal-cyclicity.md)
without excluding a counterexample and without proving universal torsion
cyclicity or two-generation of right ideals. It
shows that at minimal \((\delta,m,\alpha)\), every split extension
\(C'\oplus K'\) of finitely generated Goldie-torsion modules with \(C'\) cyclic,
\(\operatorname{Kdim}C'\le\delta\),
\(\ell_\delta(C')\le m\), and \(\operatorname{Kdim}K'\le\alpha\) is cyclic,
so the minimal counterexample \((M,C)\) fits into a non-split short exact
sequence \(0\to C\to M\to M/C\to0\) in which \(C\) is cyclic and essential in
\(M\) and \(M/C\) is \(\alpha\)-critical.
Theorem 3 does not prove \(m=1\), does not prove uniformity or indecomposability
of \(M\) when \(m\ge2\), does not prove \(\alpha=0\) when \(\delta\ge2\), and
does not establish compatibility of the epimorphisms
\(R^2\twoheadrightarrow M^{\oplus r}\) across different \(r\).
