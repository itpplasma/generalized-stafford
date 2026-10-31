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
identity. Fix any right $D$-linear operator $M_0$ on $E$.
For independent central parameters put

$$
 F=D(z_1,\ldots,z_r),\qquad H=M_0+\sum_i q_i z_i.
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

First $H$ is invertible. Express $I=\sum_i q_i c_i$ with $c_i\in C$.
The vector $(c_i)$ is nonzero; complete it to the first column of an
invertible matrix over $C$ and use that matrix to change variables
from $z$ to $y$. Then $H=y_1I+K(y_2,\ldots,y_r)$, with $M_0$ included
in $K$. Clear a common **right** polynomial denominator from any
nonzero kernel column to obtain $0\ne p\in D[y]^n$ with $Hp=0$.
If $p_d$ is its highest nonzero coefficient in $y_1$, the coefficient
of $y_1^{d+1}$ in $Hp$ is exactly $p_d$, a contradiction. Thus $H$
is injective, hence invertible over $F$. The needed central rational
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
They preserve the two fixed scalar-extended subspaces and fix $M_0$.
Differentiating in the original $z$-coordinates gives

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

For a field $D=K$ and $M_0=0$, a basis of a unital algebra
$B\subseteq\operatorname{End}_K(E)$ gives the field-module theorem:
$U_F+HV_F$ contains a nonzero $B_F$-submodule, where $B_F=F\otimes_KB$. Here
$\dim_K B$ need not equal $n$. The regular representation of a
finite-dimensional algebra gives a nonzero left ideal, and for a
commutative algebra an ideal.

The field case with $M_0=0$ is a corollary of the classical maximal-rank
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

For arbitrary $D$, take $M_0=0$ and the $q_i$ to be the coordinate projections.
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

## 3. Orbit density, Frobenius and algebraic coefficients

Orbit density has an exact automorphism criterion. If $C$ is finite,
it fails even for one coordinate, since $X^{|C|}-X$ vanishes on $C$.
For infinite $C$, condition (4) is equivalent to faithfulness of the
action on $C$ when $C$ has characteristic zero or is imperfect. If $C$ is
perfect of characteristic $p>0$, it is equivalent to injectivity of

$$
                G\longrightarrow\operatorname{Aut}(C)/\langle\mathrm{Fr}\rangle,
                \qquad \mathrm{Fr}(x)=x^p.
$$

Frobenius is central in the automorphism group. Thus in the perfect
case **every** nonidentity group element must act by an automorphism
that is not an integer Frobenius power, including power zero.

For additive maps $\lambda_1,\ldots,\lambda_n$ from an additive group
into $C$, write $\Lambda(x)=(\lambda_i(x))$. If their evaluations are
polynomially dependent, choose a nonzero relation $P$ of least total
degree $d$. Then $P(0)=0$ and $d\geq1$. For each $y$, the polynomial

$$
       Q_y(X)=P(X+\Lambda(y))-P(X)-P(\Lambda(y))
$$

vanishes on the image of $\Lambda$ and has degree less than $d$, so
minimality makes it zero. In $Q(X,Y)=P(X+Y)-P(X)-P(Y)$, each coefficient
of a nonconstant $X$-monomial therefore vanishes on that image as a
polynomial in $Y$, and has degree less than $d$. Minimality again
makes it zero; the constant $X$-coefficient is zero because $P(0)=0$.
Hence $P$ is formally additive. Separating coordinate vectors gives
$P=\sum_i P_i(X_i)$. In one variable, different monomial degrees
cannot cancel in the additivity identity. A surviving exponent is
one in characteristic zero, by its first mixed binomial coefficient.
In characteristic $p$, write it as $p^v s$ with $p\nmid s$; the
same coefficient after extracting the $p^v$-power forces $s=1$.
Thus the relation has the form

$$
       \sum_i a_i\lambda_i=0\quad\text{in characteristic zero},
       \qquad
       \sum_{i,r\geq0}a_{i,r}\lambda_i^{p^r}=0
                        \quad\text{in characteristic }p.
$$

In the applicable case the sum is finite and nonzero.
Distinct multiplicative characters of a group into $C^*$ are linearly
independent over $C$: from a shortest relation, subtract its value at
$x$ times one character's value at $y$ from its value at $yx$,
choosing $y$ that distinguishes two supported characters. This gives
a shorter nonzero relation; a one-term relation is impossible.
This is Artin's character-independence argument.

Apply it on $C^*$ to the field automorphisms $\phi_i$. In characteristic
zero, distinct $\phi_i$ cannot satisfy a polynomial relation, by the
additive reduction. In characteristic $p$, dependence forces two of
the homomorphisms $\mathrm{Fr}^r\phi_i$ to coincide. They cannot have
the same $i$ and different $r$: cancellation and surjectivity of $\phi_i$
would give $x^{p^m}=x$ on the whole infinite field for some $m>0$.
For different $i,j$, cancelling the smaller Frobenius power shows that
one automorphism is a nonnegative Frobenius iterate of the other.
Conversely such an equality gives a polynomial relation between their
coordinates. On an imperfect field positive Frobenius powers are not
surjective, so only repeated automorphisms obstruct density. On a
perfect field the obstruction is exactly coincidence modulo integer
Frobenius powers. Applying this finite-family statement to
$\phi_w=\sigma_{w^{-1}}|_C$ proves the action criterion above.

