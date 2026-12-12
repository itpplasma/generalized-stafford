# Extensions of simple modules by $P=R_H/(w-1)R_H$

Controller, 12 December 2026. Consolidates and corrects
[inbox "Controller 3"](idea-inbox.md). Steps 1–4 and 6 there are proved
below (step 6 by a shorter argument), step 7 is false (Proposition 3), and
steps 5 and 8 are replaced by the reductions of Sections 4–5. The quotient
written $P/P\varphi(t)$ there is $P/e\varphi(T)R$: $P\varphi(T)$ corresponds
to the left ideal $S\varphi(T)$ and is not a submodule.

**Question.** Is every extension $0\to P\to M\to S'\to0$ with $S'$ a simple
$R_H$-module cyclic?

**Notation.** As in the [test-ring catalogue §3](test-ring-catalogue.md#3-the-open-ring-r_h):
$K=\mathbb F_p(q_1,q_2)$, $S=S_H$ with $xz=q_1zx$, $yz=q_2zy$, $xy=zyx$,
$R=S[w^{\pm1};\tau]$, $ws=\tau(s)w$, $\tau(x)=yx^2$, $\tau(y)=yx$,
$\tau(z)=q_1q_2z$, $\tau(q_1)=q_1^2q_2$, $\tau(q_2)=q_1q_2$.
$\Gamma=\langle q_1,q_2\rangle\subset K^\times$ (free abelian of rank 2).
$P=R/(w-1)R$ with generator $e$, and $T=q_1^{-1}z$.
Right modules throughout.

## 0. Facts used

(F1) $sw=w\tau^{-1}(s)$, so $e\,s\,w=e\,\tau^{-1}(s)$. Every element of $P$
is $e\,a$ with a unique $a\in S$, $P|_S\cong S$, and $R$-submodules of $P$
are the right ideals $I\subseteq S$ with $\tau(I)=I$. Hence $e\,a$ generates
$P$ iff $\sum_k\tau^k(a)S=S$.

(F2) $\tau(T)=\tau(q_1)^{-1}q_1q_2z=T$, so $T$ commutes with $w$, and
$e\,u(T)\,w=e\,u(T)$ for $u\in\mathbb F_p[T]$.

(F3) The fixed field of $\tau$ on $K$ is $\mathbb F_p$. If $f=g/h$ in
lowest terms in the Laurent ring $\mathbb F_p[q_1^{\pm1},q_2^{\pm1}]$ is
fixed, then $\tau(g)=\lambda q^vg$. The Newton polygon then satisfies
$M\,\mathrm{Newt}(g)=\mathrm{Newt}(g)+v$ with
$M=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$, so $M$
permutes the finitely many edge vectors (for a segment, $\{\pm d\}$), and a
power of $M$ fixes one. $M$ has no root of unity as eigenvalue, so $g$ and
likewise $h$ are monomials, $f=\lambda q^u$ with $Mu=u$, and
$\det(M-I)=-1$ gives $u=0$.

(F4) $\tau$ maps $y^jx^i$ to $K^\times z^{c}\,y^{j'}x^{i'}$ with
$(i',j')=M(i,j)$. Every nonzero $(i,j)$ has an infinite $M$-orbit.

## 1. Simple quotients $\Sigma_\varphi$ of $P$

**Lemma 1.** Let $\pi\in K[z]$ be irreducible, $\pi\ne z$. Then $S/\pi(z)S$
is a simple $S$-module.

*Proof.* Let $L=K[z]/(\pi)=K(\zeta)$. Write
$S=\bigoplus_{v=(i,j)}K[z^{\pm1}]\,y^jx^i$. Then
$S/\pi(z)S=\bigoplus_v V_v$, $V_v=\bar1\,L\,y^jx^i$, and right
multiplication by $z$ acts on $V_v$ as multiplication by $c_v\zeta$ with
$c_v=q_1^iq_2^j\in\Gamma$. The minimal polynomial $\pi_v$ of $c_v\zeta$
over $K$ is irreducible, and $V_v\cong K[X]/(\pi_v)$ as $K[z]$-module,
which is simple. If $\pi_v=\pi_{v'}$ with $v\ne v'$, some
$\sigma\in\mathrm{Aut}(\bar K/K)$ has $\sigma(\zeta)=c\zeta$ with
$c=c_{v'}/c_v\in\Gamma\setminus1$, so $\sigma^n(\zeta)=c^n\zeta$ for all
$n$, infinitely many roots of $\pi$. So the $\pi_v$ are pairwise distinct,
and an $S$-submodule $W$, being a $K[z]$-submodule, is
$\bigoplus_v(W\cap V_v)$ with each summand $0$ or $V_v$. Right
multiplication by $x$ and $y$ maps $V_v$ bijectively onto its neighbours,
so $W\ne0$ forces $W=S/\pi(z)S$. $\square$

For $\varphi\in\mathbb F_p[T]$ irreducible, $\varphi\ne T$, the polynomial
$\varphi(q_1^{-1}z)$ stays irreducible over $K$ because $\mathbb F_p$ is
algebraically closed in $K$. By (F2), $\varphi(T)S$ is $\tau$-stable, so
$$
 \Sigma_\varphi=P/e\varphi(T)R=R/\bigl((w-1)R+\varphi(T)R\bigr) \tag{1}
$$
is an $R$-module whose restriction to $S$ is $S/\varphi(T)S$. By Lemma 1 it is
simple over $S$, hence over $R$. This proves Controller 3 step 6 without
the monomial-isomorphism fact.

## 2. Every extension of $\Sigma_\varphi$ by $P$ is cyclic

**Theorem 2.** Every module $M$ with $0\to P\to M\to\Sigma_\varphi\to0$ is
cyclic.

*Proof.* Let $g\in M$ lift the generator $\bar e$ of $\Sigma_\varphi$. Then
$g\varphi(T)=e\,p_2$ and $g(w-1)=e\,p_1$ with $p_1,p_2\in S$ by (F1).
Since $\varphi(T)$ commutes with $w$, applying both relations to
$g\varphi(T)(w-1)=g(w-1)\varphi(T)$ gives
$$
 \tau^{-1}(p_2)-p_2=p_1\varphi(T)\in S\varphi(T). \tag{2}
$$
So the class of $p_2$ in $Q=S/S\varphi(T)$ is $\tau$-invariant. Now
$Q=\bigoplus_v y^jx^i\,(K[T]/\varphi)$ ($z^c=q_1^cT^c$ moves to the right,
and $T$ is invertible modulo $\varphi$), and $\tau$ permutes these lines by
$M$ (F4), so an invariant element has support $\{0\}$. Its coefficient lies
in $(K[T]/\varphi)^\tau=K^\tau\otimes_{\mathbb F_p}\mathbb F_p[T]/\varphi=\mathbb F_p[T]/\varphi$
by (F3). Replacing $g$ by $g-e\,c$ with $c\in S$ changes $p_2$ by
$c\varphi(T)$, so we may take $p_2=u(T)$ with $u\in\mathbb F_p[T]$,
$\deg u<\deg\varphi$. Then the left side of (2) vanishes and $p_1=0$,
because $S$ is a domain.

*Case $u=0$.* Then $g(w-1)=g\varphi(T)=0$, so $gR\cong\Sigma_\varphi$ and
$M=P\oplus gR$. Lemma 2′ below applies.

*Case $u\ne0$.* Choose $v,b\in\mathbb F_p[T]$ with $uv=1+b\varphi$ and put
$\eta=g\,v(T)-e\,b(T)$. Using (F2),
$$
 \eta(w-1)=g(w-1)v(T)-e\bigl(\tau^{-1}(b)-b\bigr)=0,\qquad
 \eta\varphi(T)=e\,uv-e\,b\varphi=e. \tag{3}
$$
So $P\subseteq\eta R$, and the image $\bar e\,v(T)$ of $\eta$ in $\Sigma_\varphi$ is
nonzero, since $\varphi\nmid v$, and therefore generates. Hence $M=\eta R$. $\square$

**Lemma 2′ (split extensions).** For every simple $R$-module $S'$, the module
$P\oplus S'$ is cyclic.

*Proof.* Suppose $s\,v(w-1)=0$ for all $s\in S'$ and all units $v$ of $S$.
Then $s\,v\,w=s\,v$, and $v=1$ gives $sw=s$, hence also
$s\,v\,w=s\,w\,\tau^{-1}(v)=s\,\tau^{-1}(v)$, so $\tau^{-1}(y)-y\ne0$
annihilates $S'$. Since $R$ is simple, this forces $S'=0$. Choose a unit $v$
and $s\in S'$ with $s\,v(w-1)\ne0$, and put $\xi=(e\,v^{-1},s)$. Then
$\xi\,v(w-1)=(0,s\,v(w-1))$, so $0\oplus S'\subseteq\xi R$, hence
$(e\,v^{-1},0)\in\xi R$ and $P\oplus0\subseteq\xi R$. $\square$

## 3. Step 7 is false: simple modules of infinite length over $S$

**Proposition 3.** Let $\alpha\in K^\times$ with
$\tau^m(\alpha)\notin\alpha\Gamma$ for every $m\ne0$, for example
$\alpha=1+q_1$. Then $X_\alpha=R/(z-\alpha)R$ is a simple $R$-module. It is
$z$-torsion and torsion over $S$, has infinite length over $S$, and is not of
the form $\Sigma_\varphi$.

*Proof.* As in [RC12-H §2](lane-RC12-H-heisenberg-modules.md#2-the-cyclic-module-xr_hz-1r_h),
$X_\alpha=\bigoplus_kV\,w^k$ with $V=S/(z-\alpha)S$. $V$ has $K$-basis
$\bar e\,y^jx^i$ with pairwise distinct $z$-eigenvalues $\alpha q_1^iq_2^j$,
so it is simple, and $S/(z-\beta)S\cong S/(z-\beta')S$ iff
$\beta/\beta'\in\Gamma$. On $V w^k$, $z$ has the eigenvalue
$\tau^{-k}(c_k\alpha)\in\Gamma\,\tau^{-k}(\alpha)$, where
$\tau^k(z)=c_kz$ and $c_k\in\Gamma$. By hypothesis the summands are pairwise
non-isomorphic simple $S$-modules. An $R$-submodule is therefore
$\bigoplus_{k\in A}Vw^k$, and $w$-stability forces $A=\varnothing$ or
$A=\mathbb Z$. For $\alpha=1+q_1$: $\tau^m(q_1)=q^{M^me_1}$ with
$M^me_1\ne\pm e_1$, and $1+q^{M^me_1}=\gamma(1+q_1)$ has no solution
$\gamma\in\Gamma$ (compare monomials). Finally, $\Sigma_\varphi|_S$ is
simple, while $X_\alpha|_S$ has infinite length. $\square$

Controller 3 step 7 claimed that every $S$-torsion simple $R$-module has
finite length over $S$ and is some $\Sigma_\varphi$. The argument there
assumed a $\tau$-stable socle class. $X_\alpha$ is the induced module of a
simple $S$-module whose $\tau$-twists are pairwise distinct, so the claim is
false.

## 4. Reduction of the remaining cases

**Proposition 4.** Suppose the affine identity holds at the anchor $w-1$:
$$
 \forall x\in R,\ \forall t\in R\setminus0\ \ \exists H\in R:\quad
 (w-1)R+(x+Ht)R=R. \tag{AI$_{w-1}$}
$$
Then every module $M\supseteq P$ with $M/P$ cyclic and torsion is cyclic. In
particular every extension of a simple $R$-module by $P$ is cyclic.

*Proof.* Let $\bar g$ generate $M/P$ and let $t\ne0$ with $\bar gt=0$. Write
$gt=e\,x$. Take $H$ from (AI$_{w-1}$) and put $y=g+eH$. Then
$yt=e(x+Ht)$, and $1=(w-1)a+(x+Ht)b$ gives $e=e(x+Ht)b\in yR$. So
$P\subseteq yR$ and $yR=M$. $\square$

In $S$-coordinates (F1), (AI$_{w-1}$) says: for every $a\in S$ and
$t=\sum_kt_kw^k\ne0$, some $h\in S$ makes
$a+\sum_k\tau^{-k}(h\,t_k)$ a generator of $P$, that is, makes its
$\tau$-orbit generate $S$ as a right ideal. RC12-H §3 proves the analogue
at the anchor $z-1$, where $R/(z-1)R$ is semisimple over $S$. Here
$P|_S\cong S$, so that separation argument does not apply.

## 5. The anchor $w-1$ from the simple quotients of $P$

Consider the condition

> (Q) Every simple quotient of $P$ is isomorphic to some $\Sigma_\varphi$.

**Lemma 5.** Under (Q), the maximal submodules of $P$ are exactly the
$e\varphi(T)R$. Hence $e\,b$ ($b\in S$) generates $P$ iff
$b\notin\varphi(T)S$ for every irreducible $\varphi\in\mathbb F_p[T]$,
$\varphi\ne T$.

*Proof.* A surjection $f:P\to\Sigma_\varphi$ sends $e$ to a $w$-fixed vector
$\bar e\,s$, that is, $\tau^{-1}(s)\equiv s$ modulo $\varphi(T)S$. Now
$S/\varphi(T)S=\bigoplus_v(K[T]/\varphi)\,y^jx^i$, and (F3), (F4) give
$s\equiv u(T)$ with $u\in\mathbb F_p[T]$, $u\not\equiv0$. Then
$f(e\,b)=\bar e\,u(T)b$ vanishes iff $u(T)b\in\varphi(T)S$, iff
$b\in\varphi(T)S$, because $u$ is invertible modulo $\varphi$ and $u(T)$
commutes with $\varphi(T)$. So $\ker f=e\varphi(T)R$. $P$ is Noetherian, so
$e\,b$ generates iff it lies in no maximal submodule. $\square$

**Theorem 6.** (Q) implies (AI$_{w-1}$), with $H=y^N$ for a suitable $N$.

*Proof.* For $s=\sum_vs_v(z)\,y^jx^i\in S$ let $c(s)=\gcd_vs_v$ in
$K[z^{\pm1}]$. Then $s\in\varphi(T)S$ iff $\varphi(T)\mid c(s)$. Let
$t=\sum_{k\in F}t_kw^k$ with all $t_k\ne0$, put $a\in S$ with $e\,x=e\,a$,
and put $b_N=a+\sum_{k\in F}A_k$ with $A_k=\tau^{-k}(y^Nt_k)$, so that
$e(x+y^Nt)=e\,b_N$.

1. *Supports.* $y^Nf(z)=f(q_2^Nz)y^N$, so $y^Nt_k$ has support
   $\operatorname{supp}t_k+Ne_2$ and content $c(t_k)(q_2^Nz)$. $\tau^{-k}$
   maps $y^jx^i$ to $K^\times z^cy^{j'}x^{i'}$ with $(i',j')=L^k(i,j)$, where
   $L=M^{-1}$ in the basis of (F4). It maps $\varphi(T)S$ onto itself. So
   $\operatorname{supp}A_k=L^k(\operatorname{supp}t_k+Ne_2)$, and
   $\varphi(T)\mid c(A_k)$ iff $\varphi(T)\mid c(t_k)(q_2^Nz)$.
2. *Separation.* Since $L^k-L^l$ ($k\ne l$) and $L^k$ are invertible, for
   large $N$ these supports are pairwise disjoint and disjoint from
   $\operatorname{supp}a$. Then $c(b_N)$ divides $c(A_{k_0})$ for a fixed
   $k_0\in F$.
3. *Roots.* Put $f=c(t_{k_0})\ne0$. The roots of $\varphi(T)$ in $z$ are
   $q_1\zeta$ with $\zeta\in\bar{\mathbb F}_p^\times$. If
   $q_2^Nq_1\zeta=q_2^{N'}q_1\zeta'=\rho$ for one root $\rho$ of $f$, then
   $q_2^{N-N'}=\zeta'/\zeta\in\bar{\mathbb F}_p$, so $N=N'$. Hence only
   finitely many $N$ admit some $\varphi$ with $\varphi(T)\mid f(q_2^Nz)$.
4. For $N$ large outside this finite set, $b_N\notin\varphi(T)S$ for every
   $\varphi$. By Lemma 5, $e(x+y^Nt)$ generates $P$, that is,
   $(w-1)R+(x+y^Nt)R=R$. $\square$

Let $E=S[C_z^{-1}]$ with $C_z=K[z^{\pm1}]\setminus0$, a domain of Krull
dimension 1 ([RC12-H §5, A1a](lane-RC12-H-heisenberg-modules.md#5-dimension-of-the-coefficient-ring-roadmap-a1)).
$\tau$ preserves $C_z$ and extends to $E$. For an $E$-module $W$, let
$W^{\tau}$ be $W$ with $s$ acting as $\tau(s)$.

> (NP) No simple $E$-module $W$ satisfies $W\cong W^{\tau^n}$ for some $n\ge1$.

**Proposition 7.** (NP) implies (Q).

*Proof.* Let $N\subsetneq P$ be maximal, $N=eI$ with $I$ a $\tau$-stable
right ideal. $I\ne0$ because $P$ is not simple. Suppose $S/I$ is not
$z$-torsion. Then $E/IE\ne0$, since the kernel of $S/I\to E/IE$ is the
$C_z$-torsion. $IE$ is an essential right ideal of the prime Noetherian ring
$E$, so $\operatorname{Kdim}E/IE<1$ ([MR] 6.3.10) and $E/IE$ has finite
length. $\bar s\mapsto\overline{\tau(s)}$ makes $E/IE\cong(E/IE)^{\tau}$, so
$\tau$ permutes the finitely many isomorphism classes of composition factors,
and one of them satisfies $W\cong W^{\tau^n}$, which contradicts (NP). Hence
$S/I$ is $z$-torsion and $J=I\cap K[z^{\pm1}]\ne0$. $J$ is a $\tau$-stable
ideal, so its monic generator $D$ with $D(0)\ne0$ satisfies
$\tau(D)=\lambda z^mD$, and $m=0$ because $\tau(D)=D^\tau(q_1q_2z)$ has the
same degree and a nonzero constant term. Writing $D(z)=\kappa\Psi(T)$ with $\Psi$ monic gives
$\Psi^\tau=\Psi$, so $\Psi\in\mathbb F_p[T]$ by (F3), and $\Psi(0)\ne0$. Then
$I\supseteq\Psi(T)S$ and $P/N$ is a simple quotient of $P/e\Psi(T)R$. Write
$\Psi=\varphi_1\cdots\varphi_r$ and $\psi_i=\varphi_1\cdots\varphi_{i-1}$. The
isomorphism $P\to e\psi_i(T)R$, $e\mapsto e\psi_i(T)$ (well defined by
(F2), injective as $S$ is a domain), gives
$e\psi_iR/e\psi_{i+1}R\cong\Sigma_{\varphi_i}$, so $P/N\cong\Sigma_{\varphi_i}$
for some $i$ by Jordan–Hölder. $\square$

For primitive $u\in\mathbb Z^2$ let $E_u=D[m_u^{\pm1};\sigma_u]\subset E$,
$D=K(z)$, be the subring of the monomials in direction $u$.

**Lemma 8.** A nonzero $E$-module is $(E_u\setminus0)$-torsion for at most
one line $\mathbb Qu$. Hence a simple $E$-module $W$ with
$W\cong W^{\tau^n}$, $n\ge1$, is torsion over no $E_u$.

*Proof.* Let $u,u'$ be independent and $0\ne m\in V$ with
$m\,a=m\,a'=0$, $0\ne a\in E_u$, $0\ne a'\in E_{u'}$. Put
$\Lambda=\mathbb Zu+\mathbb Zu'$ and $I=\operatorname{ann}(m)$. In
$E_\Lambda=D*\Lambda$, which has the same shape as $E$ in the basis
$(u,u')$, the right ideal $I\cap E_\Lambda$ meets $E_u$ and $E_{u'}$, so
$E_\Lambda/(I\cap E_\Lambda)$ is finite-dimensional over $D$ by step 1 of
RC12-H A1a. $E$ is a free left $E_\Lambda$-module of rank
$[\mathbb Z^2:\Lambda]$, so $mE\cong E/I$ is finite-dimensional over $D$.
By step 2 of RC12-H A1a, $mE=0$, a contradiction. If $W\cong W^{\tau^n}$ is
$E_u$-torsion, it is also $E_{M^{\pm n}u}$-torsion, and $M^n$ fixes no
rational line. $\square$

So (NP) reduces to simple $E$-modules that are torsion-free over every
$E_u$. For these, assuming $E_u\setminus0$ is right Ore as for
$u=e_1,e_2$ in RC12-H (unchecked for other $u$),
$\ell_u(W)=\dim_{Q(E_u)}W\otimes_EE_{(u)}\ge1$ is finite, additive and an
isomorphism invariant, and $W\cong W^{\tau^n}$ gives
$\ell_{M^nu}(W)=\ell_u(W)$. On $E/fE$, $\ell_u$ is the width of the Newton
polygon of $f$ along $v\mapsto\det(u,v)$, a seminorm in $u$. An
$M^n$-invariant seminorm on $\mathbb R^2$ vanishes on both eigenlines of $M$
and hence everywhere. So (NP) follows once $u\mapsto\ell_u(W)$ is shown to be
subadditive and positively homogeneous for every simple $W$.

Hence (NP) ⇒ (Q) ⇒ (AI$_{w-1}$) ⇒ every module containing $P$ with cyclic
torsion quotient is cyclic.

## 6. Status and open

- Proved, one fresh-context check each after repairs: Lemma 1, Theorem 2
  with Lemma 2′, Propositions 3 and 4, Lemma 5, Theorem 6 and
  Proposition 7. Unchecked: Lemma 8. Proposition 7 and Lemma 8 use
  RC12-H §5 A1a ($\operatorname{Kdim}E=1$, no finite-$D$-dimensional
  $E$-module), a controller calculation without independent audit.
- Unconditional: every extension of $\Sigma_\varphi$ by $P$, and every split
  extension of a simple module by $P$, is cyclic.
- **Open (first gap):** (NP) for simple $E$-modules that are torsion-free
  over every $E_u$ (Lemma 8 settles the rest). This is a statement about the
  crossed product $E=K(z)*\mathbb Z^2$ of Krull dimension one alone. A
  sufficient condition is that $u\mapsto\ell_u(W)$ is a seminorm. This
  holds for $E/fE$ and is open for simple quotients of $E/fE$. (Q) itself is
  equivalent to: every maximal proper $\tau$-stable right ideal of $S$ meets
  $K[z^{\pm1}]$. A test case is $\sum_k\tau^k(x-1)S$, which (Q)
  forces to be $S$.
- Not claimed: $P$ 1-critical, the change-of-rings sequence of Controller 3
  step 5 (no longer needed), and G2 for $R_H$.
