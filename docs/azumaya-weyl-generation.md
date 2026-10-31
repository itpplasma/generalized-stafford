# Generation over Weyl algebras with Azumaya coefficients

Closed coefficient fibres determine the number of generators after a
full right Ore localization. Integrally, one additional generator suffices
when the selected principal quotients have finite integer right Krull
dimension; finite Krull dimension of the coefficient base suffices.
The argument uses weighted ranks and local right orders, without a global
matrix splitting or a Morita equivalence to a domain.

## 1. Statement and inputs

Let \(C\) be a nonzero commutative Noetherian \(\mathbb Q\)-algebra,
let \(B\) be an Azumaya \(C\)-algebra of constant degree \(s\geq1\),
and put \(R=A_n(B)\), with \(n\geq1\). Thus \(B\) is finite projective
of rank \(s^2\) over \(C\); the Weyl generators \(x_i,y_i\) commute
with \(B\) and satisfy \([y_i,x_j]=\delta_{ij}\), with all other
generator commutators zero. Here \([a,b]=ab-ba\), and \(\delta_{ij}\)
is one when \(i=j\), zero otherwise. All modules are right modules,
matrices act on columns by left multiplication, and products retain
their written order. An integral matrix has entries in \(R\).

Give \(X=\operatorname{MaxSpec}C\) its subspace Zariski topology.
For \(\mathfrak m\in X\), put \(k_{\mathfrak m}=C/\mathfrak m\) and write
\[
 B/\mathfrak mB=M_{g_{\mathfrak m}}(\Delta_{\mathfrak m}),\qquad
 \dim_{k_{\mathfrak m}}\Delta_{\mathfrak m}=e_{\mathfrak m}^2,
 \qquad e_{\mathfrak m}g_{\mathfrak m}=s.
\]
The algebra \(\Delta_{\mathfrak m}\) is central division and
\(e_{\mathfrak m}\) is its Schur degree. Let \(D_{\mathfrak m}\) be
the classical right quotient division ring of \(A_n(\Delta_{\mathfrak m})\).
Set \(F_{\mathfrak m}=R/\mathfrak mR\),
\(Q_{\mathfrak m}=M_{g_{\mathfrak m}}(D_{\mathfrak m})\), and let
\(\phi_{\mathfrak m}:R\to F_{\mathfrak m}\hookrightarrow Q_{\mathfrak m}\)
be reduction followed by quotient inclusion. Define
\[
 U=\{u\in R:\phi_{\mathfrak m}(u)\text{ is a unit for every }\mathfrak m\in X\}.
\]
An element is regular if multiplication on either side is injective;
it is full if its generated two-sided ideal is \(R\). Write \(\mu_A(N)\)
for the least number of generators of a finite (finitely generated)
right \(A\)-module, with \(\mu_A(0)=0\). Length always means ordinary
composition length, so \(\operatorname{length}_{Q_{\mathfrak m}}Q_{\mathfrak m}=g_{\mathfrak m}\).

**Theorem.** The set \(U\) is multiplicative, regular, full, and right Ore.
For \(T=RU^{-1}\), every \(\phi_{\mathfrak m}\) extends to a surjection
\(\psi_{\mathfrak m}:T\to Q_{\mathfrak m}\) with kernel \(\mathfrak mT\),
and every simple right \(T\)-module factors through one of these maps.
Every finite right \(T\)-module \(N\) satisfies
\[
 \mu_T(N)=\max_{\mathfrak m\in X}\left\lceil
 \frac{\operatorname{length}_{Q_{\mathfrak m}}
 (N\otimes_T Q_{\mathfrak m})}{g_{\mathfrak m}}\right\rceil. \tag{1}
\]
No dimension hypothesis is required for these assertions.

