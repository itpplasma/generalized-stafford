# Relative rank exchange and affine generation

Rank preservation under integral rank-one corrections gives primitive
matrix pairings, prescribed affine generators and projective comparison
with a separate capacity in each division-ring fibre. The last integral
generator is supplied by torsion compression; localized generator counts
already follow from rank preservation alone.

## 1. Hypotheses and conventions

Let R be a nonzero unital ring. Let S be a multiplicative
set containing 1, consisting of elements regular on both sides, and
satisfying the right Ore condition. Put T=RS^(-1), so R embeds in T.
Let X be a nonempty Noetherian topological space, with surjective ring
maps rho_x:T -> D_x onto division rings for every x in X. Assume:

* Every maximal right ideal of T is ker(rho_x) for some x, and
  S={r in R:rho_x(r)!=0 for every x in X}.
* For every finite matrix Q over R and every integer i, the set
  {x:rank_(D_x)(Q_x)>=i} is open in X.
* **Rank preservation (RP).** For every finite integral matrix Q,
  matching integral column u and integral row v, there exists h in S
  such that rank(Q_x+u_x h_x v_x)>=rank Q_x for every x in X.
* **Right torsion compression (RTC).** For every finitely generated
  right R-module C with C tensor_R T=0, every b in C and every s in S,
  there exists y in C such that C=(b+ys)R.

Here integral means having entries in R, and a subscript x means
extension of scalars to D_x. All modules are right modules, all matrices
act on columns, and products retain their written order. In particular
a row f acts by f(z)=sum_i f_i z_i. Write M_T=M tensor_R T and
M_x=M tensor_R D_x. No flatness of D_x over R or T is assumed.
Write e_i for a standard coordinate column and e_i^t for its row.

The division residues detect finitely generated T-modules. Indeed a
nonzero such module N has a maximal submodule, hence a simple quotient
T/J with J a maximal right ideal. By hypothesis J=ker(rho_x), so this
quotient is D_x. Its quotient map kills NJ and factors through
N/NJ=N tensor_T D_x. Thus vanishing in every residue implies N=0.
The same argument detects a finitely generated cokernel. Right Ore
localization supplies right fractions z s^(-1) and is exact.

## 2. Rank increase and primitive pairing

Over a division ring D suppose Qw=0, vw!=0 and u is outside im Q.
For h!=0 set Q'=Q+uhv. Then Q'w=uh(vw), so
u=Q'w[h(vw)]^(-1) belongs to im Q'.
The identity Q=Q'-uhv gives im Q contained in im Q'. Conversely
im Q' is contained in im Q+uD. Consequently rank Q'=rank Q+1.

For a fixed-size integral matrix put Z_i(Q)={x:rank Q_x<=i}.
These sets are closed. An RP correction makes every Z_i decrease
weakly, and the preceding kernel witness makes at least one decrease
strictly. There are finitely many relevant i. An infinite succession
would make one of their descending chains decrease strictly infinitely
often, contradicting the Noetherian property of X. Thus any procedure
that supplies this witness whenever its target fails terminates.

**Primitive pairing.** If a finite m-by-n matrix A over R satisfies
A_x!=0 for every x, there are an integral row u and column v with
uAv in S. Start v=0. At a fibre where (Av)_x=0, choose j with
(Ae_j)_x!=0. Apply RP to Q=Av, column Ae_j and row 1, and replace
v by v+e_j h. This preserves every rank and removes the chosen zero.
Termination gives z=Av nonzero in every fibre. Starting u=0, at a
zero of uz choose i with (z_i)_x!=0. Apply RP to scalar Q=uz,
column 1 and row z_i, and replace u by u+h e_i^t. The new scalar
at that fibre is h_x(z_i)_x!=0. Termination gives uAv in S.

**Finite fibre extraction.** Every submodule W of R^p has a finite list
of actual elements whose images span the same subspace as W in every
D_x^p. For a finite list H in W, let H also denote its column matrix,
and put

    U_i=union_H {x:rank H_x>=i},       1<=i<=p.

These sets are open, hence quasi-compact because X is Noetherian.
For each i choose finitely many such rank loci covering U_i and combine
all their columns into one list J. At a fixed x, the image span of W
is spanned by a finite list from W, since it lies in D_x^p. If its
dimension is j>0, the cover of U_j makes J_x attain dimension at
least j. Containment gives equality of the spans; dimension zero is
immediate. For p=0 use the empty list. A split free frame transfers
the assertion to every submodule of a finitely generated projective
module. The selected list need not generate W over R.

## 3. Prescribed generators and the localized count

