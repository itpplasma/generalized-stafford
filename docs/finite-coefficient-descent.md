# Generation and full Ore localization over arbitrary centres

Let \(C\) be any nonzero commutative \(\mathbb Q\)-algebra, \(B\) an Azumaya
\(C\)-algebra, and \(R=A_n(B)\), with \(n\geq1\). Closed coefficient fibres
determine the number of generators after full right Ore localization; before
localization one additional generator suffices, and this bound is sharp.
Neither \(C\) nor \(R\) is required to be Noetherian. The same conclusions hold
for a fixed simple nondegenerate quantum torus over its fixed coefficient field.
The proof below deduces these assertions from the finite-type graded theorem;
it does not assert a principal-quotient dimension theorem over arbitrary \(C\).

## 1. Scope and statements

Here is the precise abstract scope used in the proof. Let \(k\) be an infinite
field and \(A\) a nonzero simple unital \(\mathbb Z\)-graded \(k\)-algebra with
centre \(k\). Fix a nonzero homogeneous \(\tau\in A\) of positive degree. Assume:

1. \(A_L=A\otimes_kL\) is a domain for every field extension \(L/k\).
2. \(A\otimes_kE\) is right Noetherian for every finitely generated commutative
   \(k\)-algebra \(E\).
3. For every nonzero such \(E\), every Azumaya \(E\)-algebra \(B_E\), and
   \(R_E=A\otimes_kB_E\), each nonzero selected quotient \(R_E/uR_E\) has finite
   integer right Gabriel--Rentschler module Krull dimension, where \(u\) is
   invertible in every closed-fibre classical quotient of \(R_E\).
   Write \(\operatorname{Kdim}\) for this module dimension.

