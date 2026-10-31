# Compression in rational shift crossed products

For arbitrary division coefficients, see the
[division-coefficient extension](division-shift-compression.md), including
a central-diagonal lemma with the non-strict rank threshold.

Let $k$ be any field and $G$ any infinite amenable discrete group. Put

$$
 K=k(x_g:g\in G),\qquad \rho_g(x_h)=x_{gh},\qquad R=K\rtimes_\rho G,
$$

where the variables are algebraically independent, every $\rho_g$ fixes
$k$, and multiplication is untwisted:

$$
 T^g c=\rho_g(c)T^g,\qquad T^gT^h=T^{gh}.
$$

All rings and field inclusions preserve identity. An element is
**regular** if multiplication by it on either side is injective.
We use the finite Følner property as the definition of amenability:
for every finite $L\subseteq G$ and every $\varepsilon>0$, there is
a finite nonempty $F\subseteq G$ with
$|LF|<(1+\varepsilon)|F|$. No countability assumption is made.

**Theorem.** For every regular $d\in R$ and every nonzero $a\in R$,
there are $U,V\in R$ and a single variable $H=x_v$ such that

$$
                         1=dU+HadV.                         \tag{1}
$$

The tail $a$ may be a zero divisor. The theorem needs no domain,
Ore, or Noetherian hypothesis. Moreover, $R$ is simple and its center
is $k$.

## 1. The finite mechanism

We first isolate the linear algebra. Let a nonzero unital ring $B$
contain an infinite commutative field $K$, not necessarily centrally,
and let $K_0\subseteq K$ be a subfield. Suppose $d,e,H\in B$, units
$u_1,\ldots,u_n\in B$, and finite lists $v_j,w_l\in B$ satisfy

$$
 dv_j=\sum_i u_i A_{ij},\qquad
 ew_l=\sum_i u_i C_{il},\qquad Hu_i=u_i z_i,
$$

where $A\in M_{n,m}(K_0)$, $C\in M_{n,p}(K_0)$, and $z_i\in K$.
Write $\alpha=\operatorname{rank}_{K_0}A$ and
$\gamma=\operatorname{rank}_{K_0}C$. Then

$$
 \operatorname{trdeg}_{K_0}K_0(z_1,\ldots,z_n)
       >(n-\alpha)+(n-\gamma)
 \quad\Longrightarrow\quad dB+HeB=B.                         \tag{2}
$$

Indeed, set $P=[A,\operatorname{diag}(z)C]$. If its left kernel
contains a vector $b$ with every coordinate nonzero, then $b$ and
$c=\operatorname{diag}(z)b$ lie in the left kernels of $A$ and $C$,
respectively. These kernels have bases over $K_0$ of lengths
$n-\alpha$ and $n-\gamma$, and those bases span the kernels over $K$.
Expanding $b,c$ in these bases puts all their coordinates in a field
generated over $K_0$ by at most $(n-\alpha)+(n-\gamma)$ elements.
Since $z_i=c_i/b_i$, this contradicts the transcendence inequality.

Thus the left kernel of $P$ is covered by its intersections with the
coordinate hyperplanes. A vector space over an infinite field cannot
be a finite union of proper linear hyperplanes, so the kernel lies
in one coordinate hyperplane, say $b_i=0$. By finite-dimensional
duality, the coordinate vector $\mathbf e_i$ belongs to the column
space of $P$. Solve $P(\beta,\delta)=\mathbf e_i$. The displayed
relations give

$$
 d\Bigl(\sum_jv_j\beta_j\Bigr)
 +He\Bigl(\sum_lw_l\delta_l\Bigr)=u_i.
$$

Right multiplication by $u_i^{-1}$ proves (2). No full row rank of
$P$ is asserted. In particular, if all $n$ entries $z_i$ are
algebraically independent over $K_0$, it suffices that
$\alpha+\gamma>n$.

We now prove (1). Fix regular $d$ and nonzero $a$, and put $e=ad$.
Right multiplication by $d$ is injective, so $e\ne0$. Let $D,E$
be the finite nonempty group supports of $d,e$, and set
$c=|E^{-1}E|$. Choose a finite nonempty Følner set $F$ such that

$$
 W=(D\cup E)F,\qquad m=|F|,\quad n=|W|<(1+1/c)m.             \tag{3}
$$

Write $d=\sum_g d_gT^g$ and $e=\sum_g e_gT^g$. In right
$K$-coordinates on $(T^w:w\in W)$, the columns $dT^h,eT^h$
for $h\in F$ have matrices $A,C$ with entries