Let M be a finitely generated right R-module and put
k=max_x dim_(D_x) M_x. This maximum is a finite nonnegative integer,
since X is nonempty and any finite generating tuple bounds the dimensions.
For every q>=k+1, beta_1,...,beta_q in M and s_1,...,s_q in S,
there are y_1,...,y_q in M such that

    M=sum_(i=1)^q (beta_i+y_i s_i)R.                 (1)

Choose a presentation M=R^p/K. Finite fibre extraction supplies a
finite list in K with the same relation image in every fibre; let J
be its column matrix. It need not generate K over R.
Lift beta_i to b_i in R^p and initialize z_i=0 for i<q.
Let Q have as columns the relation list
and b_i+z_i s_i for i<q. At a deficient fibre rank Q_x<p put
k_x=dim M_x=p-rank J_x. This equality uses right exactness;
J_x records the relation image, without asserting injectivity of
K tensor_R D_x -> D_x^p. The map D_x^(q-1) -> M_x has
image dimension less than k_x and domain dimension q-1>=k_x.
Choose a nonzero kernel vector w and a coordinate w_i!=0.
Cancel its corrected-column combination by relation columns to obtain
a kernel vector wtilde of Q_x with that same corrected coordinate.

Choose e_alpha outside im Q_x. Changing z_i to z_i+e_alpha h
changes Q by e_alpha h v, where v has entry s_i in the chosen
corrected slot and zero elsewhere. Thus v_x wtilde=(s_i)_x w_i!=0.
RP and Section 2 preserve all ranks and increase this deficient rank.
Termination gives rank Q_x=p everywhere. The first q-1 corrected
elements therefore generate a submodule L with (M/L)_x=0 for all x.
Residue detection gives (M/L)_T=0. Apply RTC in M/L to the remaining
beta_q and s_q, and lift the correction to M. This proves (1).
When k=0 and q=1 the preliminary list is empty and M_T=0 already;
when M=0 all corrections can be zero.

Write mu_B(N) for the minimum number of generators of a finitely generated
right B-module N, with mu_B(0)=0. The proof gives mu_R(M)<=k+1.
Without RTC its first stage, with q=k+1, gives k actual elements
generating M_T. For k=0 residue detection gives M_T=0 directly.
Conversely every generating list of M_T generates each M_x. Hence,
under the other hypotheses alone,

    mu_T(M_T)=max_x dim_(D_x) M_x.                  (2)

More generally let N be any finitely generated right T-module, choose
T-generators n_i and put M=sum_i n_i R inside N. Then M_T -> N is
surjective. It is injective because a right fraction m s^(-1) mapping
to zero has m=0 after multiplication by the unit s. Thus M_T is
isomorphic to N, and tensor associativity extends (2) to

    mu_T(N)=max_x dim_(D_x)(N tensor_T D_x).         (3)

## 4. One exact projective column

Let P be a finitely generated projective right R-module and let d,a
belong to End_R(P), its ring of R-linear endomorphisms. Fix a frame
iota:P -> R^L and p_0:R^L -> P with p_0 iota=id_P.
Suppose rank(a_x d_x)>0 for every x. The matrix A=iota a d p_0
is nonzero in every fibre. Primitive pairing supplies u,v with
c=uAv in S. Define the actual column xi and actual row Z by

    xi=d p_0 v,       Z=u iota,       F=c^(-1) Z_T.

Then xi is in dP and

    Za xi=c,          Fa xi=1,        cF=Z_T.        (4)

This makes one dual integral by construction, using only right Ore.
Put K=dP intersect ker(Za). Right fractions
give K_T=dP_T intersect ker(Fa): if z s^(-1) in dP_T is killed by
Fa, then Za z=0 in T, hence in R. On dP_T the map
E(z)=z-xi Fa z is a projection onto K_T.

Put V_x=im d_x. The residues of actual K span exactly
V_x intersect ker(F_x a_x). One inclusion follows from its defining
equations. For the other, lift a vector in this intersection to
z in dP_T, using surjectivity T -> D_x and a projective frame.
Its Fa z has zero residue, so E(z) has the prescribed residue.
Write E(z)=k s^(-1) with k in K; its residue lies in the span of
actual K. This proves the assertion without a flat residue map.
Since F_x is onto on a_x V_x by (4), it follows that

    dim a_x(K residue image)=rank(a_x d_x)-1.        (5)

Indeed that image is the kernel of F_x restricted to a_x V_x.

## 5. Comparison with varying fibre capacities

For P,d,a as above set n_x=dim P_x, r_x=rank d_x and
t_x=rank(a_x d_x)>0. If

    ell=max_x ceil((n_x-r_x+1)/t_x),                (6)

