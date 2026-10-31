# Compression in rational shifts with division coefficients

Let $D$ be any division ring and $G$ any infinite amenable discrete group.
Take commuting central indeterminates $x_g$ over $D$ and put

$$
 K=D(x_g:g\in G),\qquad \rho_g|_D=\mathrm{id},\quad
 \rho_g(x_h)=x_{gh},\qquad R=K\rtimes_\rho G.
$$

Here $K$ is the Ore division ring of the central polynomial ring, as
constructed below; all inclusions preserve identity. The crossed product
is untwisted: $T^g c=\rho_g(c)T^g$ and $T^gT^h=T^{gh}$.
An element is **regular** if multiplication on either side is injective.
Amenability means that for every finite $L\subseteq G$ and $\varepsilon>0$
there is a finite nonempty $F\subseteq G$ with
$|LF|<(1+\varepsilon)|F|$; no countability is assumed.

**Theorem.** The ring $R$ is simple, its center is $Z(D)$, and for every
regular $d\in R$ and every nonzero, possibly singular $a\in R$, there
are $U,V\in R$ and a single sufficiently fresh variable $H=x_v$ with

$$
                         1=dU+HadV.                         \tag{1}
$$

Neither a domain, Ore, nor Noetherian hypothesis on $R$ is needed for
(1), and $D$ need not be finite dimensional over its center. This extends
the coefficient field in [rational shift compression](amenable-shift-compression.md).
The exact Ore consumers and two sufficient Ore hypotheses are given below.

## 1. Central rational extensions

For a finite set $S$ of $n$ variables, $A_S=D[x_s:s\in S]$ is a domain:
a monomial order makes the leading coefficient of a product the ordered
product of its nonzero leading coefficients. It is bilateral Ore directly.
Let $P_N$ be the polynomials of total degree at most $N$, of left and
right $D$-dimension $h_N=\binom{N+n}{n}$. For nonzero $b_1,b_2\in A_S$
of degree at most $k$, take $N$ with $2h_N>h_{N+k}$. The right
$D$-linear map $(u,v)\mapsto b_1u-b_2v$ from $P_N^2$ to $P_{N+k}$
has a nonzero kernel. The domain property makes both components and
their common product nonzero, proving right Ore. The left $D$-linear
map $(u,v)\mapsto ub_1-vb_2$ proves left Ore. For $n=0$ use $A_S=D$.

