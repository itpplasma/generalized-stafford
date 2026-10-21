# Higher-rank anchored width: an integral Morita construction

This is a conditional consequence of base S1 with an integral construction.
Its proof has a model audit; it makes no originality or algorithmic claim.

## Exact conditional theorem

Let A be a simple bilateral Noetherian right hereditary domain satisfying S1.
Let P=A^n and 0!=d in End_A(P)=M_n(A), of Q(A)-rank r, 1<=r<=n.
With anchored width defined by

    w(d)=min{m>=1: id_P=d v_0+sum_(j=1)^(m-1) h_j d v_j},

one has

    w(d) <= ceil(n/r)+1.

In particular, conditional on the programme's S1 theorem for A_1(k),
char(k)=0, this proves the displayed bound for EVERY nonzero
matrix in M_n(A_1(k)), including nonprimitive rank-r image modules.
The sharper target floor(n/r)+1 is not proved here when r does not divide n.
The proof below has no finite-Krull hypothesis and does not consume the
separate finite-Krull Goldie scratch extension.

More precisely, heredity is used only to make the saturated image of d
a finite projective direct summand. The same conclusion holds whenever
that property is supplied separately over a simple bilateral Noetherian
S1 domain A.

## 1. Regular S1 gives prescribed-tail compression over a Goldie ring

Let S be a simple right Noetherian Goldie ring, C its regular elements,
and suppose 1=cU+HcV for every c in C. Call a right S-module C-torsion
if each vector has a right annihilator in C.
For torsion x,y and t in C, choose a_0,b_0 in C with xa_0=yb_0=0.
The classical Ore denominator set C has common regular right multiples:

    (t a_0)u=b_0 v,       u,v in C.

Indeed the right Ore property supplies u in C, v in S, and the equality;
because both t a_0 and u are regular, so is b_0 v, and therefore v is regular.
Set a=a_0 u, c=ta. Both a,c are regular, xa=yc=0.
For 1=cU+HcV and z=x+yHt, the ordered identities are

    zaV=y,               z(1-aVH t)=x.

Thus xS+yS=zS. Iterating makes every finitely generated C-torsion
module cyclic. This proof does not cancel arbitrary nonzero elements;
every denominator and every tail used here is REGULAR.

## 2. Regular S1 for endomorphisms of projectives over A

Let 0!=L be finite projective over A and S=End_A(L).
S is simple bilateral Noetherian Goldie because L is a generator:
its nonzero trace ideal is the whole simple ring A.
Its classical quotient is End_Q(L_Q), with Q=Q(A), as justified below.

If e is regular in S, it becomes invertible on L_Q; hence e is injective
and T=L/eL is finitely generated A-torsion. Base S1 and Ore compression
make T=tA. If T=0, e is invertible. Otherwise choose p in L and
phi:L->A with c=phi(ep)!=0, using a projective dual basis.
Prescribed-tail compression over A gives T=(t h c)A.
Lift psi(l)=t h phi(l) along L->T to F:L->L, using projectivity of L.
Then pi F e hits the generator t h c, so (e,F e):L+L->L is onto.
Split this epimorphism to obtain id_L=eU+F eV in S.
This establishes precisely the regular-S1 input to section 1.

The quotient and module localizations admit a direct denominator proof.
The extension S->End_Q(L_Q) is injective. If regular c in S had a nonzero
kernel on L, the generator property would give a nonzero map L->ker(c),
contradicting regularity. Thus c_Q is injective and hence invertible.
Conversely, invertibility of c_Q implies regularity in S.

For any rational map f:L_Q->P_Q put H_f={l in L:f(l) belongs to P}.
Every nonzero l in L has nonzero la in H_f by right denominator clearing,
so H_f is essential in L. Exact Morita equivalence makes Hom(L,H_f)
an essential right ideal of S. Goldie's theorem supplies regular c there.
Then fc is an original map L->P, and f=(fc)c_Q^(-1). Taking P=L proves
the asserted quotient ring; taking P=A^n proves the localized Hom identity
used below. These arguments also specify the multiplication side.

