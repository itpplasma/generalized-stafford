# A Picard obstruction to gluing minimal marked certificates

31 October 2026. Complete written argument from the separately proved
[primitive-polynomial cyclic column](primitive-polynomial-compression-2026-10-31.md).
No arbitrary-prime torsion absorption, transfinite descent, general
projective cancellation, or historical-priority claim is used. All modules
are right modules. Matrices act on columns from the left.

## 1. An exact global width theorem

Let C be a commutative domain containing Q, let R=A_1(C), with
pt-tp=1, and let e in M_2(C) be an idempotent of constant rank one.
Put L=eC^2 and M=(1-e)C^2. Thus L and M are invertible C-modules and

    C^2=L direct_sum M,       M ~= L^(-1).

For the specified endomorphism e of R^2 define its anchored width by

    w_R(e)=min{m>=1 : I_2=eU_0+sum_(i=1)^(m-1) H_i e U_i},

where all matrices belong to M_2(R). The first left coefficient is fixed
to I_2; the other coefficients are arbitrary.

**Theorem.** One has the exact formula

    w_R(e)=2  if L tensor_C L ~= C,
    w_R(e)=3  otherwise.                                    (1)

On every coefficient open where L and M are free the local width is two.
Consequently local two-term solvability does NOT imply global two-term
solvability. Its exact obstruction in this class is the Picard class
2[L]. One additional term always suffices, independently of the dimension
or Noetherianity of C. If the obstruction vanishes, a two-term certificate
already exists with entries in C.

This is a negative answer to unconditional gluing at the locally minimal
marked width. It does not claim to settle comparison with arbitrary
singular images, noninvertible affine tails, or a separately specified
compatible collection of local certificates.

## 2. Two elementary lemmas

### 2.1. Induced lines do not acquire new isomorphisms

For invertible C-modules E,F,

    E tensor_C R ~= F tensor_C R  iff  E ~= F.               (2)

Indeed, choose a finite principal coefficient cover trivializing E and F.
On each member, an R-isomorphism is multiplication on the left by a unit
of A_1(C_f). The total PBW filtration has associated graded domain
C_f[t,xi]. Degrees therefore add for nonzero products. A unit and its
inverse both have degree zero, so the unit belongs to C_f^*. The local
isomorphism and its inverse consequently have coefficient entries only.
Their overlap identities descend to C, proving (2). Equivalently, expand
the maps in the PBW basis; every positive-degree coefficient vanishes on
the finite principal cover, hence vanishes globally.

This argument only uses that C is a domain. The more general nonreduced
coefficient version is proved in [the geometric audit](geometric-audit-2026-10-31.md).

### 2.2. Every induced line has two explicit generators

Let E be an invertible C-module. Choose generators e_0,...,e_(n-1) and
dual maps phi_0,...,phi_(n-1) with

    sum_i e_i phi_i = id_E,       sum_i phi_i(e_i)=1.

The second identity follows by trivializing the line and taking the trace
of the first. Put

    w(t)=sum_i e_i t^i,
    theta(t)=sum_j phi_j t^(nj),
    q(t)=theta(t)w(t)=sum_(i,j) phi_j(e_i)t^(i+nj).

All exponent pairs i+nj are distinct. The coefficients at the diagonal
positions i+ni sum to one, so q is primitive and deg(q)<=n^2-1. Since E
has rank one, for each i the identity of polynomial-valued elements is

    w(t) theta(t)(e_i)=e_i q(t).                            (3)

Choose D>=max(1,n^2-1). Thus every class of e_i in
(E tensor_C R)/wR is annihilated on the right by q. The primitive-polynomial
column (1,p^D,...,p^((n-1)D)) makes the image of this direct sum of
principal quotients cyclic. Consequently

    E tensor_C R = wR + z_E R,
    z_E=sum_i e_i p^(iD).                                  (4)

For n=1 the conclusion is immediate. The displayed generators are
explicit; their reconstruction cofactors have no asserted uniform order
bound. Equation (4) is a direct application of the polynomial column
theorem, not of general Stafford or relative rank-preservation machinery.

## 3. Proof of the exact width formula

