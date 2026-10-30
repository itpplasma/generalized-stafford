# Projective anchored width over scalar S1 domains

This conditional theorem supersedes the `ceil(n/r)+1` bound of
[matrix anchored width](matrix-anchored-width.md). It gives `floor(n/r)+1`
for every finite projective, without heredity or a split saturated image.
All modules are right modules; multiplication of maps means composition.
Here A is the base domain and K=Q(A) its fraction division ring; n and r
are K-dimensions until Section 3, where they are quotient composition
lengths. The map E in Section 2 is unrelated to the Schur ring E in the
categorical note. Section 5 uses L=dP and N=P/L locally; its N is not a
Krull-dimension ceiling.

## Exact conditional theorem

Let A be a unital bilateral Ore domain, K=Q(A), satisfying scalar S1:

    for every q!=0 in A, there exist u,h,v in A with 1=qu+hqv.

Let P be a nonzero finite projective A-module, n=dim_K(P_K), and let
d in End_A(P) have rank r=dim_K(im(d_K)), with 1<=r<=n.
For every injective a in End_A(P) and every prescribed list
B_1,...,B_(m-1) in End_A(P), there exist H_1,...,H_(m-1) and
U_0,...,U_(m-1) in End_A(P) such that

    id_P=dU_0+sum_(i=1)^(m-1) (B_i+H_i a)dU_i,
    m=floor(n/r)+1.

No Noetherianity or central-field hypothesis is imposed here. Neither dP
nor its saturation is assumed projective or split. Scalar S1 already
forces A to be simple: a two-sided ideal containing q!=0 contains 1.
The affine scalar identity implies the displayed S1 specialization;
the proof needs only that specialization.

The separate [affine projective comparison theorem](affine-projective-comparison.md)
removes the domain and Morita-to-domain assumptions for simple bilateral
Noetherian rings with an infinite central field and finite integer right
dimensions of all nonzero regular principal quotients. It uses prescribed
singular-tail torsion generation instead of scalar S1. Its Noetherian
specialization has different hypotheses from the scalar-S1 theorem here.
The abstract torsion-based consumer also covers this domain theorem,
because Section 1 proves its torsion hypothesis. The equality criteria
in Section 5 apply to both.

## 1. Prescribed-tail generation

Prescribed-right-tail affine unimodularity is prior (Stafford 1977,
Theorem 4.1, pp.254–255; Theorem 6.2, p.262); those rank hypotheses
and conclusions differ from the conditional scalar-S1 compression below.

For torsion elements xi,eta in a right A-module and t!=0, right Ore
provides alpha,q!=0 with xi alpha=eta q=0 and q=t alpha. Indeed take a
common right multiple of t alpha_0 and beta_0, where
xi alpha_0=eta beta_0=0. Choose 1=qu+hqv and put z=xi+eta h t. Then

    z alpha v=eta,       z(1-alpha v h t)=xi.

Thus xi A+eta A=zA, with the multiplication order retained. Induction
makes every finitely generated torsion module cyclic. If N=wA and b in N
is prescribed, compressing b,w gives N=(b+y t)A for some y in N.

More generally, let M be finitely generated of K-rank k, let t!=0,
and prescribe b_1,...,b_L in M with L>=k+1. Then some y_j in M satisfy

    M=sum_(j=1)^L (b_j+y_j t)A.

For the first k slots choose z_j=b_j+y_j t with independent localized
images. If W is the preceding K-span, choose w in M with w_K outside W.
Since W is a right K-subspace, w_K t is outside W; at least one of b_j
and b_j+w t lies outside W. Exact Ore localization makes the quotient
by these k columns finitely generated torsion. Compress its prescribed
(k+1)-st offset with tail t and lift the adjustment. Unused y_j may be
zero. This includes k=0 and does not require a torsion splitting.

## 2. Integral projective reconstruction

Choose E:A^r->P with T=dE injective and im(T_K)=im(d_K).
Since a_K is invertible, aT has a K-linear left inverse F:P_K->K^r.
Choose a split embedding j:P->A^N with retraction p:A^N->P.
A common nonzero LEFT denominator c clears the finitely many entries
of Fp_K. Hence the actual A-linear map Z=(cFp_K)j:P->A^r satisfies

    ZaT=cI_r.

Here cI_r is LEFT coordinate multiplication on A^r. No map on P is
being defined by right multiplication of every vector by a noncentral c.

