# Avoidance at every cyclic 1-critical module of $R_H$

Proof from Codex rounds (gpt-6.3-astra, low effort, 12 December 2026), written out
by the controller. Proof-audit of 23 December 2026 at 7e8f72e: REPAIR. Lemma 2 lacked
its lower height bound, which Lemma 1 now supplies. An independent fresh-context check
of the repaired Sections 1–3 passed, with the Lemma 3 wording fixed below.

**Question.** Does (G) hold at every cyclic 1-critical $R_H$-module $N$? That
is: for every $b\in N$ and every $j\ne0$, is some element of $b+Nj$ a
generator? With [Proposition A](lane-L1b-fs-delta1.md#2-proposition-a-where-the-gap-really-is-field-free-any-centre)
(audited, CF-26) and $\operatorname{Kdim}R_H\le2$, a positive answer gives the
affine identity at every regular $d$, hence G2 for $R_H$.

**Notation.** As in the [catalogue §3](test-ring-catalogue.md#3-the-open-ring-r_h):
- $K=\mathbb F_p(q_1,q_2)$ and $S=S_H$, with $R=S[w^{\pm1};\tau]$;
- $C=K[z^{\pm1}]$, $E=S\,C^{-1}=K(z)*\mathbb Z^2$ and $A=E[w^{\pm1};\tau]$;
- $m_a=y^jx^i$ for $a=(i,j)$, and $T=q_1^{-1}z$.

$M=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ has eigenforms
$\lambda_\pm$ with eigenvalues $\rho_\pm=(3\pm\sqrt5)/2$. A *place* is a
maximal submodule. It is *$z$-torsion* if the simple quotient is $C$-torsion.

## 1. Heights of weights

For an eigenform $\lambda$ with eigenvalue $\rho$ and $c=g/h\in K^\times$
(Laurent polynomials in $q_1,q_2$) put
$$v_\lambda(c)=\max_{\operatorname{supp}g}\lambda-\max_{\operatorname{supp}h}\lambda .$$
It is well defined and additive (Newton polygons), and
$v_\lambda(\tau c)=\rho\,v_\lambda(c)$. A simple $z$-torsion module is a direct
sum of weight spaces for monic irreducible $\pi(T)$, because its $C$-socle is
stable under the $m_a$ and $w$. The *coordinate*
$t_\lambda(\pi)=v_\lambda(\pi(0))/\deg\pi$ is translated by $\lambda(a)$ under
$m_a$ and multiplied by $\rho^{-1}$ under $w$. For a finite-support vector $u$,
$h_\lambda(u)$ is the largest and $l_\lambda(u)$ the smallest occupied coordinate,
so $l_\lambda(u)\le h_\lambda(u)$ for $u\ne0$.

**Lemma 1 (one-step growth).** For $0\ne s\in S$ there is $c_s$ such that
$h_\lambda(us)=h_\lambda(u)+\max_{\operatorname{supp}s}\lambda$ whenever
$h_\lambda(u)>c_s$, and
$l_\lambda(us)=l_\lambda(u)+\min_{\operatorname{supp}s}\lambda$ whenever
$l_\lambda(u)<-c_s$.

*Proof.* Write $s=\sum_ac_a(T)m_a$. Since $\lambda$ has irrational slope, it has
a unique maximiser $a^*$ on $\operatorname{supp}s$. Let $\pi$ be a weight of $u$ with
the largest coordinate. The weight of $u_\pi c_{a^*}m_{a^*}$ receives no other
term, because $\pi'$ and $a$ contribute there only if
$t_\lambda(\pi')+\lambda(a)=t_\lambda(\pi)+\lambda(a^*)$, which forces $a=a^*$ and $\pi'=\pi$.
The term vanishes only if $\pi\mid c_{a^*}$, and the finitely many irreducible
divisors of $c_{a^*}$ have bounded coordinates. The second claim is the same
argument with the minimiser. $\square$

**Lemma 2 (uniform window).** Let $N=eR$ with $ef=0$,
$f=\sum_{i=0}^dw^ia_i$ and $a_0a_d\ne0$. Such an $f$ exists: $N$ is 1-critical and
$\operatorname{Kdim}R_H\ge2$, so $\operatorname{ann}(e)\ne0$, and a power of $w$
normalises its lowest index. Over all $z$-torsion simple quotients of
$N$, $h_\lambda$ is bounded above and $l_\lambda$ is bounded below, uniformly, on the
nonzero images of $e$ and of any fixed element of $N$.

*Proof.* Let $u\ne0$ be the image of $e$. If $h_\lambda(u)$ is large, Lemma 1 gives
$h_\lambda(uw^ia_i)=\rho^{-i}h_\lambda(u)+\max_{\operatorname{supp}a_i}\lambda$ for every
$a_i\ne0$. Since $\rho\ne1$, one index is strictly largest, so
$uf=\sum_i(uw^i)a_i\ne0$, a contradiction. If $l_\lambda(u)$ is very negative,
$l_\lambda(uw^ia_i)=\rho^{-i}l_\lambda(u)+\min_{\operatorname{supp}a_i}\lambda$, and one index
is strictly smallest, again a contradiction. The bounds depend only on $f$. For
$r=\sum_iw^ir_i$, every coordinate of $ur$ lies between
$\min_i(\rho^{-i}l_\lambda(u)+\min_{\operatorname{supp}r_i}\lambda)$ and
$\max_i(\rho^{-i}h_\lambda(u)+\max_{\operatorname{supp}r_i}\lambda)$. $\square$

An upper bound on $h_{-\lambda}$ does not bound $h_\lambda$ below, because
$v_{-\lambda}\ne-v_\lambda$ in general. For $c=1/(q^a+q^{-a})$ both
$v_\lambda(c)$ and $v_{-\lambda}(c)$ equal $-|\lambda(a)|$.

## 2. Finitely many $z$-torsion-free places up to finite length

**Lemma 3.** Let $H$ be the intersection of the kernels of all $z$-torsion-free
simple quotients of $N$. Then $N/H$ has finite length.

*Proof.* Let $Q=\operatorname{Frac}E$. Localisation at the Ore sets $C\setminus0$ and
$E\setminus0$ is exact, and a $z$-torsion-free simple module stays simple after
localisation at $C$. For finitely many $z$-torsion-free places $Y_1,\dots,Y_k$, the
module $N/\bigcap_iY_i$ is semisimple, and its localisation is a quotient of
$N_C=A/IA$ of the same length. Steps 1 and 2 bound this length.
1. *$E$-torsion-free summands.* $Q[w^{\pm1};\tau]/fQ[w^{\pm1};\tau]$ has
   $Q$-dimension $d$, so they contribute length at most $d$.
2. *$E$-torsion summands $W$.* $\operatorname{Kdim}E=1$ (Lemma 7 below), so the image
   of $e$ generates a finite-length $E$-module, which contains a simple $U$. Then
   $W=\bigoplus_kUw^k$, and the summands are pairwise non-isomorphic by
   RC14-P Theorem 8. Filter the vectors of $W$ killed by $I$ by their lowest
   index $m$; the index-$m$ component of $uf$ is $u_ma_0$. Since
$W\cong U\otimes_EA$, every $E$-endomorphism of $Uw^m$ extends, so
$\Delta_W=\operatorname{End}_E(Uw^m)$, and non-isomorphic $W$ share no class
$Uw^m$. The graded piece at $m$ embeds in
   $\operatorname{Hom}_E(E/a_0E,Uw^m)$. These classes are distinct over all $m$
   and all $W$, so
   $\sum_W\dim_{\Delta_W}\operatorname{Hom}_A(N_C,W)\le\operatorname{length}_E(E/a_0E)$.

Hence such a quotient has length at most
$d+\operatorname{length}_E(E/a_0E)$. A finite family of maximal length has
intersection $H$, so $N/H$ has finite length. $\square$

## 3. Avoidance

**Theorem 4.** Let $N$ be cyclic and 1-critical over $R_H$. Then (G) holds at
$N$.

*Proof (given Lemmas 1–3).*
1. $H\ne0$ because $N$ has infinite length. Choose $0\ne c\in H$.
2. $N/cR$ has finite length, so (G) for finite-length modules
   ([L1b §1.3](lane-L1b-fs-delta1.md)) gives $a\in b+Nj$ with
   $aR+cR=N$.
3. Put $g_n=a+c\,x^nj\in b+Nj$, and let $Y$ be a place of $N$.
   - $Y$ is $z$-torsion-free: then $c\in Y$, so $g_n\equiv a\notin Y$.
   - $Y$ is $z$-torsion with $c\in Y$: again $g_n\equiv a\notin Y$.
   - $Y$ is $z$-torsion with $c\notin Y$: take an eigenform $\lambda$ with $\rho>1$ and
     $\lambda(1,0)>0$. By Lemma 2, $h_\lambda(\bar c)\ge l_\lambda(\bar c)\ge-B$ with $B$
     independent of $Y$. By Lemma 1, uniformly in $Y$, the image of
     $c\,x^nj$ has height
     $\max_i\big(\rho^{-i}(h_\lambda(\bar c)+n\lambda(1,0))+\max\lambda(\operatorname{supp}b_i)\big)$
     for $n$ so large that the maximising index is unique, where $j=\sum_iw^ib_i$. This exceeds the uniform bound for
     $\bar a$, so $\bar g_n\ne0$.
4. Hence one large $n$ puts $g_n$ in no place, and $g_n$ generates $N$.
   $\square$

## 3b. $\operatorname{Kdim}R_H=2$

Codex round (gpt-6.3-astra, low), outline-checked by the controller.

**Lemma 7 ($\operatorname{Kdim}E=1$).**
- If a right ideal $J$ of $E$ meets $K[z^{\pm1}][y^{\pm1}]$ and
  $K[z^{\pm1}][x^{\pm1}]$ in elements of Laurent widths $m$ and $n$, then
  $\dim_{K(z)}E/J\le mn$.
- No nonzero $E$-module is finite-dimensional over $K(z)$ ([RC14-P](lane-RC14-P-extensions-by-P.md) §6).
- So every nonzero $E$-module survives in $E_A$ or $E_B$, the skew Laurent
  principal ideal domains over the two quantum planes, and
  $\operatorname{length}_E(E/J)\le\operatorname{length}(E_A/JE_A)+\operatorname{length}(E_B/JE_B)$
  for $J\ne0$. $\square$

**Lemma 5.** Let $0\ne g=\sum_hc_hm_h$, with $c_d$ the coefficient at the
lexicographically largest $d$. Every $C$-torsion quotient of $S/gS$ has length
at most $\operatorname{length}_C(C/c_dC)$.

*Sketch.*
1. Split a generator into primary components.
2. Their weights lie in free $\mathbb Z^2$-orbits, because $q_1,q_2$ are
   multiplicatively independent.
3. At index $i+d$, the relation $tg=0$ puts $t_ic_d$ into the span $N_i$ of
   the components with larger index. So $t_i\pi_i^{v_{\pi_i}(c_d)}\in N_i$, and
   $S/\pi^vS$ has length $v$ by Lemma 1 of RC14-P.
4. Sum over indices. $\square$

**Corollary 6.** $\operatorname{Kdim}S_H=1$ and $\operatorname{Kdim}R_H=2$.

*Sketch.* In a descending chain in $S/I$, $I\ne0$, the localisation at $C$
stabilises because $\operatorname{Kdim}E=1$. The torsion tails are sums of
the images of the finitely many generators $g_k$ of the ideal at which it
stabilises. With $0\ne a_k$ and $g_ka_k\in I$, these images are $C$-torsion
quotients of $S/a_kS$, of uniformly bounded length by Lemma 5, so the chain stops. Then [MR] 6.5.4 gives
$\operatorname{Kdim}R_H\le\operatorname{Kdim}S_H+1=2$, and RC12-H §2 gives
$\ge2$. $\square$

## 4. Consequence and open

- With Corollary 6, Proposition A and Theorem 4 give the affine
  identity at every regular $d$ of $R_H$, and with it G2 for $R_H$.
- Status: the audit covered Lemmas 1–7, Theorem 4, Corollary 6, RC14-P Theorem 8,
  the simplicity of $R_H$, Proposition A and the step from the affine identity to
  G2. The independent check covered Sections 1–3 and RC14-P Theorem 8 and Lemma 7.
  Both are model checks. Human review is pending.
- The $z$-torsion case also follows from UM-33: $N$ is of generalised $X$
  type over $B=L[s^{\pm1};\theta]$. That route is not needed here.
