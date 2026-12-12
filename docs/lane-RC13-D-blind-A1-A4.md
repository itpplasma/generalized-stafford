# Blind packets A1--A4: annihilator-sum compression, recorded duplicates, and minimal-colength descent wall

This note triages and executes packets `Blind A1`--`Blind A4` of
[idea-inbox.md](idea-inbox.md) for the dimension-one G2 normal form
(\(R\) simple right Noetherian non-Artinian, \(N=cR\subsetneq M\) cyclic
essential \(1\)-critical with \(I=\operatorname{ann}(c)\), \(S=M/N\) simple,
\(y\in M\setminus N\), \(J=\{r\in R:yr\in N\}\), \(I+J=R\)).

## 1. Blind A1: compressing \(c=\sum_{i=1}^s d_i a_i\) with \(a_i\in\operatorname{ann}(z)\) (WALL)

Set \(A=\operatorname{ann}(z)\) for \(z\in M\setminus N\).

**Proposition 0 (Equivalence at \(s=1\) and failure of the unvaried \(s=2\) test).**
1. The target \(s=1\) (\(c=d_1a_1\) with \(d_1\in N\), \(a_1\in A\)) is
   equivalent to `UM-24` (\(\operatorname{ann}(d_1)+\operatorname{ann}(z)=R\)
   with \(d_1R=N\)): \(c=d_1a_1\) gives \(N=cR\subseteq d_1A\subseteq N\),
   hence \(d_1\in d_1A\), i.e. \(\operatorname{ann}(d_1)+A=R\)
   ([RC8-G2, Lemma 3](lane-RC8-G2-comaximal-first-gap.md)).
2. For \(s=2\) (\(c=d_1a_1+d_2a_2\)), the fixed-\(a_1\) test
   \(a_2\in Ra_1+\operatorname{ann}(d_2)\) fails in *both* orders already in
   \(R=A_2(\mathbb{C})\) with \(N=A_2/x_1A_2\), \(A=x_2A_2\),
   \(d_1=c\partial_2\), \(a_1=x_2\), \(d_2=-c\), \(a_2=x_2\partial_2\)
   (\(c=d_1a_1+d_2a_2\) since \(\partial_2x_2-x_2\partial_2=1\)). Indeed,
   \(\operatorname{ann}(d_1)=\operatorname{ann}(d_2)=x_1A_2\); projecting
   modulo \(x_1\) on the left (using \([x_1,x_2]=[x_1,\partial_2]=0\)),
   \(x_2\partial_2=\partial_2x_2-1\notin A_1(x_2,\partial_2)x_2\) and
   \(x_2\notin A_1(x_2,\partial_2)\partial_2\), so neither
   \(a_2\in A_2a_1+x_1A_2\) nor \(a_1\in A_2a_2+x_1A_2\) holds.

**Wall.** At \(s=2\), \(V=0\) removes the finite-length quotient \(N/V\), the
unvaried test \(a_2\in Ra_1+\operatorname{ann}(d_2)\) fails even in
\(A_2(\mathbb{C})\), and varying \(a_1\mapsto a_1+b\)
(\(b\in A\cap\operatorname{ann}(d_1)\)) asks for left-plus-right membership
\(a_2\in R(a_1+b)+\operatorname{ann}(d_2)\) with no producer for \(b\) (and
the \(s=1\) goal is `UM-24`). Reopen only with a producer for \(b\) or a
\(z\)-change compressing \(s=2\) to \(s=1\).

## 2. Blind A2: right-multiplication connecting map (DUPLICATE: `DI-107`, `UM-24`)

Setting \(b=1-a\in 1+I\) (\(a\in I\)), \(L=N\), and \(Q=M/N\), the additive
map
\[
  M/N\longrightarrow N/Nb,\qquad z+N\longmapsto zb+Nb
\]
on \(\ker_{M/N}(b)\) is identical to the connecting map
\(\partial_a:\ker_Q(1-a)\to L/L(1-a)\) of
[DI-107, Section 2](lane-RC13-C-evaluation-and-pairing-walls.md). A nonzero
kernel \(zb=nb\) (\(z\notin N\), \(n\in N\)) yields \(g=z-n\in M\setminus N\)
with \(gb=0\) and \(cb=c\), i.e. \(\operatorname{ann}(g)+I=R\), which is
[UM-24](lane-RC8-G2-comaximal-first-gap.md). The cheapest test \(Nb=N\)
(\(R=I+Rb\) for \(b\in J\cap(1+I)\)) is the strictly stronger special case
\(N/Nb=0\) (compare the additive divisibility condition of
[RC4-L](lane-RC4-L-divisible-nilpotent-source.md)); it holds when \(1-b\in I\)
acts locally nilpotently on \(N\) (e.g. \(b=1+x_1\partial_2\) on
\(A_2/x_1A_2\)), but no mechanism produces such \(b\in J\cap(1+I)\) in general.

## 3. Blind A3: fixed-retention fibre in a finite-length quotient (DUPLICATE: `DI-86`, `EQ-7`)

