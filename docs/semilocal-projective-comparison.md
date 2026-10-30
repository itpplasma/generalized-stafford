# Affine projective comparison over semilocal Ore localizations

Several division-ring residue components can be handled with the maximum
of their individual comparison bounds. One column that splits after
localization is reserved for the final torsion correction. All other
columns used in its block lie in an exact dual kernel, so that correction
preserves them.
The residue ranks may vary between components, and the projective module
need not become free after localization.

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
 A=T/J\cong\prod_{i=1}^h D_i,
$$

where \(h\geq1\) is finite and each \(D_i\) is a division ring. Thus
\(T\) is semilocal with the displayed residue ring. For an \(R\)-module
\(X\), write \(X_T=X\otimes_R T\) and \(X_i=X\otimes_R D_i\).
Ore localization is exact; residue tensoring need only be right exact.
Assume the following prescribed-offset torsion property:

$$
 \begin{gathered}
 C_T=0,\quad C\text{ finitely generated},\quad b\in C,
 \quad s\in S\\
 \Longrightarrow\quad C=(b+ys)R\text{ for some }y\in C.
 \tag{RTC}
 \end{gathered}
$$

**Theorem.** Let \(P\) be a finitely generated projective \(R\)-module,
and let \(d,a\in\operatorname{End}_R(P)\). Write \(d_i,a_i\) for
their induced endomorphisms of \(P_i\), and put

$$
 n_i=\dim_{D_i}P_i,\qquad
 r_i=\operatorname{rank}_{D_i}d_i,\qquad
 t_i=\operatorname{rank}_{D_i}(a_i d_i).
$$

Suppose \(t_i>0\) for every \(i\), and set

$$
 \ell=\max_{1\leq i\leq h}
       \left\lceil\frac{n_i-r_i+1}{t_i}\right\rceil.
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
No Noetherian hypothesis is used once the localization and
\(\mathrm{(RTC)}\) are supplied. The infinite central field is used
in the finite simultaneous rank selection below.

For \(h=1\), this recovers the scalar-local case of
[relative comparison](relative-local-projective-comparison.md), with
the field hypothesis retained here. The present theorem treats several
components without adding one term for each component.

## 2. One integral column with an exact dual

Choose \(v\in P_T\) whose image under \(a_Td_T\) has nonzero residue
in every \(P_i\). Such a vector exists: choose a preimage of a nonzero
vector in each \(\operatorname{im}(a_i d_i)\), combine these vectors in
\(P\otimes_R A\cong\prod_i P_i\), and lift to \(P_T\). Write
\(v=ps^{-1}\), with \(p\in P\) and \(s\in S\), and set \(x=d(p)\).
Then \(x\in dP\), and each \(a_i x_i\ne0\), since the residue of \(s\)
is a unit in every \(D_i\).

There is an \(A\)-linear map \(\bar F:P\otimes_R A\to A\) sending
the residue of \(ax\) to \(1_A\): choose a functional separately in
each finite-dimensional \(D_i\)-space. Projectivity of \(P_T\) lifts
the resulting map \(P_T\to A\) through \(T\to A\) to a map
\(F_0:P_T\to T\). The element \(u_0=F_0(ax)\) belongs to \(1+J\),
so is a unit. Left multiplication in the target gives
\(F=u_0^{-1}F_0\), with \(Fax=1\).

Choose a split embedding \(\iota:P\to R^N\) with retraction
\(p_0:R^N\to P\). A common left denominator \(c\in S\) clears the
finite row \(F(p_0)_T\) into \(R\). Hence the integral map

$$
 Z=(cF(p_0)_T)\iota\in\operatorname{Hom}_R(P,R)
 \quad\text{satisfies}\quad Zax=c.                    \tag{3}
$$

Left multiplication by \(c\) in the target is right \(R\)-linear.
This construction uses only one dual map, and it requires no integral
basis of \(P\).

## 3. An exact kernel with the required residue image

Put \(g=Za\) and \(K=dP\cap\ker g\). Exact localization gives
\(K_T=d(P_T)\cap\ker g_T\). On \(d(P_T)\), the formula

$$
 E(w)=w-xc^{-1}g_T(w)                                \tag{4}
$$

defines a \(T\)-linear projection onto \(K_T\), by (3). It preserves
\(d(P_T)\) because \(x\in dP\).

