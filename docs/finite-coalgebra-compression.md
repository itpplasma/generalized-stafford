# Finite coalgebra frames for scalar compression

Finite coalgebra frames give a common scalar identity for differential,
difference and mixed operators over division coefficients. The needed
coefficient condition is density of finite lists of central mixed jets.
Under this condition the ring is simple, and for every regular $d$,
nonzero, possibly singular $a$, and arbitrary offset $B_0$, there are
$H$ in the coefficient center and operators $U,V$ such that

$$
                           1=dU+(B_0+Ha)dV.                   \tag{1}
$$

The finite dual algebra detects an actual group unit in the operator
frame. This replaces any requirement that a generic matrix have full
row rank. One $H$ solves any finite family of these affine problems.
In characteristic zero, independent central derivations and a faithful
action on the center are exactly the required jet-density criterion.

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

**Theorem.** Under these hypotheses $R$ is simple, and (1) holds with
$H\in C$ and $U,V\in R$ for every regular $d\in R$, nonzero $a\in R$,
and $B_0\in R$. One $H$ can serve any finite list of input triples,
with separate witnesses $U,V$.
Here regular means multiplication on both sides is injective.
The theorem needs no Noetherianity, Ore condition, domain hypothesis
on $R$, or finite dimension of $D$ over its center. Simplicity alone
does not require amenability. Elements of $C$ need not be central in $R$.

**Simplicity lemma.** If the centralizer of $C$ in $A$ is $D$ and the
$G$-action on $C$ is faithful, then $R$ is simple. In a nonzero ideal
choose $P=\sum_hP_hT^h$ minimizing lexicographically its maximum PBW
coefficient degree and then the number of coefficients of that degree.
Choose a top index $h_0$. Commutators with $C$ lower positive PBW degree.
For $c\in C$, the twisted commutator $Pc-\sigma_{h_0}(c)P$ lowers
that component's degree and cannot increase any other degree, so
minimality makes it zero. This includes degree
zero, where the chosen commutator component vanishes. The principal
symbol of each nonzero coefficient's own equation gives
$p_h(\sigma_h(c)-\sigma_{h_0}(c))=0$. Its scalar difference is central
and hence either zero or a unit. Faithfulness forces $h=h_0$, even
for lower-degree components. The remaining coefficient centralizes
$\sigma_{h_0}(C)=C$, so lies in $D^*$; thus $P$ is a unit.

Jet density supplies these hypotheses in every characteristic. At
$W=\{1\}$ it makes the maps $S(u):C\to C$ linearly independent over $C$.
The antipode is invertible on $\mathcal C_N$, so the PBW maps $u$
are independent as well. Independence also holds with
left $D$-coefficients: a nonzero such relation, followed by a $C$-linear
functional on its finite coefficient span, would give a nonzero
$C$-coefficient relation. Centrality of the values justifies this step.
If $P\in A$ centralizes $C$, let $b=P[1]\in D$ in the natural action
on $D$. Then $P[c]=cb=bc$, so $P-b$ acts as zero on $C$.
The just-proved independence of its formal left PBW expansion gives
$P=b\in D$. Finally, at $N=0$ any nonidentity group element fixing
$C$ would give two equal jet coordinates, contradicting density.
The simplicity lemma applies, without using amenability or compression.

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

Fix regular $d$, nonzero $a$, and offset $B_0$. Put $e=ad\ne0$, using
right regularity of $d$, and $f=B_0d$. Write
$D_0=\operatorname{supp}_G d$, $E_0=\operatorname{supp}_G e$,
$K_0=\operatorname{supp}_G f$, and $c=|E_0^{-1}E_0|\geq1$.
The set $K_0$ may be empty. Choose a common degree bound $L$ for the
nonzero differential coefficients of $d,e,f$. Amenability and polynomial
PBW growth give finite nonempty $F_0\subseteq G$ and $M\geq0$ with

$$
 W=(D_0\cup E_0\cup K_0)F_0,\qquad
 \frac{|W|}{|F_0|}<1+\frac1{3c},\qquad
 \frac{h_{M+L}}{h_M}<1+\frac1{3c}.
$$

For finite $G$ take $F_0=G$; for $r=0$ the second ratio is one.
The full source $\mathcal S_0=E_{F_0,M}$ has dimension $q=|F_0|h_M$.
All three operators carry it into the target $X=E_{W,M+L}$ of dimension
$n=|W|h_{M+L}$, since group automorphisms preserve degree.
The $d$-image $P$ has dimension $q$ by left regularity.