$$
 A_{w,h}=\rho_{w^{-1}}(d_{wh^{-1}}),\qquad
 C_{w,h}=\rho_{w^{-1}}(e_{wh^{-1}}),                           \tag{4}
$$

where omitted coefficients are zero. Injectivity of left multiplication
by $d$ makes the columns of $A$ independent, so $\operatorname{rank}A=m$.
Greedily select $h\in F$ whose sets $Eh$ are pairwise disjoint.
An intersecting $Eh'$ has $h'\in E^{-1}Eh$, so each choice removes
at most $c$ candidates. At least $m/c$ columns of $C$ therefore have
nonempty disjoint supports and are independent. Consequently

$$
                  \operatorname{rank}A+\operatorname{rank}C>n. \tag{5}
$$

All matrix entries lie in $K_0=k(x_s:s\in S)$ for some finite
$S\subseteq G$; their ranks are unchanged over this subfield.
Choose $v\notin WS$, possible since $G$ is infinite, and put

$$
 H=x_v,\qquad z_w=\rho_{w^{-1}}(H)=x_{w^{-1}v}.
$$

These $n$ variables are distinct and outside $S$, hence algebraically
independent over $K_0$. Also $HT^w=T^wz_w$. Apply (2) with
$u_w=T^w$, $v_h=w_h=T^h$, and $e=ad$. Inequality (5) gives
$dR+H(ad)R=R$, proving (1) in the stated multiplication order.

This also gives a finite certificate: for a coordinate vector
$\mathbf e_w$ in the column space of
$[A,\operatorname{diag}(z)C]$, solve for $(\beta,\delta)$ and take

$$
 U=\Bigl(\sum_{h\in F}T^h\beta_h\Bigr)T^{w^{-1}},\qquad
 V=\Bigl(\sum_{h\in F}T^h\delta_h\Bigr)T^{w^{-1}}.
$$

