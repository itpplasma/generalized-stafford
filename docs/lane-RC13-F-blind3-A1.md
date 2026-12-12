# Blind3 A1: interpolation on a finite-length quotient (REFUTED)

This note executes packet `Blind3 A1` of [idea-inbox.md](idea-inbox.md) in the
dimension-one G2 normal form: \(R\) simple right Noetherian, not Artinian,
\(N=cR\subsetneq M\) cyclic essential 1-critical, \(M/N=R/J\) simple,
\(\theta:J\to N\) nonsplit. The target is some \(n\in N\) with
\((\theta+\lambda_n)(J)=N\), where \(\lambda_n(j)=nj\).

For a right ideal \(K\subseteq J\) put \(L(K)=\{u\in N:uK=0\}\),
\(T(K)=N/\theta(K)\), \(\pi:N\to T(K)\) and \(\operatorname{top}T=T/\operatorname{rad}T\).
The packet proposes

\[
  \theta(K)\ne0, \tag{1}
\]
\[
  L(K)+\pi^{-1}(\operatorname{rad}T(K))=N. \tag{2}
\]

## 1. The interpolation lemma (correct, not new)

**Lemma.** For \(V\) of finite length and any \(\alpha:J\to V\) there is
\(v\in V\) with \(\alpha+\lambda_v\) surjective.

The packet's proof is correct: \(\rho:S\to\operatorname{Hom}_R(J,S)\),
\(s\mapsto\lambda_s\), is \(\Delta\)-linear with \(\dim_\Delta\ker\rho\le1\)
and \(\dim_\Delta S=\infty\) (density, \(R\) simple non-Artinian), so the
coordinates can be chosen \(\Delta\)-independent one at a time. Independence
gives surjectivity onto each isotypic part, and distinct types do not interact.
The lift from \(V/\operatorname{rad}V\) to \(V\) is Nakayama.

It is the finite-length case of the target itself. In the pushout
\(P=(V\oplus R)/\{(-\alpha(j),j)\}\) with \(e=\bar1\) one has \((e+v)j=\alpha(j)+vj\)
and \((e+v)R\cap V=(e+v)J\), so the lemma says that \(e+V\) contains a generator
of the finite-length module \(P\). This is Stafford 1982, Prop. 1.3
(`PR-16`), and its proof is the density step of
[intrinsic finite top](intrinsic-finite-top.md), Lemma 1.1 and Theorem 3.1,
and of Blind2 A1 (`DI-109`).

## 2. Condition (2) forces \(\theta\) to be surjective

**Proposition.** Let \(Z=Z(R)\). Suppose \(K\subseteq J\) satisfies (1) and (2)
and some nonzero \(a\in K\) has \(\dim_Z N[a]<\infty\), where
\(N[a]=\{u\in N:ua=0\}\). Then \(\theta(K)=N\), hence \(\theta(J)=N\) and
\(n=0\) already solves the target.

*Proof.*

1. \(L(K)\subseteq N[a]\), so \(\dim_Z L(K)<\infty\).
2. (2) says the \(Z\)-linear map \(L(K)\to\operatorname{top}T(K)\) is onto.
3. If \(\theta(K)\ne N\), the cyclic module \(T(K)\ne0\) has a simple quotient
   \(S\) of \(\operatorname{top}T(K)\).
4. \(Z\) is a field acting on \(S\) through \(\Delta=\operatorname{End}_R(S)\),
   so \(\dim_Z S\ge\dim_\Delta S=\infty\).
5. Steps 1, 2 and 4 contradict each other, so \(\theta(K)=N\). \(\square\)

By (1) every admissible \(K\) contains such an \(a\) as soon as every nonzero
element of \(J\) has a finite-dimensional kernel on \(N\). This is the
packet's own refutation test (Section 6), since
\(L(K)\cong\operatorname{Hom}_R(R/K,N)\).

**Instance with finite centre.** In the simple two-sided Noetherian domain of
centre \(\mathbb{F}_p\) of [DI-86](lane-RC2-A-adaptive-recovery.md), with its
cyclic 1-critical module of radical zero, Lemma 4 there gives
\(|N[b]|\le p^{u-l}\) for every nonzero Laurent operator \(b\) of width
\(u-l\). So (2) never holds for nonsurjective \(\theta\).

DI-109 states the same Casoratian bound for
\(\mathbb{F}_q[u_1^{\pm1},u_2^{\pm1}][w^{\pm1};\sigma]\) with \(\sigma\)
monomial. That ring is not simple: \((u_1-1,u_2-1)\) is \(\sigma\)-stable,
since \((1,1)\) is fixed by every monomial automorphism, and it generates a
proper two-sided ideal. The refutations of Blind2 A1 and of this packet should
cite the DI-86 ring instead.

## 3. Overlap

Blind2 A1 (`DI-109`) is the case \(K=aR\), since \(L(aR)=N[a]\). Shrinking \(K\)
only shrinks \(L(K)\), so the same counting argument applies.
`UM-23` is the same kind of wall: a fixed annihilator keeps its image, and the
residual head stays too large for a fixed finite set.

## 4. What is left

Condition (2) asks for all of \(\operatorname{top}T(K)\), but steps (3)-(4)
of the packet use only one point. The exact sufficient condition is

\[
  \exists\,K\subseteq J,\ \theta(K)\ne0,\ \exists\,n\in L(K):\quad
  (\theta+\lambda_n)(J)+\pi^{-1}(\operatorname{rad}T(K))=N. \tag{2'}
\]

The counting argument does not reach (2'). The bad set in
\(\operatorname{top}T(K)\) is thin: for nonsurjective \(\theta\) and simple top \(S\not\cong R/J\) it is
the single point \(0\). The condition (2') is, however, close to the target.
Given a solution \(n_0\), (2') holds with \(K=J\cap\operatorname{ann}(n_0)\)
whenever \(\theta(K)\ne0\). At \(K_0=I\cap J\) the packet shows
\(L(K_0)=\operatorname{End}_R(N)x\), and (2') becomes surjectivity of
\(\theta+\varphi\lambda_x\) on a top for some \(\varphi\in\operatorname{End}_R(N)\).
This is the endomorphism wall of Blind2 A2 (`DI-109`).

Open: a producer of \(K\) and \(n\in L(K)\) for (2') that does not presuppose a
generator, for example \(K\) chosen after \(n\) so that \(L(K)\) is controlled
by \(\operatorname{Hom}_R(R/K,N)\) beyond \(\operatorname{End}_R(N)x\).
