# Relative rank exchange with simple Artinian residues

Integral rank corrections give localized generator counts, prescribed
affine generators and marked projective comparison over bounded matrix
residues. The proof uses a Noetherian space of rank tests; the original
ring need not be Noetherian. A free column costs the matrix size in each
residue, so the comparison bound records that cost explicitly.

## 1. Hypotheses and conclusions

Let \(R\) be a nonzero unital ring and let \(S\) be a multiplicative
set containing \(1\), consisting of elements regular on both sides and
satisfying the right Ore condition. Put \(T=RS^{-1}\), so \(R\)
embeds in \(T\). Let \(X\) be a nonempty Noetherian topological space,
and let

\[
 \rho_x:T\longrightarrow A_x=M_{g_x}(D_x)
\]

be surjective ring maps, where \(D_x\) is a division ring. Choose
positive integers \(w_x\) with \(w_xg_x\leq G\) for one finite integer
\(G\). All modules are right modules, matrices act on columns, and
products retain their written order. Write \(M_T=M\otimes_R T\),
\(M_x=M\otimes_R A_x\), and
\(\ell_x(V)=\operatorname{length}_{A_x}V\). Thus
\(\ell_x(A_x)=g_x\), while a simple \(A_x\)-module has length one.
An integral matrix has entries in \(R\). For such a matrix \(Q\), put
\(r_x(Q)=\ell_x(\operatorname{im}Q_x)\) and
\(\sigma_x(Q)=w_xr_x(Q)\). Assume:

* For every finite integral matrix \(Q\) and every integer \(i\),
  the locus \(\{x:\sigma_x(Q)\geq i\}\) is open.
* **Finite-family rank preservation.** For every finite family of integral
  matrices \(Q_j\), matching columns \(u_j\) and matching rows \(v_j\),
  there is one \(h\in S\) such that
  \[
   r_x(Q_j+u_jhv_j)\geq r_x(Q_j)\qquad\text{for every }x,j. \tag{1}
  \]

The weights are fixed at each point, so (1) equivalently preserves all
weighted ranks \(\sigma_x\). It is still the same finite-family
hypothesis. Neither the weights nor the matrix sizes need be locally
constant. All numerical bounds below use ordinary composition lengths;
the weights enter only termination and finite fibre extraction.
Taking \(w_x=1\) recovers ordinary composition-rank openness.

These hypotheses give the strict exchange lemma in Section 3. For the
module-generation conclusions also assume that every simple right
\(T\)-module factors through some \(\rho_x\). Then every finitely
generated right \(T\)-module \(N\) satisfies

\[
 \mu_T(N)=\max_x\left\lceil
       \frac{\ell_x(N\otimes_T A_x)}{g_x}\right\rceil,       \tag{2}
\]

where \(\mu_B(V)\) is the minimum number of generators of a finitely
generated right \(B\)-module, with \(\mu_B(0)=0\).

The integral conclusions use **right torsion compression**: for every
finitely generated right \(R\)-module \(C\) with \(C_T=0\), every
\(b\in C\) and every \(s\in S\), there is \(y\in C\) such that
\(C=(b+ys)R\). For a finitely generated right \(R\)-module \(M\), set

\[
 k(M)=\max_x\left\lceil\frac{\ell_x(M_x)}{g_x}\right\rceil.
\]

With this additional input, arbitrary \(\beta_i\in M\) and \(s_i\in S\)
admit corrections \(y_i\in M\) with

\[
 M=\sum_{i=1}^q(\beta_i+y_i s_i)R\qquad(q\geq k(M)+1).       \tag{3}
\]

For marked comparison additionally assume the saturation condition

\[
 S=\{r\in R:\rho_x(r)\text{ is a unit for every }x\}.         \tag{4}
\]