For each \(i\), set \(V_i=\operatorname{im}d_i\) and
\(K_i=V_i\cap\ker(Z_i a_i)\). The image of \(K_T\) in
\(P\otimes_R A\) is exactly \(\prod_i K_i\). Indeed, lift a vector
of that product to \(w\in d(P_T)\) and apply (4). Since the residue
of \(g_T(w)\) is zero, the subtracted term lies in \(P_TJ\), and the
residue is unchanged. The reverse inclusion follows from \(g_TK_T=0\).
As \(K_T=K[S^{-1}]\), the residues of actual vectors of \(K\) span
each \(K_i\) over \(D_i\). This argument does not assume that residue
tensoring preserves arbitrary kernels.

The functional \(Z_i\) is onto on \(a_i(V_i)\), since its value at
\(a_i x_i\) is the nonzero scalar \(c_i\). Consequently
\(\dim_{D_i}a_i(K_i)=t_i-1\). Choose subspaces

$$
 W_i\subseteq V_i,\quad\dim W_i=t_i,\qquad
 W'_i\subseteq K_i,\quad\dim W'_i=t_i-1,
$$

on which \(a_i\) is injective, by choosing complements to its kernels.
These are residue test subspaces; no projective lifts of them are used.

## 4. Simultaneous integral rank selection

Let \(M=P/dP\), with quotient map \(\pi:P\to M\). Right exactness
identifies \(M_i\) with \(\operatorname{coker}d_i\), of dimension
\(k_i=n_i-r_i\). For an integral tuple \(H=(H_1,\ldots,H_\ell)\),
define

$$
 \begin{aligned}
 \Psi_i(H):W_i^{\ell-1}\oplus W'_i&\longrightarrow M_i,\\
 (v_1,\ldots,v_\ell)&\longmapsto
       \sum_{j=1}^{\ell}\pi_i(B_{j,i}+H_{j,i}a_i)v_j.
 \end{aligned}                                       \tag{5}
$$

Its domain has dimension \(\ell t_i-1\geq k_i\). Some integral tuple
makes all these maps onto.

To prove this, maximize \(\sum_i\operatorname{rank}\Psi_i(H)\) over
integral tuples; the possible values form a finite nonempty set of
integers. If component \(i\) has deficient image \(Q_i\), its domain
dimension gives a nonzero \(v=(v_j)\in\ker\Psi_i(H)\). Some
\(a_i v_j\ne0\), since all the chosen restrictions of \(a_i\) are
injective.

Use the projective frame \(\iota,p_0\) from Section 2. A coordinate
\(\beta\) of \(\iota_i(a_i v_j)\) is nonzero. Since the vectors
\(\pi_i p_{0,i}(e_\alpha)\) span \(M_i\), choose \(\alpha\) whose
vector lies outside \(Q_i\). Here \(e_\alpha\) is a standard basis
vector, and \(E_{\alpha\beta}\) is the corresponding matrix unit.
The integral endomorphism

$$
 Y=p_0E_{\alpha\beta}\iota
$$

sends \(a_i v_j\), after applying \(\pi_i\), outside \(Q_i\): its
image is \(\pi_i p_{0,i}(e_\alpha)\) times a nonzero right scalar
of \(D_i\). Vary only \(H_j\) by \(Y\), and write \(G_i\) for the
resulting variation in (5). Thus \(G_i(v)\notin Q_i\).

The following finite pencil argument increases this rank and preserves
all the others. If \(F\) has rank \(b\), \(Fv=0\), and
\(Gv\notin\operatorname{im}F\), choose \(w_1,\ldots,w_b\) whose
\(F\)-images form a basis of that image. The columns

$$
 Fw_j+\lambda Gw_j\ (1\leq j\leq b),\qquad Gv
$$

form an injective pencil at \(\lambda=0\). They remain independent
outside finitely many central scalars. For \(\lambda\ne0\), their
span lies in \(\operatorname{im}(F+\lambda G)\), since
\((F+\lambda G)v=\lambda Gv\). Thus that rank increases. In every
other component, restrict the pencil to preimages of a basis of its
current image; its rank cannot decrease outside a finite set.

The pencil fact used here holds over any division ring: an injective
map with finite-dimensional domain admits a left inverse, reducing
failure of injectivity of its pencil to a central eigenvalue of a finite
matrix. Distinct central eigenvalues have independent eigenvectors.
The field \(k\) embeds centrally in every \(D_i\). Its infinitude and
the finite number of components therefore supply one scalar avoiding
all the exceptional sets. This contradicts maximality and proves the
claim. Only finite residue rank tests are used in this argument.