Disjoint-support packing in Følner sets is an established ingredient;
see [Virili, Lemma 4.17 and Proposition 4.18](https://arxiv.org/pdf/1410.8306).
The argument here uses that packing bound together with the two relation
matrices and the independent diagonal entries.

## 2. Simplicity, center, and reversal

The action is faithful, since $\rho_g(x_1)=x_g$. In a nonzero
two-sided ideal choose an element of minimum support size. Multiplication
by group and field units makes its identity coefficient one. Its
commutator with any $b\in K$ has no identity term and smaller support,
so vanishes. Any remaining nonidentity exponent $g$ would force
$\rho_g(b)=b$ for all $b\in K$, contradicting faithfulness. The
normalized element is therefore one, proving simplicity.

The same coefficient comparison puts every central element in $K$,
and then the center is $K^G$. For finite variable sets $A,B$,

$$
 k(x_s:s\in A)\cap k(x_s:s\in B)=k(x_s:s\in A\cap B).         \tag{6}
$$

To see this, work over the overlap field and write a common rational
function as $p(X)/q(X)=f(Y)$ in disjoint variable sets. Comparing a
coefficient in $p=fq$ at a nonzero coefficient of $q$ puts $f$ in
the overlap field. Now an invariant rational function uses some finite
set $A$ of variables. Choose $g\notin AA^{-1}$; then $A\cap gA$
is empty, so (6) puts the function in $k$. Thus $Z(R)=K^G=k$.

There is an anti-involution fixing $K$ pointwise and sending
$T^g$ to $T^{g^{-1}}$. It respects reversed group multiplication
and the reversed skew relation
$T^{g^{-1}}\rho_g(b)=bT^{g^{-1}}$. It transfers right-sided
assertions to left-sided assertions, with products reversed.

## 3. Exact torsion compression under an Ore hypothesis

Let $S\subseteq R$ be any multiplicative right Ore set of regular
elements, containing $1$ and excluding $0$. Here right Ore means that
for $r\in R,s\in S$ there are $s'\in S,r'\in R$ with
$rs'=sr'$. Put $T=RS^{-1}$. A right module is **$S$-torsion** if
each element is killed on the right by some member of $S$.
For a finitely generated right $B$-module $N$, let $\mu_B(N)$ denote
its minimum number of generators.

The theorem specializes the [scalar compression theorem](scalar-compression.md#1-compression-modulo-a-family-of-ideals)
with ideal family $\{R\}$ and source class $R\setminus\{0\}$:
regularity gives $(R\setminus\{0\})S\subseteq R\setminus\{0\}$.
It follows that for every finitely generated $S$-torsion right module
$C$, every $x\in C$, and every nonzero $a\in R$, there is $h\in C$
such that

$$
                         C=(x+ha)R.                           \tag{7}
$$

For clarity, the pair step is exact: choose $b\in S$ with $cb=ub=0$
and apply (1) to obtain $1=bU+HabV$. For $z=c+uHa$ one has
$u=zbV$ and $c=z-uHa$, hence $cR+uR=zR$. Right Ore gives common
annihilators and makes torsion elements a submodule. Starting at $x$
and applying this step to a finite generating list proves (7).

Applying (7) in $R/dR$ to offset $Bd+dR$ and nonzero tail $ad$
also gives, for all $d\in S$, $0\ne a\in R$, and $B\in R$,

$$
                    1=dU+(B+Ha)dV                            \tag{8}
$$

for suitable $H,U,V\in R$. Unlike (1), this consequence does not
restrict $H$ to a single variable.

Every finitely generated right $R$-module $M$ satisfies

$$
 \mu_T(M\otimes_R T)\leq\mu_R(M)
             \leq\mu_T(M\otimes_R T)+1.                      \tag{9}
$$

The first inequality follows by localization. For the second, replace
a minimum localized generating list by images of elements $m_i\in M$
by clearing right denominators. The quotient $M/\sum_i m_iR$ has zero
localization, hence is $S$-torsion by the Ore kernel criterion. It is
finitely generated and cyclic by (7); lifting one generator proves (9).
There is no assumption that the full regular set is Ore.

If $R$ is a domain, its nonzero elements are bilateral Ore. Indeed,
for nonzero $b_1,b_2$, let $D$ be their combined finite support and
choose $F$ with $|DF|<2|F|$. The right $K$-linear map

$$
 \operatorname{span}_K\{T^h:h\in F\}^{\oplus2}
 \longrightarrow\operatorname{span}_K\{T^w:w\in DF\},
 \qquad(u,v)\longmapsto b_1u-b_2v
$$

has a nonzero kernel. The domain property forces both coordinates and
their common product to be nonzero, proving right Ore; reversal gives
left Ore. This is the classical Følner dimension-count argument:
see [Kielak, Appendix A, Theorem A.1](https://arxiv.org/pdf/1605.09133)
for group algebras and [Virili, Theorem 5.9](https://arxiv.org/pdf/1410.8306)
for crossed products. If $Q$ is the resulting division ring, define
$\operatorname{rank}_R M=\dim_Q(M\otimes_R Q)$; then (9) becomes
$\operatorname{rank}_R M\leq\mu_R(M)\leq\operatorname{rank}_R M+1$.
No domain conclusion is inferred merely from torsion-freeness of $G$.

## 4. A Noetherian application with zero divisors

Suppose $G$ is infinite and polycyclic-by-finite, meaning that it has
a finite-index subgroup with a finite subnormal series of cyclic factors.
Such groups are amenable: they have a finite-index solvable subgroup;
see [Löh, Proposition 2.1.16](https://loeh.app.ur.de/teaching/grouphom_ss19/lecture_notes.pdf).
The ring $R$ is left and right Noetherian. To prove this, start at
$K$ and follow the cyclic series. An infinite cyclic factor gives an
automorphic skew-Laurent extension, preserving bilateral Noetherianity
by the skew Hilbert basis theorem and Laurent localization. A finite
factor gives a finite free module on each side over the preceding ring,
so ascending chains of one-sided ideals stabilize. The same finite-module
argument passes from the finite-index subgroup to $G$.

Since $R$ is simple, it is prime. Goldie's theorem now makes its full
regular set bilateral Ore, with simple Artinian classical quotient $Q$;
see [Swan, Theorem 3.2](https://www.math.uchicago.edu/~swan/expo/Goldie.pdf).
Thus (7) holds for every finitely generated module killed elementwise
by regular denominators, every offset, and every nonzero tail; (8) and
(9) hold with this $Q$. The localized term in (9) remains $\mu_Q$,
since $Q$ need not be a division ring.

For example, take $G=\mathbb Z\times C_2$, where $C_2$ is the cyclic
group of order two, and let $s$ be its nonidentity involution.
Both $1-T^s$ and $1+T^s$ are nonzero, but

$$
                     (1-T^s)(1+T^s)=0.
$$

This remains true in characteristic two, where the two factors coincide.
The group has a finite-index cyclic subgroup, so all conclusions above
apply, including (7) with a singular nonzero tail.

## 5. Free abelian groups of arbitrary rank

Let $I$ be any nonempty set and now write
$G=\bigoplus_{i\in I}\mathbb Z$ additively, with
$\rho_g(x_h)=x_{g+h}$. Then $R$ is a simple bilateral Ore domain
with center $k$, and is left or right Noetherian exactly when $I$ is
finite. In particular, all of (1), (7), and (8) hold, and every finitely
generated right module obeys the rank bound following (9).

Every finite group support lies in a finite-rank coordinate subgroup
$H\cong\mathbb Z^s$. Finite boxes give the Følner property: if
$L\subseteq[-M,M]^s$ and $F=\{0,\ldots,N-1\}^s$, then
$|L+F|/|F|\leq(1+2M/N)^s\to1$; for $s=0$, take $F=\{0\}$.
Keeping the entire coefficient field $K$, the ring
$K\rtimes H$ is an iterated automorphic skew-Laurent extension of $K$.
A lexicographic leading exponent makes it a domain: the leading
coefficient in a product is $c_g\rho_g(d_h)\ne0$. Thus $R$ is a
domain, and Section 3 gives bilateral Ore. If $I$ is finite, the same
skew-Laurent description proves bilateral Noetherianity.

For infinite $I$, choose distinct coordinates $i_1,i_2,\ldots$.
Writing $e_i$ for the standard coordinate basis elements, put
$t_j=T^{e_{i_j}}$ and define the finitely generated right ideals

$$
                  J_n=\sum_{j=1}^n(t_j-1)R.
$$

Let $H_n$ be the span of the first $n$ chosen coordinates, let $L_n$
be its coordinate complement, and put $B_n=K\rtimes L_n$.
Extend $\rho_h$ for $h\in H_n$ to $B_n$ by fixing its group units.
Make $B_n$ a right $R$-module by

$$
                 b\cdot(T^h c)=\rho_{-h}(b)c
                 \quad(h\in H_n,\ c\in B_n).
$$

The multiplication formula
$(T^hc)(T^{h'}c')=T^{h+h'}\rho_{-h'}(c)c'$
verifies associativity. The cyclic module map
$\pi_n:R\to B_n$, $\sum_hT^h c_h\mapsto\sum_hc_h$, is onto.
Its kernel is exactly $J_n$: it kills $t_j-1$ for $j\leq n$;
conversely, telescoping products and positive or negative powers of
the commuting $t_j$ gives $T^h-1\in J_n$ for every $h\in H_n$,
so $\sum_hc_h=0$ implies
$\sum_hT^hc_h=\sum_h(T^h-1)c_h\in J_n$.
The image of $t_{n+1}-1$ in $B_n$ is nonzero. Hence
$J_n\subsetneq J_{n+1}$, all $J_n$ are proper, and their union is
not finitely generated. Reversal gives a strict left ideal chain too.

Every finitely generated right ideal $J$ containing a prescribed nonzero
$a$ nevertheless has the form $J=aR+bR$: the quotient $J/aR$ is a
finitely generated torsion submodule of $R/aR$, so (7) makes it cyclic.
This assertion is restricted to finitely generated ideals.

The upper generator bound is sharp at every finite module rank.
For $0\ne e\in G$, set $C=R/(T^e-1)R$. This is cyclic and torsion.
It is nonzero: the right action on $K$ given by its usual field action
and $b\cdot T^g=\rho_{-g}(b)$ satisfies $1\cdot(T^e-1)=0$.
Thus $r\mapsto1\cdot r$ induces a surjection from $C$ onto $K$.
For every integer $r\geq0$, put $M_r=R^r\oplus C$. Then

$$
                \operatorname{rank}_R M_r=r,\qquad
                \mu_R(M_r)=r+1.
$$

For $r>0$, if $r$ generators sufficed, a surjection
$R^r\to R^r\oplus C$ followed by first projection would be a
surjective endomorphism $\alpha$ of $R^r$. It has a right inverse
because $R^r$ is projective. Over $Q$ this inverse is also a left
inverse, and the embedding of matrices over $R$ into matrices over
$Q$ makes $\alpha$ invertible over $R$. The original surjection's
image then meets $0\oplus C$ trivially, a contradiction. The case
$r=0$ follows from $C\ne0$. The upper bound comes from (9).
Reversal gives the corresponding left-module conclusions.