Let \(P\) be finitely generated projective and let \(d,a\) be its
\(R\)-linear endomorphisms. Put \(n_x=\ell_x(P_x)\), \(r_x=\ell_x(\operatorname{im}d_x)\),
\(t_x=\ell_x(\operatorname{im}(a_xd_x))>0\). For arbitrary prescribed
\(B_1,\ldots,B_m\in\operatorname{End}_R(P)\), there are endomorphisms
\(H_j,U_j\), including \(U_0\), with

\[
 \operatorname{id}_P=dU_0+\sum_{j=1}^m(B_j+H_ja)dU_j,
 \qquad m=\max_x\left\lceil\frac{n_x-r_x+g_x}{t_x}\right\rceil. \tag{5}
\]

The maximum is finite: a projective frame of size \(L\) gives
\(n_x\leq Lg_x\), and \(t_x\geq1\). No projectivity or splitting of
\(dP\) is assumed. Neither (2) nor (3) uses (4).

## 2. Finite separators in a right order

Fix a residue \(A=M_g(D)\), and write \(O=\rho_x(R)\) and
\(\Sigma=\rho_x(S)\). Surjectivity gives \(A=O\Sigma^{-1}\), with
unit denominators and common right denominators for finite lists.
Every nonzero two-sided ideal \(I\) of \(O\) meets \(\Sigma\).
Indeed \(IA\) is a nonzero finite-length right \(A\)-submodule of
\(A\). Left multiplication by \(s\in\Sigma\) preserves \(IA\) and
is injective, hence surjective. Thus \(s^{-1}IA=IA\), so \(IA\) is
stable under left multiplication by all of \(A\). Simplicity gives
\(IA=A\). Right-clearing an expression \(1=\sum i_j a_j\) then gives
\(s=\sum i_j b_j\in I\cap\Sigma\).

Consequently every nonzero right \(O\)-submodule of a right \(A\)-module
is faithful over \(O\): a nonzero annihilator would contain a unit from
\(\Sigma\), which cannot annihilate a nonzero element.

For every nonzero element \(\bar u\) of a right \(A\)-module there are
finitely many \(r_j\in O\), of matrix rank one over \(D\), such that

\[
 \bigcap_j\operatorname{Ann}_A(\bar u r_j)=0.                 \tag{6}
\]

Right-clear the matrix unit \(e_{11}\) to obtain \(r_0=e_{11}s\in O\)
of rank one. The nonzero ideal \(I=Or_0O\) acts nontrivially on the
faithful module \(\bar uO\); the nonzero module \(\bar uI\) is itself
faithful. For \(0\ne q\in A\), if every \(\bar u a r_0 bq\) vanished,
right-clearing \(q\) would give a nonzero element of \(O\) annihilating
\(\bar uI\). Thus some \(r=ar_0b\) satisfies \(\bar u rq\ne0\).
This \(r\) has rank exactly one. Starting from the right ideal \(A\),
intersect successively with \(\operatorname{Ann}_A(\bar u r)\), choosing
\(r\) against a nonzero member of the current intersection. Each step
is strict, and finite length makes the intersection zero after finitely
many steps. This proves (6) using only right fractions.

## 3. Strict exchange and termination

Suppose an integral matrix \(Q\) has, at a chosen \(x\), a kernel
vector \(w\), an integral column \(u\) whose class \(\bar u\) in
\(\operatorname{coker}Q_x\) is nonzero, and an integral row \(v\) with
\(v_xw\ne0\). Then some \(r\in R\) and \(h\in S\) give

\[
 Q'=Q+urhv,\qquad r_y(Q')\geq r_y(Q)\ \text{for every }y,
 \qquad r_x(Q')=r_x(Q)+1.                                   \tag{7}
\]

Lift the finite separators (6) to \(R\) and apply (1) to the family
\((Q,ur_j,v)\). The resulting single \(h\) preserves all these ranks.
Since \(h_xv_xw\ne0\), some \(j\) has
\(\bar u(r_j)_x h_xv_xw\ne0\). Choose that \(r_j\).