then every prescribed B_1,...,B_ell in End_R(P) admits H_j,U_j
in End_R(P), including U_0, with

    id_P=dU_0+sum_(j=1)^ell (B_j+H_j a)dU_j.        (7)

The maximum in (6) exists: n_x is bounded by the frame size, and
all quantities are integers with t_x>=1. The same conclusion holds
for any larger ell. No projectivity or splitting of dP is required.

Use xi,Z,c,F,K from Section 4 and write pi:P -> M=P/dP.
Finite fibre extraction in the frame of P supplies a finite list in K
whose residue spans equal those of K at every x. Let K_0 be its
generated R-submodule. Starting with H_j=0, put

    N(H)=sum_(j<ell) pi(B_j+H_j a)dP
                         +pi(B_ell+H_ell a)K_0.

Fix actual finite generating lists of dP and K_0. Form Q(H) over R
by applying iota to the dP list, then to the corrected dP lists
for j<ell, then to the corrected K_0 list for j=ell. At a deficient
fibre rank Q(H)_x<n_x choose subspaces W_x in V_x and W'_x in
the residue image of K on which a_x is injective, of dimensions
t_x and t_x-1 respectively. Equation (5) supplies the latter choice.
The map from W_x^(ell-1) direct_sum W'_x to M_x induced by the
corrected blocks has domain dimension ell t_x-1>=n_x-r_x,
but image dimension less than dim M_x=n_x-r_x. It has a nonzero
kernel vector (v_j). For some j, a_x v_j!=0; choose a nonzero
coordinate beta of iota_x a_x v_j. Choose alpha so that
p_0 e_alpha is outside the current column image in P_x.

Change only H_j by

    H_j -> H_j+p_0 e_alpha h e_beta^t iota.          (8)

This changes Q(H) by u h v, where u=iota p_0 e_alpha and v is
coordinate beta of iota a on the j-th generator block, zero elsewhere.
Represent (v_j) by the fixed generator lists. Their corrected images
sum into V_x, so cancel this sum using the first dP list. This gives
a kernel vector w of Q(H)_x with
v_x w=e_beta^t iota_x a_x v_j!=0. Also u_x is outside the old image.
RP chooses h in S, and Section 2 gives a strict rank increase there
while preserving all ranks. Termination gives full rank n_x everywhere,
so residue detection yields (M/N(H))_T=0. The fibre subspaces used
to find w were never lifted to global submodules or arbitrary maps.

Fix the resulting H^0 and let C=M/N(H^0), a finitely generated quotient
of P. Apply RTC with the class
b of pi(B_ell+H_ell^0 a)xi and c in S, obtaining C=(b+yc)R.
Lift y to ytilde in P and let Y:R -> P send 1 to ytilde.
Replace H_ell^0 by H_ell^0+YZ. On K_0 this changes nothing since
ZaK=0; on xi it adds ytilde c since Za xi=c. Thus dP and all
corrected dP images generate P. The corresponding epimorphism
P^(ell+1) -> P splits because P is projective. Its section has
components U_0,...,U_ell, proving (7). If P/dP=0, d alone has a
right inverse, independently of the positive-capacity hypotheses.

## 6. Scope and tensor specialization

The abstract argument needs neither Noetherianity of R nor a central
field. Noetherianity of the rank topology supplies the finite test lists.
Saturation of S by nonzero residues is used for primitive pairing and
the projective comparison; rank exchange and the generator conclusions
need only that elements of S have nonzero residues.

RP is a sufficient condition; necessity is not asserted. It implies
scalar unit approximation: for b=r t^(-1) in T and s in S apply RP
to scalar Q=r, column 1 and row st. Nonzero residues of r remain
nonzero in r+hst, while zero residues become h_x s_x t_x!=0.
Thus r+hst is in S and b+hs=(r+hst)t^(-1) is a unit of T.

Under the hypotheses of [content localization](tensor-content-generation.md#1-hypotheses-and-statements),
take X=Max C, primitive S and the closed division residues D_m.
Those concrete hypotheses retain right Noetherianity of R. The
localization supplies the residue hypotheses, and
[tensor rank preservation](tensor-rank-preservation.md) supplies the
open rank loci and RP with h=tau^N in S. With the stated additional
principal-quotient dimension hypotheses, [right torsion compression](bounded-torsion-compression.md#5-specializations-and-a-nonprime-example)
supplies RTC. Consequently the tensor generator bound and
[global affine projective comparison](global-projective-comparison.md)
are applications of the relative argument above. Only the latter
torsion input needs those additional dimension hypotheses.
