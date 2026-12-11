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

## 3. The affine identity at the anchor $z-1$

**Theorem.** For every $x\in R_H$ and every $t\ne0$ there is $H\in R_H$ with
$$
 (z-1)R_H+(x+Ht)R_H=R_H .
$$
Hence for $d=z-1$, every $a\ne0$ and every $B$ some $H,U,V$ satisfy
$1=dU+(B+Ha)dV$ (take $x=Bd$, $t=ad$).

*Proof.* Work in $X\cong N\otimes_{K_H}V$ of Section 2 and write
$e_v=e\,y^jx^i$ for $v=(i,j)\in\mathbb Z^2$.

1. **Monomial action.** For $s=\sum c_{m,a,b}z^my^bx^a\in S_H$,
   $e_v s=\sum_{(a,b)}p_{a,b}(v)\,e_{v+(a,b)}$, where $p_{a,b}(v)$ is a
   nonzero polynomial in $z$ evaluated at a $v$-dependent eigenvalue, up to a
   unit. The eigenvalues $q_1^iq_2^j$ are pairwise distinct, so for all but
   finitely many $v$ the support of $e_vs$ is $v+\operatorname{supp}_{x,y}(s)$.
2. **Twist.** $\varphi_0(e_v\lambda)\in K_H^\times e_{A(v)}$ with
   $A(v)=Lv+c$. Here $L\in GL_2(\mathbb Z)$ is induced by $\tau_H^{-1}$
   on $H_3(\mathbb Z)/\langle z\rangle$ and is conjugate to $M^{-1}$,
   with eigenvalues $(3\pm\sqrt5)/2$. So $L^k-L^l$ is invertible over
   $\mathbb Q$ for $k\ne l$.
3. **Product.** Write $t=\sum_{k\in F}s_kw^k$ with $s_k\in S_H\setminus0$
   and put $h=e_v\otimes f_0\in X$. Then
   $(n\otimes f)s_kw^k=\varphi_0^k(ns_k)\otimes\psi^k(f)$ gives
   $$
    ht=\sum_{k\in F}a_k\otimes\psi^k(f_0),\qquad a_k=\varphi_0^k(e_vs_k).
   $$
   By 1–2, $\operatorname{supp}a_k=A^k(v+\operatorname{supp}s_k)$ for
   generic $v$.
4. **Separation.** Write $\bar x=\sum_ib_i\otimes\beta_i$ with $b_i$
   supported in a finite set $B\subset\mathbb Z^2$. Since
   $A^k(v)-A^l(v)=(L^k-L^l)v+\text{const}$, a generic $v$ of large norm
   makes the finitely many supports of the $a_k$ pairwise disjoint and
   disjoint from $B$, with every $a_k\ne0$. The $e_v$ form a $K_H$-basis,
   so $\{b_i\}\cup\{a_k\}$ is linearly independent over $K_H$.
5. **Generation.** By density
   $(\bar x+ht)S_H=N\otimes U$ with
   $U=\operatorname{span}\{\beta_i,\psi^k(f_0)\}\ni f_0s^k$. As $s$ is a
   unit of $T'$ and $f_0T'=V$, $UT'=V$, so $(\bar x+ht)R_H=X$. Lifting
   $h=e_v$ to $H=y^jx^i$ gives the theorem. $\square$

## 4. Open

The argument uses that $X$ is semisimple over $S_H$ with simple factors
of infinite dimension over their endomorphism field. Other anchors
$d\notin K_H[z^{\pm1}]$, and the residual modules of
[W34-L](lane-W34-L-skew-laurent.md) (finitely generated over $S_H$), remain
open. G3 for $R_H$ is not claimed.

## 5. Dimension of the coefficient ring (roadmap A1)

Put $C_z=K_H[z^{\pm1}]\setminus0$, $D=K_H(z)$, $E=S_H[C_z^{-1}]$,
$A=K_H[z^{\pm1}][y^{\pm1}]$ and $B=K_H[z^{\pm1}][x^{\pm1}]$. Conjugation by
$x,y$ maps $K_H[z^{\pm1}]$, $A$ and $B$ into themselves up to
$x\,y\,x^{-1}=zy$ and $y\,x\,y^{-1}=z^{-1}x$, so $C_z$, $A\setminus0$ and
$B\setminus0$ are Ore sets ($S_H=A[x^{\pm1};\beta]=B[y^{\pm1};\alpha]$).
$E=D*\mathbb Z^2$, with $x,y$ acting on $D$ by $z\mapsto q_1z$, $z\mapsto q_2z$.

