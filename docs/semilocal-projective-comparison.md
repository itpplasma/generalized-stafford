# Affine projective comparison over semilocal Ore localizations

One projective column handles the final torsion correction across finitely
many simple Artinian residue components. The other inputs in its block
lie in an exact dual kernel and are preserved by that correction. This
gives the maximum of the componentwise comparison bounds, even when
residue multiplicities vary and the projective module does not become
free after localization. Its cost is the composition length of one
explicitly chosen idempotent column in each component. Primitive columns
cost one; a larger column gives the same proof with its actual cost.

All modules are right modules, rings are unital, and products of maps mean
composition. An element is *regular* if multiplication by it is injective
on both sides.

## 1. The comparison theorem

Let \(R\) contain an infinite central field \(k\). Let \(S\) be a left
and right Ore denominator set of regular elements, containing \(1\) and
excluding \(0\), and put

$$
 T=R[S^{-1}]=S^{-1}R,\qquad
 J=\operatorname{Jac}(T),\qquad
 A=T/J\cong\prod_{i=1}^h A_i,
$$

where \(h\geq1\) is finite and each \(A_i\) is simple Artinian. Thus
\(T\) is semilocal with the displayed residue ring. Assume there is an
idempotent \(f\in T\) whose image \(f_i\) is nonzero in every
\(A_i\), and put

$$
 c_i=\operatorname{length}_{A_i}(f_iA_i)>0.
$$

For an \(R\)-module \(X\), write \(X_T=X\otimes_R T\),
\(X_A=X\otimes_R A\) and \(X_i=X\otimes_R A_i\). Ore localization
is exact; residue tensoring need only be right exact. Define

$$
 \mathcal E_f=
 \{e\in R:e=cfs\text{ in }T\text{ for some }c,s\in S\}.
$$

Assume the following prescribed-offset torsion property:

$$
 \begin{gathered}
 C_T=0,\quad C\text{ finitely generated},\quad b\in C,
 \quad e\in\mathcal E_f\\
 \Longrightarrow\quad C=(b+ye)R\text{ for some }y\in C.
 \tag{RTC$_f$}
 \end{gathered}
$$

**Theorem.** Let \(P\) be a finitely generated projective \(R\)-module,
and let \(d,a\in\operatorname{End}_R(P)\). Write \(d_i,a_i\) for
their induced endomorphisms of \(P_i\), and define composition lengths

$$
 n_i=\operatorname{length}_{A_i}P_i,\qquad
 r_i=\operatorname{length}_{A_i}(\operatorname{im}d_i),\qquad
 t_i=\operatorname{length}_{A_i}(\operatorname{im}(a_i d_i)).
$$

Suppose \(t_i\geq c_i\) for every \(i\), and set

$$
 \ell=\max_{1\leq i\leq h}
       \left\lceil\frac{n_i-r_i+c_i}{t_i}\right\rceil.
 \tag{1}
$$

For every prescribed \(B_1,\ldots,B_\ell\in\operatorname{End}_R(P)\),
there are \(H_1,\ldots,H_\ell,U_0,\ldots,U_\ell\) in the same
endomorphism ring such that

$$
 \operatorname{id}_P
    =dU_0+\sum_{j=1}^{\ell}(B_j+H_j a)dU_j.             \tag{2}
$$

Neither \(a\) nor \(d\) must be injective, and \(dP\) need not be
projective or split in \(P\). The integers \(n_i\) need not agree.
No Noetherianity, simplicity or semiprimality of \(R\) is used once
the localization and \(\mathrm{(RTC}_f\mathrm{)}\) are supplied.
The infinite central field is used in the simultaneous rank selection.

The choice of \(f\) records the column reserved for torsion absorption.
Taking \(f=1\) is always possible, but then its lengths \(c_i\) are the
matrix sizes of the \(A_i\), and the hypothesis requires \(t_i\geq c_i\).
A choice primitive in every component has \(c_i=1\); existence of that
sharper choice does not follow merely from semilocality. Since each
nonzero \(f_i\) is full in \(A_i\), \(TfT+J=T\). Thus \(TfT\)
contains a unit in \(1+J\), and \(f\) is full in \(T\). The full
corner has

$$
 \operatorname{Jac}(fTf)=fJf,\qquad
 fTf/fJf\cong\prod_i f_iA_if_i.
