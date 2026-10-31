# Finite endomorphism rings in positive intrinsic dimension

For every prime $p$, write $\mathbb F_p$ for the field with $p$ elements.
There exists a simple Noetherian domain with centre $\mathbb F_p$
having a faithful Goldie-torsion critical module of positive finite intrinsic
dimension whose simple image in the corresponding Gabriel quotient has
endomorphism ring $\mathbb F_p$. Thus finite endomorphism rings cannot be
excluded from positive finite intrinsic strata of actual module categories
without additional hypotheses.

All rings and modules are unital, and modules are right modules. For a
right Noetherian domain $R$, let $\mathcal T$ be its category of
**Goldie-torsion modules**: each element is annihilated on the right by
some nonzero element of $R$. Let $\mathcal U\subseteq\mathcal T$ consist
of modules whose every finitely generated submodule has nonzero ordinary
two-sided annihilator. The **intrinsic category** is
$\mathcal A_{\mathrm{intr}}=\mathcal T/\mathcal U$.

We use finite Gabriel–Rentschler dimension. In an abelian category put
$\mathcal D_{-1}=\{0\}$; recursively, $X\in\mathcal D_d$ if every
descending chain of subobjects of $X$ has all but finitely many successive
factors in $\mathcal D_{d-1}$. The dimension of a nonzero object with a
finite bound is the least such $d$, and zero has dimension $-1$.
These finite bounds are Serre classes and dimension takes maxima in short
exact sequences. Dimension zero means Artinian. An object of dimension
$e$ is **$e$-critical** if every quotient by a nonzero subobject has
dimension below $e$.