These are finite-type assumptions on the fixed algebra \(A\). The
[graded Azumaya theorem](graded-azumaya-generation.md#1-hypotheses-and-conclusions)
then applies at every such model: it supplies regular full right Ore denominators,
finite full-image packing, exhaustive closed residues, exact localized generation,
and its integral, affine and marked conclusions. In particular, finite full-image
packing says that a finite row spanning every closed quotient has a right linear
combination in that model's denominator set. We use this theorem as an input,
with its attributed Gaussian, Artinian exchange and relative compression arguments.
The structural conclusions, exact localized count and sharpness use only
assumptions 1--2 and the graded data; they do not use assumption 3 or the
infinite-field premise. Those extra premises supply the integral conclusions.

Let now \(C\) be any nonzero commutative \(k\)-algebra, \(B\) an Azumaya
\(C\)-algebra, and \(R=A\otimes_kB\). Azumaya means étale locally a positive-size
matrix algebra. Its degree \(s(\mathfrak p)\), the square root of its locally
free rank, has finitely many values. All modules are right modules; finite means
finitely generated. Matrices act on columns on the left. For each prime
\(\mathfrak p\) put \(F_{\mathfrak p}=R\otimes_C\kappa(\mathfrak p)\), where
\(\kappa(\mathfrak p)\) is its residue field. These are simple right Goldie rings
by Section 2. Write their classical right quotients as
\(Q_{\mathfrak p}=M_{g_{\mathfrak p}}(D_{\mathfrak p})\), with \(D_{\mathfrak p}\)
a division ring. Length means composition length; thus \(Q_{\mathfrak p}\) has
right length \(g_{\mathfrak p}\). For maximal \(\mathfrak m\) define
\[
 U=\{u\in R:u\text{ maps to a unit of every }Q_{\mathfrak m}\},\qquad
 k(M)=\max_{\mathfrak m\in\operatorname{MaxSpec}C}
 \left\lceil\frac{\operatorname{length}_{Q_{\mathfrak m}}
 (M\otimes_RQ_{\mathfrak m})}{g_{\mathfrak m}}\right\rceil.
\]
The maximum exists: a module with \(p\) generators has each ceiling in
\(\{0,\ldots,p\}\), and nonzero \(C\) has a maximal ideal. Write \(\mu_S(V)\)
for the least number of generators of a finite right \(S\)-module.

**Theorem.** The set \(U\) is multiplicative, regular on both sides, full
(\(RuR=R\) for every \(u\in U\)), and right Ore. Its localization \(T=RU^{-1}\)
has surjections \(T\to Q_{\mathfrak m}\) with kernels \(\mathfrak mT\), and every
simple right \(T\)-module factors through one of them. For finite modules,
\[
 k(M)\leq\mu_R(M)\leq k(M)+1,\qquad
 \mu_T(N)=\max_{\mathfrak m}\left\lceil
 \frac{\operatorname{length}_{Q_{\mathfrak m}}(N\otimes_TQ_{\mathfrak m})}
 {g_{\mathfrak m}}\right\rceil.                                      \tag{1}
\]
For every \(q\geq k(M)+1\), prescribed \(\beta_i\in M\) and \(a_i\in U\)
admit \(z_i\in M\) such that
\[
 M=\sum_{i=1}^q(\beta_i+z_i a_i)R.                                  \tag{2}
\]
For a finite projective \(P\), endomorphisms \(d,a\), and each maximal
\(\mathfrak m\), put \(P_{\mathfrak m}=P\otimes_RQ_{\mathfrak m}\) and
\[
 n_{\mathfrak m}=\operatorname{length}P_{\mathfrak m},\quad
 r_{\mathfrak m}=\operatorname{length}\operatorname{im}d_{\mathfrak m},\quad
 t_{\mathfrak m}=\operatorname{length}\operatorname{im}(a_{\mathfrak m}d_{\mathfrak m}).
\]
If all \(t_{\mathfrak m}>0\), set
\[
 \ell=\max_{\mathfrak m}\left\lceil
 \frac{n_{\mathfrak m}-r_{\mathfrak m}+g_{\mathfrak m}}{t_{\mathfrak m}}
 \right\rceil.
\]
Every prescribed \(b_1,\ldots,b_\ell\in\operatorname{End}_R(P)\) admits
endomorphisms \(h_j,v_j\), including \(v_0\), satisfying the ordered identity
\[
 \operatorname{id}_P=dv_0+\sum_{j=1}^{\ell}(b_j+h_j a)dv_j.             \tag{3}
\]
No splitting or projectivity of \(dP\) is assumed. The whole-free-column cost
\(g_{\mathfrak m}\) and each ceiling are retained. The upper bound in (1) is
attained at every nonnegative integer value of \(k(M)\), as proved in Section 8.

## 2. Field quotients and invariant normalized lengths

Simplicity and \(Z(A)=k\) imply coefficient extraction: on the simple
\(A\)-bimodule \(A\), the endomorphism ring is \(k\); a finite independent
list can therefore be assigned arbitrary values by a finite sum of left and
right multiplications. Indeed a proper cyclic submodule of a finite direct
sum of copies of this simple module would have a nonzero scalar-coordinate
map to \(A\) annihilating it, contradicting independence. Applied to tensor
ideals, extraction proves \(A_L\) and \(F_L=A_L\otimes_LB_L\) simple for every
field extension \(L/k\) and central simple \(L\)-algebra \(B_L\).

Every two nonzero elements of \(A_L\) lie in \(A\otimes_kE\) for a finite-type
subalgebra \(E\subset L\). This is a right Noetherian domain by assumptions
1--2 and its injection into \(A_L\). Its right Ore equation remains a nonzero
Ore equation in \(A_L\). Thus \(A_L\) is a right Ore domain, even when no
Noetherianity over the possibly infinitely generated field \(L\) is known.

Let \(s\) be the degree of \(B_L\), and choose a finite separable splitting
field \(L'/L\). Then \(F_L\otimes_LL'=M_s(A_{L'})\) is right
Goldie. A direct sum of nonzero right ideals of \(F_L\) stays direct and
nonzero after field extension, so has at most \(s\) summands. Expansion in
an \(L\)-basis of \(L'\) gives, for every subset \(S\subset F_L\),
\[
 \operatorname{ann}_{F_L\otimes_LL'}(S\otimes1)
   =\operatorname{ann}_{F_L}(S)\otimes_LL'.
\]
Ascending right-annihilator chains therefore stabilize by faithful extension.
Goldie's theorem gives a simple Artinian quotient \(Q_L=M_{g_L}(D_L)\).
For these standard tensor-simplicity, splitting and Goldie facts see
[Artin, III.1.8, III.9.1 and II.6.7](https://ocw.mit.edu/courses/18-706-noncommutative-algebra-spring-2023/mit18_706_s23_notes_by_michael_artin.pdf).

For any extension \(K/L\), field-flatness preserves both multiplication
injections of each regular element of \(F_L\). It remains regular in \(F_K\),
giving an injection \(Q_L\hookrightarrow Q_K\). The \(g_L\) equivalent primitive
orthogonal idempotents have nonzero, orthogonal, equivalent images summing
to one in \(Q_K\).
Their right ideals have a common positive length \(w\), whence \(g_K=g_Lw\).
Extension from semisimple \(Q_L\) is exact and multiplies every finite length
by \(w\). Consequently
\[
 \frac{\operatorname{length}_{Q_K}(V\otimes_{Q_L}Q_K)}{g_K}
   =\frac{\operatorname{length}_{Q_L}V}{g_L}.                         \tag{4}
\]
This preserves normalized matrix-image and cokernel lengths, and agrees by
associativity with extending the coefficient field first. On splitting
\(B_L\), it gives \(g_L\mid s\); flattened division-ring matrix rank is
\((s/g_L)\operatorname{length}_{Q_L}\operatorname{im}H\). The integer \(g_L\)
itself need not be invariant, and no extended division ring is asserted to
remain a division ring.

## 3. Faithful finite coefficient models

Represent \(B\), as a finite projective \(C\)-module, by \(eC^N\), \(e^2=e\).
Retain the finite matrix coefficients of its multiplication, unit and inverse
of the canonical map
\[
 B\otimes_CB^{\mathrm{op}}\longrightarrow\operatorname{End}_C(B),\qquad
 b\otimes c\longmapsto(x\longmapsto bxc).
\]
All source and target modules are finite projective summands of finite free
modules, so this includes finite coordinates of every map and its identities.
Also retain a finite certificate \(\sum_j\lambda_j(p_j)=1\), with \(p_j\in B\)
and \(\lambda_j\in\operatorname{Hom}_C(B,C)\). It exists because the evaluation
ideal localizes to the unit ideal wherever \(B\) has positive rank, hence is
contained in no maximal ideal. This certificate ensures faithfulness after descent.

Let \(C_0\subset C\) be the actual finite-type \(k\)-subalgebra generated by
these coefficients. Every retained identity holds in \(C_0\), by injectivity.
They define a faithful finite projective algebra \(B_0\) with invertible
canonical map, and \(B_0\otimes_{C_0}C=B\). Decompose \(\operatorname{Spec}C_0\)
into its finitely many clopen constant-rank loci. On each, apply the Noetherian
constant-rank canonical-map criterion [Artin, III.12.1(iv)](https://ocw.mit.edu/courses/18-706-noncommutative-algebra-spring-2023/mit18_706_s23_notes_by_michael_artin.pdf).
Thus \(B_0\) is Azumaya, allowing varying degree as in the
[étale-local definition](https://stacks.math.columbia.edu/tag/0A2J).
This explicit construction is consistent with the finite-presentation limit
principle of [Stacks, Lemma 10.127.6](https://stacks.math.columbia.edu/tag/00QL).

For every finite-type \(C_0\subset E\subset C\), put
\(B_E=B_0\otimes_{C_0}E\) and \(R_E=A\otimes_kB_E\). Projectivity of \(B_0\)
makes \(B_0\otimes_{C_0}E\to B_0\otimes_{C_0}C\) injective; tensoring over \(k\)
gives \(R_E\hookrightarrow R\). Every prescribed finite family of elements
or matrices can be included by adjoining its finite coefficients to \(E\).
The ring \(R_E\) is right Noetherian: it is finite as a right
\(A\otimes_kE\)-module, and its right ideals are submodules over that ring.
No flatness of \(C\) over \(E\) is used. A projective \(P=eR^L\) and finitely
many endomorphisms descend by including their corner matrices: all idempotent
and corner equations already hold over the embedded model.

## 4. All-prime rank openness and good-open forcing

For a finite matrix \(H\) over \(R_E\), set
\(\rho_H(\mathfrak p)=\operatorname{length}_{Q_{\mathfrak p}}
\operatorname{im}H_{\mathfrak p}/g_{\mathfrak p}\).
On a constant-degree \(s\) piece, \(s\rho_H\) is integer-valued and every
upper-threshold locus is open on all of \(\operatorname{Spec}E\).
Here is why the Gaussian argument applies at every prime.

Pass to an affine étale splitting chart \(E'\), which is finite type over
\(k\). At any prime \(\mathfrak p\) of this chart, let
\(V=E'_{\mathfrak p}\), \(\mathfrak n=\mathfrak pV\), and \(S=A\otimes_kV\).
This is right Noetherian by central localization; its residue
\(A\otimes_k\kappa(\mathfrak p)\) is a right Noetherian domain. The ideal
\(\mathfrak nS\) has finite central generators. The
[central-ideal right Ore lemma](tensor-content-generation.md#3-regularity-ore-localization-and-division-residues)
therefore applies to the elements with nonzero residue. They are regular on
both sides: multiplication is injective on each layer
\(A_{\kappa(\mathfrak p)}\otimes_{\kappa(\mathfrak p)}
(\mathfrak n^j/\mathfrak n^{j+1})\), and a killed element lies in all powers.
Each element has finite \(A\)-support, so coefficientwise
[Krull intersection](https://stacks.math.columbia.edu/tag/00IP) makes that
intersection zero. No finiteness of \(S\) as a \(V\)-module is asserted.

The resulting local fraction ring permits Gaussian elimination along residue
pivots. A square submatrix invertible over the residue division ring thus has
a two-sided inverse in the local fraction ring with a finite certificate: finitely many integral
numerators to invert, central denominators, and equality witnesses. For each
inverted numerator retain one \(A\)-coefficient outside \(\mathfrak p\); clear
central denominators and retain central elements outside \(\mathfrak p\)
killing each local equality error. Their product \(f\notin\mathfrak p\)
makes the certificate evaluate in every residue division ring on \(D(f)\).
The same submatrix stays invertible there. This is the
[finite Gaussian certificate argument](tensor-rank-preservation.md#3-finite-gaussian-charts),
with \(\mathfrak p\) maximal only in its local ring, not in \(E'\).

Equation (4) identifies flattened rank with \(s\rho_H\). Splitting charts
are jointly surjective and [étale maps are open](https://stacks.math.columbia.edu/tag/03PA),
so their open rank thresholds descend to \(\operatorname{Spec}E\). Separate
finite clopen degree loci handle varying \(s\). Descent and (4) pull these
loci back to arbitrary \(\operatorname{Spec}C\). In particular, for
\(H:R^h\to R^p\), the normalized cokernel bound \(\leq q\) is open: it is
\(s\rho_H\geq s(p-q)\) on each degree piece.

We will repeatedly force a model into such a good open \(G\subseteq
\operatorname{Spec}E\). Suppose its inverse image contains every maximal
ideal of \(C\). It contains every prime, since opens are stable under
generalization. Principal opens \(D(f_i)\subset G\) pull back to a cover of
\(\operatorname{Spec}C\). [Quasi-compactness](https://stacks.math.columbia.edu/tag/00E8)
selects finitely many, and \(\sum_i c_if_i=1\) for some \(c_i\in C\).
For \(E_1=E[c_1,\ldots,c_t]\), this identity forces all of
\(\operatorname{Spec}E_1\) into \(G\). Equation (4) transfers its conditions.
This uses neither a Noetherian maximal spectrum nor contraction of maximal
ideals to maximal ideals.

## 5. Generation and prescribed affine slots

For finitely presented \(M=\operatorname{coker}(H:R^h\to R^p)\), descend the
matrix to \(R_E\) and put \(b=k(M)\). The open normalized cokernel bound
\(\leq b\) contains the image of every maximal ideal of \(C\), by (4).
Section 4 forces a larger finite model wholly into this open. Its cokernel
has intrinsic maximum at most \(b\). The finite-type integral theorem supplies
\(b+1\) generators. Right exact base change supplies them for \(M\).
Tensoring any generating surjection with \(Q_{\mathfrak m}\) proves the lower bound.

For merely finite \(M\), choose \(R^p\twoheadrightarrow M\) with arbitrary
kernel \(K\). At each maximal ideal, the image of \(K\otimes_RQ_{\mathfrak m}\)
in \(Q_{\mathfrak m}^p\) is generated by finitely many images of actual
relations in \(K\): expand generators into finite sums of simple tensors.
Choose these relations so their cokernel has normalized length at most
\(b=k(M)\). Each finite list has an open good locus by Section 4. Their union
contains all maximal points, hence all primes; quasi-compactness selects
finitely many lists. Concatenate them into \(H\), and let \(M'=\operatorname{coker}H\).
Then \(M'\twoheadrightarrow M\) is a finitely presented cover with
\(k(M')\leq k(M)\). The surjection gives the reverse inequality, so the
**global maxima** agree. Individual fibre lengths need not agree. Applying
the preceding paragraph to \(M'\) proves (1) over \(R\).

For (2), lift the prescribed \(\beta_i\) to \(R^p\) before this construction;
they give prescribed offsets in \(M'\). Descend their lifts, \(H\), and the
\(a_i\) together. Add each full-rank condition \(\rho_{a_i}=1\) to the good
open, and force the next model into it. The descended cover \(M'_E\) has maximum at most \(b\)
and all its prescribed tails belong to its own denominator set. Apply the
finite-type affine theorem with \(q\geq b+1\geq k(M'_E)+1\), extend its generating equality,
and map \(M'\) onto \(M\). This gives (2) in the displayed right multiplication
order. Every base change here uses right exactness, not flatness.

## 6. Marked projectives and whole free columns

For \(P=eR^L\), write \(\nu=\rho_e\), \(\delta=\rho_d\), and \(\theta=\rho_{ad}\)
at every prime. Since \(\rho_e+\rho_{1-e}=L\) and both have open upper
thresholds, \(\nu\) is locally constant. These ranks have finitely many possible
values: their denominators divide one of the finitely many degrees and their
sizes are bounded by \(L\). Thus \(\delta,\theta\) are lower semicontinuous,
and, on the clopen constant-\(\nu\), constant-degree loci,
\[
 \theta>0,\qquad \delta+\ell\theta\geq\nu+1                           \tag{5}
\]
defines an open. Explicitly the second threshold is a finite union of
intersections of the open integer thresholds for \(s\delta\) and \(s\theta\).

Let \(S_0\) be the largest degree of \(B\). Equation (4) gives
\(g_{\mathfrak m}\leq S_0\); also \(n_{\mathfrak m}\leq Lg_{\mathfrak m}\)
and \(t_{\mathfrak m}\geq1\). Thus \(1\leq\ell\leq(L+1)S_0\), so its maximum
exists. Descend \(e,d,a,b_1,\ldots,b_\ell\) by their corner matrices.
At every maximal ideal (5) holds by the definition of \(\ell\), and (4)
transfers it to the model. Force the model into this open. Its own marked
maximum \(\ell_E\) satisfies \(1\leq\ell_E\leq\ell\). Apply the finite-type
marked theorem to the first \(\ell_E\) prescribed endomorphisms, pad the
remaining terms by \(v_j=0\), and extend the corner identity to \(R\).
This proves (3), with every factor and the full cost \(g_{\mathfrak m}\) intact.

## 7. Localization and exhaustive residues

A denominator of any finite model is invertible at all its prime fibres:
its open full-rank locus contains all maximal ideals. Equation (4) therefore
sends \(U_E\) into \(U\), also after every finite enlargement. Conversely,
a finite list in \(U\) belongs to some \(U_E\): descend it and force the
model into the intersection of its full-rank opens. Include any additional
finite data by enlarging this good model further.

If \(ux=0\) or \(xu=0\) in \(R\), choose a good model containing \(u,x\).
Its embedding reflects the equation, and its regularity gives \(x=0\).
Its finite fullness identity gives \(RuR=R\). For \(r\in R,u\in U\), its
Ore equation \(rv=uw\), \(v\in U_E\), is an equation in \(R\) with \(v\in U\).
Thus \(U\) is regular, full and right Ore; multiplicativity is immediate,
and \(0\notin U\). Each \(T_E=R_EU_E^{-1}\) embeds in \(T\), since a zero
fraction has zero integral numerator. These form a directed union equal to \(T\).

We first extend packing to arbitrary right ideals \(I\subset R\):
\[
 IQ_{\mathfrak m}=Q_{\mathfrak m}\text{ for every }\mathfrak m
 \quad\Longrightarrow\quad I\cap U\ne\varnothing.                    \tag{6}
\]
At each maximal ideal finitely many actual elements of \(I\) span the fibre.
Their joint full-rank row locus is open; quasi-compactness selects finitely
many such lists spanning all fibres. Descend the combined list and force its
full-rank locus to contain the whole model. Finite-type packing produces
\(u=\sum_j a_jv_j\in U_E\), hence \(u\in I\cap U\). No finite generation of
\(I\) is assumed.

The maps \(R\to Q_{\mathfrak m}\) extend to \(T\). Their kernels are
\(\mathfrak mT\): an integral numerator maps to zero exactly when it lies
in \(\mathfrak mR\). To invert a regular \(\bar a\in F_{\mathfrak m}\), lift it
to \(a\in R\). The ideal \(aR+\mathfrak mR\) spans \(Q_{\mathfrak m}\), and
spans every other \(Q_{\mathfrak n}\) because some scalar of \(\mathfrak m\)
is outside \(\mathfrak n\). By (6) it contains \(u=av+w\in U\), \(w\in\mathfrak mR\).
Then \(\bar a^{-1}=\phi_{\mathfrak m}(v)\phi_{\mathfrak m}(u)^{-1}\), so
\(T\to Q_{\mathfrak m}\) is surjective. Here \(\phi_{\mathfrak m}\) denotes the
extended fibre map. For a maximal right ideal \(J\subset T\), let \(K=J\cap R\).
Every fraction of \(J\) has numerator in \(K\), so \(J=KT\). Since \(K\) misses
\(U\), (6) gives a proper \(KQ_{\mathfrak m}\). Pulling back a maximal right
ideal containing it gives a proper ideal containing \(J\), hence equal to
\(J\). Thus every simple \(T\)-module is a simple module of some \(Q_{\mathfrak m}\).

For finitely presented \(N\) over \(T\), descend its finite presentation
matrix to a good \(T_E\). Right Ore gives a common right denominator in each
column. Multiplying columns on the right by their denominators makes the
matrix integral without changing its fibre ranks or cokernel. Its normalized
cokernel bound by the global maximum is therefore an all-prime open. Force
the model into this open and apply its exact localized generator formula.
Right exact base change gives that many generators of \(N\). For merely
finite \(N\), extract finitely many actual relations at each maximal fibre
as in Section 5. A finite fractional relation matrix has an open good locus
by good-model descent and right column clearing. A finite subcover produces
a finitely presented cover at the same global maximum. This proves the upper
bound in (1) over \(T\); tensoring generating surjections proves its lower bound.
No flatness of \(T\) over \(T_E\), or Noetherianity of \(T\), is needed.

## 8. Sharpness and the concrete algebras

Each right Noetherian \(R_E\) is stably directly finite. Indeed a surjective
endomorphism of a finite free Noetherian module is injective: stabilize its
iterated kernels and use surjectivity of the corresponding iterate. Thus
\(UV=1\) for square matrices over \(R_E\) implies \(VU=1\). Any such matrix
identity over \(R\) descends to an embedded finite model; hence \(R\) is stably
directly finite too. A surjective endomorphism of \(R^z\) has a right inverse
by projectivity and is therefore invertible. This proves precisely the finite
free Hopficity needed here, without a Noetherian claim about arbitrary finite
\(R\)-modules.

Set \(t=1+\tau\). Extreme homogeneous degrees add in a graded domain, so
width is additive and \(t\), of positive width, has no right inverse in \(A\).
Consequently \(R/tR=(A/tA)\otimes_kB\ne0\). Multiplication by \(t\) is
injective on both sides of every \(A_L\) and stays injective after tensoring
with the finite-dimensional central simple coefficient algebra. Thus \(t\in U\)
and \((R/tR)\otimes_RQ_{\mathfrak m}=0\). For
\(M_z=R^z\oplus R/tR\), \(z\geq0\), one has \(k(M_z)=z\) and \(z+1\)
explicit generators. A surjection \(R^z\to M_z\), for \(z>0\), would compose
with projection onto \(R^z\) to an invertible endomorphism; a preimage of a
nonzero second-summand element contradicts its injectivity. For \(z=0\),
nonzero cyclicity suffices. Hence \(\mu_R(M_z)=z+1\).

For \(A=A_n(\mathbb Q)\), \(n\geq1\), use its usual grading with \(x_i\)
of degree one and differential generators of degree minus one. Ordered
monomials give the domain condition after every field extension, and filtered
Noetherianity gives assumption 2. For finite-type \(E\), its finite Krull
dimension and the degree filtration over \(B_E\) give finite right module
Krull dimension at most \(\dim E+2n\); all selected quotients inherit finiteness.
This is the [finite-base Weyl adapter](azumaya-weyl-generation.md#3-dimension-and-sharpness).
Thus all conclusions hold for \(A_n(B)\) over every nonzero commutative
\(\mathbb Q\)-algebra \(C\), with arbitrary Azumaya degree. For sharpness one
may also take \(t=x_1\); ordered monomials show \(R/x_1R\ne0\).

For the quantum analogue fix \(d\geq2\), \(q_{ij}\in k^*\), and
\(A=k\langle x_1^{\pm1},\ldots,x_d^{\pm1}\mid x_ix_j=q_{ij}x_jx_i\rangle\),
with \(q_{ii}=1\), \(q_{ji}=q_{ij}^{-1}\), and radical-zero commutator
bicharacter \(\beta(a,b)=\prod_{i,j}q_{ij}^{a_i b_j}\) on \(\mathbb Z^d\):
its radical \(\{a:\beta(a,b)=1\text{ for every }b\}\) is zero.
These hypotheses make \(A\) simple with centre
\(k\). They force \(k\) infinite: for finite \(k\), the nonzero subgroup
\(|k^*|\mathbb Z^d\) lies in the radical. Ordered Laurent monomials give
the domain condition over every field extension. Iterated automorphic
skew-Laurent construction gives assumption 2; grade by the first exponent
and take \(\tau=x_1\). For finite-type \(E\),
\(\operatorname{Kdim}_{B_E}B_E\leq\dim E\), since right-ideal chains are
central submodule chains of a finite \(E\)-module. Each skew-Laurent step
increases finite right Krull dimension by at most one, so
\(\operatorname{Kdim}_{R_E}R_E\leq\dim E+d\). The applicable result is the
noncommutative one-variable theorem in [Goodearl--Lenagan, *Krull dimension
of skew-Laurent extensions*, Part A, pp. 110--112](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf),
iterated over the successive right Noetherian coefficient rings. This verifies
assumption 3, as in the [fixed-parameter quantum adapter](graded-azumaya-generation.md#8-simple-quantum-tori-with-azumaya-coefficients).
All conclusions therefore hold over every nonzero commutative \(k\)-algebra
\(C\), with these fixed parameters and Azumaya coefficients. Rank-zero tori,
varying-parameter root-of-unity specializations, and the separate case of a
finite base field with only the final centre infinite are outside the integral
scope stated here.

## 9. Prime torsion absorption over domain centres

For a prime right Goldie ring \(R\), write \(Q(R)\) for its classical
right quotient. Say that \(R\) has **torsion absorption** if every finite
right module \(E\) with \(E\otimes_RQ(R)=0\), every \(\beta\in E\)
and every nonzero \(a\in R\) admit \(h\in E\) such that
\[
 \operatorname{Ann}_R\bigl(E/(\beta+ha)R\bigr)\ne0.                  \tag{TA-C}
\]
Here \(\operatorname{Ann}_R(V)=\{r\in R:Vr=0\}\) is the ordinary
two-sided annihilator; the tail \(a\) may be singular. This is the local
compression property consumed by the
[prime-spectrum generation theorem](stratified-generation.md#1-the-theorem).
That theorem retains its additional hypotheses, including right Noetherianity.

**Central model transfer.** Let \(R\) be prime right Goldie and let
\(C\) be a commutative central subring. Suppose every finite subset of
\(R\) lies in an embedded model \(R_i\), where \(C_i\subseteq C\)
is a central subring of \(R_i\), and the natural map
\(R_i\otimes_{C_i}C\to R\) is an isomorphism.
Assume each selected \(R_i\) is prime right Goldie and has torsion
absorption. Then \(R\) has torsion absorption.

One sufficient, separate premise on these models is that each \(R_i\)
is prime right Noetherian, contains an infinite central field, and has
finite integer \(\operatorname{Kdim}(R_i/dR_i)\) for every nonzero such
quotient with \(d\) regular. The
[prime singular-tail theorem](prime-affine-generation.md#2-torsion-compression-in-a-prescribed-coset)
then supplies their torsion absorption. Assumption 3 of Section 1 bounds only
selected closed-fibre-full quotients and does not by itself supply this premise.

**Proof.** Let \(e_1,\ldots,e_p\) generate \(E\). Goldie torsion and
the right Ore localization kernel criterion give regular \(d_j\in R\)
with \(e_jd_j=0\). Write \(\beta=\sum_j e_jb_j\). Choose one embedded
model containing \(a\), all \(d_j\) and all \(b_j\). Each \(d_j\)
is regular in \(R_i\): a zero-divisor equation there is the same equation
in \(R\). Also \(a\ne0\) in \(R_i\). Put
\[
 N_i=\bigoplus_{j=1}^p R_i/d_jR_i,\qquad
 \beta_i=\sum_j(1+d_jR_i)b_j\in N_i.
\]
Every \(d_j\) becomes invertible in \(Q(R_i)\), so \(N_i\) is finite
Goldie-torsion. Its actual defining relations give a surjection
\(N_i\otimes_{R_i}R\twoheadrightarrow E\) carrying \(\beta_i\) to
\(\beta\). Thus no finite presentation of \(E\) is needed.

Torsion absorption over \(R_i\) gives \(h_i\in N_i\) and a nonzero
ideal \(I_i\) annihilating \(V_i=N_i/(\beta_i+h_i a)R_i\).
Every \(r\in R\) has an expression \(r=\sum_\ell r_\ell c_\ell\)
with \(r_\ell\in R_i\) and \(c_\ell\in C\). For \(u\in I_i\),
\(ru=\sum_\ell(r_\ell u)c_\ell\in I_iR\); hence \(I_iR\) is
two-sided and is nonzero by injectivity of \(R_i\to R\). Moreover,
\[
 (v\otimes r)u=\sum_\ell v(r_\ell u)\otimes c_\ell=0
 \quad(v\in V_i),
\]
so \((V_i\otimes_{R_i}R)I_iR=0\). Right exactness and the preceding
surjection give a surjection from this extended residual onto
\(E/(\beta+ha)R\), where \(h\) is the image of \(h_i\otimes1\).
Thus its annihilator contains \(0\ne I_iR\), proving (TA-C). No flatness
of \(C\) over \(C_i\) was used. The case \(E=0\) is immediate. ∎

**Domain-centre applications.** Let \(C\) be any commutative integral
domain over \(\mathbb Q\), let \(B\) be Azumaya over \(C\), and let
\(R=A_n(B)\), \(n\geq1\). Then \(R\) is prime right Goldie and
has torsion absorption. The same assertion holds for \(R=A\otimes_kB\),
where \(A\) is the fixed nondegenerate quantum torus of Section 8,
\(C\) is any commutative integral \(k\)-algebra and \(B\) is Azumaya
over \(C\). Neither \(C\) nor \(R\) must be Noetherian or have finite
module Krull dimension.

**Proof.** Set \(K=\operatorname{Frac}(C)\), \(\Sigma=C\setminus\{0\}\)
and \(F=R\otimes_CK=R\Sigma^{-1}\). The \(C\)-module \(R\) is a
direct sum of copies of the finite projective module \(B\), so it is
\(C\)-torsionfree and \(R\to F\) is injective. In either fixed family
\(A_K\) is simple by Section 2 and right Noetherian by the Weyl filtration
or the iterated automorphic skew-Laurent presentation. Since \(B_K\) is central
simple and finite dimensional, \(F=A_K\otimes_KB_K\) is simple by the
tensor-simplicity result of Section 2, and is right Noetherian because it
is finite as a right \(A_K\)-module. Hence \(F\) is prime right Goldie.

Every nonzero ideal of \(R\) stays nonzero under central localization,
so simplicity of \(F\) implies primality of \(R\). Exact central
localization preserves direct sums of nonzero right ideals; their numbers
of summands are therefore bounded by the right uniform dimension of \(F\).
For every subset \(X\subseteq R\), injectivity gives
\[
 \operatorname{ann}_F(X)=\operatorname{ann}_R(X)\Sigma^{-1},\qquad
 \operatorname{ann}_F(X)\cap R=\operatorname{ann}_R(X),
\]
where \(\operatorname{ann}\) denotes the right annihilator. Indeed,
\(x(r/c)=0\) is equivalent to \(xr=0\). Ascending right-annihilator
chains stabilize after localization and hence before it. Thus \(R\)
is prime right Goldie. Clearing a central denominator also shows that
\(r\in R\) is regular exactly when its image in \(F\) is regular.
Consequently \(Q(R)=Q(F)\): every regular \(u/c\in F\) has
\(u\) regular in \(R\) and inverse \(cu^{-1}\in Q(R)\), and every
regular element of \(R\) is invertible in \(Q(F)\).

Section 3 gives embedded finite-type domain models \(C_i\subseteq C\),
Azumaya \(B_i/C_i\), and \(R_i=A\otimes_kB_i\) capturing any finite
family. Each \(R_i\) is prime by the preceding argument and right
Noetherian by Section 3. Section 8 gives
\(\operatorname{Kdim}_{R_i}R_i\leq\dim C_i+2n\) in the Weyl case and
\(\operatorname{Kdim}_{R_i}R_i\leq\dim C_i+d\) in the quantum case,
by the filtered Weyl argument and the cited Goodearl--Lenagan theorem.
These finite ambient bounds control every regular principal quotient,
not only the selected closed-fibre-full ones. The fixed coefficient field
is infinite. The prime singular-tail theorem therefore gives torsion
absorption at each model, and central model transfer proves (TA-C) over \(R\).
This uses neither closed-fibre torsion cyclicity nor a dimension bound on
the final base. ∎