Put ell=floor(n/r), M=P/dP, and let pi:P->M be the quotient map.
Its rank is k=n-r. There are L=ell*r column slots, and

    L>=k+1,       equivalently (ell+1)r>n.

Apply Section 1 with tail c to the offsets pi B_i T(e_j).
Lift the resulting adjustments to columns y_(i,j) in P, forming
Y_i:A^r->P, and set H_i=Y_i Z. The adjusted quotient columns are

    pi((B_i+H_i a)T(e_j))=pi B_i T(e_j)+pi(y_(i,j))c.

They generate M. Thus the actual map P direct_sum (A^r)^ell -> P
with components d and (B_i+H_i a)T is onto. Projectivity of P gives an
integral section (V_0,...,V_ell). Setting U_0=V_0 and U_i=EV_i proves
the theorem in End_A(P). Denominators were cleared before H_i was formed;
no rational section was asserted to be integral.

## 3. Integral Morita transfer

Projective lifting and Morita methods are prior (Stafford 1976, Lemma 2.1
and Theorem 2.2, p.172; Stafford 1977, §4.6, pp.256–257); the former
ideal-summation theorem permits rational coefficients.

Let R=End_A(G) for a finite projective generator G of K-rank s.
The integral equivalence P |-> P tensor_R G preserves projectivity,
injectivity, identities, composition and the actual endomorphism rings.
It therefore transfers every affine input and all the displayed witnesses.

