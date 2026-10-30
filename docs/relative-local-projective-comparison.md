# Relative affine comparison through matrix-local Ore localization

One projective comparison theorem covers both classical Goldie quotients
and Ore localizations to local rings. The bound separates the capacity
of the retained endomorphism from that available to its affine
corrections. After generating the residue module, one additional column
absorbs the localization torsion. The image being compressed may be
nonprojective and nonsplit, and the affine map need not be injective.

All modules are right modules, rings are unital, and products of maps
mean composition. An element is *regular* if multiplication by it is
injective on both sides.

## 1. The theorem and its torsion hypothesis

Let $S$ be a left and right Ore denominator set of regular elements of
a ring $R$, with $1\in S$ and $0\notin S$. Suppose its localization has
a fixed matrix presentation

$$
 T=R[S^{-1}]=S^{-1}R\cong M_s(L),
 \qquad s\geq1,
$$

where $L$ is a nonzero local ring. Put

$$
 J=\operatorname{Jac}(T)=M_s(\operatorname{Jac}(L)),\qquad
 D=L/\operatorname{Jac}(L),\qquad A=T/J\cong M_s(D),
 \qquad f=E_{11}\in T.
$$

Here $D$ is a division ring, $\operatorname{Jac}$ denotes the Jacobson
radical, and $f$ is the first matrix idempotent in this presentation.
It need not belong to $R$. For an $R$-module $X$, write

$$
 X_T=X\otimes_R T,\qquad X_A=X\otimes_R A=X_T/X_TJ.
$$

The map $R\to T$ is injective. Ore localization is exact, whereas
$-\otimes_R A$ need only be right exact. Define the set of integral
right tails

$$
 \mathcal E_f=
 \{e\in R:e=cfu\text{ in }T\text{ for some }c,u\in S\}.
$$

Assume the following prescribed-offset torsion property:

$$
 \begin{gathered}
 \text{for every finitely generated }C\text{ with }C_T=0,
 \text{ every }b\in C\text{ and every }e\in\mathcal E_f,\\
 C=(b+ye)R\text{ for some }y\in C.                    \tag{RTC$_f$}
 \end{gathered}
$$

Each $e\in\mathcal E_f$ has nonzero image in $A$, since $c$ and $u$
are units of $T$. The stronger property allowing every $e\in R$ with
nonzero image in $A$ suffices, but is not required by the theorem.

**Theorem.** Let $P$ be a nonzero finitely generated projective right
$R$-module, and let $d,a\in\operatorname{End}_R(P)$. Write
$\bar d,\bar a$ for their induced endomorphisms of $P_A$, and put

$$
 n=\operatorname{length}_A(P_A),\qquad
 r=\operatorname{length}_A(\operatorname{im}\bar d),\qquad
 t=\operatorname{length}_A(\operatorname{im}(\bar a\bar d)).
$$

These are composition lengths over the simple Artinian ring $A$.
Assume $t>0$, so $1\leq t\leq r\leq n$, and set

$$
 \ell=\left\lceil\frac{n-r+1}{t}\right\rceil.
$$

For every prescribed $B_1,\ldots,B_\ell\in\operatorname{End}_R(P)$,
there exist $H_1,\ldots,H_\ell,U_0,\ldots,U_\ell$ in the same
endomorphism ring with

$$
 \operatorname{id}_P
   =dU_0+\sum_{i=1}^{\ell}(B_i+H_i a)dU_i.              \tag{1}
$$

Neither $a$ nor $d$ is assumed injective. The image $dP$ need not be
projective or split. The abstract theorem assumes neither
Noetherianity, simplicity, semiprimality nor a central field once the
localization and $\mathrm{(RTC}_f\mathrm{)}$ are available.

If $a$ preserves the residue length of the image of $d$, so $t=r$,
then (1) has

$$
 \ell+1=\lfloor n/r\rfloor+1                           \tag{2}
$$

terms. Invertibility of $\bar a$ is sufficient for $t=r$, but is not
necessary. The ranks are measured in $P_A$; they need not be lengths
over a classical quotient of $R$. Section 8 explains the distinction
at integer rank ratios.

## 2. The residue image is a prime Goldie order