For the following integral conclusions assume additionally
\[
 \operatorname{Kdim}_R(R/uR)\text{ is a finite integer whenever }
 u\in U\text{ and }R/uR\ne0. \tag{K}
\]
Here \(\operatorname{Kdim}\) is right Gabriel--Rentschler module Krull
dimension, with the zero module assigned dimension \(-\infty\).
For a finite right \(R\)-module \(M\), put
\[
 M_{\mathfrak m}=M\otimes_R Q_{\mathfrak m},\qquad
 k(M)=\max_{\mathfrak m}\left\lceil
 \frac{\operatorname{length}_{Q_{\mathfrak m}}M_{\mathfrak m}}{g_{\mathfrak m}}
 \right\rceil.
\]
Then \(k(M)\leq\mu_R(M)\leq k(M)+1\). More precisely, for any integer
\(q\geq k(M)+1\) and arbitrary \(\beta_i\in M\), \(a_i\in U\), there
exist \(z_i\in M\) such that
\[
 M=\sum_{i=1}^q(\beta_i+z_i a_i)R. \tag{2}
\]
For a finite projective right \(R\)-module \(P\) and endomorphisms
\(d,a\), let
\[
 n_{\mathfrak m}=\operatorname{length}(P_{\mathfrak m}),\quad
 r_{\mathfrak m}=\operatorname{length}(\operatorname{im}d_{\mathfrak m}),\quad
 t_{\mathfrak m}=\operatorname{length}(\operatorname{im}(a_{\mathfrak m}d_{\mathfrak m})).
\]
Assume \(t_{\mathfrak m}>0\) everywhere and put
\(\ell=\max_{\mathfrak m}\lceil(n_{\mathfrak m}-r_{\mathfrak m}+g_{\mathfrak m})/t_{\mathfrak m}\rceil\).
For arbitrary prescribed \(b_1,\ldots,b_\ell\in\operatorname{End}_R(P)\),
there are endomorphisms \(h_j,v_j\), including \(v_0\), with
\[
 \operatorname{id}_P=dv_0+\sum_{j=1}^{\ell}(b_j+h_j a)dv_j. \tag{3}
\]
The indexed \(b_j\) are offsets, distinct from the coefficient algebra \(B\).
Finite Krull dimension of \(C\) implies (K). For each integer \(z\geq0\),
the module \(R^z\oplus R/x_1R\) has \(k=z\) and \(\mu_R=z+1\), even
without (K).

