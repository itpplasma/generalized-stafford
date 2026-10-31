# Generation over graded simple algebras with Azumaya coefficients

Closed fibres determine the number of generators after a full right Ore localization.
Before localization, one additional generator suffices when the ring contains an
infinite central field and the selected principal quotients have finite integer
dimension. The proof uses intrinsic Goldie sizes, weighted ranks and local right orders;
no global splitting of the coefficient algebra is required.

## 1. Hypotheses and conclusions

Let \(k\) be any field and \(A\) a nonzero simple unital \(\mathbb Z\)-graded
\(k\)-domain with centre \(k\). Suppose that \(A_L=A\otimes_k L\) is a domain for
**every** field extension \(L/k\), and choose a nonzero homogeneous \(\tau\in A\) of
positive degree. Let \(C\) be a nonzero commutative Noetherian \(k\)-algebra such that
\(R_0=A\otimes_k C\) is right Noetherian. Let \(B\) be an Azumaya \(C\)-algebra and set
\(R=A\otimes_k B\). Azumaya means étale locally a matrix algebra; its degree
\(s(\mathfrak p)\) is the square root of its locally free rank at \(\mathfrak
p\in\operatorname{Spec}C\). This degree has finitely many values and need not be
constant.

All modules are right modules; finite means finitely generated. Matrices act on columns
by left multiplication, and products retain their written order. An integral matrix has
entries in \(R\). Give \(X=\operatorname{MaxSpec}C\) its subspace Zariski topology. For
\(\mathfrak m\in X\), the ring \(F_{\mathfrak m}=R/\mathfrak mR\) is simple right
Noetherian and has classical right quotient \(Q_{\mathfrak m}=M_{g_{\mathfrak
m}}(D_{\mathfrak m})\), where \(D_{\mathfrak m}\) is a division ring. These assertions
are proved below. Write \(\phi_{\mathfrak m}:R\to F_{\mathfrak m}\hookrightarrow
Q_{\mathfrak m}\), and put
\[
 U=\{u\in R:\phi_{\mathfrak m}(u)\text{ is invertible for every }\mathfrak m\}.
\]
Regular means that multiplication on either side is injective; full means that the
generated two-sided ideal is \(R\). Write \(\mu_E(V)\) for the least number of
generators of a finite right \(E\)-module, with \(\mu_E(0)=0\). Length means ordinary
composition length; in particular \(\operatorname{length}_{Q_{\mathfrak m}}Q_{\mathfrak
m}=g_{\mathfrak m}\).

**Theorem.** The intrinsic size \(g_{\mathfrak m}\) divides \(s(\mathfrak m)\). For any
integral matrix \(H\), set
\[
 w_{\mathfrak m}=s(\mathfrak m)/g_{\mathfrak m},\qquad
 r_{\mathfrak m}(H)=\operatorname{length}_{Q_{\mathfrak m}}\operatorname{im}H_{\mathfrak m}.
\]
Every locus \(\{\mathfrak m:w_{\mathfrak m}r_{\mathfrak m}(H)\geq i\}\) is open. The set
\(U\) is multiplicative, regular, full and right Ore. The localization \(T=RU^{-1}\) has
surjections \(T\to Q_{\mathfrak m}\) with kernels \(\mathfrak mT\), and every simple
right \(T\)-module factors through one of them. For every finite right \(T\)-module
\(N\),
\[
 \mu_T(N)=\max_{\mathfrak m\in X}\left\lceil
 \frac{\operatorname{length}_{Q_{\mathfrak m}}(N\otimes_T Q_{\mathfrak m})}
 {g_{\mathfrak m}}\right\rceil. \tag{1}
\]
These conclusions require neither an infinite field nor a dimension bound.

