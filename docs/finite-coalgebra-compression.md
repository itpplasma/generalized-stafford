# Finite coalgebra frames for scalar compression

Finite coalgebra frames give a common scalar identity for differential,
difference and mixed operators over division coefficients. The needed
coefficient condition is density of finite lists of central mixed jets.
Under this condition, for every regular $d$ and every nonzero, possibly
singular $a$, there are $H$ in the coefficient center and operators $U,V$
such that

$$
                           1=dU+HadV.                         \tag{1}
$$

The finite dual algebra detects an actual group unit in the operator
frame. This replaces any requirement that a generic matrix have full
row rank. In characteristic zero, independent central derivations and
a faithful action on the center imply the required jet density.

## 1. The mixed operator ring and its density hypothesis

Let $D$ be a division ring of any characteristic, $C=Z(D)$ its center,
and $k\subseteq C$ a subfield. Let $\mathfrak g$ be a finite-dimensional
$k$-Lie algebra acting on $D$ by $k$-linear derivations $\delta_X$.
Let an amenable discrete group $G$ act on $D$ by $k$-automorphisms
$\sigma_h$ and on $\mathfrak g$ by $k$-Lie automorphisms, compatibly:

$$
              \sigma_h\delta_X\sigma_h^{-1}=\delta_{h\cdot X}.
$$

Put $A=D\#U_k(\mathfrak g)$, the formal differential operator algebra
with $Xb=bX+\delta_X(b)$ and $XY-YX=[X,Y]$, and put
$R=A\rtimes G$. This crossed product is untwisted, with
$T^hP=\sigma_h(P)T^h$ and $T^hT^j=T^{hj}$. The enveloping algebra
is ordinary, including in positive characteristic; no restricted
enveloping quotient is imposed. The group may be finite or infinite,
and $\mathfrak g$ may be zero or nonabelian.

Choose an ordered $k$-basis $X_1,\ldots,X_r$ of $\mathfrak g$.
The Poincaré–Birkhoff–Witt theorem gives ordered monomials $X^\alpha$
as both a left and a right $D$-basis of $A$: moving coefficients
changes only lower degree. The associated graded ring is the central
polynomial ring $D[\xi_1,\ldots,\xi_r]$, so $A$ is a domain.
The group action preserves this degree filtration. Write
$\mathcal C_N=U_k(\mathfrak g)_{\leq N}$, with its ordered monomial
basis $\mathcal U_N$ and dimension $h_N=\binom{N+r}{r}$.

Let $S$ denote the enveloping antipode, determined by
$S(X)=-X$ and $S(uv)=S(v)S(u)$. Brackets $u[f]$ mean the action of
$u\in U_k(\mathfrak g)$ on $f\in D$.
Derivations preserve $C$, since
$[\delta(c),b]=\delta([c,b])-[c,\delta(b)]=0$ for $c\in C$;
automorphisms preserve $C$ as well.

Assume **mixed jet density**: for every finite nonempty $W\subseteq G$
and every $N\geq0$, the image of

$$
 C\longrightarrow C^{|W|h_N},\qquad
 H\longmapsto
 \bigl(S(u)[\sigma_{w^{-1}}(H)]\bigr)_{w\in W,\ u\in\mathcal U_N}
                                                               \tag{2}
$$

is Zariski dense over $C$. Equivalently, every nonzero polynomial over
$C$ in these coordinates is nonzero at some actual mixed jet.
A change of $k$-basis of $\mathcal C_N$ leaves this condition unchanged.

**Theorem.** Under these hypotheses, (1) holds with $H\in C$ and
$U,V\in R$ for every regular $d\in R$ and nonzero $a\in R$.
Here regular means multiplication on both sides is injective.
The theorem needs no Noetherianity, Ore condition, domain hypothesis
on $R$, or finite dimension of $D$ over its center.

## 2. The finite dual algebra detects individual group units