## 5. Preserve the selected images and absorb torsion

Fix a tuple \(H^0\) making (5) onto, and form the submodule of \(M\)

$$
 N=\sum_{j<\ell}\pi(B_j+H_j^0a)dP
        +\pi(B_\ell+H_\ell^0a)K.                     \tag{6}
$$

By Section 3 its image fills every \(M_i\). Thus \(C=M/N\) satisfies
\(C\otimes_R A=0\). It is finitely generated, so Nakayama over \(T\)
gives \(C_T=0\). No finite generation of \(K\) or \(N\) is needed.

Let \(b\in C\) be the class of \(\pi(B_\ell+H_\ell^0a)x\).
Property \(\mathrm{(RTC)}\) with the tail \(c\in S\) gives
\(C=(b+yc)R\). Lift \(y\) to \(\widetilde y\in P\), let
\(Y_0:R\to P\) send \(1\) to \(\widetilde y\), and put

$$
 H_j=H_j^0\ (j<\ell),\qquad
 H_\ell=H_\ell^0+Y_0Z.                              \tag{7}
$$

The last correction is zero on \(aK\), since \(ZaK=0\). Hence every
image used in (6) remains exactly as before. On the reserved \(x\)-column
the correction is \(yc\), by (3), so the new column generates \(C\).
All the adjusted images together therefore generate \(M\). The map
\(P^{\ell+1}\to P\) with components \(d\) and
\((B_j+H_j a)d\) is onto. Projectivity of its target gives an integral
section, whose components \(U_j\) prove (2).

## 6. Bounds and the avoided lifting obstruction

Any identity with \(m\) terms gives \(n_i\leq mr_i\) for every \(i\).
With zero offsets it also gives \(n_i\leq r_i+(m-1)t_i\). If every
\(t_i=r_i\), put \(q=\max_i n_i/r_i\). The theorem gives
\(\lfloor q\rfloor+1\) terms; when \(q\) is nonintegral, this equals
the matching lower bound \(\lceil q\rceil\). At integer \(q\), an
additional term may be necessary. The bound is not asserted minimal
for every individual profile or affine datum.

Using only \(t_{\min}=\min_i t_i\) and
\(k_{\max}=\max_i(n_i-r_i)\) would instead give
\(\lceil(k_{\max}+1)/t_{\min}\rceil+1\) terms, sometimes a larger
bound. The proof retains the separate capacities in (1).

It also avoids lifting projective columns with variable residue support.
For the connected semilocal domain obtained from \(\mathbb Q[z]\) at
\((z)\) and \((z-1)\), the residue idempotent \((1,0)\) does not lift
to the ring. Finite projective modules there have constant rank, so a
projective column with ranks \((1,0)\) is unavailable. Here only the
single reserved column splits over \(T\); all the other subspaces are
used as residue tests inside an actual integral kernel.

## 7. Semilocal Weyl coefficients

Let \(C\) be a nonzero commutative Noetherian semilocal
\(\mathbb Q\)-algebra, with maximal ideals
\(\mathfrak m_1,\ldots,\mathfrak m_h\), and let \(w\geq1\). Put

$$
 R=A_w(C),\qquad
 S=R\setminus\bigcup_i\mathfrak m_iR,\qquad
 D_i=\operatorname{Frac}(A_w(C/\mathfrak m_i)).
$$

The [primitive denominator structure](primitive-ore-generation.md#1-primitive-denominators)
and [semilocal residue calculation](primitive-ore-generation.md#4-sharp-semilocal-generation)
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
\(\mathrm{(RTC)}\), including its prescribed offsets and tails; see
[torsion absorption](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example).
These checks allow singular and nonreduced coefficient rings. The
[tensor-content argument](tensor-content-generation.md) provides the
corresponding structural interpretation for more general scalar extensions.

The theorem therefore applies to every finite projective \(A_w(C)\)-module
whose adjustable rank is positive in every closed fiber. Compute its
ranks by reducing to each closed Weyl fiber and then tensoring with
that fiber's quotient division ring.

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

The comparison proof handles finitely many division-ring residue
components. It does not establish marked gluing over nonsemilocal
centers, general matrix-valued residue factors, or independent ordinal
controlled lifting. The infinite central field is retained. Historical
priority, human review and formal verification remain separate, as
recorded in [the live plan](../PLAN.md).