Write L_R=L tensor_C R and M_R=M tensor_C R. The ring R embeds in the
quotient division ring of A_1(Frac(C)); the latter is a Noetherian domain
by PBW and hence has that division ring by Goldie. These embeddings let us
compare ranks and detect zero submodules of finite projectives.

Suppose I_2=eU_0+HeU_1. The map

    Phi:L_R direct_sum L_R -> R^2,
    Phi(l_0,l_1)=l_0+Hl_1

is onto. It splits because R^2 is projective. Its kernel embeds in
L_R direct_sum L_R, which embeds in R^4. Tensoring this split sequence
with the division ring preserves its direct-sum decomposition. Source
and target both have rank two, so the kernel summand becomes zero.
Injectivity into the free module over that division ring makes the
kernel zero already over R. Thus Phi is an isomorphism, retaining the
specified first inclusion L_R -> R^2. Quotienting by that first summand
gives M_R ~= L_R. By (2), M~=L. Since M~=L^(-1), this is equivalent to
L tensor L~=C.

Conversely, an isomorphism g:L->M and its inverse define coefficient
matrices H and U on C^2=L+M by

    H|_L=g, H|_M=0,       U|_M=g^(-1), U|_L=0.

Then HeU=1-e, so I_2=e+HeU. One term is impossible by rank. This proves
the first line of (1) and the necessary obstruction for the second.

For the upper bound, set E=Hom_C(L,M), another invertible module. Finite
projectivity and the central PBW coefficient expansion identify

    E tensor_C R = Hom_R(L_R,M_R),
    End_R(L_R)=R.

In the second equality a choice of the natural central-line equivalence
is understood: the endomorphism corresponding to r acts on the R factor
by left multiplication. The right R-module structure on Hom_R(L_R,M_R)
is composition on the right with this endomorphism. By (4), choose two
maps g_1,g_2 generating this right module. Their images jointly generate
M_R. To see this without a Morita assertion, locally trivialize the lines
to check that the evaluation map

    Hom_R(L_R,M_R) tensor_R L_R -> M_R

is an isomorphism; the coefficient cover detects kernel and cokernel.
Thus (g_1,g_2):L_R^2 -> M_R is onto. It splits because M_R is projective;
write a section as (h_1,h_2)^T, with h_i:M_R->L_R. Extend g_i and h_i
by zero on the complementary summands of R^2, obtaining H_i and U_i.
Then

    I_2=e+H_1 e U_1+H_2 e U_2.                            (5)

This proves w_R(e)<=3 and completes (1).

## 4. An explicit local-two/global-three example

Let k be any characteristic-zero field and take

    C=k[u,v,z]/(uv-z(1-z)),       R=A_1(C),
    e=[[1-z,u],[v,z]].

The ring C is a domain: the defining polynomial is primitive and linear
in v over k[u,z], and u is relatively prime to z(1-z). Direct
multiplication gives e^2=e and tr(e)=1. The coefficient surface is smooth:
the partial derivatives of uv-z+z^2 are v,u,2z-1; their simultaneous
vanishing would give u=v=0,z=1/2, which does not satisfy the equation.
The principal opens
U=D(1-z), V=D(z) cover Spec(C). Put

    S_U=[[1-z,-u],[v,1-z]],       det(S_U)=1-z,
    S_V=[[u,z],[z,-v]],           det(S_V)=-z.

They are invertible on their respective opens and satisfy

    e S_i=S_i E_11.

Hence each localization has the completely explicit two-term certificate

    I_2=e+(S_i E_21 S_i^(-1))e(S_i E_12 S_i^(-1)).          (6)

The first columns l_U=(1-z,v)^T and l_V=(u,z)^T generate L on U,V.
Their transition function is

    l_V=[u/(1-z)] l_U.                                   (7)

This line has infinite order in Pic(C). Here is a direct proof using only
units. Localization at u gives C_u=k[u,u^(-1),z]. Therefore

    (C_z)^*=k^* z^Z,
    (C_(1-z))^*=k^*(1-z)^Z.                              (8)

For the first equality, a unit maps after inverting u to a unit
lambda u^a z^b of k[u,u^(-1),z,z^(-1)]. The proper prime
(u,z-1) of C_z rules out a>0; applying the same argument to its inverse
rules out a<0. The second equality uses the prime (u,z) instead.
All displayed remaining monomials are units, proving (8).