A is bilateral Goldie, and this property is Morita invariant. The
[integral denominator argument](matrix-anchored-width.md#2-regular-s1-for-endomorphisms-of-projectives-over-a)
identifies Q(R)=End_K(G_K)=M_s(K); its essential-ideal argument uses
semiprime Goldie hypotheses and does not require Noetherianity here.
This identification depends on that linked denominator argument; it is not
a consequence of rational matrix units alone. Goldie and Morita structure
theorems remain foundational inputs, rather than results proved here.
Define n=length_(Q(R))(P_Q) and r=length_(Q(R))(im(d_Q)). These are
exactly the A-ranks after transfer: a simple right M_s(K)-module tensors
with K^s to one K-dimension. There is no extra factor s in the bound.
This includes every M_s(A) and every such integral Morita partner.
Goldie localization alone supplies no integral equivalence to a domain.

## 4. Rank lower bound and the extra term

Each localized summand in an identity has image length at most r, so

    n<=mr,       m>=ceil(n/r).

If r does not divide n, this is floor(n/r)+1. Thus EVERY fixed affine
input in the theorem's scope attains the rank lower bound.

If r divides n, put q=n/r. Over any nondivision A choose a nonzero
nonunit x and d=diag(xI_r,0) on A^n. Even an unanchored q-term identity
would, by concatenating the active columns and rows, give square matrices

    I_n=C(xI_n)W.

Since M_n(A) embeds in M_n(K), it is directly finite. The displayed
right inverse makes C invertible over A, so (xI_n)WC=I_n. A diagonal
entry gives xz=1, making x a unit in a domain, a contradiction.
The theorem gives exactly q+1 terms, including for every fixed affine
input. Thus floor(n/r)+1 is the optimal uniform bound over nondivision
S1 domains. The extra term is sometimes necessary, not always:
e=diag(I_r,0), a=I and B_i=0 attain ceil(n/r) by coordinate blocks.
Over a division ring, invertibility of a absorbs all offsets into H_i,
and elementary linear algebra attains ceil(n/r) in every case.

## 5. Exact marked-image criteria at integer equality

These criteria require no S1. Let R be semiprime right Goldie with simple
Artinian quotient Q, let P be finite projective, and suppose n=qr>0
with lengths measured over Q as above. Put L=dP, N=P/L and pi:P->N.
The unshifted anchored width, with a=I and B_i=0, equals q if and only if

    L is a direct summand of P,       N is isomorphic to L^(q-1).

Indeed a q-term identity makes Phi:L^q->P, with first column the marked
inclusion L->P and other columns H_i|_L, onto. Its kernel has localized
length zero and lies in the Q-torsion-free module L^q subset P^q.
Hence Phi is an isomorphism, proving both conditions. Conversely choose
such an isomorphism retaining the inclusion and a projection alpha:P->L.
Extend its other columns g_i by H_i=g_i alpha. Since L is projective,
d:P->L has a section beta. If V_i are the inverse components of Phi,
U_i=beta V_i give the identity.

For fixed injective a and offsets B_1,...,B_(q-1), q terms are possible
if and only if L splits and there exists an isomorphism
Theta:L^(q-1)->N whose columns satisfy

    theta_i-pi B_i|_L=f_i a|_L,       f_i in Hom_R(P,N).

Necessity follows from the same Phi with columns (B_i+H_i a)|_L and
f_i=pi H_i. Conversely projectivity of P lifts f_i through pi to H_i.
The induced quotient map is Theta, so Phi is onto and hence an isomorphism
by the same kernel argument. A section of d:P->L supplies the U_i.

Injectivity of a identifies L with aL. The required maps on aL extend
precisely when their restriction classes vanish in

    coker[Hom_R(P,N)->Hom_R(aL,N)] = Ext^1_R(P/aL,N).

This follows from the Hom exact sequence and projectivity of P. Vanishing
is required for at least one Theta. For a=I, splitting makes restriction
onto, even with arbitrary offsets. For q=1 both criteria reduce to L=P.
In the conditional domain/Morita scope and the separate affine comparison
theorem's scope, failure of the respective criterion forces exactly q+1
terms. A torsion-free quotient alone is insufficient:
the marked isomorphism type and affine extension classes must also match.
The spare slot (m-1)r>=n-r+1 in Section 2 absorbs residual torsion;
at mr=n that slot disappears.

## 6. Consequences and explicit Weyl certificates

Combining this theorem with [fixed-anchor gluing](fixed-anchor-gluing.md)
gives the bound for every finite projective over a simple bilateral
Noetherian domain containing an infinite central field with right
Gabriel–Rentschler Kdim<=omega, and over its integral Morita partners.
The dimension hypothesis produces universal scalar S1; it is not used in
Section 2. A finite principal quotient for only one d does not supply this
universal hypothesis. Left Ore is separately needed for Section 2
and is supplied here by bilateral Noetherianity; opposite S1 is not a
hypothesis of this projective construction.
The same conclusion applies to the existing [filtered](proof.md),
[centrally finite symbol](central-finite-symbols.md), and
[coordinate](coordinate-producer.md) S1 classes with their stated inputs.
Examples include [Weyl algebras, smooth integral differential-operator rings
and Laurent–Euler rings](applications.md), and [simple crossed products
by finite-rank free abelian groups](crossed-products.md), including simple
algebraic quantum tori over infinite fields. No new S1 producer is asserted.

Here A=A_1(Q), Dx-xD=1, d_x=diag(xI_r,0), e=diag(I_r,0).

| n | r | d | a | Offsets | Terms | Rank bound |
|---|---|---|---|---|---|---|
| 1 | 1 | d_x | I | zero | 2 | 1 |
| 3 | 2 | d_x | I | zero | 2 | 2 |
| 4 | 2 | d_x | I | zero | 3 | 2 |
| 5 | 3 | d_x | I | zero | 2 | 2 |
| 4 | 2 | e | I | zero | 2 | 2 |
| 4 | 2 | e | xI_4 | zero | 3 | 2 |

These are exact certificates, not numerical approximations. Non-tracked
supporting evidence is the [construction verifier](../.lake/research/active/wave1-scripts/wave2-conjU-general/verify.py)
and [independent verifier](../.lake/research/active/wave1-scripts/wave2-conjU-audit/verify.py).
The latter reconstructs nine certificates, checking 193 PBW matrix entries
and 478 polynomial-vector identities. Polynomial action tests every coordinate
on 1,t,...,t^b for a proved differential-order bound b, which determines
an operator of order <=b exactly in characteristic zero. These ignored
paths are local evidence, not tracked dependencies of the argument.

## Status and boundary

The argument is written and independently model-audited; it is not
human-reviewed or formally verified. Its general domain conclusion remains
conditional on scalar S1. The separate affine projective theorem proves
the same bound without Morita equivalence to a domain under its field
and finite regular-principal-quotient hypotheses. Unrestricted Conjecture U
for simple bilateral Noetherian rings outside the available torsion
generation hypotheses remains open.
No originality claim is made. Relative to Robson (1976) and Stafford (1976, 1977),
the proposed additional content is the conditional integral affine bound
floor(n/r)+1 and its marked-image equality criteria. [PLAN.md](../PLAN.md)
records the reported Stafford (1978, 1982) inspections and remaining source
gaps; the comparison is not exhaustive and priority remains open. These
documentary attributions do not supply exact archival theorem statements
sufficient to decide priority. The [proof dossier](proof.md) and
[live plan](../PLAN.md) retain separate application, attribution, semantic
correspondence, formal-verification and human-review gates.
