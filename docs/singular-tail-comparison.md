# Singular affine tails and strict simple-ring generation

Over a simple Noetherian ring, a nonzero source tail need not be regular.
The fixed-anchor argument extends to such tails by inserting one
separator and allowing its intermediate multiplier to be singular. The
resulting torsion-generation statement uses the unused fractional Goldie
capacity of a module and yields the strict simple-ring generator bound.

The proof uses the torsion-category, source-selection and pencil arguments
in [relative full-Ore compression](relative-full-ore-2026-10-30.md).
Its hypotheses on regular principal quotients are retained throughout.
The final comparison assumes Noetherianity on both sides; the affine and
torsion statements need only right Noetherianity.

## 1. Statements

Let R be a simple right Noetherian ring containing an infinite central
field k. A *regular* element is one whose left and right multiplication
maps are injective. Let S be the set of regular elements. Goldie's theorem
gives its classical right quotient ring

    Q=RS^(-1)=M_s(D),

where D is a division ring and s is the Goldie rank of R. Every nonzero
element a of R is *full*: its two-sided ideal RaR equals R. A full element
may be a zero divisor. Write Kdim for right Gabriel--Rentschler dimension,
with Kdim(0)=-infinity.

**Theorem 1 — singular affine tails.** Fix d in S such that R/dR is zero
or has finite integer Krull dimension. For every nonzero a in R and every
B in R there exist H,U,V in R with

    1=dU+(B+Ha)dV.                                      (1)

When N=Kdim(R/dR)>=0, the construction also retains any finite list of
the admissible epic-germ tests from the relative theorem in strata
0,...,N. Their right test tails remain regular. Only the affine tail a
has been allowed to be singular.

**Theorem 2 — singular-tail torsion generation.** Suppose that for
EVERY regular d in R, the nonzero right module R/dR, when present, has
finite integer Krull dimension. If C is a finitely generated right module
with C tensor_R Q=0, then for every nonzero e in R there is y in C with

    C=y eR.                                            (2)

**Theorem 3 — strict generator bound.** Let R be simple, left and right
Noetherian, and contain an infinite central field. Assume that for EVERY
regular d in R the nonzero right module R/dR, when present, has finite
integer Krull dimension. For every finitely generated right R-module M put

    M_Q=M tensor_R Q,
    t(M)=length_Q(M_Q),    rho(M)=t(M)/s,

where length_Q is composition length over Q=M_s(D). If mu_R(M) denotes
the minimum number of R-generators of M, then

    mu_R(M)<=floor(rho(M))+1.                           (3)

If rho(M) is not an integer, localization supplies the matching lower
bound, so mu_R(M)=ceil(rho(M)). At integer rank the theorem permits one
additional generator. If R is Artinian, semisimplicity gives the stronger
exact formula mu_R(M)=ceil(rho(M)) for every M.

No Morita equivalence to a domain is assumed. These are ordinary module
generation statements: they do not prescribe a projective complement or
a marked embedding.

## 2. Regular separators

**Lemma.** For r_0 in R, the element r_0+lambda*1 is regular for all but
at most s scalars lambda in k.

Proof. Regard r_0 as a matrix in M_s(D). If r_0+lambda*1 is singular,
its kernel contains a nonzero right D-vector with central eigenvalue
-lambda. Eigenspaces for distinct central eigenvalues are independent.
Indeed, applying r_0 minus one of the eigenvalues to a shortest nontrivial
relation would give a shorter relation, since the other scalar differences
are nonzero units. Their direct sum has D-dimension at most s. There are
therefore at most s such eigenvalues. An element of R is regular exactly
when its image in its classical quotient Q is invertible. QED.

Consequently, for any nonzero A,a in R there is r in S with Ara!=0.
Fullness of a gives r_0 with Ar_0a!=0. The pencil

    A(r_0+lambda*1)a=Ar_0a+lambda Aa

vanishes at at most one scalar, or at none when Aa=0. Avoid that scalar
and the finitely many singular shifts from the lemma. The infinitude of k
supplies the required regular r. This stronger choice is optional in
the compression proof below: primality already supplies a separator in R.

## 3. The regularity needed by source selection and the colon lemma

Use the category of S-torsion modules from the relative proof. Every
finite subset of such a module has a common right annihilator in S.
For each integer e>=0, let F_e be its exact Gabriel quotient by modules
locally of Krull dimension below e, and let G_e be the section functor
back into the S-torsion category. For a quotient R/I in that category,
q_I is the image of 1+I in G_e F_e(R/I), called its canonical germ.
Its cyclic submodule generates F_e(R/I) after applying F_e.

