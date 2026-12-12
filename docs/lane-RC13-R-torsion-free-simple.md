# DI-86 domain: a simple module torsion-free over T

Ledger row `UM-28`. Ring, \(F\), \(v_j\), \(D_t\), \(t=z-1\) and (19)-(21) as in
[RC13-Q](lane-RC13-Q-di86-torsion-extensions.md). \(A=T_F=F[z^{\pm1};\theta]\),
\(\tau=\sigma^{-1}\), \(W(x)=x*w=t\,\tau(x)\).

**Theorem.** \(S=1*R\subset D_t\) is a simple right \(R\)-module. It is
\(T\)-torsion-free, and \(S\cong R/(w-t)R\).

Hence Proposition 2 of RC13-Q holds unconditionally. The argument is the
packet Blind12 A1 of the idea inbox, checked step by step below with its
omissions filled in.

## Proof

**Isomorphism.** Let \(e=1+(w-t)R\). From \(ew=et\) and \(tw^{-1}=w^{-1}\sigma(t)\),
\(ew^i\in eT\) for \(i\ge0\) and \(ew^{-J}=ew^{-J-1}\sigma^{J+1}(t)\), so every
element of \(R/(w-t)R\) is \(ew^{-J}a\), \(a\in T\). The map \(e\mapsto1\) sends
it to \(1*w^{-J}a=d_J^{-1}a\), zero only for \(a=0\). So
\(R/(w-t)R\cong S\) (the packet treats only \(S\)).

Let \(0\ne N\le S\) and \(L=N\cap T\), a right ideal of \(T\) with
\(W(L)\subset L\).

**Step 0 (\(L\ne0\)).** Every \(y\in S\) is \(y=d_J^{-1}a\), \(a\in T\), for large
\(J\), and \(y*w^J=\sigma^{-J}(a)\in T\). Right action by \(w\) is injective.