On the overlap, u is a unit because uv=z(1-z) is a unit, and

    C_(z(1-z))=k[u,u^(-1),z,z^(-1),(1-z)^(-1)].

If L^tensor m were trivial, for any integer m, the m-th power of (7)
would be a ratio of units from the two charts. By (8) that ratio has
u-exponent zero, whereas [u/(1-z)]^m has u-exponent m. Thus m=0.
In particular L^tensor 2 is not trivial. Formula (1) now proves

    w_(R_z)(e)=w_(R_(1-z))(e)=2,       w_R(e)=3.             (9)

The obstruction concerns the specified noncentral idempotent in M_2(R),
even though its entries lie in the central coefficient algebra. It
persists after adjoining the Weyl pair. This is an actual failure of
global minimal-width gluing, not a finite-field pencil counterexample or
a failure of a particular algorithm.

## 5. Explicit global correction sources of orders zero and sixteen

Projection to the first coordinate identifies

    L~=(u,1-z)=J,       M~=(u,z)=K,
    JK=uC,             Hom_C(L,M)~=K^2/u.

The projections are injective because the displayed rank-one lines embed
in C^2 over a domain; the first-coordinate images are the stated ideals.
The ideal identity follows from uv=z(1-z) and z+(1-z)=1. In particular
K^2 is generated by e_0=u^2, e_1=uz, e_2=z^2. A dual frame is

    phi_0=(1-z)^2/u^2,       phi_1=2(1-z)/u,       phi_2=1.

These are actual maps K^2->C: their products with each e_i belong to C,
using uv=z(1-z). Moreover sum_i e_i phi_i=1 in Frac(C).
The construction in Section 2.2 gives

    w=u^2+uz t+z^2 t^2,
    q=(1-z)^2+v(1-z)t+v^2 t^2
      +2u(1-z)t^3+2z(1-z)t^4+2zv t^5
      +u^2 t^6+uz t^7+z^2 t^8.

The coefficients of t^0,t^4,t^8 sum to one. Thus q is primitive of
degree eight, and (3)-(4) give the exact right-ideal equality

    K^2 R=wR+hR,       h=u^2+uz p^8+z^2 p^16.             (10)

All right multiplication orders in this equality are fixed as written.
It supplies two explicit maps g_w,g_h:L_R->M_R, given in the fractional
ideal coordinates by multiplication on the left by w/u and h/u.
Their zero extensions to R^2 are the actual polynomial matrices

    H_k=[[(1-z)k/u, k],
         [-(1-z)^2 k/u^2, -(1-z)k/u]],       k=w,h.        (11)

Every entry is in R, since k belongs to K^2R and the displayed fractions
are the dual maps already checked. They satisfy H_k e=H_k and
(1-e)H_k=H_k. Their differential orders are zero and sixteen. A split
surjection as in Section 3 supplies U_1,U_2 for (5). No order bound or
explicit closed formula for those right cofactors is asserted.

The [exact verifier](../research/verify_marked_picard_gluing.py) checks
the idempotent, both chart diagonalizations and cleared local certificates,
the primitive coefficient witness, all three polynomial pairing
identities behind (10), and the integral correction matrices (11). It
also rejects corrupted identities. The Picard obstruction and the
universal generation equality (10) are proved above; finite computation
is not substituted for either argument.

## 6. Consequence for the remaining programme

A universal rule preserving the locally minimal marked width across
central charts is false, already on this smooth affine coefficient
surface. The correct equality problem must retain the gluing class of the
marked complement. In this rank-one idempotent case that class is exactly
2[L] in Pic(C), and one spare term absorbs it after one Weyl extension.

The construction leaves the unrestricted non-FBN-prime scalar producer,
transfinite activation, and arbitrary noncentral marked comparison open.
It converts one potential universal gluing target into a sharp obstruction
theorem with an exact local/global gap, rather than declaring all those
different problems solved.

The separate [all-rank classification](marked-width-k0-classification-2026-10-31.md)
identifies the exact analogous obstruction in K0(C) for coefficient
idempotents of any rank over smooth integral affine C. That further
composition uses global comparison, cancellation and Quillen
K-theory, unlike the direct proof above.