$$

The radical identity follows directly from quasi-regularity of \(fJf\)
and the semisimple corner quotient, or from the usual full-corner Morita
identity. The corner factors can be matrix rings; no division-ring
hypothesis on this corner is used. No other idempotents are lifted.

If each \(f_i\) is primitive, formula (1) becomes

$$
 \ell=\max_i\left\lceil\frac{n_i-r_i+1}{t_i}\right\rceil,
$$

requiring only \(t_i>0\). If \(f=1\), the torsion directions are
\(\mathcal E_f=S\), so the ordinary prescribed regular-tail torsion
property suffices, subject to the stated larger capacity requirement.
If all \(A_i\) are division rings, take \(f=1\); then
\(\mathcal E_f=S\), and the torsion hypothesis is the usual prescribed
regular-tail property. If \(T=M_s(L)\) for a local ring \(L\), take
\(f=E_{11}\). This recovers [matrix-local comparison](relative-local-projective-comparison.md)
under the additional field hypothesis used here. That predecessor also
has a field-free conditional formulation, which remains separate.

## 2. Residue orders and integral perturbations

Put \(\mathfrak p_i=\ker(R\to A_i)\) and
\(O_i=R/\mathfrak p_i\), viewed inside \(A_i\). The image \(S_i\)
of \(S\) consists of units of \(A_i\), hence regular elements of
\(O_i\). Reducing left and right fractions from \(T\) gives

$$
 A_i=O_i[S_i^{-1}]=S_i^{-1}O_i.
$$