Goldie's regular-element theorem and exact Ore localization have the
semiprime right Goldie hypotheses available here; see
[Swan, Lemmas 3.13–3.14 and Corollaries 2.5/2.10](https://math.uchicago.edu/~swan/expo/Goldie.pdf).

## 3. Saturation and the integral right section

Inside P_Q let L=P intersect im(d_Q), with inclusion i:L->P.
Then L has rank r, and P/L is finitely generated torsion-free.
A finitely generated torsion-free module over a bilateral Ore domain
embeds in a finite free module by clearing common LEFT coordinate
denominators. Heredity makes P/L projective, so L is a direct summand.
Fix alpha:P->L with alpha i=id_L; write d=i d_L, d_L=alpha d.

Let N=im(d_L), regarded as a submodule of L. It has full Ore rank r,
so L/N is torsion and N is essential in L. Indeed every nonzero l in L
has some nonzero a with la in N, and la!=0 by torsion-freeness.

Under the exact Morita equivalence Hom_A(L,-),

    J=Hom_A(L,N) subset S=End_A(L)

is an ESSENTIAL right ideal. Every essential right ideal of a semiprime
right Goldie ring contains a regular element. Choose e in J regular.
Since L is projective, the map e:L->N lifts along the actual surjection
P->N induced by d_L. Thus there is an ACTUAL A-linear beta:L->P with

    d_L beta=e.

This is the required integral lift. It does not multiply vectors in L
on the right by a noncentral scalar, and does not assume a rational
section is integral. Both alpha and beta are original-ring maps.

## 4. Tail generators over a matrix quotient, retaining the anchor

Set M=Hom_A(L,P), a finite right S-module. Morita localization identifies

    Q(S)=End_Q(L_Q)=M_r(Q),
    M localized at C = Hom_Q(L_Q,P_Q)=M_(n by r)(Q).

Let q=ceil(n/r). The fixed z_0=i e in Me has localized image dimension r.
Choose q-1 further rational maps f_j:L_Q->P_Q so that the images of
z_0,f_1,...,f_(q-1) span P_Q. This is elementary division-ring linear
algebra: complete the initial r-dimensional image in blocks of at most r.

Every f_j can be written m_j c_j^(-1) with m_j in M and c_j regular in S,
by Ore localization of the module. Thus m_j=f_j c_j, and

    z_j=m_j e=f_j c_j e

has exactly the same Q-image as f_j, since c_j e is invertible on L_Q.
Consequently z_0,...,z_(q-1) in Me generate the localization M_C as a
right M_r(Q)-module. This is generation, not a claim of a free basis
when r does not divide n.

Let K=sum_(j<q) z_j S. Then T=M/K is finitely generated C-torsion.
Simplicity gives M=MeS, so some finite list from Me generates M.
Compress its images in T using section 1 with tail e. The operation
preserves the image of Me because

    (b e)+(c e)H e=(b+c eH)e.

Thus one further z_q in Me completes z_0,...,z_(q-1) to generators of M.
Write z_j=g_j e for j>=1, retaining z_0=i e unchanged.

## 5. Integral anchored reconstruction

Because L is a generator, the q+1 maps z_j:L->P jointly generate P.
Projectivity of P splits their evaluation map L^(q+1)->P, providing
A-linear V_j:P->L with id_P=sum_(j=0)^q z_j V_j. Therefore

    id_P=d(beta V_0)+sum_(j=1)^q (g_j alpha)d(beta V_j).

All cofactors belong to End_A(P), and the first left coefficient is id_P.
This proves anchored width <=q+1.

## 6. Sharpness when r divides n

Let x be any nonzero nonunit in A, let r divide n, and put
D=diag(x I_r,0) in M_n(A). A sum of fewer than n/r translates cannot be
the identity by rank over Q. If n/r translates suffice, even with every
left coefficient unrestricted, concatenate the first r columns and rows
of those coefficients to obtain square matrices C,W over A with

    I_n=C diag(x,...,x) W.

Matrices over the Ore domain embed into matrices over Q, hence are directly
finite. The displayed right inverse therefore makes C invertible and
implies diag(x,...,x)(WC)=I_n. Its diagonal entry gives a right inverse
for x; in a domain this makes x a unit, a contradiction. Consequently
w(D)>=n/r+1. The upper theorem gives equality. In particular every
rank-one matrix has width at most n+1, and diag(x,0,...,0) attains it.

## Scope

This proves the proposed strict-rank bound when r divides n. For other
ranks it is one term weaker than that target. No sharpness for arbitrary
intermediate-rank matrices or extension to nonsplit saturated images is
claimed. The theorem depends on S1 for A; it is a consequence and matrix
test of the programme, not a new S1 producer. It gives no effective witness
bounds. Classical heredity of A_1(k) is an additional application input.
