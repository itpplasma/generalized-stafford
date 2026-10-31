# Generic mixing and scalar compression

Generic linear mixing can detect a useful coordinate without making an entire
matrix surjective. This gives the ordered identity

$$
                         1=dU+HadV.                         \tag{1}
$$

Two realizations are proved below. In an amenable crossed product, a dense
central coefficient orbit realizes a generic diagonal. For differential
operators over rational functions, polynomial coefficients realize generic
jets, whose matrices act through a truncated polynomial algebra. The
diagonal detects a coordinate idempotent; the truncated algebra detects its
socle, which represents the differential-operator unit in the chosen basis.

## 1. The finite-operator mixing mechanism

Let $D$ be a division ring with center $C$, and let $E=D^n$, $n\geq1$,
be a right vector space of columns. Choose finitely many right
$D$-linear operators $q_1,\ldots,q_r$ whose $C$-span contains the
identity. For independent central parameters put

$$
 F=D(z_1,\ldots,z_r),\qquad H=\sum_i q_i z_i.
$$

For a right $D$-subspace $U$, write $U_F$ for its right $F$-span in
$F^n$; its dimension is unchanged by extension. If fixed subspaces
$U,V\subseteq E$ satisfy $\dim_D U+\dim_D V\geq n$, then for some
$0\ne v\in F^n$,

$$
       0\ne\operatorname{span}_F\{q_i v\}_i
                       \subseteq W=U_F+HV_F.                 \tag{2}
$$

All spans use right coefficients. No invariance is asserted until the
operator list has an additional closure property.