Put $K=\ker(R\to A)$ and $O=R/K$, viewed as a subring of $A$.
The image $S_O$ of $S$ consists of units of $A$, hence regular elements
of $O$. Reducing left and right fractions from $T$ gives

$$
 A=O[S_O^{-1}]=S_O^{-1}O.
$$

The Ore relations descend because these denominators remain regular.
Every regular element $b\in O$ is invertible in $A$. Indeed, if $b$
were singular in the simple Artinian ring $A$, some $0\ne v\in A$
would satisfy $bv=0$. Write $v=xu^{-1}$ with $x\in O$ and
$u\in S_O$. Then $x\ne0$ and $bx=0$, contradicting regularity.

Thus $A$ is also the classical quotient at all regular elements of
$O$. To check the right Ore condition for this larger set, for regular
$c\in O$ and $b\in O$ express $c^{-1}b=xu^{-1}$ in $A$ with
$u\in S_O$. This gives $bu=cx$. Left fractions give the left Ore
condition. Conversely, all the displayed $S_O$-fractions are fractions
at regular elements, so the resulting quotient is exactly $A$.

The classical-quotient converse of Goldie's theorem now makes $O$
prime Goldie, with quotient $A$; see
[Goodearl, *Ring Theory: Nonsingular Rings and Modules*, Corollary 3.36,
p.100](https://djvu.online/file/0mnHggtHsJJhA).
Primeness is obtained from this quotient theorem, not merely from an
embedding in a simple Artinian ring.

Every nonzero $O$-submodule $V$ of an $A$-module is consequently
faithful over $O$. If its ordinary annihilator $I$ were nonzero,
primeness would make $I$ essential as a right ideal: for a nonzero
right ideal $W$ and $0\ne w\in W$, one has
$0\ne wI\subseteq W\cap I$. Goldie's regular-element lemma puts a
regular element $c$ in $I$. But $c$ is a unit of $A$, so $Vc=0$
forces $V=0$. This argument does not require $V$ to be an $A$-submodule.

## 3. Primitive projective columns before clearing denominators

Finite projectivity embeds $P$ as a direct summand of some $R^N$.
Regularity of $S$ therefore makes $P\to P_T$ injective, so $P_T$ is
nonzero and finite projective. Morita equivalence by $f$ sends $P_T$
to the finite projective right $L$-module $P_Tf$, which is free because
$L$ is local. Hence

$$
 P_T\cong(fT)^n.
$$

The exponent is $n$ because reduction of $fT$ modulo $J$ is a simple
right $A$-module. Local projective freeness uses only Nakayama and
projectivity: lifting a residue basis gives a split epimorphism from
a finite free module, and its finite projective kernel has zero residue
and is therefore zero.

Represent $(fT)^n$ as $n$-by-$s$ matrices over $L$. Its endomorphisms
are left multiplication by $n$-by-$n$ matrices over $L$. Under this
Morita equivalence, $\bar a\bar d$ acts on $D^n$ with rank $t$.
Choose $t$ columns of the matrix of $a_Td_T$ whose residues are independent in
$D^n$. Let $v_j$ be the corresponding standard generators supported
in the first matrix column, and put

$$
 y_j=d_Tv_j,
 \qquad v_j=v_jf,
 \qquad y_j=y_jf,
 \qquad 1\leq j\leq t.
$$

The first columns of $a_Ty_j$ have independent residues. Extend these
to a $D$-basis and lift the other basis vectors to $L^n$. The resulting
square matrix is invertible over $L$, since its reduction is invertible
and $\operatorname{Jac}(M_n(L))=M_n(\operatorname{Jac}(L))$.
The corresponding coordinate rows give $T$-linear maps $F_j:P_T\to T$
with values in $fT$ and

$$
 F_ja_Ty_l=\delta_{jl}f.                               \tag{3}
$$

Only these selected columns are split; neither $a_T$ nor $d_T$ must
be invertible. In fact $fT\to y_jT$, $fq\mapsto y_jq$, is an
isomorphism. Surjectivity follows from $y_j=y_jf$, and (3) proves
injectivity. Applying $a_T$ likewise embeds $y_jT$ as a split primitive
projective module. In particular, writing $\operatorname{ann}_T(v)$
for the right annihilator of an individual element,

$$
 \operatorname{ann}_T(y_j)=\operatorname{ann}_T(f)=(1-f)T. \tag{4}
$$

These are actual primitive projective cyclic modules over $T$.
A residue length of one alone would not establish this fact.

## 4. Integral columns and separated dual maps

Write $v_j=p_ju_j^{-1}$ with $p_j\in P$ and $u_j\in S$, and set

$$
 x_j=d(p_j)=y_ju_j\in dP.
$$

Since $u_j$ is a unit of $T$, $x_jT=y_jT$. This equality does not
assert that right multiplication by a noncentral $u_j$ on all vectors
is $T$-linear. Equation (3) gives

$$
 F_jax_l=\delta_{jl}fu_l.
$$

Choose a split embedding $i:P\to R^N$ with retraction $p:R^N\to P$.
Each $F_jp_T$ is a finite row over $T$. A common **left** denominator
$c_j\in S$ clears its entries into $R$, giving

$$
 Z_j=(c_jF_jp_T)i\in\operatorname{Hom}_R(P,R),
 \qquad Z_jax_l=\delta_{jl}e_j,
 \qquad e_j=c_jfu_j\in\mathcal E_f.                    \tag{5}
$$

Left multiplication by $c_j$ in the target is right $R$-linear.
Equality holds in $R$ because $R\to T$ is injective. This is the only
step requiring left denominator clearing.

The units $c_j,u_j$ remain units modulo $J$, so the residue of $e_j$
has cyclic $A$-length one. Equations (4)–(5) also give exactly

$$
 \operatorname{ann}_T(x_j)
   =u_j^{-1}(1-f)T
   =\operatorname{ann}_T(e_j).                         \tag{6}
$$

Their residues satisfy

$$
 \operatorname{ann}_A(\bar x_j)
   =\bar u_j^{-1}(1-\bar f)A
   =\operatorname{ann}_A(\bar e_j).                    \tag{7}
$$

To see that (7) is equality, reduce (3): the induced map is injective
on $\bar y_jA\cong\bar fA$. Every element of the annihilator in (7)
lifts to $u_j^{-1}(1-f)q$ for some $q\in T$, which belongs to the
common annihilator in (6). This lifting will control quotient columns
without assuming exactness of residue tensoring.

## 5. Residue generation and one torsion slot

Put $M=P/dP$, with quotient map $\pi:P\to M$. Right exactness gives

$$
 M_A=\operatorname{coker}\bar d,
 \qquad k:=\operatorname{length}_A(M_A)=n-r.             \tag{8}
$$

No identification of $(dP)_A$ with $\operatorname{im}\bar d$ is made.
There are $\ell t\geq k+1$ column slots $(i,j)$ with offsets and
adjustments

$$
 b_{ij}=\pi B_ix_j,
 \qquad z_{ij}=b_{ij}+h_{ij}e_j,
 \qquad h_{ij}\in M.                                  \tag{9}
$$

Every such column has residue cyclic length at most one. The common
right annihilator in (6) kills both summands after localization: the
first through the $T$-linear map $(\pi B_i)_T$, and the second through
its right factor $e_j$. By the lifting following (7), their residues
are killed by $\operatorname{ann}_A(\bar x_j)$. Their cyclic span is
therefore a quotient of the simple module
$A/\operatorname{ann}_A(\bar x_j)$.

Choose the first $k$ adjustments successively with independent simple
residue spans in $M_A$. Suppose their preceding sum is
$W\subsetneq M_A$. If the next offset has residue outside $W$, take
its adjustment to be zero. Otherwise the image $V$ of $M$ in $M_A/W$
is nonzero, since its $A$-span is the whole quotient. It is an
$O=R/K$-submodule and is faithful by Section 2. As $e_j\notin K$,
some $h\in M$ has $he_j$ outside $W$. The adjusted column then has
nonzero simple residue span modulo $W$ and increases the length by one.

After $k$ choices, quotient $M$ by their integral cyclic submodules,
and call the result $C$. It is finitely generated and $C_A=0$ by right
exactness. Hence $C_T/C_TJ=0$, and finite Nakayama over $T$ gives
$C_T=0$. This does not imply $C=0$ over $R$.

A next slot exists because $\ell t\geq k+1$. Apply
$\mathrm{(RTC}_f\mathrm{)}$ to its prescribed offset in $C$ and its
tail $e_j$, and lift the adjustment to $M$. The first $k+1$ adjusted
columns generate $M$ over $R$. Set unused adjustments to zero. This
includes $k=0$ and $C=0$.

## 6. Reconstructing the affine identity

Lift each $h_{ij}$ to $\widetilde h_{ij}\in P$, let
$Y_{ij}:R\to P$ send $q$ to $\widetilde h_{ij}q$, and put

$$
 H_i=\sum_{j=1}^{t}Y_{ij}Z_j\in\operatorname{End}_R(P).
$$

Exact cross-vanishing in (5) gives

$$
 \pi(B_i+H_i a)x_j=b_{ij}+h_{ij}e_j.                   \tag{10}
$$

These columns generate $P/dP$, and every $x_j$ belongs to $dP$.
Consequently

$$
 \Phi:P^{\ell+1}\longrightarrow P,\qquad
 \Phi(p_0,\ldots,p_\ell)
   =dp_0+\sum_{i=1}^{\ell}(B_i+H_i a)dp_i
$$

is onto. Projectivity of its target $P$ supplies an integral section.
Its component maps $U_0,\ldots,U_\ell$ give (1). Neither $dP$ nor
$a(dP)$ was required to be projective as a whole or to split integrally.
No homomorphism defined only on those images was extended.

## 7. Torsion inputs and the two specializations

If $s=1$ and $f=1$, then $\mathcal E_f=S$, since $S$ is multiplicative
and contains $1$. Thus $\mathrm{(RTC}_f\mathrm{)}$ is exactly the
regular-tail torsion property. The ranks become dimensions over the
residue division ring $D$, and the theorem applies whenever $T$ is
local with this property.

For this scalar-local case, suppose $R$ is right Noetherian with an
infinite central field, $S$ is full, and every nonzero $R/uR$, $u\in S$,
has finite integer right Gabriel–Rentschler Krull dimension. Fullness
means $RuR=R$. The
[relative Stafford theorem](relative-full-ore-2026-10-30.md#1-statements)
gives $1=ev+He w$ for every $e\in S$, including units directly.
For $x,z$ in an $S$-torsion module and a prescribed $u\in S$, choose
a common right annihilator $b\in S$ with $xb=0$ and $zub=0$.
Apply the identity to $e=ub$ and put $q=x+zHu$. Then

$$
 qbw=z,\qquad x=q-zHu,\qquad xR+zR=qR.
$$

Starting with a prescribed element and merging a finite generating list
proves $\mathrm{(RTC}_f\mathrm{)}$ with each prescribed tail $u\in S$.
The dimension hypothesis concerns only denominators in $S$; left
Noetherianity is unnecessary when left Ore is independently available.
The [scalar-S1 domain theorem](projective-anchored-width.md#1-prescribed-tail-generation)
also supplies this regular-tail property without Noetherianity or a
central field.

For the matrix-local case there is a more general concrete producer.
Retain $K=\ker(R\to A)$ and suppose $R$ is right Noetherian with an
infinite central field, every nonzero $R/uR$, $u\in S$, has finite
integer right Krull dimension, and every element outside $K$ is full.
The order argument in Section 2 makes $K$ prime and the images of $S$
regular modulo $K$. All elements of $S$ are outside $K$, so are full.
For the source class $\mathscr A=R\setminus K$, every $a\in\mathscr A$
and $u\in S$ have $au\notin K$, while primeness supplies some $v\in R$
with $auva\notin K$. Thus the two source conditions in
[common compression and torsion absorption](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example)
hold. Its exact full-denominator conclusion gives

$$
 C=(b+ye)R
 \quad(C_T=0,\ C\text{ finitely generated},\ b\in C,
           \ e\notin K).
$$

This implies $\mathrm{(RTC}_f\mathrm{)}$, because every
$e\in\mathcal E_f$ is outside $K$.

Finally, let $R$ be simple bilateral Goldie, $S$ all its regular
elements, and $T=Q(R)=M_s(D)$. Here $L=D$ and $J=0$. The prescribed
nonzero-tail torsion property in the
[simple-ring comparison theorem](affine-projective-comparison.md#1-the-comparison-theorem-and-its-torsion-hypothesis)
implies $\mathrm{(RTC}_f\mathrm{)}$. The integers $n,r$ become its
quotient composition lengths. If $a$ is injective, exact Goldie
localization makes $a_T$ invertible, so $t=r$ and (2) recovers that
theorem. The current result also permits noninjective $a$ when $t>0$.
Thus the scalar-local and simple Goldie arguments are specializations
of one comparison proof; no integral Morita equivalence to a domain
is assumed.

## 8. Rank bounds and the distinction from Goldie equality

Reducing any $m$-term identity of this shape to $A$ gives
$n\leq mr$, so

$$
 m\geq\lceil n/r\rceil.                                \tag{11}
$$

When $t=r$ and $n/r$ is nonintegral, (2) attains this lower bound for
every prescribed offset tuple. If all offsets vanish, each adjustable
summand has residue length at most $t$, so necessarily

$$
 m-1\geq\left\lceil\frac{n-r}{t}\right\rceil.
$$

The theorem's upper bound differs from this by at most one adjustable
summand. When $t=0$, all offsets are zero and $r<n$, the residue
identity is impossible. The theorem makes no claim for $t=0$, including
the case $r=n$.

When $T=Q(R)$ is simple Artinian and $a$ is injective, the earlier
[Goldie marked-image equality criteria](affine-projective-comparison.md#5-sharpness-and-the-exact-integer-rank-obstruction)
retain their own hypotheses and apply at integer $n/r$. They do not
extend to arbitrary radical residue reductions. For example, take

$$
 R=\mathbb Q[\varepsilon]/(\varepsilon^2),\quad
 S=R^\times,\quad T=R,\quad
 P=R^2,\quad d=\operatorname{diag}(1,\varepsilon),\quad a=I_2.
$$

Here $n=2$ and $r=t=1$. With $E_{ij}$ denoting matrix units,

$$
 I_2=dE_{11}+E_{21}dE_{12}.                            \tag{12}
$$

Thus two anchored terms exist, although $dP=R\oplus\varepsilon R$
is nonprojective and does not split in $P$. Indeed,
$\varepsilon R$ has $\mathbb Q$-dimension one, whereas finite
projectives over the local ring $R$ are free and have even
$\mathbb Q$-dimension. If $dP$ were projective, its direct summand
$\varepsilon R$ would be projective, a contradiction. A split image
in $P$ would also be projective. Equality of residue capacities need
not kill an integral kernel and therefore does not force the marked
splitting valid in the Goldie setting.

## 9. Weyl algebras over local coefficient rings

Let $(C,\mathfrak m)$ be a nonzero commutative Noetherian local
$\mathbb Q$-algebra of finite Krull dimension, and let $q\geq1$. Put

$$
 R=A_q(C),\qquad S=R\setminus\mathfrak mR,
 \qquad T=R[S^{-1}],\qquad
 D=\operatorname{Frac}(A_q(C/\mathfrak m)).
$$

These rings satisfy the regular-tail torsion hypotheses of Section 7
and the localization hypotheses of Section 1 with $s=1$, including when
$C$ is singular or nonreduced. The structural checks follow the
[local-centre localization argument](relative-full-ore-2026-10-30.md#7-proof-of-the-local-centre-weyl-application).

The Poincaré–Birkhoff–Witt basis gives a nonnegative filtration with
commutative symbol ring
$C[x_1,\ldots,x_q,\xi_1,\ldots,\xi_q]$. Filtered lifting makes $R$
Noetherian on both sides. The coarse filtered-dimension inequality
gives finite integer right Krull dimension and hence the required
principal-quotient finiteness. No exact dimension formula is needed.
Iterated commutators extract the coefficients of any element, with
factorials invertible in $C$. An element outside $\mathfrak mR$ has
a unit coefficient and is therefore full.

The quotient $R/\mathfrak mR=A_q(C/\mathfrak m)$ is a Noetherian
domain. The ideal $\mathfrak mR$ is generated by finitely many central
elements, so the polycentral-prime localization theorem makes $S$
right Ore. The precise classical input is
[Passman, Lemma 1.4(i), p.105](https://doi.org/10.1017/S0017089500004869),
which attributes this theorem to P. F. Smith. The anti-isomorphism
fixing $C$ and every $x_i$ and sending $\partial_i$ to $-\partial_i$
preserves $\mathfrak mR$ and $S$. Applying it to the right Ore condition
gives the left Ore condition needed for Section 4.

Regularity of $S$ holds even when $C$ has zero divisors. The basis
identifies each layer

$$
 (\mathfrak mR)^j/(\mathfrak mR)^{j+1}
   \cong (\mathfrak m^j/\mathfrak m^{j+1})
                \otimes_{C/\mathfrak m}A_q(C/\mathfrak m)
$$

with a direct sum of copies of the fiber domain, on either side.
Multiplication by the nonzero residue of $s\in S$ is injective on
each layer. Coefficientwise commutative Krull intersection gives
$\bigcap_j(\mathfrak mR)^j=0$. The first nonzero layer of a nonzero
element detects both products by $s$, proving regularity.

Localization identifies $T/(\mathfrak mR)T$ with $D$. A fraction
$rs^{-1}$ outside $(\mathfrak mR)T$ has $r\notin\mathfrak mR$:
its image in the division localization of the fiber is nonzero.
Thus $r\in S$ and the fraction is a unit. It follows that $T$ is
local with radical $J=(\mathfrak mR)T$.

The theorem consequently applies to every finite projective module
over $A_q(C)$. Its ranks are computed by reducing to the closed-fiber
Weyl algebra and then tensoring with that algebra's quotient division
ring. Singular $a$ is allowed when $t>0$. The center is local; this
application does not assert marked gluing across several central
maximal ideals.

For matrix algebras the same application follows with no new
localizability assumption. Write $R_0=A_q(C)$ and
$S_0=R_0\setminus\mathfrak mR_0$. For $h\geq1$, put

$$
 R'=M_h(R_0),\qquad
 S'=\{uI_h:u\in S_0\},\qquad T'=M_h(T).
$$

Finite-entry common denominators give the left and right Ore conditions
for $S'$ and identify its localization with $T'$. Every such denominator
is regular. A matrix outside $M_h(\mathfrak mR_0)$ has an entry outside
$\mathfrak mR_0$, which is full in $R_0$; matrix units show that the
matrix is full in $R'$. The selected principal quotients have finite
right Krull dimension by Morita invariance and the finite dimension of
$R_0$. The matrix-local producer in Section 7 therefore applies to
$R'$, with residue ring $M_h(D)$ and lengths measured over that ring.

## 10. The common mechanism and its scope

The theorem separates relative torsion absorption from projective
reconstruction. Primitive projective columns over $M_s(L)$ supply one
unit of residue capacity each. Separated integral duals realize the
chosen affine quotient columns, while Nakayama leaves one localization-
torsion quotient for the remaining slot. This is the same argument
whether $L$ is a division ring or has a nonzero radical.

The exact torsion directions $\mathcal E_f$ and bilateral regular Ore
localization are retained. The abstract theorem does not assert that
arbitrary rings satisfy $\mathrm{(RTC}_f\mathrm{)}$. Its stated
Noetherian producers use finite integer dimensions of the selected
principal quotients and an infinite central field. Classical Goldie
localization, Morita equivalence, local projective freeness, Nakayama
and projective lifting retain their usual attribution. The filtered
and localization inputs for the Weyl application are specified in the
[relative proof's source discussion](relative-full-ore-2026-10-30.md#10-sources-and-scope-of-attribution).
No historical priority claim is made for their composition.

Neither arbitrary ordinal torsion compression nor marked gluing across
multiple simple residue components or central maximal ideals is proved
here. A separate [simultaneous semilocal comparison theorem](semilocal-projective-comparison.md)
handles finitely many simple Artinian residue components, with an infinite
central field, an actual common primitive idempotent and the stated
torsion property, by reserving one column and preserving its exact dual
kernel. Left denominator clearing remains
a hypothesis. Human review,
formal verification, semantic correspondence and novelty remain
separate, as recorded in [the live plan](../PLAN.md).
