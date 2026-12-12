# Annihilator window: conditional theorem correct, ring (ii) not discriminating

Packet `Fable 2` of [idea-inbox.md](idea-inbox.md). Notation as in
[the orbit window](lane-RC13-G-orbit-window.md): \(R\) simple right Noetherian
with centre \(k=\mathbb F_q\), dimension-one normal form
\(0\to N\to M\to S\to0\), \(N=nR\) 1-critical and essential, \(S\) simple,
\(g\in M\setminus N\), \(J=\{r:gr\in N\}\), \(\theta(j)=gj\).
Window \(P=n\,k[z]\) with \(nf(z)=0\), \(f\) irreducible of degree \(d\);
candidates \(g_\lambda=g+n\lambda(z)\), \(\deg\lambda<d\).

## 1. Conditional theorem (confirmed)

For \(e\in\operatorname{ann}_R(P)\) and \(G_P=g\operatorname{ann}_R(P)\):

1. \(g_\lambda e=ge\), so every \(g_\lambda R\) contains \(G_P\supseteq geR\).
2. Distinct candidates lie in distinct maximal submodules of \(M\)
   (orbit window, Proposition A(b)).
3. Hence \(\#\{\lambda\text{ bad}\}\le\#\operatorname{Max}(M/G_P)\le
   \#\operatorname{Max}(M/geR)\), and (H1)+(H2) with \(q^d>C\) give a generator.

All three steps hold. Since \(f(z)R\subseteq\operatorname{ann}_R(P)\),
\(G_P\supseteq gf(z)R\): the count is never larger than the
[DI-111](lane-RC13-G-orbit-window.md) count.

**(H1) against SJ-26.** (H1) bounds \(\#\operatorname{Max}(M/yR)\) uniformly
over \(0\ne y\in gA\). It is not SJ-26 (evaluation rank, proved) but the
missing aggregate bound of SJ-26 and DI-111, made independent of \(d\) by
moving the retained element into the orbit \(gA\). It is a sharper,
unproved sufficient condition, not a restatement.

**Overlap with [W26-I](lane-W26-I-coefficient-annihilators.md).** For
\(M=N\) the mechanism is W26-I Theorem 1: in ring (ii) take
\(T=A=K[u^{\pm1};\sigma]\), \(K'=K^\sigma=\mathbb F_p(s_i)\subseteq Z(A)\),
\(\alpha=\tau\), and the A-torsion element \(1\in R/(u-1)R\). Both keep one
cyclic submodule \(g\cdot b\) inside every candidate with \(b\) commuting with
the window coefficients. Only the case \(g\notin N\) is new.

## 2. Ring (ii) claims

\(R=K[u^{\pm1};\sigma][v^{\pm1};\tau]\), \(K=\mathbb F_p(s_i,t_i:i\in\mathbb Z)\),
\(\sigma\) shifts the \(t_i\), \(\tau\) the \(s_i\); \(N=R/(u-1)R\cong
K[v^{\pm1};\tau]\), \(A=K[u^{\pm1};\sigma]\).

| Claim | Verdict |
| --- | --- |
| (a) (H1) for \(M=N\) by the \(v\)-width | Correct: \(ga\) for \(a\in A\) has \(v\)-support inside that of \(g\), so \(\dim_K N/gaR\le\) width of \(g\) |
| (b) endomorphism bound | Sketch only; with \(l=\dim_KS\) the bound \(\lvert\operatorname{End}S\rvert\le p^{l^2}\) follows from the shortest-dependence argument over \(K^{\langle\sigma,\tau\rangle}=\mathbb F_p\) |
| (c) windows of every \(d\) | Correct, provided the window basis is independent over \(K^\sigma=\mathbb F_p(s_i)\) (Casoratian), not merely over \(\mathbb F_p\) |
| (d) \(ge\ne0\) for a transverse window | Correct as a condition, not automatic: in the packet's own test 5 of 9 pairs \((d,g)\) have \(ge=0\) |
| (e) one bad candidate of \(2^d\), \(d=2,3,4\) | Reproduced exactly (\(p=2\)); every bad candidate certified by a \(\sigma\)-stable gcld. Where \(ge=0\) the count does not come from the mechanism |
| (f) "open case \(M/N\cong R/(v-1)R\)" | Wrong example: \(R/(v-1)R\cong A\) with \(v\) acting by \(\tau\) is not simple, since \((u-t_0)A\) is \(\tau\)-stable |

## 3. Non-split test in ring (ii)

**Ring (ii) is covered by PR-7.** It is a crossed product \(K*\mathbb Z^2\)
with faithful action, so the [multiaffine theorem](multiaffine-crossed-products-2026-10-31.md)
(§5) gives prescribed generators \(x+ha\) for every finitely generated
Goldie-torsion module. Every non-split \(M\) over ring (ii) is cyclic, and
ring (ii) cannot discriminate any dimension-one mechanism.

**The known non-split \(M\)** ([RC13-H](lane-RC13-H-blind4.md) §2):
\(J=(u-1)R+(v-1)R\), \(S=R/J\cong K\), \(\theta(u-1)=0\), \(\theta(v-1)=1\).
Then \(J\cap A=(u-1)A\) (kernel of \(A\to K\), \(a\mapsto1\cdot a\)), and for
every \(a\in A\setminus J\), with \(c=1\cdot a\in K^\times\) and
\(ac^{-1}=1+(u-1)a'\),
\[
  \theta\bigl(ac^{-1}(v-1)\bigr)=\theta(v-1)+\theta(u-1)\,a'(v-1)=1 .
\]
So \(gaR\supseteq N\) and \(ga\) generates \(M\). The annihilator window
works with bad count 0 whenever \(e\in A\cap\operatorname{ann}(P)\) has
\(1\cdot e\ne0\). If \(1\in P\), then \(A\cap\operatorname{ann}(P)\subseteq J\cap A=(u-1)A\)
and \(ge=0\), so (H2) fails. The test is degenerate: \(g\) times any element
of \(A\setminus J\) is already a generator.

**Case \(J\cap A=0\).** \(S\) is then A-torsion-free (the A-torsion part of
an R-module is an R-submodule). Every simple module finite-dimensional over
\(K\) is A-torsion, so this case needs a simple \(S\) of infinite
\(K\)-dimension. None is known, and by PR-7 the case is cyclic anyway.

Independently of the window, the density supplier of `Blind5 A1` §4 gives
the UM-24 pair in ring (ii) for every \(g\) with \(\operatorname{ann}(g)\ne0\);
its key step, a generator \(x\in K\) with \(xbR=N\), checks exactly for five
test elements \(b\) (\(p=2\)), with \(x=s_8t_5+s_{11}t_9\) and failing for
\(x=t_5,s_5,s_5t_5\) at \(b=1+v\). That packet is recorded separately.

## 4. Remaining statement

Ring (ii) and every faithful field crossed product are closed by PR-7, so the
mechanism needs a ring outside PR-7 (for example the
[DI-86](lane-RC2-A-adaptive-recovery.md) domain, whose coefficients are not a field).
The sharp open statement is:

> In the dimension-one normal form over a finite centre, there are a window
> \(P=n\,k[z]\) of degree \(d\) and the retained module
> \(G_P=g\operatorname{ann}_R(P)\) with \(\#\operatorname{Max}(M/G_P)<q^d\).

At \(d=1\) with count 0 this is the UM-24 pair. Fable 2's (H1) is a sufficient
condition through a subring \(A\) with \(A\cap\operatorname{ann}(P)\ne0\) at
every degree. Scripts were in `/tmp/annwin/` and `/tmp/rc13i/` and are not kept.