First $H$ is invertible. Express $I=\sum_i q_i c_i$ with $c_i\in C$
and translate $z_i=c_i+t_i$, giving $H=I+\sum_iq_i t_i$. If $H$ had
nonzero right kernel, clear a common **right** polynomial denominator
from a kernel column to obtain $0\ne p\in D[t]^n$ with $Hp=0$.
The lowest nonzero homogeneous component of $p$ is also the component
of that degree in $Hp$, a contradiction. Thus $H$ is injective, hence
invertible over the division ring $F$. The needed central rational
extension and common denominators are constructed in
[central rational extensions](division-shift-compression.md#1-central-rational-extensions).

If $W=F^n$, choose any nonzero $v$. Otherwise the dimension formula gives

$$
 \dim_F(U_F\cap HV_F)=\dim_D U+\dim_D V-\dim_F W\geq1.
$$

Choose $0\ne u=Hv$ in the intersection. Central partial derivations
$\partial_i=\partial/\partial z_i$ fixing $D$ extend to $F$ by the
Ore localization property, with
$\partial_i(b^{-1})=-b^{-1}(\partial_i b)b^{-1}$.
They preserve the two fixed scalar-extended subspaces. Differentiating
in the displayed order gives

$$
                    q_i v=\partial_i u-H\partial_i v\in W.
$$

This proves (2); its span is nonzero because the $C$-span of the $q_i$
contains the identity. No finite dimension of $D$ over $C$ is used,
and the argument works with finite center and in every characteristic.

If the $q_i$ span a unital $C$-algebra $B$, their orbit span in (2) is
invariant under $B$: each product $bq_i$ is a $C$-linear combination
of the $q_j$, and each operator is right $F$-linear. This does not
commute a noncentral coefficient through an operator. Alternatively,
for any finite operator family $S$, choose the $q_i$ to be all words
in $S$ of length at most $n-1$, including the identity. Then
$N_k=\operatorname{span}_F\{wv:|w|\leq k\}$ satisfies
$N_{k+1}=N_k+\sum_{s\in S}sN_k$. Once two successive spaces agree,
they are invariant and the chain stabilizes. Otherwise its $n-1$
strict increases from dimension one make $N_{n-1}=F^n$.
Thus (2) contains a nonzero invariant subspace without a finite
$C$-dimension hypothesis on the generated operator algebra.

For a field $D=K$, a basis of a unital algebra
$B\subseteq\operatorname{End}_K(E)$ gives the field-module theorem:
$U_F+HV_F$ contains a nonzero $B_F$-submodule, where $B_F=F\otimes_KB$. Here
$\dim_K B$ need not equal $n$. The regular representation of a
finite-dimensional algebra gives a nonzero left ideal, and for a
commutative algebra an ideal.

The field case is a corollary of the classical maximal-rank
kernel/image lemma: if $M$ has maximum rank in a matrix space over
an infinite field, every $N$ in the space satisfies
$N\ker M\subseteq\operatorname{im}M$. This is the first conclusion
of the Flanders–Atkinson lemma; see
[Atkinson, Lemma 3](https://doi.org/10.1017/S1446788700023740).
Apply it over the infinite rational field to the matrix space
$\{[tP,bQ]:t\in F,\ b\in B_F\}$, where $P,Q$ are basis maps for $U,V$.
Generic rank is maximal there by vanishing-minor identities, even
when the original field is finite. This attribution concerns the
field result, rather than a stated division-ring version in that source.

For arbitrary $D$, take the $q_i$ to be the coordinate projections.
Then $H=\operatorname{diag}(z)$, and (2) contains
$\mathbf e_i v_i$ for every $i$. Some $v_i\ne0$; multiplying on the
**right** by $v_i^{-1}$ gives a coordinate column. In matrix terms,

$$
 \operatorname{rank}A+\operatorname{rank}B\geq n
 \Longrightarrow\quad
 \mathbf e_j\in\operatorname{col}_{D(z)}[A,\operatorname{diag}(z)B]
 \text{ for some }j.                                        \tag{3}
$$

Rank means right column rank. This is the
[central-diagonal lemma](division-shift-compression.md#2-a-generic-central-diagonal);
it detects a coordinate idempotent, without promising full row rank.

## 2. Central orbit density in amenable crossed products

Let $D$ be any division ring, $C=Z(D)$ its center, and $G$ an amenable
discrete group acting on $D$ by automorphisms $\sigma_g$. Finite groups
are allowed. Let $R=D\rtimes_\sigma G$ be the untwisted crossed product:
$T^g b=\sigma_g(b)T^g$ and $T^gT^h=T^{gh}$. Assume **orbit density**:
for every finite nonempty $W\subseteq G$ and every nonzero
$f\in C[z_w:w\in W]$, some $H\in C$ satisfies

$$
                  f\bigl((\sigma_{w^{-1}}(H))_{w\in W}\bigr)\ne0.
                                                               \tag{4}
$$

Thus the displayed orbit tuples are Zariski dense over $C$.
Then $R$ is simple, $Z(R)=C^G$, and (1) holds for every regular $d\in R$
and every nonzero, possibly singular $a\in R$, with $H\in C$ and $U,V\in R$.
Regular means multiplication on either side is injective. No domain, Ore,
Noetherian, countability or finite-central-degree hypothesis is imposed.

Fix $d,a$ and put $e=ad\ne0$, using right regularity of $d$.
Write $D_0=\operatorname{supp}d$, $E_0=\operatorname{supp}e$ and
$c=|E_0^{-1}E_0|$. Amenability gives finite nonempty $F$ such that

$$
 W=(D_0\cup E_0)F,\qquad n=|W|<(1+1/c)|F|.
$$

This is the finite-set Følner condition applied to $D_0\cup E_0\cup\{1\}$;
for finite $G$, take $F=G$. In right $D$-coordinates on $(T^w)_{w\in W}$,
the columns $dT^h,eT^h$, $h\in F$, give matrices

$$
 A_{w,h}=\sigma_{w^{-1}}(d_{wh^{-1}}),\qquad
 B_{w,h}=\sigma_{w^{-1}}(e_{wh^{-1}}).
$$

Left regularity gives $\operatorname{rank}A=|F|$. Greedily selecting
pairwise disjoint nonempty supports $E_0h$ retains at least $|F|/c$
columns of $B$: choosing $h$ excludes only $h'\in E_0^{-1}E_0h$.
Disjoint supports give right-linear independence, so the rank sum exceeds
$n$. These are the
[finite-support and packing arguments](division-shift-compression.md#3-the-shift-certificate);
their established packing ingredient is
[Virili, Lemma 4.17 and Proposition 4.18](https://arxiv.org/pdf/1410.8306).

By (3), for independent central $z_w$ there is a rational certificate
$A\beta+\operatorname{diag}(z)B\delta=\mathbf e_j$ over $D(z)$.
The central polynomial ring $P=D[z]$ is bilateral Ore, as shown in
[central rational extensions](division-shift-compression.md#1-central-rational-extensions).
Choose a common nonzero **right** denominator $Q\in P$ for the finitely
many entries of $\beta,\delta$: if their denominators are $Q_i$, take
$Q=Q_iS_i$ a common right multiple. Write $\beta=pQ^{-1}$ and
$\delta=rQ^{-1}$ entrywise. Multiplication on the right gives the
polynomial identity

$$
                Ap+\operatorname{diag}(z)Br=\mathbf e_jQ.   \tag{5}
$$

There is no commutation of $Q$ with the matrix entries. Choose a
$C$-linear functional on the finite $C$-span of its coefficients,
nonzero on one nonzero coefficient. Applied to $Q$, it gives a nonzero
$f\in C[z]$. Use (4) to choose $H$, and put $\xi_w=\sigma_{w^{-1}}(H)$.
These values are central, so polynomial evaluation fixes $D$ and respects
products. The functional shows $Q(\xi)\ne0$. Evaluate (5) and multiply
on the right by $Q(\xi)^{-1}$, obtaining columns $\beta_0,\delta_0$ with
$A\beta_0+\operatorname{diag}(\xi)B\delta_0=\mathbf e_j$.
Since $HT^w=T^w\xi_w$, this gives (1) with

$$
 U=\Bigl(\sum_{h\in F}T^h(\beta_0)_h\Bigr)T^{j^{-1}},\qquad
 V=\Bigl(\sum_{h\in F}T^h(\delta_0)_h\Bigr)T^{j^{-1}}.
$$

The coordinate index $j$ is an element of $W\subseteq G$.
Only a polynomial identity was specialized; no map on the whole rational
division ring is required. The group unit stays on the right, and $a,d$
retain their order.

Orbit density implies that the action on $C$ is faithful: if $g\ne1$
fixed $C$, the polynomial $z_1-z_g$ would contradict (4). In a nonzero
two-sided ideal choose minimum support and normalize its identity
coefficient to one by right translation and left coefficient scaling.
Its commutator with each $c\in C$ has smaller support, hence is zero.
A nonidentity term would force $b_g(\sigma_g(c)-c)=0$ for all $c$,
contrary to faithfulness. Thus the ideal contains one. The same
commutator argument for a central element leaves only its identity
coefficient; commuting with $D$ and the group units gives $Z(R)=C^G$.

## 3. Two orbit-density sources and a boundary

First suppose the action on $C$ is faithful and $C^G$ contains an
infinite subfield $k$. For finite $W$, the distinct automorphisms
$\phi_w=\sigma_{w^{-1}}|_C$ are linearly independent as functions over
$C$. The Dedekind–Artin argument is short: in a nonzero relation with
minimum support, choose a supported map $\phi_{w_0}$ and compare its
value at $yx$ with $\phi_{w_0}(y)$ times its value at $x$, choosing
$y$ that distinguishes two supported maps.
One term disappears and another survives, a contradiction; a one-term
relation is impossible at $x=1$. Therefore their evaluation vectors
span $C^W$. Choose $h_1,\ldots,h_n\in C$ for which
$M=(\phi_w(h_i))$ is invertible. For $\lambda\in k^n$, the orbit of
$H=\sum_i\lambda_i h_i$ is $M\lambda$. The grid $k^n$ is Zariski
dense over $C$ by the one-variable root bound and induction. Invertible
linear substitution preserves density, proving (4).

Second let $G$ be infinite and $D=D_0(x_g:g\in G)$ for any division
ring $D_0$, with independent central variables and the regular left
shift fixing $D_0$. Then
$C=Z(D_0)(x_g:g\in G)$, with no finite-central-degree restriction;
see the [exact center proof](division-shift-compression.md#4-simplicity-and-the-exact-center).
The coefficients of a nonzero polynomial $f\in C[z_w:w\in W]$ lie in
$C_0=Z(D_0)(x_s:s\in S)$ for finite $S$. Choose $v\notin WS$ and
$H=x_v$. The entries $x_{w^{-1}v}$ are distinct variables outside $S$,
so they are algebraically independent over $C_0$, and $f$ cannot vanish.
This proves orbit density even when $C^G=Z(D_0)$ is finite. Independence
is over the finite coefficient subfield $C_0$, not over all of $C$.

Faithfulness and infinitude of $C$ alone do not suffice. On
$C=\overline{\mathbb F_q}$ let $G=\mathbb Z$ act by powers of
$\sigma(c)=c^q$. This action is faithful: no positive power fixes the
whole infinite field, by the root bound for $X^{q^m}-X$. But for
$W=\{0,1\}$ every orbit pair satisfies $z_1^q-z_0=0$, so (4) fails.
This is a boundary of the sufficient criterion, with no conclusion
about failure of (1).

## 4. Rational differential operators and polynomial jets

Let $k$ have characteristic zero, let $s\geq1$, put
$K=k(x_1,\ldots,x_s)$, and let $\delta_i=\partial/\partial x_i$.
Let $R$ be the differential-operator ring over $K$ with commuting
$\partial_i$ and $\partial_i f=f\partial_i+\delta_i(f)$.
Then every nonzero $d,a\in R$ satisfies (1) with
$H\in k[x_1,\ldots,x_s]$ and $U,V\in R$.

For a multi-index $\alpha\in\mathbb N^s$, write
$\alpha!=\prod_i\alpha_i!$, $|\alpha|=\sum_i\alpha_i$ and
$e_\alpha=\partial^\alpha/\alpha!$. The ordered-monomial normal form,
followed by triangular coefficient commutation, gives unique finite
expressions $\sum_\alpha e_\alpha f_\alpha$ with coefficients on the
right. The derivative-order associated graded ring is
$K[\xi_1,\ldots,\xi_s]$, so $R$ is a domain.

Choose coordinate bounds $D_i\geq0$ for the derivative indices of both
$d$ and $ad$, and then $M\geq1$ so large that

$$
 n=\prod_i(M+D_i)<2M^s=2m.
$$

Put $F=\{h:0\leq h_i<M\}$, $N_i=M+D_i$,
$\mathcal B=\{w:0\leq w_i<N_i\}$, and
$E_{\mathcal B}=\bigoplus_{w\in\mathcal B}e_wK$.
Moving coefficients to the right only lowers derivative coordinates,
so $de_h$ and $ad e_h$, $h\in F$, belong to this target box.
Their right-coordinate matrices $P,Q$ both have rank $m$, since
left multiplication by the nonzero $d,ad$ is injective.

Left multiplication by a coefficient $H$ has the exact formula

$$
 He_w=\sum_{\alpha\leq w}e_{w-\alpha}z_\alpha,\qquad
 z_\alpha=\frac{(-1)^{|\alpha|}}{\alpha!}\delta^\alpha(H).
                                                               \tag{6}
$$

It follows by iterating $f\partial_i=\partial_i f-\delta_i(f)$.
On the scalar-extended target box its column matrix $T(z)$ has entry
$z_{w-v}$ when $v\leq w$, and zero otherwise. This is a multivariable
triangular Toeplitz matrix.

Consider the commutative truncated algebra
$A=K[t_1,\ldots,t_s]/(t_1^{N_1},\ldots,t_s^{N_s})$, and put
$\tau=(N_1-1,\ldots,N_s-1)$. The reverse-box isomorphism
$J(e_w)=t^{\tau-w}$ transports $T(z)$ to multiplication by
$Z=\sum_{\alpha\in\mathcal B}z_\alpha t^\alpha$:
a term survives precisely when $\alpha\leq w$. In particular
$J(e_0)=t^\tau$. The ideal $(t_1,\ldots,t_s)$ is nilpotent and its
annihilator, the socle, is exactly $Kt^\tau$. Every nonzero ideal
contains this line: take the last nonzero power of the maximal ideal
on that ideal. These statements remain true after field extension.

For independent $z_\alpha$, Section 1 applied to the regular
representation of $A$ gives a nonzero ideal in
$J(\operatorname{col}P)+ZJ(\operatorname{col}Q)$ over $K(z)$, since
$2m>n$. It contains $t^\tau$, so

$$
               e_0=P b(z)+T(z)Q c(z)                      \tag{7}
$$

for rational columns $b,c$. The socle detects the **operator unit**;
the algebra unit of $A$ instead corresponds to $e_\tau$. Full row rank
is unnecessary.

Introduce independent differential constants $\lambda_\beta$,
$\beta\in\mathcal B$, and set
$H_\lambda=\sum_{\beta\in\mathcal B}\lambda_\beta x^\beta/\beta!$.
Its jets satisfy

$$
 \delta^\alpha H_\lambda
   =\sum_{\beta\geq\alpha}\lambda_\beta
                         \frac{x^{\beta-\alpha}}{(\beta-\alpha)!}.
$$

This transformation is triangular with diagonal one; the nonzero factors
in (6) preserve invertibility. Thus these $z_\alpha$ are algebraically
independent over $K$, with $K(z)=K(\lambda)$. Transport the rational
matrix identity (7) through this field isomorphism. In the actual
differential ring over $K(\lambda)$, formula (6) then gives

$$
 1=dU_\lambda+H_\lambda adV_\lambda,\qquad
 U_\lambda=\sum_{h\in F}e_h b_h(\lambda),\quad
 V_\lambda=\sum_{h\in F}e_h c_h(\lambda).
$$

The coefficients stay on the right, so no derivative of $b_h,c_h$
is introduced in this translation. No differential compatibility of
the intermediate generic field isomorphism is required.

Choose a common nonzero denominator $q\in K[\lambda]$ for these
coefficients. The coefficient ring $K[\lambda,q^{-1}]$ is stable
under every $\delta_i$, since $\delta_i(q^{-1})=-q^{-2}\delta_i(q)$.
Expand the coefficients of $q$ in a $k$-basis of their finite span.
One component is a nonzero polynomial over the infinite field $k$,
so some tuple $c\in k^{\mathcal B}$ has $q(c)\ne0$ in $K$.
Evaluation $\lambda\mapsto c$ on this localized ring commutes with
all derivations: the parameters and their images are constants, and
the quotient rule treats $q^{-1}$. It therefore extends to the
differential-operator rings and proves (1), with polynomial
$H=\sum_\beta c_\beta x^\beta/\beta!$ and rational-coefficient $U,V$.

Polynomial $H$ does not imply polynomial coefficients for $U,V$.
Indeed in the unlocalized Weyl algebra $A_s$ take $d=x_1$ and $a=1$.
Every polynomial $H$ commutes with $x_1$, so
$dU+HadV=x_1(U+HV)$. The right ideal $x_1A_s$ is proper: its left
polynomial coefficients in ordered
derivative normal form are divisible by $x_1$. Hence it cannot
contain one. Rational localization removes this obstruction.

[Leykin, Sections 5.1–5.3 and Theorem 15](https://arxiv.org/html/math/0204303v2)
already treats rational differential-operator rings and proves
two-generation of their ideals. The inspected compression lemmas allow
differential-operator multipliers; they do not state the polynomial-$H$
identity above. This distinction supplies no originality conclusion.

## 5. Exact consumers

In either setting, let $S$ be a multiplicative right Ore set of regular
elements, containing one and excluding zero, and put $T=RS^{-1}$.
The [scalar compression theorem](scalar-compression.md#1-compression-modulo-a-family-of-ideals)
with ideal family $\{R\}$ and source class $R\setminus\{0\}$ applies
to (1). Every finitely generated right $S$-torsion module $C$, every
$x\in C$ and every nonzero tail $a\in R$ admit $h\in C$ with
$C=(x+ha)R$. Here torsion means that each element is killed on the
right by a member of $S$. For every finitely generated right module $M$,

$$
 \mu_T(M\otimes_RT)\leq\mu_R(M)\leq\mu_T(M\otimes_RT)+1,
$$

where $\mu$ denotes the minimum generator number. The exact pair step
uses a common annihilator $b\in S$ and $1=bU+HabV$:
for $z=c+uHa$ one has $u=zbV$, hence $cR+uR=zR$.
Finite induction preserves the prescribed tail. Clearing denominators
in a localized generating list leaves a torsion cyclic quotient,
so one lift proves the upper bound; localization proves the lower one.

For crossed products, sufficient full Ore hypotheses and their exact
division-coefficient proofs are given in
[the Ore applications](division-shift-compression.md#5-exact-consumers-and-sufficient-ore-hypotheses):
a domain is bilateral Ore by the two Følner dimension counts; a
polycyclic-by-finite group gives bilateral Noetherianity and then Goldie.
In the latter case the simple Artinian quotient need not be a division
ring, so the localized count remains $\mu_T$. No full regular Ore
assertion for arbitrary amenable crossed products is needed here.