The enveloping coproduct has $\Delta(X)=X\otimes1+1\otimes X$ and
counit $\epsilon(X)=0$. It makes $\mathcal C_N$ a finite cocommutative
coalgebra: the total degree in every iterated coproduct is at most $N$.
Its convolution dual
$B_N=\operatorname{Hom}_C(C\otimes_k\mathcal C_N,C)$ is a commutative
local $C$-algebra. Indeed $\mathfrak m=\{\eta:\eta(1)=0\}$ has
$\mathfrak m^{N+1}=0$: among $N+1$ tensor factors in an iterated
coproduct one has degree zero and is killed by its functional.
An element outside $\mathfrak m$ is a nonzero scalar multiple of
$\epsilon$ plus a nilpotent, hence invertible.

On the right $D$-space $\mathcal C_ND$ use the coregular action

$$
                  T_\eta(u)=\sum_{(u)}u_{(1)}\eta(u_{(2)}).
$$

The sum notation denotes $\Delta(u)=\sum_{(u)}u_{(1)}\otimes u_{(2)}$.
These matrices have entries in $C$, multiply by convolution, and act
faithfully: applying the counit gives $\epsilon(T_\eta u)=\eta(u)$.
They form a finite unital $C$-algebra of right $D$-linear operators.

After any division extension $D\subseteq F$ keeping $C$ central, the
common kernel of $\mathfrak m$ on $\mathcal C_NF$ is exactly $1F$.
For if $T_\eta v=0$ for every $\eta\in\mathfrak m$, applying
$\epsilon$ and taking the dual functionals to the nonconstant PBW
monomials forces every nonconstant coordinate of $v$ to vanish.
Conversely $\mathfrak m$ kills $1$. Nilpotence then puts $1F$ in every
nonzero invariant right subspace: take the last nonzero power of
$\mathfrak m$ on that subspace and rescale a nonzero vector on the right.

For finite $W$ use the group-first frame

$$
 E_{W,N}=\bigoplus_{w\in W}T^w\mathcal C_ND,\qquad
 B_{W,N}=\prod_{w\in W}B_N.
$$

Block projection followed by the preceding kernel argument shows that
every nonzero $B_{W,N}$-invariant right $F$-subspace contains some
$T^w$. These are actual ring units. The finite coalgebra spanned by
group-like elements $[w]$ has diagonal dual $C^W$; adjoining the
enveloping coalgebra replaces each scalar block by the local jet algebra
$B_N$. The representation used here is coregular. No identification
with a regular or Gorenstein representation is needed.

For actual $H\in C$ its left action on this frame is exactly

$$
 H T^w u=\sum_{(u)}T^w u_{(1)}
                     S(u_{(2)})[\sigma_{w^{-1}}(H)].          \tag{3}
$$

First move $H$ across $T^w$, then apply
$fu=\sum u_{(1)}S(u_{(2)})[f]$. The latter follows by induction from
$fX=Xf-\delta_X(f)$: the induction for $uv$ reverses the coefficient
operators to $S(v_{(2)})S(u_{(2)})=S(u_{(2)}v_{(2)})$.
Thus noncommuting Lie generators retain the antipode's order.
In the PBW-dual operator basis of $B_{W,N}$, the coordinates of (3)
are precisely (2), and all lie in $C$.

## 3. Group packing and polynomial degree growth provide the ranks

Fix regular $d$ and nonzero $a$. Put $e=ad\ne0$, using right regularity
of $d$. Write $D_0=\operatorname{supp}_G d$, $E_0=\operatorname{supp}_G e$,
$c=|E_0^{-1}E_0|\geq1$, and choose a degree bound $L$ for their
differential coefficients. Amenability and polynomial PBW growth give
a finite nonempty $F_0\subseteq G$ and an integer $M\geq0$ with

$$
 W=(D_0\cup E_0)F_0,\qquad
 \frac{|W|}{|F_0|}<1+\frac1{3c},\qquad
 \frac{h_{M+L}}{h_M}<1+\frac1{3c}.
$$

For finite $G$ take $F_0=G$; for $r=0$ the second ratio is one.
Both $d$ and $e$ map the source $E_{F_0,M}$ into $E_{W,M+L}$,
because group automorphisms preserve degree. Put $q=|F_0|h_M$ and
$n=|W|h_{M+L}$. The $d$-image $P$ has dimension $q$ over $D$,
by left regularity.

