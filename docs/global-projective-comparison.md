# Affine projective comparison over global Weyl coefficient rings

A single affine correction can realize several prescribed generator
choices at once. Exact dual columns supply that capacity globally,
including over nonlocal coefficient rings. Prime-stratum selection
preserves the prescribed right factors, so the resulting generators
give an identity over the original ring.

All modules are right modules, rings are unital, and products of maps
mean composition. An element is regular when multiplication by it is
injective on both sides.

## 1. The global comparison theorem

Let \(C\) be a nonzero commutative Noetherian \(\mathbb Q\)-algebra
of finite Krull dimension \(j\), let \(w\geq1\), and put
\(R=A_w(C)\). Its Weyl generators satisfy
\([\partial_i,x_l]=\delta_{il}\); the \(x_i\) commute, the
\(\partial_i\) commute, and \(C\) is central. Let \(P\) be a finitely
generated projective \(R\)-module and let
\(d,a\in\operatorname{End}_R(P)\). For a maximal ideal
\(\mathfrak m\) of \(C\), write

$$
 D_{\mathfrak m}=\operatorname{Frac}(A_w(C/\mathfrak m)),
 \qquad P_{\mathfrak m}=P\otimes_R D_{\mathfrak m}.
$$

Here \(\operatorname{Frac}\) denotes the quotient division ring. Define

$$
 \begin{gathered}
 n_{\mathfrak m}=\dim_{D_{\mathfrak m}}P_{\mathfrak m},\qquad
 r_{\mathfrak m}=\operatorname{rank}_{D_{\mathfrak m}}d_{\mathfrak m},\qquad
 t_{\mathfrak m}=\operatorname{rank}_{D_{\mathfrak m}}
                         (a_{\mathfrak m}d_{\mathfrak m}),\\
 k=\max_{\mathfrak m}(n_{\mathfrak m}-r_{\mathfrak m}),\qquad
 t=\min_{\mathfrak m}t_{\mathfrak m}.
 \end{gathered}
$$

Subscripts denote induced maps. These extrema exist: \(P\) is a
summand of some \(R^N\), so all ranks lie in a finite set of integers,
and \(C\) has a maximal ideal. Suppose \(t>0\), and set

$$
                 \ell=\left\lceil\frac{k+j+1}{t}\right\rceil.
                                                               \tag{1}
$$

**Theorem.** For every prescribed
\(B_1,\ldots,B_\ell\in\operatorname{End}_R(P)\), there are
\(H_1,\ldots,H_\ell,U_0,\ldots,U_\ell\) in the same endomorphism
ring such that

$$
 \operatorname{id}_P
       =dU_0+\sum_{l=1}^{\ell}(B_l+H_la)dU_l.                    \tag{2}
$$

Neither \(a\) nor \(d\) must be injective, \(dP\) need not be
projective, and \(P\) need not become free after localization. The
coefficient ring may be nonlocal, singular or nonreduced.