The imported results are the scalar finite Gaussian certificate theorem
in [tensor rank preservation, §3](tensor-rank-preservation.md#3-finite-gaussian-charts),
the abstract [Artinian rank-exchange theorem, §1](artinian-rank-exchange.md#1-hypotheses-and-conclusions),
and [relative full-Ore compression, Theorem A and Corollary B](relative-full-ore-2026-10-30.md#1-statements).
The latter retains the source-selection and gluing attribution given there.
The proof below verifies their concrete hypotheses; it does not assert
unrestricted primitive cost-one comparison, originality, formal verification,
or human review.

## 2. Fibre ranks and uniform powers

Ordered Weyl monomials form a \(B\)-basis of \(R\). Its total-degree
graded ring is \(B[X_1,\ldots,X_n,Y_1,\ldots,Y_n]\), finite over the
central Noetherian polynomial ring over \(C\); hence \(R\) is right
Noetherian. This also holds after every central localization or Noetherian
base change. For a division coefficient algebra \(E\) finite over its
centre, the same graded ring is a domain, so \(A_n(E)\) is a right
Noetherian domain with quotient division ring \(D_E\). Matrix formation
commutes with the Weyl presentation, giving
\(F_{\mathfrak m}=M_{g_{\mathfrak m}}(A_n(\Delta_{\mathfrak m}))\).
Common right denominators show its classical right quotient is
\(Q_{\mathfrak m}\): a singular matrix over the division ring has a
nonzero kernel column, which can be right-cleared into the order.
Thus regular elements of \(F_{\mathfrak m}\) are exactly those invertible
in \(Q_{\mathfrak m}\).

For an integral matrix \(H\), write
\(r_{\mathfrak m}(H)=\operatorname{length}_{Q_{\mathfrak m}}\operatorname{im}H_{\mathfrak m}\)
and \(\sigma_{\mathfrak m}(H)=e_{\mathfrak m}r_{\mathfrak m}(H)\).
The [weighted rank-openness theorem](azumaya-rank-frontier.md#3-schur-index-weighted-rank-is-open)
proves that all upper-threshold loci of \(\sigma\) are open over this
Noetherian base. We shall also need, for each finite family of compatible
integral triples \((H_i,L_i,V_i)\) of sizes
\(a_i\times b_i,a_i\times t_i,t_i\times b_i\),
one integer \(N_0\geq0\) such that all integers \(N\geq N_0\) satisfy
\[
 r_{\mathfrak m}(H_i+L_i(x_1^N I_{t_i})V_i)
 \geq r_{\mathfrak m}(H_i)\quad\text{for every }i,\mathfrak m. \tag{4}
\]
Empty sizes are allowed and give vacuous inequalities when appropriate.

First work over a scalar Noetherian \(\mathbb Q\)-algebra \(C'\).
On \(A_n(E)\), give \(x_1\) degree one, \(y_1\) degree minus one,
and all other variables and coefficients degree zero. The Weyl relations
are homogeneous. Let \(\nu(f)\) be the smallest grade of a nonzero
polynomial, and \(\nu(0)=+\infty\). The lowest homogeneous components
have nonzero product, so
\[
 \nu(fg)=\nu(f)+\nu(g),\qquad
 \nu(f+g)\geq\min(\nu(f),\nu(g)),\qquad \nu(x_1)=1.
\]
Common right multiples prove that
\(\nu(ab^{-1})=\nu(a)-\nu(b)\) is well defined on \(D_E\): if
\(bc=de\) compares two fractions, equality of their cleared numerators
gives the same difference. The same denominator calculation proves the
product and sum rules there. If every entry of a square matrix \(W\)
has positive valuation, \(I+W\) is invertible. Indeed, for a nonzero
column choose a coordinate of minimum valuation \(t\); every coordinate
of its product by \(W\) has valuation greater than \(t\), so that
coordinate survives in the sum. Injectivity implies bijectivity over
the finite-dimensional right division space.

Apply the scalar certificate theorem with \(A=A_n(\mathbb Q)\), the
transcendental element \(x_1\), and base \(C'\). The total-degree
filtration verifies its Noetherian and domain-fibre hypotheses. It gives
finitely many exact-rank charts on \(\operatorname{MaxSpec}C'\), with
a chosen invertible square corner \(H_0\) at each positive-rank chart.
On a chart, its inverse entries are fixed finite expression trees in
integral polynomials and inverses of finitely many fixed integral
polynomials \(p_j\), nonzero at every chart point. To see the last
assertion precisely, the certificate retains finitely many local
elements \(a/c\), with central \(c\), and their inverse relations;
replace \((a/c)^{-1}\) by \(ca^{-1}\). Its retained equality witnesses
and central denominators hold throughout the chart. Thus every inverse
leaf is a fixed polynomial inverse, not an uncontrolled rational pivot.

For a fixed polynomial \(p\), let \(l(p),u(p)\) be its least and greatest
grades in its finite support. Specialization only deletes terms, so
\(\nu(p_z)\geq l(p)\) and, when \(p_z\ne0\),
\(\nu(p_z^{-1})\geq-u(p)\). A zero polynomial leaf can be assigned any
finite lower bound. Recursion using minima for sums and addition for
products gives a uniform lower bound \(L\) for every entry of
\(K_z=V_{0,z}H_{0,z}^{-1}L_{0,z}\) on this chart. Here the subscript
zero restricts to the chosen corner's columns and rows. For \(N+L>0\),
put \(J_z=(I+x_1^N K_z)^{-1}\), which exists by the matrix argument.
The ordered inverse identity is
\[
 (H_0+L_0x_1^N V_0)^{-1}
 =H_0^{-1}-H_0^{-1}L_0J_zx_1^N V_0H_0^{-1}. \tag{5}
\]
In this formula each scalar \(x_1^N\) denotes the matching diagonal
matrix. Multiplication on the two sides leaves respectively the extra
factors \([I-(I+x_1^N K_z)J_z]x_1^N\) and
\([I-J_z(I+x_1^N K_z)]x_1^N\), both zero. Thus the old rank corner
remains invertible. Rank-zero charts need no correction. Taking the
maximum of finitely many thresholds handles every chart and triple.

For descent choose finitely many affine étale splitting charts
\(f_j:\operatorname{Spec}C_j\to\operatorname{Spec}C\) for \(B\).
They are finitely presented, hence \(C_j\) is Noetherian. Put
\(Y_j=f_j^{-1}(X)\subseteq\operatorname{MaxSpec}C_j\); their union
maps onto \(X\). These facts and the correct restricted-cover topology
are proved in the [rank-openness note](azumaya-rank-frontier.md#3-schur-index-weighted-rank-is-open).
Flatten matrices using \(B\otimes_C C_j=M_s(C_j)\). At \(z\in Y_j\)
above \(\mathfrak m\), extension to \(L=\kappa(z)\) gives an injection
\(Q_{\mathfrak m}\hookrightarrow M_s(D_L)\): field extension preserves
both injective multiplication maps of each regular fibre element, and
the source quotient is simple. Its \(g_{\mathfrak m}\) equivalent
primitive idempotents become equivalent orthogonal idempotents summing
to one, so each has image length \(s/g_{\mathfrak m}=e_{\mathfrak m}\).
Semisimplicity makes extension exact; hence it multiplies all image
lengths by \(e_{\mathfrak m}\). Matrix Morita equivalence identifies
that length with the division rank of the flattened matrix. The scalar
inequality therefore descends to (4), taking one threshold for all charts.
No finite-type or dimension condition on \(C\) was used. Finally
\(x_1^N\in U\) for every \(N\geq0\), since its diagonal fibre entries
are nonzero in the Weyl domains.

## 3. Full-rank ideal packing before global localization

We prove that a finite right ideal \(I\) with
\(\phi_{\mathfrak m}(I)Q_{\mathfrak m}=Q_{\mathfrak m}\) everywhere
meets \(U\), using only the local right orders \(F_{\mathfrak m}\).
Fix one order \(O=F_{\mathfrak m}\subseteq A=Q_{\mathfrak m}=M_g(D)\)
and let \(\Sigma\) be its regular elements. Every nonzero two-sided
ideal \(J\) of \(O\) meets \(\Sigma\). Indeed \(JA\) is nonzero
of finite length. Left multiplication by \(c\in\Sigma\) preserves
\(JA\) and is injective, hence surjective. Thus \(c^{-1}JA=JA\),
making \(JA\) a two-sided ideal of \(A\); simplicity gives \(JA=A\).
Right-clear \(1=\sum j_i a_i\) to get an element of \(J\cap\Sigma\).
Consequently every nonzero right \(O\)-submodule of a right \(A\)-module
is faithful: its two-sided annihilator cannot contain a unit of \(A\).

For a nonzero module element \(\bar u\), there are finitely many
matrix-rank-one elements \(c_j\in O\) with
\(\bigcap_j\operatorname{Ann}_A(\bar u c_j)=0\). Right-clear the matrix
unit \(e_{11}\) to obtain \(c_0=e_{11}t\in O\), \(t\in\Sigma\), of
rank one. The ideal \(J=Oc_0O\) acts nontrivially on the faithful
module \(\bar uO\); thus \(\bar uJ\) is nonzero and faithful. For any
nonzero \(q\in A\), it cannot annihilate \(\bar uJ\), since clearing
\(q\) on the right would give a nonzero annihilator in \(O\). Some
\(c=ac_0b\), \(a,b\in O\), therefore has \(\bar u c q\ne0\), and
has rank exactly one. Successively intersect the annihilators, choosing
against a nonzero member of the current intersection. Finite length of
\(A_A\) terminates this strictly decreasing chain. Each \(c_j\) lifts
to \(R\), because \(O\) is its actual image.

Suppose an integral matrix \(H\) at this fibre has \(w\in\ker H\),
an integral column \(u\) nonzero modulo its image, and an integral row
\(v\) with \(vw\ne0\). Apply (4) to all triples \((H,uc_j,v)\),
choosing one \(h=x_1^N\in U\). Some separator detects \(hvw\), so
the correction \(K=uc_jhv\) sends \(w\) nontrivially outside the old
image. Its image has length at most one, hence is simple and disjoint
from the old image. Since \((H+K)w=Kw\ne0\), this simple image lies
in \(\operatorname{im}(H+K)\). The identity \(H=(H+K)-K\) now shows
\(\operatorname{im}(H+K)=\operatorname{im}H\oplus\operatorname{im}K\).
Thus the rank increases by one at the chosen fibre and decreases nowhere.

Write \(I=\sum a_jR\), and start with \(b=0\in I\). At a deficient
fibre the endomorphism given by \(b\) has nonzero kernel and some
\(a_j\) lies outside its image. The preceding exchange with row \((1)\)
replaces \(b\) by \(b+a_j c h\), remaining in \(I\). For each
\(0\leq i<s\), the closed set \(\{\mathfrak m:\sigma_{\mathfrak m}(b)\leq i\}\)
decreases, and one decreases strictly at every update, since a deficient
weighted rank is less than \(e_{\mathfrak m}g_{\mathfrak m}=s\).
The Noetherian space \(X\) admits no infinite such sequence for finitely
many thresholds. At termination all fibre endomorphisms are surjective,
hence invertible by finite length. Therefore \(b\in I\cap U\).

## 4. Regularity, right Ore, fullness and residues

Fix \(\mathfrak m\), set \(A=R\otimes_C C_{\mathfrak m}\) and
\(I=\mathfrak m C_{\mathfrak m}A\). The local coefficient algebra is
finite free, so \(A\) is \(C_{\mathfrak m}\)-flat and
\[
 I^j/I^{j+1}=(\mathfrak m^j C_{\mathfrak m}/\mathfrak m^{j+1}C_{\mathfrak m})
 \otimes_{k_{\mathfrak m}}F_{\mathfrak m}.
\]
These are finite direct sums of the fibre on both sides. Multiplication
by \(u\in U\) is injective on each layer. Thus \(uv=0\) or \(vu=0\)
puts \(v\) in every \(I^j\). Its finitely many Weyl coefficients then
vanish by [Krull intersection](https://stacks.math.columbia.edu/tag/00IP)
in the finite local coefficient module. Vanishing at all maximal central
localizations implies vanishing in \(R\). Hence every \(u\in U\) is
regular on both sides. The definition gives multiplicativity, \(1\in U\)
and \(0\notin U\).

We need a central-ideal Ore lemma. Let \(A\) be right Noetherian,
\(I=(z_1,\ldots,z_l)A\) with central generators, and \(A/I\) semiprime
right Goldie. The elements regular modulo \(I\) satisfy right Ore.
For a right ideal \(E\), the Rees ring \(\bigoplus I^jt^j\) is a
quotient of \(A[Z_1,\ldots,Z_l]\), hence right Noetherian. Its graded
right ideal \(\bigoplus(E\cap I^j)t^j\) has generators of bounded
degree, so \(E\cap I^h\subseteq EI\) for some \(h\geq1\).
For \(r\in A\) and \(c\) regular modulo \(I\), Goldie's quotient
first gives \(rc_1-cr_1\in I\), with \(c_1\) regular modulo \(I\).
If \(rc_j-cr_j=\sum_{|\alpha|=j}z^\alpha v_\alpha\), right-clear the
finitely many \((c+I)^{-1}(v_\alpha+I)\) with a common regular
denominator \(d+I\). Then \(v_\alpha d-cw_\alpha\in I\), and
\[
 c_{j+1}=c_jd,\qquad
 r_{j+1}=r_jd+\sum z^\alpha w_\alpha
\]
improve the error to \(I^{j+1}\). For \(E=rA+cA\), choose the above
\(h\), write \(rc_h-cr_h=ra+cb\), \(a,b\in I\), and obtain
\(r(c_h-a)=c(r_h+b)\) with \(c_h-a\) regular modulo \(I\).
This finite right-sided argument extends the domain case of
[content localization, §3](tensor-content-generation.md#3-regularity-ore-localization-and-division-residues);
the regular-mod-semiprime-ideal localization method is due to
[Ardakov--Brown, §3.6](https://arxiv.org/pdf/math/0412401v1).

For \(r\in R,u\in U\), set \(K=\{v\in R:rv\in uR\}\), a finite
right ideal. Exact central localization identifies its localization at
\(\mathfrak m\) with the analogous ideal in \(A\). The lemma supplies
an element there regular modulo \(\mathfrak mA\); clearing its central
denominator gives \(k\in K\) invertible in \(Q_{\mathfrak m}\).
Thus \(KQ_{\mathfrak m}=Q_{\mathfrak m}\) everywhere. Section 3 gives
\(v\in K\cap U\), so \(rv=uw\) for some \(w\in R\). This proves
right Ore and constructs the injective localization \(T=RU^{-1}\).

Every two-sided ideal \(J\) of \(R\) is generated by its Weyl
coefficients. Choose a term \(b_{\alpha,\beta}x^\alpha y^\beta\) of
maximum total degree, with exponent vectors \(\alpha,\beta\), and apply
the commuting derivations \(\prod_i\operatorname{ad}(y_i)^{\alpha_i}
\operatorname{ad}(-x_i)^{\beta_i}\). Only the chosen exponent pair
survives, giving \(\alpha!\beta!\) times its coefficient in \(J\cap B\).
Here \(\operatorname{ad}(c)(r)=[c,r]\).
Rational scalars are invertible; subtract these extracted terms and
descend in degree. Hence \(J=(J\cap B)R\). The Azumaya isomorphism
\(B\otimes_C B^{\mathrm{op}}\cong\operatorname{End}_C(B)\), checked
étale locally by matrix units, makes \(H=J\cap B\) invariant under
all coefficient endomorphisms. Choose a projective dual basis \(p_i,f_i\),
so \(b=\sum_i p_i f_i(b)\) with \(f_i:B\to C\) linear. The maps
\(b\mapsto f_i(b)1\) preserve \(H\). Thus \(H=(J\cap C)B\),
and \(J=(J\cap C)R\). If \(RuR\) were proper for \(u\in U\), its
central ideal would lie in a maximal ideal, forcing that fibre of \(u\)
to vanish. Consequently every \(u\in U\) is full.

The maps \(\psi_{\mathfrak m}\) exist by localization. To invert a
regular \(\bar a\in F_{\mathfrak m}\), lift it to \(a\in R\) and
pack \(aR+\mathfrak mR\). It has full image at \(\mathfrak m\); at
every different maximal ideal a scalar in \(\mathfrak m\) outside that
ideal already has invertible image. Thus it contains \(u=av+w\in U\),
\(w\in\mathfrak mR\), giving
\(\bar a^{-1}=\phi_{\mathfrak m}(v)\phi_{\mathfrak m}(u)^{-1}\).
All right fractions are in the image, proving surjectivity. A fraction
\(ru^{-1}\) maps to zero exactly when \(r\in\mathfrak mR\), so
\(\ker\psi_{\mathfrak m}=\mathfrak mT\).

For a maximal right ideal \(L\) of \(T\), put \(K=L\cap R\).
It is finite and misses \(U\); packing gives a fibre where
\(\phi_{\mathfrak m}(K)Q_{\mathfrak m}\) is proper. Enclose this ideal
in a maximal right ideal of \(Q_{\mathfrak m}\). Its inverse image is
proper and contains \(L=KT\), since \(ru^{-1}\in L\) implies \(r\in K\).
Maximality forces equality, so \(\mathfrak mT\subseteq L\). This proves
the asserted exhaustion of simple modules.

## 5. Generator counts, integral corrections and sharpness

All hypotheses of [Artinian rank exchange](artinian-rank-exchange.md#1-hypotheses-and-conclusions)
now hold with weights \(e_{\mathfrak m}\), bound \(s\), rank preservation
from (4), and saturation exactly the definition of \(U\). Its localized
generator assertion gives (1). To check the passage to an arbitrary
finite \(T\)-module \(N\), choose generators \(n_i\) and let
\(M=\sum n_iR\subseteq N\). Then \(M\otimes_R T\cong N\): it is
surjective, and a fraction mapping to zero has numerator zero after
multiplication by its unit denominator. Tensor associativity identifies
the fibres. A list of \(p\) generators bounds every fibre length by
\(pg_{\mathfrak m}\), so the nonnegative integer maximum exists; any
generating list also proves the lower bound in (1). No compression or
dimension input enters this step.

Assume (K). The infinite central field \(\mathbb Q\), right Noetherianity,
and full regular right Ore set verify the hypotheses of
[relative full-Ore compression, Corollary B](relative-full-ore-2026-10-30.md#1-statements).
Every finite \(U\)-torsion module \(E\), meaning \(E\otimes_R T=0\),
is cyclic. Write \(E=qR\), choose \(d\in U\) with \(qd=0\), and
write a prescribed \(\beta\in E\) as \(q b\). For a prescribed
\(a\in U\), Theorem A there supplies
\[
 1=dv_0+(b+ha)dv_1.
\]
If \(d\) is a unit then \(E=0\); otherwise (K) permits this application.
Multiplying by \(q\) gives \(q=(\beta+(qh)a)dv_1\), so
\(E=(\beta+za)R\) with \(z=qh\). This is the precise regular-tail
torsion compression required by the exchange theorem. Its affine and
marked conclusions now give (2) and (3), in the displayed right order.
The lower bound \(k(M)\leq\mu_R(M)\) follows by tensoring a generating
list. If \(\rho(M)=\max_{\mathfrak m}\operatorname{length}(M_{\mathfrak m})/g_{\mathfrak m}\),
then \(k(M)=\lceil\rho(M)\rceil\): a finite generating list and
\(1\leq g_{\mathfrak m}\leq s\) leave finitely many possible ratios.
The ceiling cannot be replaced by a floor. For (3), a projective frame
of size \(L\) bounds \(n_{\mathfrak m}\leq Lg_{\mathfrak m}\) and
\(t_{\mathfrak m}\geq1\), so \(\ell\leq(L+1)s\); no splitting of
\(dP\) is assumed.

If \(\dim C=d_C<\infty\), the total-degree graded ring of \(R\)
is finite over the central ring
\(Z=C[X_1,\ldots,X_n,Y_1,\ldots,Y_n]\), of dimension \(d_C+2n\).
The [direct filtered dimension bridge, §5](intrinsic-finite-krull.md#5-a-direct-filtered-dimension-bridge)
applies: the filtration is exhaustive and nonnegative, its graded ring
is right Noetherian and finite over \(Z\), and the regular module has
a good filtration. It gives \(\operatorname{Kdim}_R R\leq d_C+2n\)
without requiring domain symbols. The quotient bound gives (K).

Finally ordered monomials show that \(x_1R\) consists exactly of terms
with positive \(x_1\)-exponent, so \(R/x_1R\ne0\). Since \(x_1\in U\),
this quotient vanishes after localization and in every \(Q_{\mathfrak m}\).
Thus \(M_z=R^z\oplus R/x_1R\) has \(k(M_z)=z\) and has \(z+1\)
explicit generators. If it had \(z\) generators, a surjection
\(R^z\to M_z\) followed by projection would be a surjective endomorphism
of the Noetherian module \(R^z\), hence injective by stabilization of
the kernels of its powers. The original surjection could then hit no
nonzero element of the second summand, a contradiction. For \(z=0\),
nonzero cyclicity gives the same conclusion. This proves sharpness.