To check the strict increase, put \(e=e_{11}\in A_x\). The exact
functor \(V\mapsto Ve\) identifies composition length with dimension
over \(eA_xe=D_x\). On these vector spaces the correction has rank
at most one, since \((r_j)_x\) has matrix rank one. Its nonzero
cokernel class on \(w\) remains nonzero after multiplication by some
\(e_{i1}\), because \(1=\sum_i e_{i1}e_{1i}\). Thus a vector of the
old kernel is sent outside the old image. For a rank-one linear
correction \(ab\), such a vector shows that \(a\) belongs to the new
image and lies outside the old image. The identity \(Q=Q'-ab\) then
puts the old image inside the new one. The dimension increases exactly
one, proving (7); no nonzero singular matrix is inverted.

For a fixed matrix size with \(p\) rows, weighted ranks satisfy
\(0\leq\sigma_x(Q)\leq pw_xg_x\leq pG\).
For each threshold \(0\leq i<pG\), the closed sets
\(Z_i(Q)=\{x:\sigma_x(Q)\leq i\}\) decrease under (7).
At the chosen point the weighted rank increases by \(w_x>0\), so
the threshold \(i=\sigma_x(Q)<pG\) decreases strictly.
Each descending chain stabilizes by Noetherianity of \(X\).
There are finitely many threshold indices, so a sequence supplying (7)
at every failure must terminate.

The single common \(h\) in (1) is important: the separator is selected
after \(h\), since the element to be detected is \(h_xv_xw\). A
single-triple existential preservation assertion does not supply this
finite-family choice. When \(g_x=1\), the direct division-ring argument
in [relative rank exchange](relative-rank-exchange.md) needs only its
single-triple preservation hypothesis.

## 4. Finite fibre extraction and generator counts

Every submodule \(K\subset R^p\) has a finite list of elements whose
images span its image in \(A_x^p\) for every \(x\). For each finite
list \(H\) in \(K\), regard \(H\) as an integral column matrix. For
\(1\leq i\leq pG\), the open set

\[
 U_i=\bigcup_H\{x:\sigma_x(H)\geq i\}
\]

is quasi-compact, since \(X\) is Noetherian. Finitely many lists cover
each \(U_i\); combine their columns into \(J\). At a fixed \(x\),
let \(K[x]\) be the \(A_x\)-span of the image of \(K\) and put
\(l_x=\ell_x(K[x])\). Finite length supplies a finite list spanning
\(K[x]\). If \(l_x>0\), then \(x\in U_{w_xl_x}\), so the chosen
\(J\) satisfies \(w_xr_x(J)\geq w_xl_x\). Its image lies in
\(K[x]\); positivity of \(w_x\) gives equality of ordinary lengths
and hence equality of the submodules. If \(l_x=0\), equality is
immediate. This also applies to
submodules of a finite projective module through a split embedding in
\(R^p\). It asserts equality of residue images, not finite generation
of \(K\) or flatness of the residue maps.

Choose \(M=R^p/K\) and such a relation list \(J\). Right exactness gives
\(M_x=A_x^p/\operatorname{im}J_x\). Lift the prescribed \(\beta_i\)
to \(b_i\in R^p\), initialize \(z_i=0\) for \(i<q\), and form the
matrix \(Q\) with columns \(J\) and \(b_i+z_i s_i\), \(i<q\).
At a deficient fibre, the induced map \(A_x^{q-1}\to M_x\) has proper
image and domain length

\[
 (q-1)g_x\geq k(M)g_x\geq\ell_x(M_x).
\]

Its kernel therefore contains \(0\ne w=(w_i)\). Cancel the corrected
column combination by \(J_x\) to obtain a kernel vector \(\widetilde w\)
of \(Q_x\), with the same corrected coordinates. Choose \(w_i\ne0\)
and a standard column \(e_\alpha\) outside the image of \(Q_x\).
The integral row \(v\) with entry \(s_i\) at that corrected position
and zero elsewhere satisfies \(v_x\widetilde w=(s_i)_xw_i\ne0\).
Exchange (7) is realized by the permitted update
\(z_i\mapsto z_i+e_\alpha rh\). Termination yields full fibre rank.
Thus the first \(q-1\) corrected elements generate a submodule
\(L\subset M\) with \((M/L)_x=0\) everywhere.

These residues detect finitely generated \(T\)-modules. A nonzero such
module has a simple quotient factoring through some \(A_x\); this
quotient remains nonzero after tensoring with \(A_x\). Right exactness
therefore gives \((M/L)_T=0\). Right torsion compression applied in
\(M/L\) to \(\beta_q+L\) and \(s_q\) fills the final slot and proves
(3). For \(k(M)=0\), residue detection already gives \(M_T=0\); if
\(q=1\) there are no preliminary slots.

Without torsion compression, take zero offsets, unit tails and
\(q=k(M)+1\). The preliminary construction gives \(k(M)\) generators
of \(M_T\). Conversely, \(b\) generators imply
\(\ell_x(M_x)\leq bg_x\), giving the opposite bound. For arbitrary
finitely generated \(T\)-module \(N\), let \(M=\sum n_iR\subset N\)
for a finite \(T\)-generating list. The natural map \(M_T\to N\) is
onto and injective: a right fraction \(ms^{-1}\) mapping to zero has
\(m=0\) after multiplication by the unit \(s\). Tensor associativity
identifies its fibres, proving (2). The integer maxima used here exist
because any finite generating list bounds them and \(X\) is nonempty.

## 5. Pairing a whole free column

Assume (4). If a finite integral matrix \(M\) has
\(r_x(M)\geq g_x\) everywhere, there are an integral row \(b\) and
column \(v\) with \(c=bMv\in S\). Start \(v=0\), \(z=Mv\).
Where \(r_x(z)<g_x\), some column \(Me_j\) is outside its image,
and \(z_x:A_x\to A_x^p\) has nonzero kernel. Apply (7) with that
column and row \(1\), updating \(v\mapsto v+e_jrh\). Termination
makes every \(z_x\) injective.

Now start \(b=0\). Where \(bz\) has deficient rank, its image is a
proper right ideal of \(A_x\), so it does not contain \(1\). Choose
\(0\ne w\in\ker(bz)_x\). Injectivity of \(z_x\) makes some
\((z_i)_xw\ne0\). Apply (7) with column \(1\) and row \(z_i\),
updating \(b\mapsto b+rh e_i^t\). Termination makes \((bz)_x\) a
unit everywhere. Condition (4) gives \(c=bMv\in S\). This reserves
a free \(R\)-column of residue length \(g_x\), not a simple column.

## 6. Marked comparison with a distributed correction column

Use the data of (5), put \(\kappa_x=n_x-r_x\), and choose a projective
frame \(\iota:P\to R^L\), \(p_0:R^L\to P\), with \(p_0\iota=1\).
Let \(V=(dP)^m\subset P^m\), and let \(a^\Delta\) act componentwise.
Its residue span is \(V_x=(\operatorname{im}d_x)^m\). The image of
\(a_x^\Delta\) on that span has length
\(mt_x\geq\kappa_x+g_x\). Apply Section 5 to a finite generator
matrix for \(a^\Delta V\) in the diagonal frame. It supplies an actual
\(\xi=(\xi_j)\in V\) and an actual row
\(Z=(Z_j):P^m\to R\) with

\[
 c=Za^\Delta\xi=\sum_j Z_ja\xi_j\in S.                     \tag{8}
\]

Put \(K=V\cap\ker(Za^\Delta)\), without assuming it finitely
generated. Exact right Ore localization identifies its localization
with the kernel over \(T\). The map

\[
 E(v)=v-\xi c^{-1}Za^\Delta v
\]

projects \(V_T\) onto \(K_T\). At a residue, every vector of
\(V_x\cap\ker(Z_xa_x^\Delta)\) lifts to \(V_T\); applying \(E\)
preserves that residue, and right-clearing its value expresses it in
the span of actual \(K\). Hence the residue span \(\bar K_x\) equals
this kernel. The row \(Z_x\) maps \(a_x^\Delta V_x\) onto \(A_x\),
since its value on \(a_x^\Delta\xi_x\) is the unit \(c_x\). Therefore

\[
 \ell_x(a_x^\Delta\bar K_x)=mt_x-g_x\geq\kappa_x.            \tag{9}
\]

Section 4 extracts a finite list \(K_0\subset K\) spanning every
\(\bar K_x\). Write \(\pi:P\to M=P/dP\) and
\(\Psi_H(v)=\sum_j(B_j+H_ja)v_j\). Starting with \(H_j=0\), form
the integral matrix \(Q(H)\) of the images under \(\iota\) of a fixed
finite generator list of \(dP\) and the elements \(\Psi_H(K_0)\).

At a deficient fibre its column image has length less than \(n_x\).
Choose a semisimple complement \(W\) to the kernel of
\(a_x^\Delta\) on \(\bar K_x\). By (9), \(\ell_x(W)\geq\kappa_x\),
whereas the image of \(\pi_x\Psi_{H,x}|_W\) has length less than
\(\kappa_x\). Its kernel contains \(0\ne v=(v_j)\), and some
\(a_xv_j\ne0\). Choose a frame coordinate \(\beta\) detecting this
vector and a frame column \(p_0e_\alpha\) outside the current image.
Represent \(v\) using \(K_0\), and cancel \(\Psi_{H,x}(v)\) by the
\(dP\) list. This gives a kernel vector \(w\) for \(Q(H)_x\).

The integral change
\(H_j\mapsto H_j+p_0e_\alpha rh e_\beta^t\iota\) changes \(Q(H)\)
by \(urhv'\), where \(u=\iota p_0e_\alpha\) and \(v'\) is coordinate
\(\beta\) of \(\iota a\) on the \(j\)-th components of the \(K_0\)
list, zero on the \(dP\) list. Its value on \(w\) is nonzero. Thus
(7) applies, and termination gives full rank at every fibre.

The finite quotient \(C=M/\pi\Psi_H(K_0)R\) now has \(C_T=0\).
Apply torsion compression to the class of \(\pi\Psi_H(\xi)\) and
\(c\). Lift its correction to \(Y:R\to P\), and replace every
\(H_j\) by \(H_j+YZ_j\). The combined change on \(V\) is
\(YZa^\Delta\), zero on \(K_0\) and equal to \(Yc\) on \(\xi\).
The new images contain the previous \(K_0\)-image and generate its
quotient \(C\). Together with \(dP\) they generate \(P\). The resulting
epimorphism \(P^{m+1}\to P\) splits, proving (5).

The reserved column is distributed across all blocks. Individual
\(t_x\) may be smaller than \(g_x\); only the aggregate inequality
in (9) is used. If \(d\) is onto it already has a right inverse,
independently of this construction.

## 7. Matrix tensor families supply the hypotheses

Use the hypotheses of [tensor-content localization](tensor-content-generation.md#1-hypotheses-and-statements).
Thus \(k\) is an infinite field, \(A\) is a simple unital domain with
centre \(k\) and an element \(\tau\) transcendental over \(k\), and
\(C\) is a nonzero commutative Noetherian \(k\)-algebra. Assume
\(R_0=A\otimes_k C\) is right Noetherian and every closed fibre
\(A\otimes_k(C/\mathfrak m)\) is a domain. Let \(S_0\) consist of the
primitive elements, whose coefficients in a \(k\)-basis of \(A\)
generate the unit ideal of \(C\). The cited theorem gives regular full
right Ore \(S_0\), its right Noetherian localization \(T_0\), and the
exhaustive division residues \(D_{\mathfrak m}=\operatorname{Frac}(A\otimes_k(C/\mathfrak m))\).
For a fixed \(s\geq1\), put

\[
 R=M_s(R_0),\quad T=M_s(T_0),\quad X=\operatorname{Max}C,
 \quad A_{\mathfrak m}=M_s(D_{\mathfrak m}),\quad S=R\cap T^\times.
\]

Every matrix over \(T_0\) has the form \(V(uI_s)^{-1}\), with
\(V\in R\) and \(u\in S_0\), by common right denominators. Members
of \(S\) are regular in \(R\). Writing
\(q^{-1}r=V(uI_s)^{-1}\) gives \(r(uI_s)=qV\), proving that \(S\)
is right Ore with localization \(T\). No centrality of \(u\) is used.
Matrix Morita equivalence sends every simple \(T\)-module to a simple
\(T_0\)-module, so the displayed matrix residues exhaust the simples.
If an integral \(q\) is invertible in every residue, its finitely
generated cokernel over \(T\) vanishes by residue detection. Left
multiplication by \(q\) on \(T_T\) is therefore onto, and is injective
because a surjective endomorphism of a Noetherian module is injective.
Thus \(q\) is a unit in \(T\), proving (4).

Every \(q\in S\) is full. Matrix units identify \(RqR\) with
\(M_s(J)\), where \(J\) is generated by all entries of \(q\). The
coefficient-extraction argument in tensor-content localization identifies
\(J=IR_0\), where \(I\) is their collective content. A proper \(I\)
would lie in a maximal ideal \(\mathfrak m\) and make \(q_{\mathfrak m}=0\),
contrary to invertibility. Hence \(RqR=R\).

Flatten a block matrix over \(R\) into a scalar matrix over \(R_0\).
The Morita functor \(V\mapsto Ve_{11}\) identifies the composition
rank of its matrix residue with the division rank of its flattened
residue. [Uniform tensor rank preservation](tensor-rank-preservation.md)
therefore supplies open rank loci, giving the weighted hypothesis with
\(w_{\mathfrak m}=1\). It also proves (1), as follows.
For each triple \((Q_j,u_j,v_j)\), let \(U_{ji}\) be internal scalar
column \(i\) of the flattened \(u_j\), and \(V_{ji}\) internal scalar
row \(i\) of the flattened \(v_j\). Starting with
\(Q_j^{(0)}=\operatorname{flat}(Q_j)\), choose exponents successively:

\[
 Q_j^{(i)}=Q_j^{(i-1)}+U_{ji}\tau^{N_i}V_{ji},
 \qquad 1\leq i\leq s.
\]

At stage \(i\), the scalar theorem gives a threshold for each current
triple, valid at every closed fibre and all larger exponents. Choose
\(N_i\) above their finite maximum. Every stage preserves every rank.
With \(h=\operatorname{diag}(\tau^{N_1},\ldots,\tau^{N_s})\in S\),
ordered multiplication gives
\(Q_j^{(s)}=\operatorname{flat}(Q_j+u_jhv_j)\). This proves the exact
finite-family condition. It does not require one common exponent.
All structural hypotheses now hold with \(g_{\mathfrak m}=s\), so (2)
applies without a principal-dimension assumption.

For the integral conclusions, additionally require every nonzero
\(R_0/uR_0\), \(u\in S_0\), to have finite integer right
Gabriel--Rentschler Krull dimension. For \(q\in S\), right-clear its
inverse as \(q^{-1}=V(uI_s)^{-1}\). Then \(qV=uI_s\), so \(R/qR\)
is a quotient of \(R/(uI_s)R\). Under matrix Morita equivalence the
latter becomes \((R_0/uR_0)^s\); hence every selected nonzero
\(R/qR\) has finite integer dimension. The [relative full-Ore theorem](relative-full-ore-2026-10-30.md)
now applies to the right Noetherian ring \(R\), its infinite central
field and its regular full right Ore set \(S\). It supplies cyclicity
of finitely generated torsion modules. For a cyclic generator \(c\),
choose \(d\in S\) with \(cd=0\) and write \(b=cB\). Its identity
\(1=dU+(B+Ha)dV\) gives
\(c=(b+(cH)a)dV\) for every prescribed \(a\in S\). Thus (3) and (5)
apply as well, with right torsion compression proved in its prescribed
order. Scalar comparison and Morita transfer can yield sharper
bounds in this model; its role here is to supply the abstract inputs.

## 8. Semilocal right Ore localizations

Suppose \(R\) contains an infinite central field \(k\), and let
\(S\) be a multiplicative set containing \(1\), consisting of elements
regular on both sides and satisfying the right Ore condition. Put

\[
 T=RS^{-1},\qquad J=\operatorname{Jac}(T),\qquad
 T/J\cong\prod_{i=1}^h A_i,\qquad A_i=M_{g_i}(D_i),
 \quad 1\leq h<\infty.
\]

Assume right torsion compression for \(S\): every finitely generated
\(C\) with \(C_T=0\), every \(b\in C\) and every \(s\in S\)
admit \(y\in C\) with \(C=(b+ys)R\). Here each \(D_i\) is a
division ring and \(g_i\geq1\). For a finitely generated projective
\(P\) and \(d,a\in\operatorname{End}_R(P)\), write
\(P_i=P\otimes_R A_i\), and put

\[
 n_i=\operatorname{length}_{A_i}P_i,\quad
 r_i=\operatorname{length}_{A_i}(\operatorname{im}d_i),\quad
 t_i=\operatorname{length}_{A_i}(\operatorname{im}(a_i d_i))>0,
 \qquad
 m=\max_i\left\lceil\frac{n_i-r_i+g_i}{t_i}\right\rceil.
\]

**Corollary.** For arbitrary prescribed
\(B_1,\ldots,B_m\in\operatorname{End}_R(P)\), there are
\(H_1,\ldots,H_m,U_0,\ldots,U_m\) in that endomorphism ring with

\[
 \operatorname{id}_P=dU_0+\sum_{j=1}^m(B_j+H_ja)dU_j.       \tag{10}
\]

Neither left Ore nor Noetherianity of \(R\) is required. The column
cost is \(g_i\), including when \(0<t_i<g_i\).

To prove the corollary, first saturate the denominators. Set
\(\Omega=R\cap T^\times\). Units lift modulo \(J\): if \(z\in T\)
is a unit modulo \(J\), a lift \(y\) of its inverse has
\(zy,yz\in1+J\). Then \(y(zy)^{-1}\) is a right inverse and
\((yz)^{-1}y\) a left inverse of \(z\); they coincide. Consequently

\[
 \Omega=\{e\in R:\rho_i(e)\in A_i^\times\text{ for every }i\},
\]

where \(\rho_i:T\to A_i\) is the quotient projection.
The set \(\Omega\) is multiplicative, contains \(S\), and consists
of elements regular on both sides in \(R\). Given \(e\in\Omega\)
and \(r\in R\), write \(e^{-1}r=vs^{-1}\), with \(v\in R\),
\(s\in S\). Then \(rs=ev\), proving right Ore for \(\Omega\).
The map \(R\Omega^{-1}\to T\) is onto since \(S\subseteq\Omega\),
and injective since a fraction \(re^{-1}\) with zero image has
\(r=0\). Thus it has the same localization and torsion modules.

Compression extends with the prescribed offset and order. For
\(e\in\Omega\), write \(e^{-1}=vs^{-1}\), so \(ev=s\in S\).
Apply compression to offset \(bv\) and tail \(s\) to obtain

\[
 C=(bv+ys)R=((b+ye)v)R\subseteq(b+ye)R\subseteq C.
\]

Hence \(C=(b+ye)R\), exactly as required for \(\Omega\).

For completeness, a finite-dimensional central pencil over any division
ring has only finitely many parameters that lower rank. Indeed, let
\(U,V:E\to F\) be maps of finite-dimensional right \(D\)-spaces,
where \(k\subseteq Z(D)\), and suppose \(U\) injective. A left
inverse \(L\) gives \(L(U+\lambda V)=I+\lambda W\), with
\(W=LV\). For \(\lambda\in k^\times\), failure of injectivity
forces the central eigenvalue \(-\lambda^{-1}\) of \(W\).
Distinct central eigenspaces are independent: from
\(\sum_jx_j=0\), \(Wx_j=x_j\mu_j\) with distinct \(\mu_j\), apply
\(\prod_{j\ne i}(W-\mu_jI)\) to get
\(x_i\prod_{j\ne i}(\mu_i-\mu_j)=0\), hence \(x_i=0\).
There are therefore at most \(\dim_D E\) such eigenvalues. Zero is
not an exceptional parameter. For arbitrary \(Q:E\to F\), restrict
to a complement of \(\ker Q\) and obtain
\(\operatorname{rank}_D(Q+\lambda V)\geq\operatorname{rank}_D Q\)
outside a finite set.

Now take the finite discrete space \(X=\{1,\ldots,h\}\), weights
\(w_i=1\), and \(G=\max_i g_i\). It is Noetherian and all rank
loci are open. The central field \(k\) stays central in \(T\) and
embeds in each \(A_i\), where it acts by central scalar matrices.
For every finite family \((Q_j,u_j,v_j)\), the exact Morita functor
\((- )e_{11}\) in each \(A_i\) identifies composition ranks with
division-ring ranks. Apply the pencil result to
\(Q_{j,i}+\lambda u_{j,i}v_{j,i}\). Only finitely many scalars are
excluded over all \((i,j)\); an infinite \(k\) supplies one common
\(\lambda\in k^\times\). Then \(\lambda1_R\in\Omega\)
supplies the common element in (1). Membership in the original \(S\)
is unnecessary.

Every simple right \(T\)-module is killed by \(J\) and factors
through one \(A_i\). Saturation and torsion compression for
\(\Omega\) were proved above. Thus all hypotheses of (5) hold with
\(S\) replaced by \(\Omega\), giving (10). Its maximum is finite
because a projective frame of size \(L\) gives \(n_i\leq Lg_i\)
and \(t_i\geq1\).

This is the free-column case \(f=1\) of
[semilocal comparison](semilocal-projective-comparison.md#1-the-comparison-theorem).
That note's proof for a general idempotent \(f\), including a common
primitive column of cost one, retains its bilateral Ore and stated
torsion hypotheses. The corollary does not construct such a column.

## 9. Scope

The abstract consumers require no left Ore condition, central field or
Noetherianity of \(R\). Finite fibre extraction replaces finite relation
and kernel generators; bounded weighted capacities \(w_xg_x\), open
weighted rank loci and the Noetherian topology remain inputs to this
proof. The exchange
and pairing steps do not use exhaustive simple residues or torsion
compression; residue detection uses the former, and only the final
integral slot uses the latter. Saturation (4) is used to produce (8).

For \(g_x=1\), [the division-residue theorem](relative-rank-exchange.md)
has the weaker single-triple preservation input. Section 7 supplies a
concrete bounded matrix class. The abstract theorem itself requires no
global Morita presentation or lift of primitive idempotents; it retains
the stated finite-family input for general matrix residues.
That producer uses \(w_x=1\); no new geometric producer of weighted
rank openness is supplied here.

For normalized residue rank \(\varrho_x=\ell_x(M_x)/g_x\), (3) gives
\(\mu_R(M)\leq\max_x\lceil\varrho_x\rceil+1\). It does not give
\(\max_x(\lfloor\varrho_x\rfloor+1)\) at nonintegral ranks. Likewise (5)
pays \(g_x\) composition factors for one whole column. Primitive
cost-one compression, unbounded matrix sizes and unrestricted
prime-stratum gluing require further input; no such conclusions or
optimality claim follow from this argument.