The $e$-image of each single group block $T^h\mathcal C_MD$ has
dimension $h_M$. Indeed if $e=\sum_gP_gT^g$ and $0\ne v\in\mathcal C_MD$,
its coefficient at $gh$ in $eT^hv$ is $P_g\sigma_{gh}(v)$, nonzero
whenever $P_g\ne0$, since $A$ is a domain. Greedily select
$F_1\subseteq F_0$ with pairwise disjoint supports $E_0h$.
Selecting $h$ removes at most $c$ possibilities, namely
$h'\in E_0^{-1}E_0h$, so $|F_1|\geq|F_0|/c$.
On the packed source $\mathcal S_1=E_{F_1,M}$ these images are independent.
Thus $e:\mathcal S_1\to Q=e\mathcal S_1$ is an isomorphism and

$$
 \dim_D P+\dim_D Q\geq(1+1/c)q>n,
$$

using $(1+1/(3c))^2<1+1/c$. No injectivity of $e$ on the full source
or on $R$ is asserted. Its restricted injectivity makes
$M_0(ex)=fx$, $x\in\mathcal S_1$, a well-defined right $D$-linear map
from $Q$ to $X$. Extend it to $X$ using a vector-space complement.
Enlarging the target for $f$ changes neither the packing constant nor
this argument. This is the step that allows singular tails and offsets.

## 4. Affine mixing, finite compatibility and polynomial evaluation