Every regular \(b\in O_i\) is invertible in \(A_i\). Otherwise
there is \(0\ne v\in A_i\) with \(bv=0\). Write
\(v=xu^{-1}\), where \(x\in O_i\) and \(u\in S_i\). Then
\(x\ne0\) and \(bx=0\), a contradiction. These fraction descriptions
also give the Ore conditions for all regular elements: for regular
\(c\in O_i\), write \(c^{-1}b=xu^{-1}\), obtaining \(bu=cx\),
and use left fractions for the opposite condition. Consequently \(A_i\)
is the classical quotient of \(O_i\). The converse of Goldie's theorem
makes \(O_i\) prime Goldie; see
[Goodearl, *Ring Theory: Nonsingular Rings and Modules*, Corollary 3.36,
p.100](https://djvu.online/file/0mnHggtHsJJhA).
Primeness is not inferred merely from an embedding in \(A_i\).

Every nonzero \(O_i\)-submodule \(U\) of an \(A_i\)-module is
faithful over \(O_i\). Indeed a nonzero annihilator ideal \(I\) is
essential as a right ideal by primeness: for every nonzero right ideal
\(V\) and \(0\ne v\in V\), one has \(0\ne vI\subseteq V\cap I\).
Goldie's regular-element lemma puts a regular element in \(I\). This
is a unit of \(A_i\), so it cannot annihilate \(U\). The argument
requires no stability of \(U\) under inverse denominators.

It follows that, for a nonzero element \(u\) of an \(A_i\)-module and
\(0\ne q\in A_i\), some \(r\in R\) satisfies

$$
 u r q\ne0.                                          \tag{3}
$$

Otherwise right-clear \(q\) to a nonzero \(qs\in O_i\), with
\(s\in S_i\). It would annihilate the nonzero \(O_i\)-submodule
\(uO_i\), contradicting faithfulness. In (3), \(r\) acts through its
image in \(A_i\). In particular, \(q\) may be singular in the matrix
ring \(A_i\); it is never inverted.

## 3. One supported column with an exact integral dual

Regularity embeds \(P\) into its finite projective localization \(P_T\).
The inequality \(t_i\geq c_i\) supplies an injection
\(\beta_i:f_iA_i\to\operatorname{im}(a_i d_i)\), since finite
semisimple modules over the simple Artinian ring \(A_i\) are compared
by composition length. Projectivity of \(f_iA_i\) lifts this injection
through the surjection \(a_i d_i:P_i\to\operatorname{im}(a_i d_i)\)
to a map \(\alpha_i:f_iA_i\to P_i\). Set
\(v_i=\alpha_i(f_i)\); then \(v_i=v_if_i\) and
\(a_i d_i v_i=\beta_i(f_i)\). Combine these vectors in \(P_Af\),
lift to \(v\in P_Tf\), and put \(y_0=d_Tv\), so \(y_0=y_0f\).

The map \(fA\to P_A\) sending \(f\) to the residue of \(a_Ty_0\)
has components \(\beta_i\), so it is injective. Semisimplicity supplies
an \(A\)-linear retraction
\(\bar F:P_A\to fA\), with \(\bar F(a_Ty_0)=f\) modulo \(J\).
Projectivity of \(P_T\) lifts it through \(fT\to fA\) to
\(F_0:P_T\to fT\). The element

$$
 u_0=F_0(a_Ty_0)\in fTf,
 \qquad u_0\equiv f\pmod{fJf},
$$

is a unit of the unital corner \(fTf\). Left multiplication of values
by its corner inverse gives \(F:P_T\to fT\) with

$$
 F a_T y_0=f.                                        \tag{4}
$$

Its residue is \(\bar F\). Write \(v=ps_0^{-1}\), with \(p\in P\)
and \(s_0\in S\), and put \(x=d(p)=y_0s_0\in dP\).
Choose a split embedding \(\iota:P\to R^N\) with retraction
\(p_0:R^N\to P\). A common left denominator \(c\in S\) clears
the finite row \(F(p_0)_T\), giving the actual integral map

$$
 Z=(cF(p_0)_T)\iota:P\longrightarrow R,
 \qquad Z_T=cF,\qquad Zax=cfs_0=:e\in\mathcal E_f.    \tag{5}
$$

Left multiplication in the target is right-linear. The equality in (5)
holds in \(R\), using its embedding in \(T\). The element \(e\) may
be singular and is never inverted. The map \(fT\to y_0T\),
\(fq\mapsto y_0q\), is an isomorphism with retraction \(Fa_T\), by
(4). Thus the reserved column splits over \(T\). No splitting of
\(xR\) or \(dP\) over \(R\) is asserted.

## 4. An exact kernel with the required residue image

Put \(g=Za\) and \(K=dP\cap\ker g\). Exact localization gives

$$
 K_T=d(P_T)\cap\ker g_T=d(P_T)\cap\ker(Fa_T).
$$

On \(d(P_T)\), the formula

$$
 E(w)=w-y_0Fa_Tw                                    \tag{6}
$$

defines a \(T\)-linear projection onto \(K_T\), by (4). It preserves
\(d(P_T)\). For each \(i\), put

$$
 V_i=\operatorname{im}d_i,\qquad
 K_i=V_i\cap\ker(\bar F_i a_i).
$$

The image of \(K_T\) in \(P_A\) is exactly \(\prod_iK_i\).
Indeed lift a vector of that product to \(w\in d(P_T)\). Its dual
\(Fa_Tw\) belongs to \(fTJ\), so applying (6) changes \(w\) by an
element of \(P_TJ\) and preserves its residue. The reverse inclusion
is immediate. As \(K_T=K[S^{-1}]\), residues of actual elements of
\(K\) span the same \(A\)-submodule. This proves the required kernel
image without assuming flat residue reduction.

Moreover,

$$
 a_iK_i=(a_iV_i)\cap\ker\bar F_i.
$$

The restriction \(\bar F_i:a_iV_i\to f_iA_i\) is onto, since it takes
\(a_i y_0\) to \(f_i\). Therefore
\(\operatorname{length}_{A_i}(a_iK_i)=t_i-c_i\). By splitting the relevant
kernels over \(A_i\), choose semisimple submodules

$$
 \begin{gathered}
 W_i\subseteq V_i,\quad\operatorname{length}_{A_i}W_i=t_i,\\
 W'_i\subseteq K_i,\quad\operatorname{length}_{A_i}W'_i=t_i-c_i,
 \end{gathered}
$$

on which \(a_i\) is injective. These are residue test modules; no
projective lifts of them are used.

## 5. Simultaneous integral rank selection

Let \(M=P/dP\), with quotient map \(\pi:P\to M\). Right exactness
identifies \(M_i\) with \(\operatorname{coker}d_i\), of length
\(k_i=n_i-r_i\). For an integral tuple \(H=(H_1,\ldots,H_\ell)\),
define

$$
 \begin{aligned}
 \Psi_i(H):W_i^{\ell-1}\oplus W'_i&\longrightarrow M_i,\\
 (v_1,\ldots,v_\ell)&\longmapsto
       \sum_{j=1}^{\ell}\pi_i(B_{j,i}+H_{j,i}a_i)v_j.
 \end{aligned}                                       \tag{7}
$$

Its domain has length \(\ell t_i-c_i\geq k_i\). Some integral tuple
makes all these maps onto.

Choose a primitive idempotent \(\varepsilon_i\in A_i\), and put
\(D_i=\varepsilon_iA_i\varepsilon_i\), a division ring. These
idempotents are used only in the residue rings and need not lift to
\(T\). They are independent of the possibly nonprimitive \(f_i\).

Maximize the finite integer sum of the image lengths of \(\Psi_i(H)\)
over integral tuples. If component \(i\) has deficient image \(Q_i\),
its kernel contains a nonzero simple submodule. Choose a nonzero
\(v=(v_j)\) in its \(\varepsilon_i\)-part. Some \(a_i v_j\ne0\),
since the chosen restrictions of \(a_i\) are injective.

Use the projective frame \(\iota,p_0\) from Section 3. Some coordinate
\(q\in A_i\) of \(\iota_i(a_i v_j)\), say coordinate \(\beta\), is
nonzero. The elements \(\pi_i p_{0,i}(e_\alpha)\) generate \(M_i\),
where \(e_\alpha\) is a standard basis vector. Thus one has nonzero
image \(u\) in \(M_i/Q_i\). By (3), choose \(r\in R\) with
\(urq\ne0\). The integral endomorphism

$$
 Y=p_0E_{\alpha\beta}(r)\iota
$$

sends \(a_i v_j\), after applying \(\pi_i\), outside \(Q_i\).
Here \(E_{\alpha\beta}(r)\) is the matrix with entry \(r\) in that
position and all other entries zero. Vary only \(H_j\) by \(Y\),
and write \(G_i\) for the resulting variation in (7). Then
\(G_i(v)\notin Q_i\). Both \(v=v\varepsilon_i\) and \(G_i(v)\)
belong to their \(\varepsilon_i\)-parts, so the new nonzero quotient
class generates a simple submodule.

Apply the exact Morita functor \((- )\varepsilon_i\), whose scalar
division ring is \(D_i\); composition lengths become dimensions over
\(D_i\).
If \(\Psi_i(H)\) has image length \(b\), choose
\(w_1,\ldots,w_b\) in its \(\varepsilon_i\)-domain whose images form
a basis of \(Q_i\varepsilon_i\). The columns

$$
 \Psi_i(H)w_j+\lambda G_iw_j\ (1\leq j\leq b),\qquad G_iv
$$

are independent at \(\lambda=0\). They remain independent outside
finitely many central scalars. For \(\lambda\ne0\), their span lies
in \(\operatorname{im}(\Psi_i(H)+\lambda G_i)\varepsilon_i\), since
\((\Psi_i(H)+\lambda G_i)v=\lambda G_iv\). Thus its image length
increases. For every other component, restrict to preimages of a basis
of its current image; its length cannot decrease outside a finite set.

The pencil fact used here holds over any division ring: an injective
map with finite-dimensional domain admits a left inverse, reducing
failure of injectivity of its pencil to a central eigenvalue of a finite
matrix. Distinct central eigenspaces are independent. The field \(k\)
embeds centrally in every \(D_i\). Its infinitude and the finite number
of components supply one scalar avoiding all exceptional sets, contrary
to maximality. No openness of successful integral corrections or module
epimorphisms is assumed.

## 6. Preserve the selected images and absorb torsion

Fix a tuple \(H^0\) making (7) onto, and form the submodule of \(M\)

$$
 N=\sum_{j<\ell}\pi(B_j+H_j^0a)dP
        +\pi(B_\ell+H_\ell^0a)K.                     \tag{8}
$$

By Section 4 its image fills every \(M_i\). Thus \(C=M/N\) satisfies
\(C_A=0\). It is finitely generated, so Nakayama over \(T\), applied
to \(C_T/C_TJ=0\), gives \(C_T=0\). No finite generation of \(K\)
or \(N\) is needed, and Nakayama is not applied over \(R\).

Let \(b\in C\) be the class of \(\pi(B_\ell+H_\ell^0a)x\).
Property \(\mathrm{(RTC}_f\mathrm{)}\) with the element \(e\) in (5)
gives \(C=(b+ye)R\). Lift \(y\) to \(\widetilde y\in P\), let
\(Y_0:R\to P\) send \(1\) to \(\widetilde y\), and put

$$
 H_j=H_j^0\ (j<\ell),\qquad
 H_\ell=H_\ell^0+Y_0Z.                              \tag{9}
$$

The last correction is zero on \(aK\), since \(ZaK=0\). Hence every
image used in (8) remains exactly as before. On the reserved \(x\)-column
the correction is \(ye\), by (5), so the new column generates \(C\).
All the adjusted images together therefore generate \(M\). The map
\(P^{\ell+1}\to P\) with components \(d\) and
\((B_j+H_j a)d\) is onto. Projectivity of its target gives an integral
section, whose components \(U_j\) prove (2).

## 7. A finite-prime torsion criterion

The following sufficient hypotheses construct
\(\mathrm{(RTC}_f\mathrm{)}\). Suppose \(R\) is right Noetherian,
every nonzero \(R/sR\) for \(s\in S\) has finite integer right
Gabriel--Rentschler Krull dimension, and every element of

$$
 \mathcal A=R\setminus\bigcup_i\mathfrak p_i
$$

is full in \(R\), meaning that it generates the whole two-sided ideal.
Section 2 makes each \(\mathfrak p_i\) prime. Every denominator has
unit image in every \(A_i\), so it belongs to \(\mathcal A\) and is
full. For \(a\in\mathcal A\) and \(s\in S\), the element \(as\)
is again outside every prime and is full. Thus \(R(as)R\) meets \(S\).

There is also \(r\in R\) such that \(asra\in\mathcal A\).
Primeness gives a suitable \(r_i\) separately modulo each
\(\mathfrak p_i\), because \(a\) and \(as\) have nonzero residues.
Successive central linear pencils combine these finitely many choices.
A nonzero residue along a pencil can vanish at at most one central
scalar; a previously zero residue with nonzero new direction excludes
only scalar zero. Infinitude of \(k\) supplies the choices preserving
all earlier nonzero residues. No comaximality of these primes or
regularity of \(r\) is required.

These are precisely conditions (F) and (C) of
[source-class compression](bounded-torsion-compression.md).
Its [prescribed-coset conclusion](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example)
for full denominators gives \(C=(b+ye)R\) for every finitely generated
\(S\)-torsion \(C\), prescribed \(b\in C\), and \(e\in\mathcal A\).
Every \(e=cfs\in\mathcal E_f\) belongs to \(\mathcal A\): its residue
is a product of units with the nonzero \(f_i\) in every component.
This proves exactly \(\mathrm{(RTC}_f\mathrm{)}\), including its
possibly singular tails.

## 8. Bounds and the avoided lifting obstruction

Any identity with \(m\) terms gives \(n_i\leq mr_i\) for every \(i\).
With zero offsets it also gives \(n_i\leq r_i+(m-1)t_i\). In the
primitive-column case \(c_i=1\), if every \(t_i=r_i\), put
\(q=\max_i n_i/r_i\). The theorem gives
\(\lfloor q\rfloor+1\) terms; when \(q\) is nonintegral, this equals
the matching lower bound \(\lceil q\rceil\). At integer \(q\), an
additional term may be necessary. The bound is not asserted minimal
for every individual profile or affine datum. Integer equality criteria
for classical Goldie quotients are not transferred through a nonzero
localization radical.

Using only \(t_{\min}=\min_i t_i\),
\(k_{\max}=\max_i(n_i-r_i)\) and \(c_{\max}=\max_i c_i\) gives
the coarser bound \(\lceil(k_{\max}+c_{\max})/t_{\min}\rceil+1\)
terms. For primitive columns this is
\(\lceil(k_{\max}+1)/t_{\min}\rceil+1\), sometimes a larger bound.
Formula (1) retains the separate capacities and costs.

It also avoids lifting projective columns with variable residue support.
For the connected semilocal domain obtained from \(\mathbb Q[z]\) at
\((z)\) and \((z-1)\), the residue idempotent \((1,0)\) does not lift
to the ring. Finite projective modules there have constant rank, so a
projective column with ranks \((1,0)\) is unavailable. Here only one
column, supplied by the stated \(f\), splits over \(T\); all the other
submodules are used as residue tests inside an actual integral kernel.

The following finite order shows that a common primitive choice can
fail even though a larger column exists. Let \(B\) be the localization
of \(\mathbb Q[z]\) outside \((z)\cup(z-1)\), and put

$$
 T_*=
 \left\{\begin{pmatrix}a&zb\\zc&d\end{pmatrix}:a,b,c,d\in B\right\},
 \qquad p=z(z-1).
$$

This ring is finite free over the central Noetherian domain \(B\), so
is left and right Noetherian. Evaluation gives a surjection

$$
 \rho:T_*\longrightarrow\mathbb Q\times\mathbb Q\times M_2(\mathbb Q),
 \qquad \rho(t)=(t_{11}(0),t_{22}(0),t(1)),
$$

with kernel \(pM_2(B)\). For surjectivity, the preimage of
\((\alpha,\delta,\left(\begin{smallmatrix}u&v\\w&x\end{smallmatrix}\right))\)
is \(\left(\begin{smallmatrix}
\alpha+(u-\alpha)z&zv\\zw&\delta+(x-\delta)z
\end{smallmatrix}\right)\).
If \(j\) belongs to that kernel and \(t\in T_*\), then \(1-tj\)
evaluates to \(I_2\) at both points. Its determinant is a unit of
\(B\), and its adjugate still lies in \(T_*\). Thus \(1-tj\) is a
unit of \(T_*\), proving \(pM_2(B)\subseteq\operatorname{Jac}(T_*)\).
The semisimple quotient gives the reverse inclusion. Consequently

$$
 \operatorname{Jac}(T_*)=pM_2(B),\qquad
 T_*/\operatorname{Jac}(T_*)
   \cong\mathbb Q\times\mathbb Q\times M_2(\mathbb Q).
$$

If an idempotent \(f\in T_*\) were primitive and nonzero in all three
factors, then \(f(0)=I_2\). The element \(\det f\) is an idempotent
of the domain \(B\), so its value at zero forces \(\det f=1\).
Hence \(f\) is invertible and \(f^2=f\) gives \(f=I_2\), whose last
residue is not primitive. There is no common primitive choice. The
choice \(f=1\), with lengths \((1,1,2)\), remains available under the
corresponding capacity requirements.

This example obstructs automatic primitive lifting, not affine
comparison itself. In fact, when \(R=T\) is already semilocal, no torsion
remains and a stronger direct bound holds:

$$
 \ell=\max_i\left\lceil\frac{n_i-r_i}{t_i}\right\rceil,
 \qquad t_i>0.
$$

To see this, choose a complement \(W_i\) to the kernel of \(a_i\) on
\(\operatorname{im}d_i\). Maps from \(\ell\) copies of \(W_i\) onto
\(\operatorname{coker}d_i\) can be realized by residue endomorphisms
\(H_j\): subtract the fixed \(B_j\) maps, lift through \(P_i\) onto
the cokernel, and extend along the injection \(a_iW_i\to P_i\).
Projectivity lifts those endomorphisms to \(R\), Nakayama makes the
resulting integral map onto, and projectivity supplies its section.
This argument needs neither an infinite field nor a common idempotent;
\(\ell=0\) is allowed when every residue cokernel vanishes. It does
not supply the torsion correction for a proper Ore subring \(R\subset T\).

## 9. Semilocal Weyl coefficients

Let \(C\) be a nonzero commutative Noetherian semilocal
\(\mathbb Q\)-algebra, with maximal ideals
\(\mathfrak m_1,\ldots,\mathfrak m_h\), and let \(w\geq1\). Put

$$
 R=A_w(C),\qquad
 S=R\setminus\bigcup_i\mathfrak m_iR,\qquad
 D_i=\operatorname{Frac}(A_w(C/\mathfrak m_i)).
$$

The [primitive denominator structure](primitive-ore-generation.md#1-primitive-denominators)
and [semilocal residue calculation](primitive-ore-generation.md#4-sharp-global-generation)
give full regular right Ore denominators with
\(T/\operatorname{Jac}(T)=\prod_iD_i\). Equivalently, the denominator
set is the regular set modulo \((\operatorname{Jac}C)R\). This ideal
is generated by finitely many central elements; the classical
polycentral semiprime localization theorem applies, as stated in
[Ardakov--Brown, Section 3.6](https://arxiv.org/abs/math/0412401).
This does not infer that intersections of arbitrary Ore sets are Ore.
The Weyl anti-isomorphism fixing \(C,x_j\) and sending
\(\partial_j\) to \(-\partial_j\) preserves \(S\), and supplies left
Ore as well.

A Noetherian semilocal \(C\) has finite Krull dimension: its finitely
many maximal ideals have finite heights by the height theorem. The
Bernstein filtration consequently gives finite integer right Krull
dimension of every nonzero \(R/sR\). Full-Ore compression then supplies
\(\mathrm{(RTC}_f\mathrm{)}\) with \(f=1\), including its prescribed
offsets and tails; see
[torsion absorption](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example).
These checks allow singular and nonreduced coefficient rings. The
[tensor-content argument](tensor-content-generation.md) provides the
corresponding structural interpretation for more general scalar extensions.

Here \(c_i=1\). The theorem therefore applies to every finite projective
\(A_w(C)\)-module whose adjustable rank is positive in every closed
fiber. Compute its ranks by reducing to each closed Weyl fiber and then
tensoring with that fiber's quotient division ring.

For an exact two-point example, take \(C\) to be the localization of
\(\mathbb Q[z]\) outside \((z)\cup(z-1)\), and \(P=R^4\). Set

$$
 \begin{gathered}
 d=\operatorname{diag}(1,1,z,0),\quad
 a=\operatorname{diag}(1,z-1,z-1,0),\quad H=E_{41}+E_{32},\\
 U_0=\operatorname{diag}(1,1,1,0),\qquad U_1=E_{14}-E_{23}.
 \end{gathered}
$$

Then \(dU_0+HadU_1=I_4\). Indeed the second summand is
\(E_{44}-(z-1)E_{33}\). At the two fibers the pairs \((r_i,t_i)\)
are \((2,2)\) and \((3,1)\). Formula (1) gives three terms, whereas
the common-capacity bound gives four; this particular datum even admits
the displayed two-term certificate.

The same comparison holds for finite projective modules over
\(R=M_b(A_w(C))\), for any \(b\geq1\). To check the hypotheses, write
\(R_0=A_w(C)\), let \(S_0\) be its primitive denominator set above,
and take

$$
 S=\{sI_b:s\in S_0\},\qquad
 T=M_b(T_0),\quad T_0=R_0[S_0^{-1}],\qquad f=E_{11}.
$$

Regularity follows entrywise. The finite Ore equations for the entries
of a matrix admit a common right denominator in \(S_0\), and likewise
on the left; hence this is the stated matrix localization. Its residue
ring is \(\prod_i M_b(D_i)\), and \(f_i\) is primitive in every factor,
so again \(c_i=1\).
The residue-kernel primes are \(M_b(\mathfrak m_iR_0)\).

For a matrix outside their union, the collective Poincare–Birkhoff–Witt
(PBW) coefficients of all its entries generate \(C\): their ideal lies in
none of the finitely many maximal ideals. Matrix units extract its entries
into the generated two-sided ideal, and the Weyl coefficient-extraction
argument extracts all those coefficients. The matrix is therefore full.
Right Noetherianity and finite integer dimensions of the selected
principal quotients pass through matrix Morita equivalence from the
filtered ring \(R_0\) of finite Krull dimension. Section 7 consequently
supplies \(\mathrm{(RTC}_f\mathrm{)}\). The ranks in (1) are now
composition lengths over \(M_b(D_i)\), or equivalently dimensions after
applying \((- )E_{11}\); no freeness of the localized projective module
is required.

The comparison proof handles finitely many simple Artinian residue
components using the actual capacity of one chosen idempotent column.
It does not produce a primitive column in every semilocal ring, remove
the condition \(t_i\geq c_i\), or give independent ordinal controlled
lifting. General matrix residues over nonsemilocal centers remain outside
this proof; the separate [global tensor theorem](global-projective-comparison.md)
treats its stated division-fibre class. Bilateral Ore and the infinite
central field are retained. Historical priority, human review and formal
verification remain separate, as recorded in [the live plan](../PLAN.md).