The reduction is [Lang, Algebra, VI §12, Theorem 12.1 (Artin),
pp.309–310](https://web.math.utk.edu/~finotti/files/m551/Lang-Algebra-V-VI.pdf);
the additive-polynomial forms follow in the discussion on p.310.
The proof of Theorem 12.2 on p.311 contains the character/Frobenius
comparison. That theorem's statement concerns a finite automorphism
group; the criterion for arbitrary actions here follows from the
explicit cancellation argument above.

The regular shift realizes (4) by a single fresh variable. Let $G$ be infinite and
$D=D_0(x_g:g\in G)$ for any division ring $D_0$, with central variables
and the left shift fixing $D_0$. Then $C=Z(D_0)(x_g:g\in G)$;
see the [exact center proof](division-shift-compression.md#4-simplicity-and-the-exact-center).
The coefficients of $0\ne f\in C[z_w:w\in W]$ lie in
$C_0=Z(D_0)(x_s:s\in S)$ for finite $S$. Choose $v\notin WS$.
For $H=x_v$, the entries $x_{w^{-1}v}$ are distinct variables outside
$S$, hence algebraically independent over $C_0$, so $f$ cannot vanish.
This works even when $C^G=Z(D_0)$ is finite; independence is over
$C_0$, not over all of $C$.

There are also examples with entirely algebraic coefficients. Fix any
prime $p$ and put $C=\overline{\mathbb F_p}$. For $d\geq1$, choose
residues $a_d,b_d$ modulo $d$ by the Chinese remainder theorem:

$$
 \begin{array}{lll}
 a_d\equiv2&\text{modulo the }3\text{-primary part of }d,
 &a_d\equiv1\text{ modulo its coprime part},\\
 b_d\equiv2&\text{modulo the }5\text{-primary part of }d,
 &b_d\equiv1\text{ modulo its coprime part}.
 \end{array}
$$

These residues restrict compatibly whenever $d$ divides $e$. On
$\mathbb F_{p^d}$ define $\sigma=\mathrm{Fr}^{a_d}$ and
$\tau=\mathrm{Fr}^{b_d}$. They give commuting automorphisms of $C$,
with inverses given by exponents $-a_d,-b_d$. Each exponent is coprime
to $d$, so $C^\sigma=C^\tau=\mathbb F_p$. Here we use the finite-field
Galois and subfield facts in
[Milne, Propositions 4.20 and 4.23, pp.66–67](https://www.jmilne.org/math/Books/FT0.pdf).
If $\sigma^n\tau^m=\mathrm{Fr}^k$ for integers $n,m,k$, restriction
to extension degrees $2^s,3^s,5^s$ for every $s\geq1$ gives

$$
                 n+m=k,\qquad 2n+m=k,\qquad n+2m=k
$$

as integer equalities, since the respective congruences hold modulo
arbitrarily large prime powers. Hence $n=m=k=0$. The primes index
extension degrees, so this argument also permits $p=2,3,5$.
The resulting $\mathbb Z^2$ action is injective modulo Frobenius.

Its crossed product
$R=C[t^{\pm1},u^{\pm1};\sigma,\tau]$, with $tu=ut$, is a bilateral
Noetherian domain by two automorphic skew-Laurent steps. The criterion
and Section 2 give simplicity, center $\mathbb F_p$, and (1) for every
nonzero $d,a$, with $H\in C$. No transcendental coefficient variables
have been introduced. Its full nonzero Ore set gives the exact torsion
and generator consumers of Section 5.

Its right Gabriel–Rentschler Krull dimension is exactly two. The upper
bound follows by applying the skew-Laurent bound twice, starting at
the dimension-zero field; see
[Goodearl–Lenagan, Part A, p.112](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf).
For the lower bound put $B=C[u^{\pm1};\tau]$ and extend $\sigma$ by
fixing $u$. As right $R$-modules, $R/(t-1)R\cong B$, with its usual
right $B$-action and $b\cdot t=\sigma^{-1}(b)$. Indeed the map
$\sum_i t^i b_i\mapsto\sum_i b_i$ is an onto module map with kernel
$(t-1)R$, by Laurent telescoping. The right ideals $(u-1)^rB$ are
stable under $\sigma^{\pm1}$ and strictly descend: cancellation of
an equality would give a right inverse for $u-1$, impossible because
nonzero Laurent widths add. Thus this quotient is not Artinian.
Domain cancellation identifies every successive factor of
$R\supset(t-1)R\supset(t-1)^2R\supset\cdots$ with that quotient.
Right Krull dimension at most one would require all but finitely many
factors in every descending chain to be Artinian, a contradiction.

For comparison, ordinary Frobenius powers on $\overline{\mathbb F_q}$
give a faithful $\mathbb Z$ action but fail (4): with $\sigma(c)=c^q$
and $W=\{0,1\}$, every inverse-action orbit pair satisfies
$z_1^q-z_0=0$. Failure of orbit density alone gives no conclusion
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