**A1a. $\operatorname{Kdim}E=1$.** $E$ is a domain but not a division ring,
so $\operatorname{Kdim}E\ge1$. The localizations $E_A=Q(A)[x^{\pm1};\beta]$
and $E_B=Q(B)[y^{\pm1};\alpha]$ are skew Laurent rings over division rings,
hence principal right ideal domains of Krull dimension one.

1. For a right ideal $I$ of $E$, $IE_A=E_A$ iff $I\cap A\ne0$. If $I$ meets
   both $A$ and $B$, right multiples of a nonzero $p\in I\cap A$ reduce the
   $y$-degree of every monomial $y^bx^a$ to a window of width
   $\deg_yp$, since leading coefficients lie in $D^\times$, and
   $q\in I\cap B$ does the same for the $x$-degree. So $E/I$ is
   finite-dimensional over $D$.
2. No nonzero $E$-module $P$ has $\dim_DP=s<\infty$. In a $D$-basis, $x$
   and $y$ act by invertible matrices $M_x,M_y$, semilinear for
   $z\mapsto q_1^{\pm1}z$ and $z\mapsto q_2^{\pm1}z$. The relation
   $xy=zyx$ and determinants in the field $D$ give
   $\det M_x\,\sigma(\det M_y)=c\,z^{s}\det M_y\,\sigma'(\det M_x)$ with
   $c\in K_H^\times$. The $z$-degree (numerator minus denominator) is
   additive and invariant under $z\mapsto qz$, so $0=s$.
3. By 1 and 2, every nonzero module survives in $E_A$ or $E_B$, so
   $I\mapsto(IE_A,IE_B)$ preserves proper inclusion and
   McConnell–Robson 6.5.3(i) gives
   $\operatorname{Kdim}E\le\max(\operatorname{Kdim}E_A,\operatorname{Kdim}E_B)=1$.
   This is McConnell–Pettit 3.6–3.7 for this crossed product.

**A1b. $C_z$-torsion modules.** For irreducible $f\in K_H[z]$ with
$f(0)\ne0$, $f(z)S_H=\bigoplus_{(a,b)}f(z)K_H[z^{\pm1}]\,y^bx^a$, so
$S_H/f(z)S_H=\bigoplus_{(a,b)}L_f\,y^bx^a$ with $L_f=K_H[z]/(f)$. Right
multiplication by $z$ acts on the $(a,b)$-component as multiplication by
$c_{a,b}z$ with $c_{a,b}=q_1^aq_2^b$. Two components have no common
eigenvalue: $c\theta=\theta'$ for roots $\theta,\theta'$ of $f$ and
$1\ne c\in\langle q_1,q_2\rangle$ would make the Galois orbit of $\theta$
infinite, as $c$ has infinite order. Hence a submodule is the sum of its
components, each a $K_H[z]$-submodule of the field $L_f$, and $x,y$ permute
the components transitively. So $S_H/f(z)S_H$ is simple, every simple
$C_z$-torsion module is of this form, and every finitely generated
$C_z$-torsion $S_H$-module has finite length.

## 6. Finite centre forces an expanding twist (roadmap C2)

Let $K=\mathbb F_p(q_1,\dots,q_m)$ and let an automorphism $\tau$ act on
$K$ by $\tau(q^v)=c_v\,q^{Nv}$, $c_v\in\mathbb F_p^\times$, with
$N\in GL_m(\mathbb Z)$. If some eigenvalue of $N$ is a root of unity, then
$N^kv=v$ for some $k\ge1$ and $0\ne v\in\mathbb Z^m$. The orbit
$q^v,\tau(q^v),\dots,\tau^{k-1}(q^v)$ is permuted by $\tau$ up to
scalars in $\mathbb F_p^\times$, so after raising to the power $p-1$ its
elementary symmetric functions are nonconstant elements of $K^\tau$.
Hence $K^\tau=\mathbb F_p$ forces $N$ to have no root of unity among its
eigenvalues.

For $R_H$ and $R_2$ the commutator relations force $N$ to be the twist
matrix on supports ($M$ on $H_3(\mathbb Z)/\langle z\rangle$, $A^{-T}$ on
$\mathbb Z^3$). So in these families finite centre is equivalent to a twist
without root-of-unity eigenvalues, which is what the separation of
supports in Section 3 and the dynamics of PR-156 Lemma 5 use. A parabolic or
elliptic twist, where separation fails, always comes with an infinite
centre, where G0 already applies at finite dimension. This closes roadmap
C2 for these families: their finite-centre members offer no near-miss twist.
