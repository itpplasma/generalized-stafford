# The Heisenberg testbed $R_H$: a twist-stable simple module and $\operatorname{Kdim}R_H\ge2$

Controller calculation, 11 December 2026. No independent audit.

Notation as in [RC7-F, Section 4.1](lane-RC7-F-obstructions-and-testbeds.md):
$K_H=\mathbb F_p(q_1,q_2)$, $S_H=K_H*H_3(\mathbb Z)$ with
$xz=q_1zx$, $yz=q_2zy$, $xy=zyx$, $K_H=Z(S_H)$, and
$R_H=S_H[w^{\pm1};\tau_H]$ with $ws=\tau_H(s)w$,
$\tau_H^{-1}(z)=q_2^{-1}z$. Modules are right modules.

## 1. A simple coefficient module with a bijective twist

Let $N=S_H/(z-1)S_H$ and $e=1+(z-1)S_H$.

1. $N$ has $K_H$-basis $e\,y^jx^i$, $(i,j)\in\mathbb Z^2$: since
   $z^k-1\in(z-1)S_H$ every monomial reduces to $z$-degree zero, and
   $(z-1)p(z)$ is never a nonzero constant.
2. $y^jx^iz=q_1^iq_2^jz\,y^jx^i$ and $ez=e$ give
   $(e\,y^jx^i)z=q_1^iq_2^j\,e\,y^jx^i$. The eigenvalues are pairwise
   distinct. An $S_H$-submodule is stable under $K_H[z]$, hence a sum of
   eigenlines, and $x,y$ move eigenlines bijectively. So $N$ is simple,
   and $\operatorname{End}_{S_H}(N)=K_H$ because an endomorphism sends
   $e$ into the eigenline of $e$.
3. $(z-1)y=y(q_2^{-1}z-1)=y\,\tau_H^{-1}(z-1)$. Hence
   $\varphi_0(es)=e\,y\,\tau_H^{-1}(s)$ is well defined, bijective and
   satisfies $\varphi_0(ns)=\varphi_0(n)\tau_H^{-1}(s)$.

Consequently $M_H=R_H/((z-1)R_H+(w-y)R_H)$, which is $N$ with $w$ acting
by $\varphi_0$, is a simple $R_H$-module that is finitely generated over
$S_H$. Since $S_H$ is simple, no nonzero element of $S_H$ annihilates a
nonzero module. The last step of [W34-L](lane-W34-L-skew-laurent.md) and
the support argument of [PR-156](lane-RC8-F-twist-invariance.md) both end
by producing such an annihilator, so neither closes $R_H$ (DI-103).

## 2. The cyclic module $X=R_H/(z-1)R_H$

Since $(z-1)\sum_k s_kw^k=\sum_k(z-1)s_kw^k$,
$$
 X=\bigoplus_{k\in\mathbb Z}N\,w^k,\qquad (n w^k)s=n\,\tau_H^k(s)\,w^k ,
$$
so the $k$-th summand is $N^{\tau_H^k}\cong S_H/(c_kz-1)S_H$ with
$c_k\in\langle q_1,q_2\rangle$. For a monomial $m=y^jx^i$,
$(z-1)m=m(q_1^{-i}q_2^{-j}z-1)$, so left multiplication by $m^{-1}$
identifies every $S_H/(cz-1)S_H$, $c\in\langle q_1,q_2\rangle$, with $N$.
Thus $X$ is an isotypic semisimple $S_H$-module, $X\cong N\otimes_{K_H}V$
with $V=\operatorname{Hom}_{S_H}(N,X)$ of countable dimension over $K_H$.

1. **Submodules.** $S_H$-submodules of $X$ correspond to $K_H$-subspaces
   of $V$. By Jacobson density ($N$ simple, endomorphism field $K_H$),
   $xS_H=N\otimes U_x$ for the least subspace $U_x$ with
   $x\in N\otimes U_x$.
2. **The twist.** $\psi(f)=w\circ f\circ\varphi_0^{-1}$ is a bijective
   semilinear map of $V$, and $R_H$-submodules of $X$ correspond to
   $\psi$-stable subspaces. So $V$ is a module over the skew Laurent ring
   $T'=K_H[s^{\pm1};\theta]$, $s$ acting by $\psi$, where $\theta$ is the
   automorphism of $K_H$ induced by $\tau_H$ (infinite order, fixed field
   $\mathbb F_p$).
3. **$V\cong T'$.** The generator $1+(z-1)R_H$ has $U$ of dimension one,
   spanned by $f_0$, and generates $X$, so $f_0T'=V$. A nonzero
   annihilator $p\in T'$ would make $V\cong T'/pT'$ finite-dimensional
   over $K_H$, while $X$ has infinitely many simple $S_H$-summands.

Hence the lattice of $R_H$-submodules of $X$ is that of right ideals of
the domain $T'$, a principal right ideal domain of Krull dimension one.
The chain $(s-1)^nT'$ is strictly descending, so $X$ is a cyclic,
$1$-critical, Goldie-torsion $R_H$-module of infinite length. By
McConnell–Robson 6.3.9 applied to the regular element $z-1$,
$$
 \operatorname{Kdim}R_H\ \ge\ \operatorname{Kdim}X+1\ =\ 2 .
$$
This removes the non-claim of RC7-F Section 5 that
$\operatorname{Kdim}R_H\ge2$ was unproved.

## 3. Open

The critical test on $X$: for $t\ne0$, some $h\in X$ with
$(x+ht)R_H=X$, equivalently $U_{x+ht}T'=V$. Density allows $U$ of any
finite dimension, which gives rank room inside $T'$. Control of $U_{ht}$
for a fixed $t$ outside $S_H$ is missing.