There is a more precise bound. Put \(M=P/dP\) and
\(X=\operatorname{Spec}_2(R)\), the two-sided prime spectrum. Let
\(b_X(M)\) be the faithful-fibre cost defined in
[stratified generation, Section 1](stratified-generation.md#1-the-theorem).
Then (2) holds with

$$
                    \ell=\left\lceil\frac{b_X(M)}t\right\rceil.
                                                               \tag{3}
$$

If \(b_X(M)=0\), then \(M=0\), and \(\ell=0\) means that \(d\)
alone has a right inverse. The same conclusion holds for any larger
number of prescribed affine blocks. The explicit bound (1) follows
from (3) by the rank comparison in Section 4.

## 2. Global exact dual columns

For an element of \(R\), its content is the ideal of \(C\) generated
by its coefficients in the Poincare–Birkhoff–Witt (PBW) basis
\(x^\alpha\partial^\beta\). Let \(S\) consist of the primitive
elements, those with content \(C\), and put \(T=R[S^{-1}]\).
The [primitive localization theorem](primitive-ore-generation.md)
proves that these denominators are full, regular and right Ore, and
that \(T\to D_{\mathfrak m}\) is onto with kernel
\(\mathfrak mT\) for every maximal \(\mathfrak m\).

The same set is left Ore. The Weyl anti-involution fixing \(C,x_i\)
and sending \(\partial_i\) to \(-\partial_i\) preserves content:
reordering its value forms \(C\)-linear combinations of the original
coefficients, and applying the involution twice gives the reverse
containment. It therefore preserves \(S\) and carries right Ore to
left Ore. In particular, finitely many elements of \(T\) admit a
common left denominator in \(S\).

There are actual vectors \(\xi_1,\ldots,\xi_t\in dP\) and
\(T\)-linear maps \(F_i:P_T\to T\), where \(P_T=P\otimes_R T\),
such that

$$
                 F_i a_T\xi_l=\delta_{il}
                         \quad(1\leq i,l\leq t).                \tag{4}
$$

We construct them successively. Suppose \(h<t\) columns and duals
have been constructed, and put

$$
 K=\{\xi\in dP:F_i a\xi=0\text{ in }T
                              \text{ for }1\leq i\leq h\}.
$$

This is an actual finitely generated \(R\)-submodule, since \(R\)
is right Noetherian. Its localization is exactly

$$
 K_T=d(P_T)\cap\bigcap_{i=1}^h\ker(F_i a_T).
$$

Indeed, write a vector in the displayed intersection as
\(d(p)s^{-1}\), with \(p\in P\) and \(s\in S\). Multiplication
of each equality \(F_i a_Td(p)s^{-1}=0\) by \(s\) shows that
\(d(p)\in K\). On \(d(P_T)\), formula (4) gives the projection

$$
            E(z)=z-\sum_{i=1}^h\xi_i F_i a_Tz                 \tag{5}
$$

onto \(K_T\).

Fix a maximal \(\mathfrak m\), put
\(V_{\mathfrak m}=\operatorname{im}d_{\mathfrak m}\), and use bars
for reduction along \(T\to D_{\mathfrak m}\). The residue image of
\(K_T\) is exactly

$$
 K_{\mathfrak m}=V_{\mathfrak m}\cap
                         \bigcap_{i=1}^h\ker(\bar F_i a_{\mathfrak m}).
$$

For the nontrivial inclusion, lift a vector on the right to
\(z\in d(P_T)\). Every \(F_i a_Tz\) belongs to \(\mathfrak mT\),
so (5) changes \(z\) only by an element of \(P_T\mathfrak mT\).
It produces a vector of \(K_T\) with the same residue. The opposite
inclusion is immediate. Residues of actual elements of \(K\) span
\(K_{\mathfrak m}\), because denominator residues are units. This
argument does not assume flat residue reduction.

The map

$$
 a_{\mathfrak m}V_{\mathfrak m}\longrightarrow D_{\mathfrak m}^{h},
 \qquad u\longmapsto(\bar F_1u,\ldots,\bar F_hu)
$$

is onto by (4), and its kernel is
\(a_{\mathfrak m}K_{\mathfrak m}\). Thus

$$
 \dim_{D_{\mathfrak m}}a_{\mathfrak m}K_{\mathfrak m}
                         =t_{\mathfrak m}-h>0.                  \tag{6}
$$

Choose generators \(k_1,\ldots,k_g\) of \(K\) and a split embedding
\(\iota:P\to R^N\) with retraction \(p_0:R^N\to P\). Form the
matrix \(Q\) whose columns are \(\iota(ak_l)\). By (6), it is
nonzero in every closed Weyl fibre, so the collective content of its
entries is \(C\). PBW support separation now gives a row \(u\) and
column \(v\) over \(R\) with \(s=uQv\in S\): right multiplication
of column \(l\) by a sufficiently separated power of \(\partial_1\)
preserves all coefficients without overlap; left multiplication of
the resulting row entries by separated powers of \(x_1\) does the
same. Neither operation produces commutator terms in PBW normal form.

Set \(\xi_{h+1}=\sum_l k_lv_l\in K\) and \(Z=u\iota:P\to R\).
Then \(Za\xi_{h+1}=s\). Let \(G=s^{-1}Z_T\) and define

$$
 L=\operatorname{id}_{P_T}-\sum_{i=1}^h(a_T\xi_i)F_i,
 \qquad F_{h+1}=GL.                                             \tag{7}
$$

The map \(L\) kills every earlier \(a_T\xi_i\) and fixes
\(a_T\xi_{h+1}\), so \(F_{h+1}a_T\xi_{h+1}=1\). The old duals
vanish on the new column by definition of \(K\). This proves (4)
with \(h+1\) columns and completes the induction. All maps are
right-linear; multiplication by \(s^{-1}\) is on the left in the
scalar target.

Finally choose a common left denominator \(c\in S\) clearing the
finitely many coefficients of every row \(F_i(p_0)_T\). The actual
integral maps

$$
 Z_i=(cF_i(p_0)_T)\iota:P\to R
 \quad\text{satisfy}\quad Z_i a\xi_l=c\delta_{il}.                \tag{8}
$$

Regularity embeds \(R\) into \(T\), so these are equalities in
\(R\). Neither \(dP\) nor its successive kernels has been assumed
projective.

## 3. Realizing generators inside the prescribed blocks

Every two-sided ideal of \(R\) is \(IR\) for an ideal \(I\) of
\(C\), by Weyl coefficient extraction. Thus \(X\) identifies with
\(\operatorname{Spec}C\) and has finite chain height. Each prime
factor \(A_w(C/\mathfrak p)\) is a right Noetherian domain. The
Bernstein filtration supplies finite integer right Krull dimension of
its regular principal quotients. Hence the hypotheses of
[stratified generation](stratified-generation.md#1-the-theorem) hold.
In particular its cost \(b=b_X(M)\) is finite and is zero exactly
when \(M=0\).

Assume \(b>0\) and choose \(\ell\) with \(q=\ell t\geq b\). Let
\(\pi:P\to M\) be the quotient map. For each pair \((l,i)\),
prescribe the element \(\beta_{li}=\pi(B_l\xi_i)\). The element
\(c\) from (8) is primitive, so its image in every prime factor
\(A_w(C/\mathfrak p)\) is nonzero and regular. The
[prescribed-right-tail corollary](stratified-generation.md#prescribed-offsets-and-regular-right-tails)
therefore gives \(y_{li}\in M\) such that

$$
                  M=\sum_{l,i}(\beta_{li}+y_{li}c)R.             \tag{9}
$$

Lift each \(y_{li}\) to \(\widetilde y_{li}\in P\), let
\(Y_{li}:R\to P\) send \(1\) to that lift, and set

$$
                         H_l=\sum_{i=1}^tY_{li}Z_i.
$$

Equation (8) gives the exact equality

$$
       \pi((B_l+H_la)\xi_i)=\beta_{li}+y_{li}c.                  \tag{10}
$$

Since every \(\xi_i\in dP\), (9)--(10) show that the images
\(\pi((B_l+H_la)dP)\) generate \(M\). Consequently the actual
map \(P^{\ell+1}\to P\) with components \(d\) and
\((B_l+H_la)d\) is onto. Projectivity of its target supplies a
section, whose components \(U_l\) give (2). If \(b=0\), the same
argument starts with the epimorphism \(d:P\to P\), which splits.
This proves (3) and the assertion for any larger number of blocks.

## 4. Comparing prime and closed ranks

For a prime \(\mathfrak p\) of \(C\), put
\(D_{\mathfrak p}=\operatorname{Frac}(A_w(\operatorname{Frac}(C/\mathfrak p)))\)
and define \(n_{\mathfrak p},r_{\mathfrak p}\) as above. For every
matrix \(W\) over \(R\) and \(\mathfrak p\subseteq\mathfrak m\),

$$
 \operatorname{rank}_{D_{\mathfrak p}}W_{\mathfrak p}
       \geq\operatorname{rank}_{D_{\mathfrak m}}W_{\mathfrak m}.
                                                               \tag{11}
$$

Choose independent columns in the closed fibre. They define an
injective map over the residue Weyl domain. Work over the Noetherian
local domain \(B=(C/\mathfrak p)_{\mathfrak m/\mathfrak p}\), with
maximal ideal \(\mathfrak n\). On each \(\mathfrak n\)-adic layer,
the selected matrix is a direct sum of copies of that injective
residue map: the layer is
\((\mathfrak n^h/\mathfrak n^{h+1})\otimes_{C/\mathfrak m}
 A_w(C/\mathfrak m)\). Coefficientwise Krull intersection makes
the PBW filtration by these central powers separated. A nonzero
kernel vector would therefore have a nonzero first layer, contradicting
injectivity there. The selected columns are injective over \(A_w(B)\),
and exact Goldie localization into \(D_{\mathfrak p}\) preserves
that injection. This proves (11), without flat specialization or an
openness assertion.

Represent \(P\) by the idempotent \(E=\iota p_0\in M_N(R)\).
Applying (11) to \(E\) and \(1-E\) gives respectively
\(n_{\mathfrak p}\geq n_{\mathfrak m}\) and the reverse inequality.
Thus \(n_{\mathfrak p}=n_{\mathfrak m}\). Applied to
\(\iota d p_0\), it gives \(r_{\mathfrak p}\geq r_{\mathfrak m}\).
Consequently

$$
 n_{\mathfrak p}-r_{\mathfrak p}
       \leq n_{\mathfrak m}-r_{\mathfrak m}\leq k.                \tag{12}
$$

Right exactness identifies the Goldie rank of \(M/M\mathfrak pR\)
with \(n_{\mathfrak p}-r_{\mathfrak p}\). Its local count in the
stratified theorem is at most that integer plus one, and the remaining
prime-chain height is \(\dim(C/\mathfrak p)\leq j\). Every prime
lies in a maximal ideal, so (12) proves
\(b_X(M)\leq k+j+1\). Formula (1) follows.

## 5. Scope of the bound

The construction supplies uniform capacity \(t=\min t_{\mathfrak m}\)
in every block. It does not assert the optimal count for every varying
rank profile. The [semilocal comparison theorem](semilocal-projective-comparison.md)
retains separate component capacities and can give a sharper bound.

The [ordinary global generator bound](primitive-ore-generation.md)
has no central-dimension term. That numerical conclusion alone does
not remove \(j\) from the present marked comparison: here all affine
offsets and their simultaneous realization by endomorphisms must also
be retained. The exact global columns and prescribed-tail selection
provide those additional requirements.

The column construction itself needs no finite central dimension; that
hypothesis supplies the finite stratified cost used in (9). The argument
does not establish arbitrary-ordinal controlled lifting, comparison over
unrestricted noncentral prime spectra, or historical priority. Formal
verification and human review remain separate, as recorded in
[the live plan](../PLAN.md).