Thus $D(x_S)$ exists. For $S\subseteq S'$ its inclusion extends uniquely
to an injection $D(x_S)\to D(x_{S'})$. Their directed union defines $K$
for any variable set: any two polynomials and their Ore equations already
lie in a finite-variable ring. Variable permutations extend uniquely to
$K$. Every variable remains central, since it commutes with polynomial
elements and their inverses.

If $S,T$ are finite and disjoint, put $E=D(x_S)$. The polynomial map
$E[X_t:t\in T]\to K$, $X_t\mapsto x_t$, is injective. Indeed, clear
a common nonzero **left** denominator in $A_S$ from any proposed finite
relation. Centrality of the fresh variables gives a polynomial relation
over $D$ in the disjoint variables $S\cup T$, whose coefficients must
all vanish. Ore localization therefore embeds $E(x_T)$ in $K$.
Gaussian reduction to an identity block and zeros also shows that any
matrix over a division subring keeps its rank in a larger division ring;
a left-nullspace basis extends to a left-nullspace basis there.

## 2. A generic central diagonal

**Lemma.** Let $E$ be any division ring, $n\geq1$, and let
$z_1,\ldots,z_n$ be commuting central indeterminates. Put
$F=E(z_1,\ldots,z_n)$. For matrices $A\in M_{n,m}(E)$ and
$C\in M_{n,p}(E)$ with
$\alpha=\operatorname{rank}A$, $\gamma=\operatorname{rank}C$, suppose
$\alpha+\gamma\geq n$. Then some coordinate column $\mathbf e_j$
belongs to the **right** column space of
$B=[A,\operatorname{diag}(z)C]$ over $F$.

Rank throughout means right column rank, equivalently left row rank.
The lemma asserts a coordinate column, not full row rank. Over fields it
is a classical matroid-union consequence: the generic diagonal represents
the union of the two row matroids, and the rank-sum bound forces an
element whose deletion lowers union rank. See
[Schulze–Serocold–Theran, Lemma 4.3](https://arxiv.org/pdf/1807.05376)
for the real row representation and
[Narayanan–Saran–Vazirani, Lemma 3.1](https://ics.uci.edu/~vazirani/NSV.pdf)
for the transposed construction over rational representations. The cited
formulations concern fields. The following proof uses central derivations
and works directly over arbitrary $E$ in every characteristic.

Formal partial derivatives fixing $E$ extend to derivations $\partial_j$
of $F$, with $\partial_jz_i=\delta_{ji}$. To check existence, the map
$b\mapsto b+\epsilon\partial_jb$ from the polynomial ring to
$F[\epsilon]/(\epsilon^2)$, with central $\epsilon$, is a homomorphism.
Every nonzero polynomial maps to a unit, with inverse
$b^{-1}-\epsilon b^{-1}(\partial_jb)b^{-1}$. The Ore universal property
extends the map to $F$; its constant component is the identity and its
$\epsilon$ component is the required derivation.

Put $Z=\operatorname{diag}(z_1,\ldots,z_n)$ and
$W=\operatorname{col}_F A+Z\operatorname{col}_F C$.
Ranks are preserved under $E\subseteq F$, and $Z$ is invertible.
If $W=F^n$, the claim is immediate. Otherwise the right-vector-space
dimension formula gives

$$
 \dim_F(\operatorname{col}_F A\cap Z\operatorname{col}_F C)
       =\alpha+\gamma-\dim_F W\geq1.
$$

Choose $0\ne u=Zv$ in this intersection, with
$v\in\operatorname{col}_F C$. Each $\partial_i$ preserves both constant
matrix column spaces: $\partial_i(A\beta)=A\partial_i\beta$, and
likewise for $C$. Differentiating $u=Zv$ therefore gives

$$
 \mathbf e_i v_i=\partial_i u-Z\partial_i v\in W.
$$

Since $v\ne0$, some $v_i\ne0$; right multiplication by $v_i^{-1}$
gives $\mathbf e_i\in W$, in exactly that order. ∎

Zero block widths are allowed; the rank hypothesis then makes the other
block full row rank. This also settles $n=1$. The case $n=0$ is excluded
because there is no coordinate column. The rank-only threshold is sharp:
for $n=3$, take
$A=C=(1,1,1)^{\mathsf T}$. Their rank sum is $n-1$, yet no coordinate
column lies in the right span of $(1,1,1)^{\mathsf T}$ and
$(z_1,z_2,z_3)^{\mathsf T}$. Its other two coordinates would imply
$(z_i-z_l)\mu=0$, then $\mu=0$ and $\lambda=0$. This works over every
$E$, including in characteristic two.

## 3. The shift certificate

Fix $d,a$ as in the theorem and put $e=ad\ne0$, using injectivity of
right multiplication by $d$. Write $D_0=\operatorname{supp}d$ and
$E_0=\operatorname{supp}e$ for their finite group supports, and set
$c=|E_0^{-1}E_0|\geq1$. The Følner property gives finite nonempty $F$
with $W=(D_0\cup E_0)F$ and $n=|W|<(1+1/c)|F|$.
In right $K$-coordinates on $(T^w:w\in W)$ the columns $dT^h,eT^h$,
$h\in F$, have matrices

$$
 A_{w,h}=\rho_{w^{-1}}(d_{wh^{-1}}),\qquad
 C_{w,h}=\rho_{w^{-1}}(e_{wh^{-1}}).
$$

Here $d=\sum_gd_gT^g$, $e=\sum_ge_gT^g$, and absent coefficients are
zero. Left multiplication by $d$ is injective, so $\operatorname{rank}A=|F|$.
A greedy packing retains at least $|F|/c$ columns of $C$ with disjoint
nonempty supports $E_0h$: selecting $h$ excludes only
$h'\in E_0^{-1}E_0h$. Such columns are right-linearly independent over
any division ring. Hence $\operatorname{rank}A+\operatorname{rank}C>n$.
These are the finite-support and packing steps of the
[field argument](amenable-shift-compression.md#1-the-finite-mechanism);
they use only division-linear algebra. For the established packing input
see [Virili, Lemma 4.17 and Proposition 4.18](https://arxiv.org/pdf/1410.8306).

The entries lie in $K_0=D(x_s:s\in S)$ for finite $S$, with unchanged
ranks. Choose $v\notin WS$ and put $H=x_v$, $z_w=x_{w^{-1}v}$.
Their indices are distinct and outside $S$. Section 1 embeds
$K_0(z_w:w\in W)$ in $K$, and $HT^w=T^wz_w$. The lemma gives
$A\beta+\operatorname{diag}(z)C\delta=\mathbf e_w$ for some $w\in W$.
Thus $d\sum_hT^h\beta_h+H(ad)\sum_hT^h\delta_h=T^w$, and

$$
 U=\Bigl(\sum_{h\in F}T^h\beta_h\Bigr)T^{w^{-1}},\qquad
 V=\Bigl(\sum_{h\in F}T^h\delta_h\Bigr)T^{w^{-1}}
$$

give (1). The final group unit stays on the right. Neither $a$ nor $d$
is commuted with another factor; $H$ is central in $K$, generally not in $R$.

## 4. Simplicity and the exact center

In a nonzero two-sided ideal choose an element with minimum support size.
Right translation and left multiplication by a coefficient unit normalize
its identity coefficient to one. Its commutator with any $b\in K$ has
smaller support, so vanishes. A nonidentity support exponent $g$ would
give, for $b=x_1$, the nonzero coefficient $a_g(x_g-x_1)$ in that
commutator. Thus the normalized element is one and $R$ is simple.

Write $C_0=Z(D)$. For a central indeterminate $z$, first prove
$Z(D(z))=C_0(z)$. The Laurent-series ring $D((z))$ is a division ring:
factor a nonzero series by its lowest term and invert the resulting
$1+h$ by a geometric series. Consequently $D(z)$ embeds in it.
If $f\in Z(D(z))$, comparing coefficients in $fd=df$ for $d\in D$
puts all Laurent coefficients of $f$ in $C_0$. Write $f=pq^{-1}$ with
$p,q\in D[z]$, $q\ne0$. Choose a $C_0$-linear functional
$L:D\to C_0$ nonzero on a coefficient of $q$. Applying it coefficientwise
to $fq=p$ is legitimate: each coefficient is a finite sum, and the
coefficients of $f$ are central scalars. Hence $fL(q)=L(p)$ with
$0\ne L(q)\in C_0[z]$, giving $f\in C_0(z)$. The reverse inclusion
is immediate. No finite dimension over $C_0$ is used.

Iterating this identity gives $Z(D(x_S))=C_0(x_S)$: the iterated
extension and the multivariate Ore division ring are the same division
closure of their polynomial ring. A central element of $K$ lies in a
finite-variable subring and is central there; conversely $C_0(x_G)$
commutes with every generator and inverse. Therefore $Z(K)=C_0(x_G)$.

Commuting an element $\sum_g a_gT^g$ of $Z(R)$ with $x_1$ gives
$a_g(x_g-x_1)=0$ for every $g\ne1$. The remaining coefficient must
be central in $K$ and fixed by the shifts, so $Z(R)=Z(K)^G$.
For a $G$-fixed $f\in C_0(x_S)$ with finite $S$, choose $g\notin SS^{-1}$;
then $S$ and $gS$ are disjoint. Write $f=p(x_S)/q(x_S)=r(x_{gS})/s(x_{gS})$.
In $ps=qr$, compare the coefficient of a monomial of $s$ with nonzero
coefficient $s_\beta\in C_0$. It gives $ps_\beta=qr_\beta$, hence
$f=r_\beta/s_\beta\in C_0$. Constants are fixed, proving $Z(R)=Z(D)$.

## 5. Exact consumers and sufficient Ore hypotheses

Let $S$ be any multiplicative right Ore set of regular elements, with
$1\in S$, $0\notin S$, and put $T=RS^{-1}$. Right Ore means that
$rs'=sr'$ is solvable with $s'\in S$, $r'\in R$ for every $r\in R$,
$s\in S$. A right module is **$S$-torsion** if each element is killed
on the right by a member of $S$. For a finitely generated right
$B$-module $N$, let $\mu_B(N)$ be its minimum number of generators.
The [scalar compression theorem](scalar-compression.md#1-compression-modulo-a-family-of-ideals),
with ideal family $\{R\}$ and source class $R\setminus\{0\}$, gives

$$
 C=(x+ha)R,\qquad
 \mu_T(M\otimes_RT)\leq\mu_R(M)\leq\mu_T(M\otimes_RT)+1.       \tag{2}
$$

The first assertion holds for every finitely generated $S$-torsion $C$,
every $x\in C$, and every nonzero, possibly singular $a\in R$, with
some $h\in C$; the bound holds for every finitely generated $M$.
For the exact pair step, take $b\in S$ with $cb=ub=0$ and use
$1=bU+HabV$. Then $z=c+uHa$ satisfies $u=zbV$, $c=z-uHa$, so
$cR+uR=zR$. Right Ore gives common annihilators and closure of torsion
under the module operations. Induction from $x$ through a finite list
of generators proves (2) with the same prescribed tail. Clearing each
denominator in a minimum localized generating list gives $m_i\in M$;
$M/\sum_i m_iR$ has zero localization, hence is torsion and cyclic.
One lift proves the upper bound; localization gives the lower bound.
Only finite generation is used, not finite presentation.

Applying cyclicity in $R/dR$ with offset $Bd+dR$ and nonzero tail $ad$
gives $1=dU+(B+Ha)dV$ for every $d\in S$, $B\in R$, $0\ne a\in R$.
Here $H$ need not be a single variable. These consumers assume a chosen
Ore set; they do not assert that the full regular set is Ore for every $G$.

If $R$ is a domain, its nonzero set is bilateral Ore. For nonzero
$b_1,b_2$ put $B_0=\operatorname{supp}b_1\cup\operatorname{supp}b_2$.
A left Følner $F$ with $|B_0F|<2|F|$ makes
$(u,v)\mapsto b_1u-b_2v$, from two right $K$-spans of $T^F$ to the
right $K$-span of $T^{B_0F}$, a right-linear map with nonzero kernel.
The domain property makes both coordinates and the common product nonzero.
For left Ore use a right Følner $F$ with $|FB_0|<2|F|$ and the left
$K$-linear map $(u,v)\mapsto ub_1-vb_2$ on left $K$-spans. Such right
Følner sets follow by inverting left Følner sets for $B_0^{-1}$.
Both sides are thus proved without an anti-involution of $D$. This is
the classical Følner dimension argument; see
[Virili, Theorem 5.9](https://arxiv.org/pdf/1410.8306).
For the resulting division ring $Q$, (2) reads
$\operatorname{rank}_RM\leq\mu_R(M)\leq\operatorname{rank}_RM+1$,
where $\operatorname{rank}_RM=\dim_Q(M\otimes_RQ)$.
A bi-invariant total order on $G$ suffices for the domain hypothesis:
the maximum support exponents give a unique maximum product term with
nonzero coefficient $b_g\rho_g(c_h)$. Torsion-free amenability alone
is not asserted to suffice.

If $G$ is infinite **polycyclic-by-finite**, it has a finite-index subgroup
with a finite subnormal series of cyclic factors. Such groups are amenable;
see [Löh, Proposition 2.1.16](https://loeh.app.ur.de/teaching/grouphom_ss19/lecture_notes.pdf).
Starting with the division ring $K$, infinite cyclic factors give
automorphic skew-Laurent extensions, preserving bilateral Noetherianity.
Finite factors, and the final finite-index extension, are finite free on
both sides, so ascending chains of one-sided ideals stabilize as chains
of submodules of finite Noetherian modules. These arguments work over
division coefficients; see the [field adapter](amenable-shift-compression.md#4-a-noetherian-application-with-zero-divisors).
Thus $R$ is bilateral Noetherian and simple, hence prime. Goldie's theorem
gives the full regular set bilateral Ore with simple Artinian quotient
$Q$; see [Swan, Theorem 3.2](https://www.math.uchicago.edu/~swan/expo/Goldie.pdf)
and its opposite-ring instance. Formula (2) then holds for all finitely
generated modules and all nonzero tails, with torsion taken with respect
to the full regular set. Its localized count is $\mu_Q$, since $Q$ need
not be a division ring. These results concern the stated regular-shift
family; they make no claim for arbitrary prime Goldie rings with finite
center, or for controlled lifting of localized generators.