For the integral conclusions suppose additionally that \(R\) contains an infinite
central field (sufficient: \(C\) contains one, in particular if \(k\) is infinite), and
that
\[
 \operatorname{Kdim}_R(R/uR)\text{ is a finite integer whenever }
 u\in U\text{ and }R/uR\ne0. \tag{K}
\]
Here \(\operatorname{Kdim}\) is right Gabriel--Rentschler module Krull dimension, with
dimension \(-\infty\) for zero. For finite \(M\), put \(M_{\mathfrak m}=M\otimes_R
Q_{\mathfrak m}\) and \(k(M)=\max_{\mathfrak m}\lceil\operatorname{length}(M_{\mathfrak
m})/g_{\mathfrak m}\rceil\). Then \(k(M)\leq\mu_R(M)\leq k(M)+1\). More precisely, for
any \(q\geq k(M)+1\), arbitrary \(\beta_i\in M\) and \(a_i\in U\) admit \(z_i\in M\)
such that
\[
 M=\sum_{i=1}^q(\beta_i+z_i a_i)R. \tag{2}
\]
For a finite projective \(P\) and endomorphisms \(d,a\), write \(n_{\mathfrak
m}=\operatorname{length}(P_{\mathfrak m})\), \(r_{\mathfrak
m}=\operatorname{length}(\operatorname{im}d_{\mathfrak m})\) and \(t_{\mathfrak
m}=\operatorname{length}(\operatorname{im}(a_{\mathfrak m}d_{\mathfrak m}))\). If
\(t_{\mathfrak m}>0\) everywhere, put \(\ell=\max_{\mathfrak m}\lceil(n_{\mathfrak
m}-r_{\mathfrak m}+g_{\mathfrak m})/t_{\mathfrak m}\rceil\). Every prescribed
\(b_1,\ldots,b_\ell\in\operatorname{End}_R(P)\) admits endomorphisms \(h_j,v_j\),
including \(v_0\), with
\[
 \operatorname{id}_P=dv_0+\sum_{j=1}^{\ell}(b_j+h_j a)dv_j. \tag{3}
\]
No projectivity or splitting of \(dP\) is assumed.