An admissible finite test is a tuple (e,V,q,z,b). Here V has finite
length in the e-th quotient category, q,z belong to its section module
G_e(V), q is epic in the preceding cyclic-image sense, and b is regular.
A source f meets the test when z+qfb is epic. These are exactly the
[tests of the relative proof, Section 3](relative-full-ore-2026-10-30.md#3-epic-germs-and-finite-source-selection).

The escape lemma there extends from regular b to any full b. Let W be an
S-torsion right module with a commuting left action of a division ring
Delta, let g be a nonzero element of W, and let Y be a finite-dimensional
left Delta-subspace of W. If gRb were contained in Y, a fullness expression
1=sum a_i b c_i would put gR inside sum Yc_i. The Delta-span of gR would
be nonzero, finite-dimensional
and right R-stable. A common S-annihilator of a finite basis would
annihilate that whole span. Its two-sided annihilator would then contain
a full regular element, hence 1, a contradiction. Regularity of b is
not used in this argument.

If a!=0 and b is a regular test tail, then ab!=0 and is full by simplicity.
The same finite source-selection proof therefore gives f=B+Ha meeting
any finite test list for every nonzero affine tail a. Its linear-algebra
pencils are unchanged; no inverse of a occurs.

The [mixed-anchor colon lemma, Section 4](relative-full-ore-2026-10-30.md#4-a-module-level-mixed-anchor-colon-lemma)
also needs less regularity than its original statement. It remains valid
for arbitrary L in R, provided d is regular and fdL=dC_0 for some C_0.
Put

    I=dR+fdR,  Q_0=dR+gdLR,
    K={u in R: gd u in dR},  J=dR+fdK.

The map u |-> gd u+dR gives

    R/(K+LR) ~= (dR+gdR)/Q_0.

The right side is a submodule of R/Q_0. The map u |-> fd u+J surjects
onto I/J and kills K+LR. Thus I/J is a quotient of a submodule of R/Q_0,
and the exact sequence with middle term R/J gives

    Kdim(R/J)<=max(Kdim(R/I),Kdim(R/Q_0)).             (4)

All these modules are S-torsion by their subquotient descriptions and
the common regular anchor d. Moreover, J is contained in
I_lambda=dR+(f+lambda g)dR for every central lambda. Neither statement
requires L to be regular.

Finally, the activated-pencil argument uses the section-module operator
w |-> wL. It requires vL=0 and joint epicity of v,uL, but never inverts L.
It therefore also permits arbitrary L. These are the two regularity
relaxations needed in the following induction.

## 4. Proof of the singular-tail affine theorem

If d is a unit, (1) is immediate and Section 3 supplies the tests
separately. Otherwise put N=Kdim(R/dR). For h=0,...,N+1, assert uniformly
for every nonzero a, every B and every finite admissible test list in
strata 0,...,N that some f=B+Ha meets the tests and satisfies

    Kdim(R/(dR+fdR))<=N-h.

At h=N+1 the displayed bound means that the quotient is zero. Section 3
proves the initial assertion h=0.

Suppose the assertion holds for h and put e=N-h>=0. Its first use gives
f and I=dR+fdR. If Kdim(R/I)<e, the next assertion already holds.
Otherwise Kdim(R/I)=e. Right Ore supplies T in S with fdT=dC_0.
Since a dT!=0, primality supplies r in R with a dT r a!=0.
Set

    L=T r a d,    C_1=C_0 r a d,    a'=a dT r a.

Then fdL=dC_1 and a'!=0. The element L may be singular.

Add the single admissible test (e,F_e(R/I),q_I,0,d). Its target has finite
length by the dimension-quotient theorem. Apply the same h-th assertion
a second time with offset zero and affine tail a'. Write its output as
F_2=H_2a' and set g=H_2a. Exact right-factor order gives

    F_2d=H_2 a dT r a d=gdL,
    Q_0=dR+F_2dR=dR+gdLR,    Kdim(R/Q_0)<=e.

The added test says q_I gdL is epic. Form J as in Section 3. Equation (4)
gives Kdim(R/J)<=e; since J is contained in I, it equals e. In the
finite-length object V=F_e(R/J), set v=q_J fd and u=q_J gd. Then

    vL=q_J dC_1=0.

The cokernel of v is F_e(R/I), on which uL is epic by the added test.
The activated pencil makes v+lambda u epic outside finitely many scalars.
Ordinary epic pencils preserve all old tests at f+lambda g outside
finitely many more scalars. Choose one common lambda in k.

The inclusion J subset I_lambda and this epicity kill F_e(R/I_lambda).
Its dimension is at most e, so it is below e. Finally

    f+lambda g=B+(H+lambda H_2)a

retains the original affine constraint. This proves the next assertion.
After N+1 steps the quotient is zero. Membership of 1 gives (1).

An inserted separator may be necessary; its regularity is not. For
example, in R=M_2(A_1(Q)), write x,p for the Weyl pair with [p,x]=1,
I_2 for the identity matrix, and e_ij for the matrix units. Take

    d=T=xI_2,    f=0,    a=e_12.

Then fdT=d0 and I=dR+fdR=dR is proper, but the naive tail a dT a is zero. The regular
matrix r=I_2+e_21 instead gives a'=x^2e_12!=0 and
L=x^2(e_12+e_22). This L annihilates e_11 and is singular, illustrating
why the proof must allow it without treating it as a denominator.

## 5. Torsion generation with a singular tail

Under the hypotheses of Theorem 2, regular-tail cyclicity from
[Corollary B of the relative theorem](relative-full-ore-2026-10-30.md#1-statements)
gives C=cR. This uses only the a=1 case of Theorem 1. The zero module is
immediate. Otherwise c has a regular right annihilator d. Apply (1) with
this d, a=e and B=0:

    1=dU+(He)dV.

Multiplication by c gives c=cHe dV. Hence cHe generates C, and y=cH
proves (2). No regular element inside the possibly singular right ideal
eR is asserted or needed.

## 6. Using fractional Goldie capacity

Now impose all hypotheses of Theorem 3, including left Noetherianity and
the finite dimension condition for every regular principal quotient.
First suppose 0<t=t(M)<s. Decompose Q_Q into s simple right ideals E_jQ,
where E_1,...,E_s are orthogonal primitive idempotents of Q. Right
denominator clearing gives nonzero x_j in R intersect E_jQ. Left
clearing gives f_j=c_jE_j in R with c_j regular. Thus

    f_jx_l=0 for j!=l,  e_j=f_jx_j!=0,
    length_Q(e_jQ)=1.

These e_j need not be idempotents of R; the displayed orthogonality of
f_j and x_l is what the proof uses.

Choose m_1,...,m_t in M successively so the images of m_j e_j under the
localization map M -> M_Q have Q-spans filling M_Q. Indeed, if the image
of M e_j lay in the Q-submodule already spanned, then so would the image
of M R e_j R. Fullness Re_jR=R would put the image of all of M there,
hence all of M_Q, contrary to the current nonzero quotient. Each nonzero
added image has simple Q-span and increases the length by one. No
injectivity of M -> M_Q is assumed.

Put L=sum_(j<=t) m_j e_jR. The quotient C=M/L is finitely generated
Goldie-torsion. Apply (2) to C with e=e_(t+1), and lift the chosen element
to m_(t+1) in M. The t+1 elements m_j e_j generate M. Define

    z=sum_(j<=t+1) m_jf_j.

Orthogonality gives z x_l=m_l e_l for every l<=t+1. All the chosen
generators therefore belong to zR, proving M=zR when 0<rho(M)<1.
The rank-zero case is ordinary torsion cyclicity.

For arbitrary rho(M), put q=floor(rho(M)). The semisimple module M_Q
contains Q^q. Choose Q-independent free generators there and clear their
right denominators individually, obtaining m_1,...,m_q in M. The map
R^q -> M they define is injective: its kernel localizes to zero and is a
submodule of the Goldie-torsion-free module R^q. The quotient has
normalized rank rho(M)-q in [0,1), so the preceding cases make it cyclic.
The q chosen elements and one lift prove (3).

## 7. Classical input and scope

For finite-length modules over simple Noetherian non-Artinian rings,
prescribed nonzero-tail generation is already in Stafford,
[*Generating modules efficiently over noncommutative rings*, Proposition
1.3, printed p.74 (1982)](https://doi.org/10.1007/BFb0092926).
The present argument retains the categorical source-selection machinery
and extends the singular-tail conclusion under the finite regular-principal
quotient hypotheses. No historical priority is claimed for the mechanism
or its consequences without further comparison.

Simplicity is used to make every nonzero source product full and to obtain
the regular separator. Regularity remains necessary for the fixed anchor,
for the right test tails and for the denominator-clearing steps. Theorem 1
uses only one principal quotient of finite Krull dimension; Theorems 2 and 3
require that condition for every regular principal quotient. Theorem 3 also
uses left denominators to construct the elements f_j with the displayed
orthogonality relations.

The argument does not establish arbitrary ordinal descent, singular-tail
generation in arbitrary nonsimple rings, the global two-sided-spectrum
conjecture for all Noetherian rings, or marked projective comparison.
Those require additional inputs; the ordinary rank bound here does not
encode a prescribed embedding or its projective complement.