Fixing \(a\in J\) with \(ya\ne0\), setting \(U=yaR\), \(F=M/U\), and
\(H=\{h\in N:ha=0\}\), the candidate family \(y+H\) is the exact
fixed-retention fibre \(\{z\in M:za=ya\}\) of
[DI-86](lane-RC2-A-adaptive-recovery.md), and testing generation of \(F\) by
injectivity of \(\operatorname{Hom}_R(F,S)\to S\) is `EQ-7`. By
[DI-86, Theorem 1](lane-RC2-A-adaptive-recovery.md), in the simple two-sided
Noetherian domain \(R_P\) of centre \(\mathbb{F}_p\), an entire fixed fibre
\(y+H=y+\mathbb{F}_p c\) (for \(a\in I\cap J\)) can contain no generator.
For a *single* maximal submodule \(K\supseteq yaR\) containing \(y\) (the
cheapest test with \(a\in I\cap J\)), \(c\in H\) always escapes \(K\) since
\(M=cR+yR\not\subseteq K\); the obstruction is simultaneous escape of finitely
many maximal submodules by the additive subgroup \(H\).

## 4. Blind A4: strict descent of minimal cokernel length (WALL)

Put \(m=\min\{\ell(M/zR):z\in M\setminus N\}\) and assume \(m\ge1\), attained
at \(z\in M\setminus N\). For \(h\in N\), set \(T=zR+hR\),
\(K_0=\{r\in R:hr\in zR\}\), and \(K_1=\{r\in R:hr\in(z+h)R\}\).

**Proposition 1 (Exact identities and annihilator bound).**
1. \(\ell(M/(z+h)R)-\ell(M/zR)=\ell(R/K_1)-\ell(R/K_0)\).
2. Under \(\pi:R\twoheadrightarrow hR\) (\(r\mapsto hr\)),
   \(K_0/\operatorname{ann}(h)\cong hR\cap zR\) and
   \((\operatorname{ann}(h)+\operatorname{ann}(z))/\operatorname{ann}(h)\cong h\cdot\operatorname{ann}(z)\),
   hence
   \[
     R/K_0\cong hR/(hR\cap zR),\qquad
     R/(\operatorname{ann}(h)+\operatorname{ann}(z))\cong hR/(h\cdot\operatorname{ann}(z)).
   \]
   In particular, \(K_1\supseteq\operatorname{ann}(h)+\operatorname{ann}(z)\)
   yields \(\ell(R/K_1)\le\ell(hR/h\cdot\operatorname{ann}(z))\), and at
   \(h=c\) gives \(\ell(M/(z+c)R)\le\ell(R/(I+\operatorname{ann}(z)))\).

*Proof.* (1) follows from \(T\supseteq zR,(z+h)R\), \(T/zR\cong R/K_0\), and
\(T/(z+h)R\cong R/K_1\). For (2), \(\ker\pi=\operatorname{ann}(h)\),
\(\pi(K_0)=hR\cap zR\), and \(\pi(\operatorname{ann}(h)+\operatorname{ann}(z))=h\cdot\operatorname{ann}(z)\).
Since \(ha=(z+h)a\in(z+h)R\) for \(a\in\operatorname{ann}(z)\), we have
\(\operatorname{ann}(h)+\operatorname{ann}(z)\subseteq K_1\). \(\square\)

**Proposition 2 (Collapse at \(m=1\) and annihilator-colength wall).**
1. If \(m=1\), then \(zR\) is maximal in \(M\), so every \(h\in N\setminus zR\)
   has \(T=M\) and \(\ell(R/K_0)=1\); no length-two image exists. Strict
   descent \(\ell(R/K_1)<1\) forces \(K_1=R\), i.e. \((z+h)R=M\) with zero loss
   of \(zR\).
2. Using only \(K_1\supseteq\operatorname{ann}(h)+\operatorname{ann}(z)\),
   strict descent at \(m=1\) requires \(\operatorname{ann}(h)+\operatorname{ann}(z)=R\)
   for some \(h\in N\setminus zR\) (the open comaximal-pair problem `UM-24`,
   relaxed only from \(hR=N\) to \(h\in N\setminus zR\)). At \(m\ge2\) it
   requires \(\ell(hR/h\cdot\operatorname{ann}(z))<\ell(hR/(hR\cap zR))\le m\),
   for which no bound on \(\ell(hR/h\cdot\operatorname{ann}(z))\) is supplied.

*Proof.* Immediate from Proposition 1: \(\ell(T/zR)\le\ell(M/zR)=m=1\) leaves
only \(\ell(R/K_0)=1\), so \(\ell(R/K_1)=0\) means \(h\in(z+h)R\), hence
\((z+h)R=T=M\). \(\square\)

**Wall.** Minimizing \(\ell(M/zR)\) does not bypass the annihilator problem: at
\(m=1\) no partial-loss exchange is available, and the annihilator lower bound
on \(K_1\) reduces to `UM-24` (at \(m=1\)) or an uncontrolled
annihilator-colength bound \(\ell(hR/h\cdot\operatorname{ann}(z))<m\) (at
\(m\ge2\)). Reopen only with an upper bound on
\(\ell(hR/h\cdot\operatorname{ann}(z))\) or an element of
\(K_1\setminus(\operatorname{ann}(h)+\operatorname{ann}(z))\) that works at
\(m=1\).