**Step 1 (\(L\cap C\ne0\)).** \(W\) extends to \(A\) with
\(W(xf)=W(x)\tau(f)\), so it preserves \(LA\). It is injective on
\(M=A/LA\): if \(W(x)\in LA\), choose \(c'\in\Sigma\) with \(xc'\in T\), then
\(c''\in\Sigma\) with \(W(xc')c''\in L\). For \(y=xc'\sigma(c'')\in T\),
\(W(y)\in L\subset N\), so \(y=W(y)*w^{-1}\in N\cap T=L\) and \(x\in LA\).
\(A\) is a principal right ideal domain and \(LA=gA\), \(g\ne0\), so
\(\dim_FM=\operatorname{width}(g)<\infty\). An injective \(\tau\)-semilinear
endomorphism of a finite-dimensional space is bijective, so \(M\) is an
\(R_F\)-module with \(w\mapsto W\). Lemma C of RC13-Q gives \(M=0\), i.e.
\(1\in LA\), and a common right denominator \(c\) gives \(0\ne c\in L\cap C\).
(The packet's determinant computation (1)-(2) is Lemma C (15)-(16) with
\(r=d\).)

**Step 2 (uniform zero bound).** Write \(c=\sum_{a\in E}c_au^a\), \(c_a\ne0\),
\(B_0=\binom{|E|}2\). Let \(x\) be a point of the torus over a finite extension
\(\kappa\) of \(k\) and \(n,l\in\mathbb Z\). With \(\theta(u^m)=\mu^mu^m\),

\[
\theta^{-l}\tau^n(c)(x)=\sum_{a\in E}\alpha^{-n}(c_a)\,x^{a'}\mu^{-la'},\qquad a'=P^{-n}a. \tag{1}
\]

Take a real monomial valuation \(v\) of \(k\) with \(v(\mu_1),v(\mu_2)\)
rationally independent, extended to \(\kappa\). The summands of (1) have
valuations \(v(\alpha^{-n}(c_a)x^{a'})-l\,v(\mu^{a'})\), affine in \(l\) with
pairwise distinct slopes. Vanishing needs the minimum twice, so

\[
\#\{l:\theta^{-l}\tau^n(c)(x)=0\}\le B_0\quad\text{for all }x,n. \tag{2}
\]

**Step 3 (functional).** Suppose \(L\ne T\). \(Q=T/L\) is a right \(C\)-module
and \(\operatorname{ann}_C(1+L)=L\cap C\) is proper. Pick a maximal
\(\mathfrak m\supset L\cap C\), \(\kappa=C/\mathfrak m\), \(x\) its point. Then
\(Q_\mathfrak m\ne0\). Since \(cz^j=z^j\theta^{-j}(c)\), in right coefficients

\[
T/cT\cong\bigoplus_{j}z^j\,C/\theta^{-j}(c)C \twoheadrightarrow Q. \tag{3}
\]

By (2) with \(n=0\) at most \(B_0\) summands survive localization at
\(\mathfrak m\), so \(Q_\mathfrak m\) is finitely generated and
\(Q/\mathfrak mQ=Q_\mathfrak m/\mathfrak mQ_\mathfrak m\ne0\). A nonzero
\(\kappa\)-functional on it pulls back to \(\varphi:T\to\kappa\),

\[
\varphi\Big(\sum_jz^jf_j\Big)=\sum_jb_jf_j(x),\qquad b_j=\varphi(z^j),\qquad \varphi(L)=0, \tag{4}
\]

with \(b_j=0\) outside the surviving summands and some \(b_j\ne0\), since
\(T\to Q/\mathfrak mQ\) is onto.

**Step 4 (bounded support).** \(\tau^r(t)=\rho_r^{-1}z-1\) with
\(\rho_r=\prod_{s=1}^r\alpha^{-s}(\lambda)\), and

\[
W^n(c)=q_n(z)\,\tau^n(c),\qquad q_n=\prod_{r=0}^{n-1}\tau^r(t)=\sum_{r=0}^nd_{n,r}z^r\in k[z]. \tag{5}
\]

\(k\) is central and \(fz^l=z^l\theta^{-l}(f)\), so for \(f=\tau^n(c)\)

\[
0=\varphi\big(W^n(c)z^l\big)=\theta^{-l}(f)(x)\sum_rd_{n,r}b_{l+r}. \tag{6}
\]

The sum is the coefficient of \(X^l\) in \(f_n(X)=G(X)q_n(X^{-1})\),
\(G=\sum_jb_jX^j\ne0\). By (2), \(|\operatorname{supp}f_n|\le B_0\) for all
\(n\).

**Step 5 (root valuations).** \(f_n\ne0\) vanishes at \(\rho_r^{-1}\),
\(0\le r<n\). \(\alpha^{-s}(\lambda)=1+\mu^{a_s}\), \(a_s=P^{-s}e_1\ne0\). For
\(v\) as in Step 2 and \(v'\) with opposite weights, exactly one of
\(v(\alpha^{-s}\lambda),v'(\alpha^{-s}\lambda)\) is negative and the other zero.
So \(v(\rho_r^{-1})\), \(v'(\rho_r^{-1})\) are nondecreasing in \(r\), with
exactly one rising at each step, and one of them takes at least
\(1+\lceil(n-1)/2\rceil\) values on \(r<n\). A Laurent polynomial with \(m\)
terms has roots of at most \(m-1\) valuations (lower envelope of \(m\) lines),
so

\[
2+\lceil(n-1)/2\rceil\le|\operatorname{supp}f_n|\le B_0, \tag{7}
\]

false for large \(n\). So \(L=T\), \(1\in N\), \(N=S\). \(\square\)

## Check of the packet

| Packet step | Verdict |
| --- | --- |
| \(L\ne0\) | correct, computation of Step 0 omitted in packet |
| injectivity of \(W\) on \(A/LA\), \(\dim_F<\infty\) | correct after clearing the denominator of \(x\) before applying \(W\) (packet clears only after); finiteness by the PID property |
| determinant relation (1), valuations (2) | correct, identical to Lemma C (14)-(16) |
| bound (4) | correct, uniform in \(x\) and \(n\): \(B_0\) depends only on \(|E|\), one valuation serves all \(x\) |
| (6)/(7) right coefficients, functional | correct; \(b_j\ne0\) only on surviving summands, \(\varphi\ne0\) by surjectivity onto \(Q/\mathfrak mQ\) |
| convolution (9) | correct; symbolic check for \(n=3\), \(l=-2\) and sample \(c=u_1+\mu_2u_2^{-1}+1\) (degrees \(-2..1\) agree), and \(\tau^r(t)=\rho_r^{-1}z-1\) for \(r\le3\) |
| roots (11)-(12) | correct |

## Verdict

CHECKED (one cross-family check, final audit pending). \(S=R/(w-z+1)R\) is a
simple \(R\)-module that is \(T\)-torsion-free.

## Consequence for UM-27

UM-27 does not cover all extensions of \(K\): \(T\)-torsion-free simple
modules exist. For \(S\) above, extensions split over \(T\) are cyclic
(Proposition 2 of RC13-Q, now unconditional).

## Open

1. Extensions of \(K\) by \(S\) (and by other \(T\)-torsion-free simples) that
   do not split over \(T\).
2. Classification of \(T\)-torsion-free simple modules, e.g.
   \(R/(w-t)R\) for other \(t\in T\).