The imported results are the [finite scalar Gaussian
certificates](tensor-rank-preservation.md#3-finite-gaussian-charts), the [scalar
central-ideal right Ore
lemma](tensor-content-generation.md#3-regularity-ore-localization-and-division-residues),
[Artinian rank exchange, §§1–7](artinian-rank-exchange.md#1-hypotheses-and-conclusions),
and [relative full-Ore compression, Theorem A and Corollary
B](relative-full-ore-2026-10-30.md#1-statements). The last source retains its
attribution to categorical localization and fixed-anchor gluing. Sections 2–5 verify the
hypotheses of these inputs; Section 4 supplies the uniform graded-matrix argument in
full, and Section 5 extends the scalar Ore lemma to semiprime Goldie quotients.

## 2. Finite coefficient extraction and Noetherianity

Let \(E=A\otimes_k A^{\mathrm{op}}\) act on \(A\) by \((a\otimes
b^{\mathrm{op}})x=axb\). Simplicity of \(A\) makes it a simple \(E\)-module. An
endomorphism is determined by its value at one, which must be central; hence
\(\operatorname{End}_E(A)=k\). If \(x_1,\ldots,x_r\) are \(k\)-independent, then
\(E(x_1,\ldots,x_r)=A^r\). Otherwise the finite semisimple module \(A^r\) supplies a
nonzero map to \(A\) vanishing on this cyclic submodule. Its coordinate maps are
scalars, contradicting independence. Thus any prescribed values of these \(x_i\) can be
interpolated by one element of \(E\), a finite sum of left/right products. This
elementary case of [Jacobson density, Theorem
A](https://academicweb.nd.edu/~andyp/notes/JacobsonDensity.pdf) uses no
finite-dimensionality of \(A\).

For any unital \(k\)-algebra \(V\), expand an element of a two-sided ideal \(J\subseteq
A\otimes_k V\) as \(\sum_i x_i\otimes v_i\) with independent \(x_i\). Interpolation
extracts each \(1\otimes v_i\) inside \(J\). Consequently \(J=A\otimes_k H\), where
\(H=\{v:1\otimes v\in J\}\) is an ideal of \(V\). In particular \(A_L\) is simple for
every field extension \(L/k\). Expanding a central element with independent
\(L\)-coefficients and commuting with \(A\) also gives \(Z(A_L)=L\).

Apply this to \(V=B\). The Azumaya isomorphism \(B\otimes_C
B^{\mathrm{op}}\cong\operatorname{End}_C(B)\) makes \(H\) invariant under all
\(C\)-linear endomorphisms of \(B\). For a projective dual basis \(p_i,f_i\), the maps
\(b\mapsto f_i(b)1\) preserve \(H\). Thus \(H=\mathfrak jB\), where \(\mathfrak j=\{c\in
C:c1\in H\}\), and every two-sided ideal of \(R\) equals \(\mathfrak jR\). Extraction
with the central simple algebra \(B/\mathfrak mB\) proves that \(F_{\mathfrak m}\) is
simple.

Tensoring a finite projective splitting of \(B\) over \(C\) shows that \(R\) is finite
projective as a right \(R_0\)-module, hence right Noetherian. As a \(C\)-module, it is a
direct sum of copies of \(B\) indexed by a \(k\)-basis of \(A\), so it is flat and every
element has finite support. For every finitely presented commutative \(C\)-algebra
\(C'\), the ring \(A\otimes_k C'\) is a quotient of a polynomial ring in finitely many
central variables over \(R_0\), hence right Noetherian.

## 3. Intrinsic sizes and the restricted splitting cover

First suppose \(B\) has constant degree \(s\). Each nonzero simple right Noetherian
\(F_{\mathfrak m}\) is prime right Goldie, so its classical right quotient is simple
Artinian; see [Goldie's theorem, Theorem 1.10, p.
8](https://bpb-us-w2.wpmucdn.com/sites.uwm.edu/dist/7/135/files/2016/04/locnotes-1n1lpo7.pdf).
Only right Noetherianity is needed. Choose finitely many affine étale splitting charts
\(f_j:\operatorname{Spec}C_j\to\operatorname{Spec}C\) covering the base; see [Azumaya
splitting](https://stacks.math.columbia.edu/tag/0A2J). The \(C_j\) are finitely
presented and Noetherian. Put \(Y_j=f_j^{-1}(X)\). An étale fibre over \(\mathfrak m\)
consists of finite separable residue extensions, so
\(Y_j\subseteq\operatorname{MaxSpec}C_j\). Since étale maps are
[open](https://stacks.math.columbia.edu/tag/03PA), \(Y_j\to X\) is open and these maps
are jointly surjective: for every open \(W\) upstairs, \(f_j(W\cap Y_j)=f_j(W)\cap X\).
This restricted cover does not require \(C\) to be Jacobson.

At \(z\in Y_j\) over \(\mathfrak m\), put \(L=\kappa(z)\). Then \(F_{\mathfrak
m}\otimes_{C/\mathfrak m}L=M_s(A_L)\). The right Noetherian domain \(A_L\) has right
quotient division ring \(D_L\), and \(M_s(A_L)\) has classical right quotient
\(Q'=M_s(D_L)\). Common right denominators clear every matrix; a singular integral
matrix has a nonzero kernel column that right-clears into \(A_L\). Field-flatness
preserves both multiplication injections for every regular element of \(F_{\mathfrak
m}\), giving an injection \(Q_{\mathfrak m}\hookrightarrow Q'\). The \(g_{\mathfrak m}\)
equivalent primitive idempotents remain nonzero, orthogonal and equivalent in \(Q'\),
with sum one. Their right ideals have one common positive length \(w\), so
\(g_{\mathfrak m}w=s\). Semisimplicity makes extension exact and multiplies finite
lengths by \(w=w_{\mathfrak m}\). Flattening block matrices therefore gives
\[
 \operatorname{rank}_{D_L}(H\text{ flattened at }z)
   =w_{\mathfrak m}r_{\mathfrak m}(H). \tag{4}
\]
The size \(g_{\mathfrak m}\) is intrinsic to the Goldie quotient; it has not been
identified with the matrix size of \(B/\mathfrak mB\).

Scalars lie in degree zero. Indeed extreme degrees add in a graded domain, so every unit
has width zero (greatest degree minus least degree); for \(c\in k^*\), a nonzero degree
would make the unit \(1+c\) have positive width. Distinct powers of \(\tau\) have
distinct degrees, making \(\tau\) transcendental. The scalar certificate hypotheses hold
on every \(C_j\): right Noetherianity was proved above, and **every** closed residue
field is a field extension of \(k\), so its \(A\)-fibre is a domain. The scalar rank
thresholds are open on \(\operatorname{MaxSpec}C_j\). Equation (4) and the open
restricted cover descend weighted openness to \(X\). Closed chart points outside \(Y_j\)
need not map to closed points of \(C\); the every-field hypothesis covers them as well.

## 4. One homogeneous power for every finite rank family

Work first over any one scalar chart base \(C'\). In its closed fibre domain define
\(\nu(f)\) as the least homogeneous degree of \(f\ne0\), with \(\nu(0)=+\infty\). Lowest
components multiply nontrivially, giving \(\nu(fg)=\nu(f)+\nu(g)\) and
\(\nu(f+g)\geq\min(\nu(f),\nu(g))\). Common right denominators extend this valuation to
the quotient division ring by \(\nu(ab^{-1})=\nu(a)-\nu(b)\). If \(bu=dv\) compares two
fractions, equality of cleared numerators proves well-definedness. Clearing \(cv=bu\)
expresses \((ab^{-1})(cd^{-1})=au(dv)^{-1}\), proving the product rule; common right
denominators also prove the sum rule. If every entry of a square \(W\) has positive
valuation, \(I+W\) is invertible: in a nonzero column, a coordinate of minimum valuation
cannot cancel against its coordinate in \(W\) times that column. Injectivity implies
bijectivity on a finite-dimensional right division space.

Fix finitely many compatible integral triples \((H_i,L_i,V_i)\) of sizes \(a_i\times
b_i,a_i\times t_i,t_i\times b_i\). The finite Gaussian certificate theorem gives
finitely many exact-rank charts for each \(H_i\), with an invertible \(r\)-square corner
\(H_0\) on each positive-rank chart. Its inverse entries are fixed finite expressions in
integral elements and inverses of finitely many fixed integral elements \(p\), nonzero
throughout the chart. Precisely, the certificate retains local elements \(a/c\), their
inverse relations and both matrix inverse identities; replace \((a/c)^{-1}\) by
\(ca^{-1}\). It also retains central denominators and equality witnesses annihilating
coefficient-torsion errors. Thus these expressions evaluate to the inverse on the whole
chart, even for nonreduced bases; there are no inverses of uncontrolled fibre-dependent
pivots.

For a fixed nonzero integral \(p\), let \(l(p),u(p)\) be its extreme support degrees.
Specialization can delete degrees but cannot add them, so \(l(p)\leq\nu(p_z)\leq u(p)\)
when \(p_z\ne0\). Each inverse leaf therefore has the uniform lower bound \(-u(p)\).
Zero leaves admit any finite lower bound. Recursion using minima for sums and sums for
products gives a uniform integer lower bound \(\lambda\) for all entries of
\(K_z=V_{0,z}H_{0,z}^{-1}L_{0,z}\); subscripts zero restrict to the chosen corner's rows
and columns. If \(d=\deg\tau>0\) and \(Nd+\lambda>0\), put \(G_z=\tau_z^N I_{t_i}\) and
\(J_z=(I+G_zK_z)^{-1}\). The preceding argument supplies this inverse. The ordered
identity is
\[
 (H_0+L_0G_zV_0)^{-1}
 =H_0^{-1}-H_0^{-1}L_0J_zG_zV_0H_0^{-1}. \tag{5}
\]
Multiplying on the two sides leaves respectively the extra factors
\(G_z-(I+G_zK_z)J_zG_z\) and \(G_z-J_z(I+G_zK_z)G_z\), both zero. No factors have been
commuted. The old corner remains invertible. Rank-zero charts need nothing; empty sizes
and empty families cause no difficulty. Taking the maximum of all finite thresholds,
then of those for the finitely many splitting charts, and using (4), gives one \(N_0\)
such that for every \(N\geq N_0\),
\[
 r_{\mathfrak m}(H_i+L_i(\tau^N I_{t_i})V_i)
 \geq r_{\mathfrak m}(H_i)\quad\text{for every }i,\mathfrak m. \tag{6}
\]
This is nondecrease, not equality. Moreover \(\tau^N\in U\): both multiplication
injections on \(A\) remain injective after tensoring over \(k\) with \(B/\mathfrak mB\).
No domain assertion about tensoring \(A\) with a division coefficient algebra is
required.

## 5. Packing, regularity and exhaustive localization

Fix the local right order \(O=F_{\mathfrak m}\subseteq Q=M_g(D)\). Every nonzero
two-sided ideal \(J\) of \(O\) meets its regular set. Indeed \(JQ\) is preserved by left
multiplication by regular \(c\); injectivity and finite length give \(c^{-1}JQ=JQ\).
Hence \(JQ\) is a nonzero two-sided ideal of \(Q\), equals \(Q\), and right-clearing one
gives a regular element of \(J\). Every nonzero \(O\)-submodule of a right \(Q\)-module
is therefore faithful over \(O\). Right-clear \(e_{11}\) to a rank-one \(c_0=e_{11}t\in
O\), with \(t\) regular. For a nonzero module element \(\bar u\), the module \(\bar
uOc_0O\) is nonzero and faithful. For any \(0\ne q\in Q\), right-clearing \(q\) shows
that some rank-one \(c=ac_0b\in O\) satisfies \(\bar u c q\ne0\). Strict descent of
annihilators in the finite-length module \(Q_Q\) thus supplies finitely many such
\(c_j\) with \(\bigcap_j\operatorname{Ann}_Q(\bar u c_j)=0\).

Suppose at this fibre that \(H\) has kernel vector \(v_0\), an integral column \(u\) is
outside its image, and an integral row \(v\) satisfies \(vv_0\ne0\). Lift the separators
\(c_j\) from the actual image \(O\) to \(R\), and apply (6) simultaneously to
\((H,uc_j,v)\). For one \(h=\tau^N\in U\), some correction \(K=uc_jhv\) sends \(v_0\)
outside the old image. Its image has length one and meets the old image trivially. Since
\((H+K)v_0=Kv_0\), that simple image lies in \(\operatorname{im}(H+K)\); subtracting
\(K\) shows \(\operatorname{im}(H+K)=\operatorname{im}H\oplus\operatorname{im}K\). Thus
rank increases there and decreases nowhere.

For a finite right ideal \(I=\sum a_jR\) spanning every \(Q_{\mathfrak m}\), start with
\(b=0\). At a deficient fibre some \(a_j\) lies outside \(bQ_{\mathfrak m}\). Apply the
preceding exchange with row one to replace \(b\) by \(b+a_jch\in I\). Weighted ranks
never decrease and one increases. The finitely many closed sets \(\{\mathfrak
m:w_{\mathfrak m}r_{\mathfrak m}(b)\leq i\}\), \(0\leq i<s\), decrease, at least one
strictly per step. Noetherianity terminates these chains, giving \(b\in I\cap U\). This
packing uses only the fibre orders and precedes construction of the global localization.

To prove regularity, localize centrally at \(\mathfrak m\), obtaining \(R'=R\otimes_C
C_{\mathfrak m}\), and put \(I=\mathfrak mR'\). Flatness identifies \(I^j/I^{j+1}\) with
finite direct sums of \(F_{\mathfrak m}\). Multiplication by \(u\in U\) is injective on
both sides on these layers. Their intersection is zero: each element has finitely many
coefficients in the finite \(C_{\mathfrak m}\)-module \(B\otimes_C C_{\mathfrak m}\), to
which [Krull intersection](https://stacks.math.columbia.edu/tag/00IP) applies. Thus
\(u\) is regular locally and globally. The set \(U\) is multiplicative, contains one and
excludes zero.

The scalar central-ideal Ore lemma extends to a right Noetherian ring \(E\) and finitely
centrally generated ideal \(J\) with semiprime right Goldie quotient, as follows. The
Rees ring is a quotient of a central polynomial ring over \(E\), hence right Noetherian.
Bounded degrees of homogeneous generators of \(\bigoplus_h(K\cap J^h)z^h\) give \(K\cap
J^h\subseteq KJ\) for each right ideal \(K\) and large \(h\). If \(c\) is regular modulo
\(J\), Goldie right-clearing first gives \(rc_1-cr_1\in J\), with \(c_1\) regular modulo
\(J\). Write an error in \(J^h\) as \(\sum_{|\alpha|=h}x^\alpha v_\alpha\), using
central generators \(x_i\) of \(J\). Common right denominators give \(t\) regular modulo
\(J\) and \(w_\alpha\) with \(v_\alpha t-cw_\alpha\in J\). Replacing \(c_h\) by \(c_ht\)
and \(r_h\) by \(r_ht+\sum x^\alpha w_\alpha\) moves the error into \(J^{h+1}\). For the
bound above with \(K=rE+cE\), the resulting error is \(ra+cb\), \(a,b\in J\). Thus
\(r(c_h-a)=c(r_h+b)\), with \(c_h-a\) still regular modulo \(J\). This is the
regular-mod-semiprime-ideal method of [Ardakov–Brown,
§3.6](https://arxiv.org/pdf/math/0412401v1), in the right-sided form used by the scalar
central-ideal lemma.

For \(r\in R,u\in U\), the finite right ideal \(K=\{v:rv\in uR\}\) localizes to the
corresponding kernel at every \(\mathfrak m\). Apply that lemma to \(R',\mathfrak mR'\),
then clear a central denominator to obtain an element of \(K\) regular at that fibre.
Thus \(KQ_{\mathfrak m}=Q_{\mathfrak m}\) everywhere; packing gives \(v\in K\cap U\), so
\(rv=uw\). This proves right Ore and constructs \(T\). If \(RuR\) were proper,
coefficient extraction would put it in \(\mathfrak mR\) for some \(\mathfrak m\),
contradicting the invertible fibre of \(u\). Thus every denominator is full.

To invert a regular \(\bar a\in F_{\mathfrak m}\), lift \(a\in R\) and pack
\(aR+\mathfrak mR\). It has full image at \(\mathfrak m\); at any other maximal ideal a
scalar from \(\mathfrak m\) outside that ideal is a unit. Thus \(u=av+w\in U\) for
\(w\in\mathfrak mR\), and \(\bar a^{-1}=\phi_{\mathfrak m}(v)\phi_{\mathfrak
m}(u)^{-1}\). Hence \(T\to Q_{\mathfrak m}\) is onto, with kernel \(\mathfrak mT\). For
a maximal right ideal \(L\subset T\), \(K=L\cap R\) misses \(U\). Packing gives a fibre
with \(KQ_{\mathfrak m}\) proper. The inverse image of a maximal right ideal containing
it is proper and contains \(L=KT\), hence equals \(L\). Every simple \(T\)-module
therefore factors through \(Q_{\mathfrak m}\).

## 6. Module consumers and variable degree

Artinian rank exchange now applies with weights \(w_{\mathfrak m}\), bound \(s\), (6),
and saturation exactly the definition of \(U\), proving (1). An arbitrary finite
\(T\)-module \(N\) has a finite \(R\)-span \(M\subseteq N\) of chosen generators, with
\(M\otimes_R T\cong N\): a fraction mapping to zero has zero numerator because its
denominator acts invertibly. Thus no finiteness assumption on an integral lattice is
missing. A list of \(p\) generators bounds every normalized fibre length by \(p\). Since
\(1\leq g_{\mathfrak m}\leq s\), the maxima in (1) and \(k(M)\) exist, and
\(k(M)=\lceil\max_{\mathfrak m}\operatorname{length}(M_{\mathfrak m})/g_{\mathfrak
m}\rceil\). The ceiling cannot be replaced by a floor.

With an infinite central field and (K), relative full-Ore compression makes every finite
\(U\)-torsion module \(E\) cyclic. Write \(E=qR\), choose \(d\in U\) with \(qd=0\), and
write \(\beta=qb\). For prescribed \(a\in U\), its Theorem A gives
\(1=dv_0+(b+ha)dv_1\). Multiplying by \(q\) yields \(q=(\beta+(qh)a)dv_1\), hence
\(E=(\beta+za)R\), with \(z=qh\). If \(d\) is a unit then \(E=0\) and the assertion is
immediate. This verifies precisely the prescribed-coset torsion premise of rank
exchange, which gives (2) and (3) in the displayed right order. Tensoring generators
proves the lower bound. A projective frame of size \(L\) gives \(n_{\mathfrak m}\leq
Lg_{\mathfrak m}\), so \(\ell\leq(L+1)s\); the marked maximum is finite.

Finally the finitely many degree loci of \(B\) are clopen and split \(C,R_0,R,T\) into
finite products of constant-degree components. Apply the preceding proof on each
component, with \(G=\max_{\mathfrak m}s(\mathfrak m)\) as a uniform bound. Generator
numbers are componentwise maxima. Condition (K) passes to a component by extending its
denominator by ones on the others. Affine identities assemble componentwise for the same
\(q\); marked identities do so with extra terms zero. Weighted openness also assembles
across the clopen pieces. This proves the theorem for arbitrary Azumaya degree.

## 7. Sharpness without the integral hypotheses

Set \(t=1+\tau\). For a nonzero \(a\in A\), its homogeneous width is its greatest degree
minus its least degree. Extreme degrees add under multiplication, so widths add; a unit
has width zero. The element \(t\) has positive width and thus no right inverse, even
when \(\tau\) is a unit. Consequently \(A/tA\ne0\), and tensoring over \(k\) gives
\(R/tR\cong(A/tA)\otimes_k B\ne0\). Both multiplication maps by \(t\) on \(A\) are
injective and remain so after tensoring with \(B/\mathfrak mB\), hence \(t\in U\). Right
exactness of tensoring the presentation by left multiplication by \(t\) shows that
\((R/tR)\otimes_R Q_{\mathfrak m}=0\), without a flatness claim. Thus, for every integer
\(z\geq0\), \(M_z=R^z\oplus R/tR\) has \(k(M_z)=z\) and \(z+1\) explicit generators. If
it had at most \(z\), a surjection \(p:R^z\to M_z\) followed by projection would be a
surjective endomorphism \(f\) of the Noetherian module \(R^z\). Stabilization of \(\ker
f^j\), together with surjectivity of \(f^j\), gives \(\ker f=0\). But a preimage under
\(p\) of a nonzero element of the second summand lies in this kernel, a contradiction.
Hence \(\mu_R(M_z)=z+1\), including \(z=0\). Neither (K) nor an infinite central field
is needed for this example.

Finite Krull dimension of \(C\) alone has not been shown to imply (K) for arbitrary
\(A\). The theorem makes no unrestricted primitive cost-one, universal C1, originality,
formal-verification, semantic- correspondence or human-review claim. The independent
Stafford38 manuscript and earlier Stafford results retain their own scopes.

## 8. Simple quantum tori with Azumaya coefficients

The theorem applies to simple quantum tori, with the positive homogeneous element
chosen to be a unit. Let \(k\) be a field, \(d\geq2\), and
\(q_{ij}\in k^*\) satisfy \(q_{ii}=1\) and \(q_{ij}q_{ji}=1\). Let \(A\) be the
\(k\)-algebra on invertible generators \(x_1,\ldots,x_d\) with relations
\(x_ix_j=q_{ij}x_jx_i\). For \(a\in\mathbb Z^d\), write
\(x^a=x_1^{a_1}\cdots x_d^{a_d}\). Its commutator bicharacter is
\[
 \beta(a,b)=\prod_{i,j=1}^d q_{ij}^{a_i b_j},\qquad
 x^ax^b=\beta(a,b)x^bx^a.
\]
Assume it is nondegenerate, meaning
\(\operatorname{rad}\beta=\{a:\beta(a,b)=1\text{ for every }b\in\mathbb Z^d\}=0\).
This forces \(k\) to be infinite: if \(e=|k^*|\) were finite, then
\(e\mathbb Z^d\subseteq\operatorname{rad}\beta\). Thus the infinite central field
premise of the integral conclusions is satisfied, in every characteristic.

The ordered Laurent monomials \(x^a\) form a basis. Indeed, \(A\) is the iterated
skew-Laurent extension in the order \(x_1,\ldots,x_d\), where the automorphism
\(\sigma_j\) at stage \(j\) sends \(x_i\) to \(q_{ji}x_i\) for \(i<j\).
These invertible diagonal scalings preserve all earlier relations, with convention
\(x_jr=\sigma_j(r)x_j\). The same basis exists over every field extension \(L/k\).
In the lexicographic order on \(\mathbb Z^d\), the largest exponent of a product
of nonzero finite sums is uniquely the sum of their largest exponents, with nonzero
coefficient. Hence \(A\otimes_k L\) is a domain for every \(L/k\).

Conjugation by the generators shows that a central sum is supported in
\(\operatorname{rad}\beta\), so \(Z(A)=k\). To prove simplicity, normalize a nonzero
element of a two-sided ideal by a monomial unit and scalar so its constant coefficient
is one. For any other exponent \(a\), choose \(b\) with \(\beta(b,a)\ne1\).
Writing \(\operatorname{Ad}(x^b)(f)=x^b f(x^b)^{-1}\), the operator
\[
 \frac{\operatorname{Ad}(x^b)-\beta(b,a)\operatorname{id}}{1-\beta(b,a)}
\]
preserves the ideal and the constant coefficient, kills the \(a\)-term, and introduces
no new exponents. Repeating leaves one, proving simplicity. Conversely a nonzero
radical exponent yields a central nonunit \(1+x^a\): grade by a coordinate where
\(a\) is nonzero and use additive homogeneous width. Thus nondegeneracy is exactly
the simplicity condition. Give \(A\) the grading \(\deg x^a=a_1\) and take
\(\tau=x_1\), a homogeneous unit of positive degree one.

Let \(C\) be any nonzero commutative Noetherian \(k\)-algebra and \(B\) an Azumaya
\(C\)-algebra, of possibly varying degree, and put \(R=A\otimes_k B\).
The same skew-Laurent construction over \(C\), with each \(\sigma_j\) fixing \(C\),
makes \(A\otimes_k C\) right Noetherian by the skew Hilbert basis theorem and
localization. Section 2 then gives right Noetherianity of \(R\). All structural
hypotheses of Section 1 are now verified. Its weighted rank openness, full regular
right Ore set \(U\), localization with exhaustive closed fibres, and exact localized
generator count (1) apply without a dimension bound on \(C\). Its integral generator
bound, prescribed-coset assertion (2), and marked endomorphism identity (3) apply
under (K). The intrinsic Goldie size \(g_{\mathfrak m}\) still divides the Azumaya
degree \(s(\mathfrak m)\); it need not equal a matrix size of the coefficient fibre.

Finite Krull dimension of \(C\) supplies (K) in this family. If \(n=\dim C<\infty\), then
\(B\), finite over its central subring \(C\), satisfies
\(\operatorname{Kdim}_B B\leq\operatorname{Kdim}_C B\leq n\).
For the first inequality, right \(B\)-submodule chains are \(C\)-submodule chains;
induction on finite commutative module dimension applies to their subquotients.
Now write
\[
 R=B[x_1^{\pm1};\sigma_1]\cdots[x_d^{\pm1};\sigma_d],
 \qquad \sigma_j|_B=\operatorname{id}_B,
 \quad \sigma_j(x_i)=q_{ji}x_i\quad(i<j).
\]
Each stage is right Noetherian. For a right Noetherian coefficient ring of finite
right Gabriel--Rentschler dimension and any automorphism, adjoining one skew-Laurent
variable increases that dimension by at most one; see Goodearl--Lenagan (1984),
[*Krull dimension of skew-Laurent extensions*, Part A, pp. 110–112](https://doi.org/10.2140/pjm.1984.114.109),
especially the final paragraph of p. 112. This result allows noncommutative
coefficients, so it iterates over \(B\) to give \(\operatorname{Kdim}_R R\leq n+d\).
Every nonzero quotient \(R/uR\) consequently has finite integer dimension, proving
(K) and hence all integral conclusions when \(\dim C<\infty\).

Section 7 gives uniform sharpness with \(t=1+x_1\): for every integer \(z\geq0\),
\(M_z=R^z\oplus R/(1+x_1)R\) has \(k(M_z)=z\) and \(\mu_R(M_z)=z+1\).
Here \(1+x_1\) has positive homogeneous width although \(x_1\) is a unit; the
sharpness assertion requires no dimension bound on \(C\). This application uses
the common graded argument. Earlier crossed-product generation and its attribution
are recorded in [Simple crossed products by free abelian groups](crossed-products.md).