For $e\ge0$, let $\mathcal B_e\subseteq\mathcal A_{\mathrm{intr}}$
consist of objects whose every Noetherian subobject has dimension below
$e$, and write $Q_e:\mathcal A_{\mathrm{intr}}\to
\mathcal A_{\mathrm{intr}}/\mathcal B_e$ for the exact Gabriel quotient.
These are the [intrinsic finite-dimension conventions](intrinsic-obstruction-dimension.md#2-intrinsic-finite-bounds-and-finite-top-length).

**Theorem.** For every prime $p$, there exist a simple left and right
Noetherian domain $R$ with $Z(R)=\mathbb F_p$, an integer $1\le e\le4$,
and a nonzero faithful Goldie-torsion Noetherian right $R$-module $L$
such that $\mathcal U=0$, $L$ is intrinsically $e$-critical, $Q_eL$ is
simple, and the scalar map is an isomorphism
$$
 \mathbb F_p\ \xrightarrow{\;\sim\;}
 \operatorname{End}_{\mathcal T/\mathcal B_e}(Q_eL).
$$
No exact value of $e$ is asserted.

**Construction of the ring.** Fix $p$ and put
$k=\mathbb F_p(q_{11},q_{12},q_{21},q_{22})$, with the four variables
algebraically independent. Let $A$ be the quantum torus over $k$ with
invertible generators $u_1,u_2,v_1,v_2$, commuting $u$-generators,
commuting $v$-generators, and relations $u_iv_j=q_{ij}v_ju_i$.
Write $u^a=\prod_i u_i^{a_i}$ and $v^b=\prod_jv_j^{b_j}$.
The normal monomials $u^av^b$, $a,b\in\mathbb Z^2$, form a $k$-basis.
Adjoin $u_1,u_2,v_1,v_2$ in that order; each $v_j$ acts on the
preceding algebra by $u_i\mapsto q_{ij}^{-1}u_i$, fixing $k$ and the
preceding $v$-generator. This iterated automorphic skew-Laurent presentation
makes $A$ a left and right Noetherian Ore domain, with fraction division
ring $D=\operatorname{Frac}(A)$.

Set
$$
 U=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
 V=\begin{pmatrix}3&2\\1&1\end{pmatrix}.
$$
Using column exponent vectors, define
$$
 \sigma(u_i)=\prod_a u_a^{U_{ai}},\qquad
 \sigma(v_j)=\prod_b v_b^{V_{bj}},\qquad
 \sigma(q_{ij})=\prod_{a,b}q_{ab}^{U_{ai}V_{bj}}.
$$
This is an $\mathbb F_p$-automorphism, generally not a $k$-automorphism.
To check it and the fraction invariants, consider the group $G$ of triples
$(C,a,b)\in\operatorname{Mat}_2(\mathbb Z)\times\mathbb Z^2\times\mathbb Z^2$
with multiplication
$$
 (C,a,b)(C',a',b')=(C+C'-a'b^T,\ a+a',\ b+b').
$$
Bilinearity of the correction gives associativity, and this law is exactly
multiplication of $q^Cu^av^b$, where $q^C=\prod_{i,j}q_{ij}^{C_{ij}}$.
The subgroup $Z=\{(C,0,0)\}$ is central, and $G/Z\cong\mathbb Z^4$.
The generator assignments above give
$$
 \sigma(C,a,b)=(UCV^T,Ua,Vb).
$$
They preserve the group law since $U(a'b^T)V^T=(Ua')(Vb)^T$;
$\det U=\det V=1$ supplies the inverse. Localizing $\mathbb F_p[G]$
at all nonzero central Laurent polynomials in the $q_{ij}$ gives exactly
$A$, so the same assignments extend to $A$ and then uniquely to $D$.

**Fixed fractions.** The eigenvalues of $U$ and $V$ are respectively
$\lambda^{\pm1}$ and $\mu^{\pm1}$, where
$\lambda=(3+\sqrt5)/2$ and $\mu=2+\sqrt3$. They are positive and none
is $1$. In row-major coordinates on $C$, the action $C\mapsto UCV^T$
has matrix $W=U\otimes V$, with eigenvalues
$\lambda^{\pm1}\mu^{\pm1}$. Its characteristic polynomial is
$x^4-12x^3+23x^2-12x+1$, whose value at $1$ is $1$.
Thus these eigenvalues are also positive and different from $1$.
Neither $W$ nor $\operatorname{diag}(U,V)$ has a root-of-unity eigenvalue.

Order each real vector space lexicographically in a real eigenbasis and
restrict the order to its integer lattice. Positive diagonal scaling
preserves these translation-invariant total orders. Order $G$ by its
quotient $G/Z$ first, and by $Z$ when the quotient is zero. The positive
cone is closed under multiplication; conjugation preserves it because
it fixes quotient coordinates and every central element. This is a
bi-invariant group order, and $\sigma$ preserves it.

The Mal'cev–Neumann theorem now embeds $\mathbb F_p[G]$ in the division
ring $M=\mathbb F_p((G))$ of series with well-ordered support. Its precise
form for any field and any bi-ordered group is stated in
[Doliwa–Noumi, Section 2.1](https://doi.org/10.1007/s11005-020-01317-6),
which attributes the construction to Mal'cev and
[Neumann, *On ordered division rings* (1949)](https://doi.org/10.1090/S0002-9947-1949-0032593-5).
Central localization embeds $A$ into $M$, and the Ore fraction property
extends this to $D\hookrightarrow M$. Reindexing series by $\sigma$
is an automorphism of $M$, since an order automorphism preserves
well-ordered support and multiplication. It agrees with $\sigma$ on $D$.

The only fixed group element is $1$: its quotient coordinate is fixed
by $\operatorname{diag}(U,V)$ and hence zero, after which its central
coordinate is fixed by $W$ and hence zero. From a fixed series subtract
its coefficient at $1$. A nonempty remaining support would have a least
element, which $\sigma$ must fix, a contradiction. Consequently
$$
 M^\sigma=D^\sigma=A^\sigma=k^\sigma=\mathbb F_p.
$$
In particular this computes invariant fractions, not just invariant
quantum Laurent polynomials.

**Simplicity and the centre.** A monomial $u^av^b$ commuting with all
$u_i$ has $b=0$, by independence of the $q_{ij}$; commuting also with all
$v_j$ gives $a=0$. The monomial basis therefore gives $Z(A)=k$.
In a nonzero two-sided ideal choose an element with minimal monomial
support and normalize one term to the constant $1$ using units.
Subtracting its conjugate by any monomial unit cancels the constant
term and introduces no new exponent. Minimality forces each difference
to vanish. The chosen element is central, hence a nonzero scalar.
Thus $A$ is simple.

Put $R=A[t,t^{-1};\sigma]$, with $ta=\sigma(a)t$. It is a left and
right Noetherian domain. For every nonzero integer $n$, $W^n$ has no
fixed nonzero vector, so $\sigma^n$ moves some $q_{ij}$ and acts
nontrivially on $k$. Choose in a nonzero two-sided ideal of $R$ an
element $f=\sum_n a_nt^n$ with minimal nonzero support, shifting one
exponent to zero. If $a_n\ne0$ for $n\ne0$, choose $c\in k$ with
$\sigma^n(c)\ne c$. Then $fc-cf$ is nonzero, has zero constant
coefficient, and has smaller support. Hence the ideal intersects $A$
and equals $R$. The same coefficient comparison puts every central
element in $A$, then in $k$, and then in $k^\sigma$. Thus $R$ is simple
and $Z(R)=\mathbb F_p$.

**A positive-dimensional critical module.** Give $C=A$ its usual right
$A$-action and the right action $c\cdot t=\sigma^{-1}(c)$. This respects
the skew relation. The map $R\to C$, $r\mapsto1\cdot r$, is onto;
writing $r=\sum_n t^na_n$ shows its value is $\sum_n a_n$.
Since $t^n-1\in(t-1)R$ for all integers $n$, its kernel is $(t-1)R$.
Thus $C\cong R/(t-1)R$ is Noetherian. Right Ore common multiples
$rs=(t-1)b\ne0$ show that every nonzero coset is killed by a nonzero
$s$, so $C\in\mathcal T$. Its $R$-submodules are precisely the right
$A$-ideals $I$ with $\sigma(I)=I$.

Let $B=k[u_1^{\pm1},u_2^{\pm1}]$, $\mathfrak m=(u_1-1,u_2-1)B$,
and $J_n=\mathfrak m^nA$ for $n\ge0$. The decomposition
$A=\bigoplus_{b\in\mathbb Z^2}Bv^b$ gives
$J_n=\bigoplus_b\mathfrak m^nv^b$. Every nonzero Laurent polynomial
has finite vanishing order at $(1,1)$, so $\bigcap_nJ_n=0$.
Each $J_n$ contains $(u_1-1)^n\ne0$. The integral invertible exponent
action of $\sigma$ preserves $\mathfrak m$ in both directions, hence preserves
every $J_n$, which is therefore an $R$-submodule. Any two nonzero
right $A$-ideals meet by the right Ore property. Each $J_n$ is thus
essential in $C$: it meets every nonzero submodule. A simple submodule
would lie in every $J_n$, contradicting their zero intersection.
Every nonzero Artinian module has a simple submodule, so $C$ has no
nonzero Artinian submodule.

Adjoining one automorphic skew-Laurent variable to a right Noetherian
ring of finite right Gabriel–Rentschler dimension increases that dimension
by at most one; see [Goodearl–Lenagan, Part A, printed p. 112](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf).
Four successive adjunctions over $k$ give $\dim_AA\le4$. Every descending
$R$-submodule chain is an $A$-submodule chain. Induction on the finite
dimension bound, including the successive factors, gives
$\dim_RC\le\dim_AA\le4$.
Choose the least dimension $e$ of a nonzero submodule of $C$; it is
positive. Start with a submodule of dimension $e$. If it is not critical,
replace it by a nonzero submodule whose quotient still has dimension $e$.
Minimality makes the replacement also dimension $e$. Infinite repetition
would contradict the dimension-$e$ descending-chain bound. Thus some
$e$-critical $L\subseteq C$ exists with $1\le e\le4$, and every nonzero
submodule of $L$ has dimension $e$.

**The intrinsic quotient and all its endomorphisms.** Every nonzero
module over simple $R$ has zero ordinary annihilator. Each nonzero module
also contains a nonzero cyclic submodule, so $\mathcal U=0$ and
$\mathcal A_{\mathrm{intr}}=\mathcal T$. In particular $L$ is faithful
and its intrinsic dimension and criticality are exactly those just proved.
Here $\mathcal B_e$ is localizing: subobjects are immediate; extensions
use Noetherian intersections and the maximum rule for dimension;
coproducts use finite support. For quotients, lift finitely many generators
of a Noetherian submodule through the epimorphism; their span is
Noetherian since $R$ is right Noetherian. This proves quotient closure.

No nonzero submodule $K\subseteq L$ belongs to $\mathcal B_e$, whereas
$L/I\in\mathcal B_e$ for every nonzero $I\subseteq L$ by criticality.
Subobjects in a Gabriel quotient lift to subobjects of $L$; hence
$Q_eL\ne0$ is simple. The full Gabriel morphism formula is
$$
 \operatorname{End}(Q_eL)=
 \varinjlim_{\substack{I\subseteq L,\ L/I\in\mathcal B_e\\
                       K\subseteq L,\ K\in\mathcal B_e}}
 \operatorname{Hom}_R(I,L/K);
$$
see [Barakat–Lange-Hegermann, Section 3.1](https://arxiv.org/html/1409.2028).
The target condition forces $K=0$, and the source condition forces
$I\ne0$. Thus every endomorphism is represented by an actual map
$f:I\to L\subseteq A$ on a nonzero $\sigma$-stable right $A$-ideal.
Choose $0\ne n\in I$ and set $q=f(n)n^{-1}\in D$. For $0\ne m\in I$,
right Ore gives $0\ne na=mb$. Right $A$-linearity gives
$ qmb=qna=f(n)a=f(m)b$, and cancellation gives $f(m)=qm$.
Compatibility with $t$ now gives, for every $i\in I$,
$$
 q\sigma^{-1}(i)=\sigma^{-1}(q)\sigma^{-1}(i).
$$
Cancellation at a nonzero $i$ implies $q=\sigma^{-1}(q)\in D^\sigma
=\mathbb F_p$. Every scalar already acts on all of $L$, so these are all
quotient endomorphisms. Distinct scalars remain distinct because a nonzero
scalar induces an automorphism of the nonzero object $Q_eL$. This proves
the claimed isomorphism. $\square$

**An explicit identity at the same anchor.** In this same ring put
$d=t-1$ and $H=q_{11}u_1$. There are finite elements
$U_{\mathrm{int}},V_{\mathrm{int}}\in R$ with
$$
 1=dU_{\mathrm{int}}+HdV_{\mathrm{int}}.
$$
Thus the finite top endomorphism field does not obstruct this particular
identity. The preceding existence theorem is independent of this calculation.

Work in the commutative subring $B=k[u_1^{\pm1},u_2^{\pm1}]$ and put
$h_j=\sigma^j(H)$ for $0\le j\le3$. These are units. Define
$$
 c_0=h_2h_0h_1^{-3}=q_{11}^{38}q_{12}^{14}q_{21}^{24}q_{22}^9,
 \qquad
 c_1=h_3h_1h_2^{-3}=q_{11}^{374}q_{12}^{137}q_{21}^{232}q_{22}^{85}.
$$
These formulas follow by applying the displayed exponent matrices to $H$;
$U^2-3U+I_2=0$ cancels the $u$-exponents, where $I_2$ is the identity
matrix. The two coefficient exponent vectors are distinct, so
$\delta=c_0-c_1$ is nonzero in every characteristic and is a unit of $k$.
Set $\Delta_j=h_{j+1}-h_j$ for $j=0,1,2$, and define elements of $B$ by
$$
 \begin{aligned}
 a_0&=\delta^{-1}h_0^{-1}
       [h_1h_2^{-2}-(h_0+h_1)h_1^{-2}],\\
 a_1&=\delta^{-1}h_0^{-1}
       [h_0^2h_1^{-3}+(h_1+h_2)h_2^{-2}],\\
 a_2&=-\delta^{-1}h_1h_2^{-3}.
 \end{aligned}
$$
For arbitrary commuting units $h_0,h_1,h_2,h_3$, direct expansion gives
$$
 \begin{aligned}
 c_0h_0-1&=\Delta_1h_0^2h_1^{-3}
              -\Delta_0(h_0+h_1)h_1^{-2},\\
 c_1h_0-1&=\Delta_2h_0h_1h_2^{-3}
              -\Delta_0h_1h_2^{-2}
              -\Delta_1(h_1+h_2)h_2^{-2}.
 \end{aligned}
$$
Subtracting these identities and multiplying by $\delta^{-1}h_0^{-1}$
proves $\sum_{j=0}^2\Delta_ja_j=1$ for the coefficients above.

Put $b_0=0$ and $b_n=-\sum_{r=1}^nt^{-r}$ for $1\le n\le3$, so
$(t-1)b_n=t^{-n}-1$. Explicit finite coefficients in $R$ are
$$
 V_{\mathrm{int}}=-\sum_{j=0}^2t^{-j-1}a_j,\qquad
 U_{\mathrm{int}}=\sum_{j=0}^2
       [b_jh_ja_j-b_{j+1}h_{j+1}a_j].
$$
Keeping every coefficient on its displayed side of $t$, the skew relation
$Ht^{-j}=t^{-j}h_j$ gives
$$
 \begin{aligned}
 HdV_{\mathrm{int}}
   &=\sum_{j=0}^2[-t^{-j}h_ja_j+t^{-j-1}h_{j+1}a_j],\\
 dU_{\mathrm{int}}
   &=\sum_{j=0}^2[(t^{-j}-1)h_ja_j
                    -(t^{-j-1}-1)h_{j+1}a_j].
 \end{aligned}
$$
Adding cancels all Laurent terms and leaves
$\sum_{j=0}^2(h_{j+1}-h_j)a_j=1$, proving the ring identity.
The denominators in the $a_j$ are units already in $B$; no passage from
fraction coefficients or quotient endomorphisms to integral coefficients
is used. The certificate concerns this one $d$ and this one $H$.

The example refutes the universal assertion that positive finite intrinsic
critical strata always have infinite endomorphism rings. The explicit
identity supplies no theorem for arbitrary prescribed offsets or nonzero
tails, and makes no claim that torsion absorption or prescribed-coset
compression fails for $R$. It gives no automatic scalar-extension argument
or lifting of arbitrary quotient-category operators to integral ones.
Universal torsion absorption and general integral corrections remain open.
No originality, formal verification or human review is claimed here.