Take the blockwise PBW-dual basis $b_1,\ldots,b_n$ of $B_{W,M+L}$,
acting on $X$, and independent central variables $z_i$.
Over $F=D(z_1,\ldots,z_n)$ let $M(z)=\sum_i b_i z_i$.
The [affine finite-operator mixing lemma](generic-mixing-compression.md#1-the-finite-operator-mixing-mechanism)
places a nonzero invariant right $F$-subspace in
$P_F+(M_0+M(z))Q_F$. Section 2 puts a unit $T^w$ in it.
This uses the finite central operator algebra, without assuming an
algebra of arbitrary noncentral $F$-linear combinations of operators.

Let $A_d$ be the matrix of $d$ on $\mathcal S_0$ and $A_e,A_f$ the
matrices of $e,f$ on the same packed source $\mathcal S_1$.
Since $M_0A_e=A_f$, the unit coordinate gives columns $\beta,\delta$ with
$A_d\beta+(A_f+M(z)A_e)\delta=\mathbf e_{w,1}$.
Choose a common nonzero **right** denominator $Q_0\in D[z]$ and write
$\beta=\mathbf pQ_0^{-1}$, $\delta=\mathbf rQ_0^{-1}$ with polynomial
columns. The [central polynomial Ore construction](division-shift-compression.md#1-central-rational-extensions)
gives this choice. Multiplication on the right yields

$$
 A_d\mathbf p+(A_f+M(z)A_e)\mathbf r=\mathbf e_{w,1}Q_0.       \tag{4}
$$

A $C$-linear functional on the finite $C$-span of the coefficients of
$Q_0$, nonzero on one of them, gives a nonzero scalar polynomial
$\varphi\in C[z]$. Every actual jet $\xi$ of $H\in C$ with
$\varphi(\xi)\ne0$ has $Q_0(\xi)\ne0$. Such $H$ exists by (2).
Centrality makes polynomial evaluation $D[z]\to D$ a homomorphism.
Evaluate (4) **before** taking an inverse. If $(s_i),(t_j)$ denote the
full and packed source frames, respectively, then

$$
 U=\Bigl(\sum_i s_i p_i(\xi)\Bigr)Q_0(\xi)^{-1}T^{w^{-1}},\qquad
 V=\Bigl(\sum_j t_j r_j(\xi)\Bigr)Q_0(\xi)^{-1}T^{w^{-1}}
$$

give (1), by (3) and $f=B_0d$, $e=ad$. Both final factors remain
on the right in the indicated order. This fixed polynomial certificate
works for every $H$ with $\varphi(\xi)\ne0$. No rational specialization
map, infinite denominator family, or full target rank is needed.

For a nonempty finite list of triples $(d_i,a_i,B_i)$, each construction gives
a nonzero $\varphi_i$ on a finite jet frame $(W_i,N_i)$. Use
$W=\bigcup_i W_i$ and $N=\max_i N_i$, with the same ordered Lie basis.
Each old jet tuple is a coordinate projection of the enlarged one.
The product of the $\varphi_i$ remains a nonzero polynomial over $C$.
Density supplies one $H$ at which the product is nonzero, giving

$$
                  1=d_iU_i+(B_i+Ha_i)d_iV_i\quad\text{for every }i.
$$

This finite compatibility needs no infinite common constant field.
All problems belong to the same ring, with separate witnesses $U_i,V_i$.
An empty list admits any $H$.

### Preserving finite-length epimorphism tests

Suppose an infinite subfield $\kappa\subseteq C$ is fixed by $G$ and
killed by every Lie derivation, so is central in $R$.
In each of finitely many $\kappa$-linear abelian categories choose a
source object $A_j$, a finite-length target $V_j$, and a unital
$\kappa$-algebra homomorphism $\rho_j:R\to\operatorname{End}(A_j)$.
For a map $x$ out of $A_j$ set $xr=x\circ\rho_j(r)$.
Fix maps $z_j,e_j:A_j\to V_j$ and elements $b_j\in R$.
If $B_0$ already makes every $z_j+e_j(B_0b_j)$ an epimorphism,
then $H$ in (1) can be chosen so that $B_0+Ha$ preserves every test.
This includes tests in $\kappa$-linear exact quotient categories:
take $A_j$ to be the image of the right module $R$ and induce its
action by left multiplication.

Choose $H_*$ with its polynomial certificate nonzero. On the line
$H=tH_*$, $t\in\kappa$, the jet is $t\xi_*$, and
$\varphi(t\xi_*)$ is nonzero at $t=1$, so only finitely many $t$ fail
that certificate. Each test becomes the ordinary pencil

$$
             [z_j+e_j(B_0b_j)]+t\,e_j(H_*ab_j).
$$

Such a pencil, epic at zero, is epic outside finitely many $t$.
For each simple composition type $Q$ of $V_j$, let
$E_Q=\operatorname{End}(Q)$, a division ring.
The left $E_Q$-space $\operatorname{Hom}(V_j,Q)$ is finite-dimensional,
by induction on a composition series. Precomposition with the zero-value
map is injective into $\operatorname{Hom}(A_j,Q)$. A left inverse of
this injection retracts the pencil to $I+tT$ on the finite-dimensional
space. It is invertible except at finitely many $t$: distinct central
eigenvalues have independent eigenvectors. No finite dimension of
$\operatorname{Hom}(A_j,Q)$ is required. A nonzero cokernel, being a
quotient of $V_j$, has a simple quotient of one of these finitely many
types. Thus injectivity of all the precomposition maps implies epimorphy.
Avoid their finite exceptional sets and the certificate roots in
$\kappa$ to obtain the claimed $H$.

The same scaling argument preserves finite tests already passed by each
$B_i$ in a finite family, using its common product certificate.
It gives a cofinite good set on this chosen constant-field line;
it asserts neither openness in all of $R$ nor gluing across prime factors.

## 5. A characteristic-zero producer of central mixed jet density

In characteristic zero, (2) holds if and only if the restrictions of
$\delta_{X_1},\ldots,\delta_{X_r}$ to $C$ are $C$-linearly independent
and the $G$-action on $C$ is faithful. Amenability is unnecessary for
this equivalence. At $W=\{1\}$, $N=1$, a dependence among the restricted
derivations gives a nonzero linear polynomial in their jet coordinates.
At $N=0$, an action-kernel element gives two equal coordinates.
Density excludes both obstructions. Sufficiency takes place entirely in the field
$C$, including when $D$ is noncommutative and $\mathfrak g$ nonabelian.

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

The simplicity lemma of Section 1 now applies to $R_C$, using this
centralizer and the assumed faithful center action, without invoking jet
density. Thus $R_C$ is simple.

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
so (2) follows.

## 6. Specializations and exact consumers

For $\mathfrak g=0$, each $B_N=C$, its product action is diagonal,
and (2) is exactly [central orbit density](generic-mixing-compression.md#2-central-orbit-density-in-amenable-crossed-products).
For $G=\{1\}$, $D=C=k(x_1,\ldots,x_s)$ and commuting coordinate
derivations in characteristic zero, their independence gives (1) with
$H\in C$. For zero offset, the
[rational differential proof](generic-mixing-compression.md#4-rational-differential-operators-and-polynomial-jets)
further gives polynomial $H$; that refinement is not required here.

For any multiplicative right Ore set $S_0$ of regular elements with
$1\in S_0$, $0\notin S_0$, put $T=RS_0^{-1}$.
The [scalar compression theorem](scalar-compression.md#1-compression-modulo-a-family-of-ideals)
applies to (1) at $B_0=0$, with ideal family $\{R\}$ and source class $R\setminus\{0\}$.
Every finitely generated right $S_0$-torsion module $M$, every $x\in M$
and every nonzero tail $a\in R$ admit $h\in M$ with $M=(x+ha)R$.
Torsion means each element is killed on the right by some member of $S_0$.
For every finitely generated right module $N$,

$$
             \mu_T(N\otimes_RT)\leq\mu_R(N)\leq\mu_T(N\otimes_RT)+1,
$$

where $\mu$ is the minimum generator number. The localization $T$ need
not be a division ring. No full regular Ore property is asserted
for arbitrary amenable $G$. The stated hypotheses do not give an
identity in an unlocalized Weyl algebra,
controlled lifts of a prescribed localized generating list, or an
unrestricted generator bound for arbitrary Noetherian rings.