The $e$-image of each single group block $T^h\mathcal C_MD$ has
dimension $h_M$. Indeed if $e=\sum_gP_gT^g$ and $0\ne v\in\mathcal C_MD$,
its coefficient at $gh$ in $eT^hv$ is $P_g\sigma_{gh}(v)$, nonzero
whenever $P_g\ne0$, since $A$ is a domain. Greedily choose group
indices with pairwise disjoint supports $E_0h$. Selecting $h$ removes
at most $c$ possibilities, namely $h'\in E_0^{-1}E_0h$, so at least
$|F_0|/c$ blocks remain. Their images have disjoint group supports.
Consequently the whole $e$-image $Q$ satisfies

$$
 \dim_D P+\dim_D Q\geq(1+1/c)q>n,
$$

where the strict bound follows from $(1+1/(3c))^2<1+1/c$.
This uses no regularity of $e$ in $R$ and allows singular $a$.

## 4. Generic mixing and evaluation of one polynomial certificate

Take the blockwise PBW-dual basis $b_1,\ldots,b_n$ of $B_{W,M+L}$,
acting on the target frame, and independent central variables $z_i$.
Over $F=D(z_1,\ldots,z_n)$ let $M(z)=\sum_i b_i z_i$.
The [finite-operator mixing lemma](generic-mixing-compression.md#1-the-finite-operator-mixing-mechanism)
places a nonzero invariant right $F$-subspace in $P_F+M(z)Q_F$.
Section 2 puts a unit $T^w$ in it. This uses a finite central operator
algebra, rather than an algebra formed by arbitrary noncentral
$F$-linear combinations of operators.

Let $A_d,A_e$ be the right $D$-column matrices of the two source maps.
There are columns $\beta,\delta$ over $F$ with
$A_d\beta+M(z)A_e\delta=\mathbf e_{w,1}$, the target coordinate of $T^w$.
Choose a common nonzero **right** denominator $Q_0\in D[z]$ for all
their entries, and write $\beta=\mathbf pQ_0^{-1}$,
$\delta=\mathbf rQ_0^{-1}$ with polynomial columns $\mathbf p,\mathbf r$.
The [central polynomial Ore construction](division-shift-compression.md#1-central-rational-extensions)
justifies this choice. Multiplication on the right gives

$$
                  A_d\mathbf p+M(z)A_e\mathbf r=\mathbf e_{w,1}Q_0. \tag{4}
$$

in $D[z]^n$. A $C$-linear functional on the finite $C$-span of the
coefficients of $Q_0$, nonzero on one of them, gives a nonzero scalar
polynomial $f\in C[z]$. Density (2) supplies an actual mixed jet
$\xi$ of some $H\in C$ with $f(\xi)\ne0$, hence $Q_0(\xi)\ne0$.
Its coordinates are central, so polynomial evaluation $D[z]\to D$
is a homomorphism. Evaluate (4) **before** taking an inverse.
If $s_i$ denotes the source frame, the actual action (3) then yields
(1) with

$$
 U=\Bigl(\sum_i s_i p_i(\xi)\Bigr)Q_0(\xi)^{-1}T^{w^{-1}},\qquad
 V=\Bigl(\sum_i s_i r_i(\xi)\Bigr)Q_0(\xi)^{-1}T^{w^{-1}}.
$$

Both final factors stay on the right, in the indicated order.
No rational specialization map or infinitely many translated denominator
conditions are needed. The argument detects one unit coordinate and
never asserts full target rank.

## 5. A characteristic-zero producer of central mixed jet density

Suppose now that $\operatorname{char}k=0$, that the restrictions of
$\delta_{X_1},\ldots,\delta_{X_r}$ to $C$ are $C$-linearly independent,
and that the $G$-action on $C$ is faithful. These hypotheses imply (2),
including when $D$ is noncommutative and $\mathfrak g$ is nonabelian.
The argument takes place entirely in the coefficient field $C$.

Set $A_C=C\#U_k(\mathfrak g)$ and $R_C=A_C\rtimes G$. The centralizer
of $C$ in $A_C$ is $C$. For an element of positive degree $m$ with
principal symbol $p$, the degree-$(m-1)$ symbol of its commutator
with $f\in C$ is

$$
                    \sum_i\delta_{X_i}(f)\frac{\partial p}{\partial\xi_i}.
$$

This follows from the commutator product rule; coefficient commutations
and Lie brackets contribute only lower degree. If it vanishes for all
$f$, compare symbol coefficients and use independence of the derivations.
All partial derivatives of $p$ vanish. Characteristic zero makes $p$
constant, contradicting its positive homogeneous degree.

In a nonzero ideal of $R_C$, choose $P=\sum_hP_hT^h$ minimizing
lexicographically its maximum coefficient degree and then the number
of coefficients of that degree. Choose a top-degree index $h_0$.
For every $f\in C$, the twisted commutator
$Pf-\sigma_{h_0}(f)P$ loses that top component and cannot increase
any other degree, so minimality makes it zero. For each nonzero $P_h$,
the principal symbol of its own coefficient equation gives
$p_h(\sigma_h(f)-\sigma_{h_0}(f))=0$. Faithfulness forces $h=h_0$,
including for lower-degree components. The remaining coefficient
centralizes $C$, hence lies in $C^*$. Thus $P$ is a unit and $R_C$
is simple. The case $r=0$ uses the same argument with degree zero.

Its natural action on $C$ is nonzero and therefore faithful, since its
kernel is an ideal. Hence the finite operators
$S(u)\sigma_{w^{-1}}:C\to C$ are $C$-linearly independent: a relation
would be a nonzero formal PBW/group element acting trivially.
Here $S$ is an invertible map of $\mathcal C_N$, so its images are
again a basis. The evaluation vectors consequently span $C^{|W|h_N}$.
Choose $h_1,\ldots,h_n\in C$ giving an invertible evaluation matrix $J$.
For $\lambda\in\mathbb Q^n$, the actual mixed jet of
$H=\sum_j\lambda_jh_j$ is $J\lambda$: rationals are fixed by the
group and killed by every derivation. The grid $\mathbb Q^n$ is
Zariski dense over $C$ by the finite-root bound and induction on the
number of variables. Invertible linear substitution preserves density,
so (2) follows. This proves density for the division-coefficient theorem;
the simplicity argument above concerns only the auxiliary field ring $R_C$.

## 6. Specializations and exact consumers

For $\mathfrak g=0$, each $B_N=C$, its product action is diagonal,
and (2) is exactly [central orbit density](generic-mixing-compression.md#2-central-orbit-density-in-amenable-crossed-products).
For $G=\{1\}$, $D=C=k(x_1,\ldots,x_s)$ and commuting coordinate
derivations in characteristic zero, their independence gives (1) with
$H\in C$. The [rational differential proof](generic-mixing-compression.md#4-rational-differential-operators-and-polynomial-jets)
further gives polynomial $H$; that refinement is not required here.

For any multiplicative right Ore set $S_0$ of regular elements with
$1\in S_0$, $0\notin S_0$, put $T=RS_0^{-1}$.
The [scalar compression theorem](scalar-compression.md#1-compression-modulo-a-family-of-ideals)
applies to (1) with ideal family $\{R\}$ and source class $R\setminus\{0\}$.
Every finitely generated right $S_0$-torsion module $M$, every $x\in M$
and every nonzero tail $a\in R$ admit $h\in M$ with $M=(x+ha)R$.
Torsion means each element is killed on the right by some member of $S_0$.
For every finitely generated right module $N$,

$$
             \mu_T(N\otimes_RT)\leq\mu_R(N)\leq\mu_T(N\otimes_RT)+1,
$$

where $\mu$ is the minimum generator number. The localization $T$ need
not be a division ring. No Ore property or simplicity is asserted
for the full mixed ring under abstract jet density. The stated
hypotheses do not give an identity in an unlocalized Weyl algebra,
controlled lifts of a prescribed localized generating list, or an
unrestricted generator bound for arbitrary Noetherian rings.
