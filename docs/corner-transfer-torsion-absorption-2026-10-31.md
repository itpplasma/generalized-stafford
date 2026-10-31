# Exact transfer through nonzero corners

31 October 2026. Initial read: generalized-stafford@d50a96e66a109228dc0404ad4e0ac2c17e39d0c5;
concurrent additive-source work at ce580a5f0cdd583b365736ff611654a8824f5c37
was read and is preserved. This note proves a property-transfer theorem, not
unrestricted Stafford or TA. It has a complete written proof and self-audit;
no independent review, Lean verification, or historical-priority claim is made.

Rings are nonzero, associative and unital. All modules are right modules.
Regular means regular on both sides. Endomorphism multiplication is composition.
A corner eRe has identity e, not the identity of R unless e=1.

## 1. The theorem and its exact quantifiers

For a prime right Noetherian ring R, write TA(R) for:

    for every regular d in R, every a!=0 and every B in R,
    some H in R makes dR+(B+Ha)dR contain a nonzero two-sided ideal.

Write S(R) for the same assertion with right-ideal equality to R, equivalently
1=dU+(B+Ha)dV for some H,U,V. If R is simple, TA(R) and S(R) are equivalent.

**Theorem.** Let R be prime right Noetherian.

1. For every nonzero idempotent e in R, E=eRe is prime right Noetherian and

       TA(R) if and only if TA(E).                         (1)

   The idempotent need not be full: ReR can be a proper ideal.
2. For every n>=1, TA(R) is equivalent to TA(M_n(R)).
3. For every nonzero finitely generated projective P_R,
   TA(R) is equivalent to TA(End_R(P)). P need not be a generator.
4. For simple right Noetherian rings, S is Morita invariant, with a regular
   anchor and an arbitrary nonzero, possibly singular affine tail.

The assertion concerns the full property, quantified over all inputs.
An isolated diagonal-amplified certificate is not assumed to descend.
In the simple case the qualitative projective transfer already follows
from [affine projective comparison](affine-projective-comparison.md).
The prime non-full-corner statement and the explicit two directions below
are the contribution of this note to the current dossier, not a claim of
historical priority for corner methods or Morita theory.

## 2. Elementary corner facts

Put E=eRe. For any right ideal L of E,

    LR intersect E = L.                                   (2)

Indeed, if x=sum_i l_i r_i also lies in E, then x=xe=sum_i l_i(e r_i e)
belongs to L. Ascending chains of right ideals of E therefore extend to
strict ascending chains in R. Thus E is right Noetherian.
If x,y in E satisfy xEy=0, then xRy=x(eRe)y=0; primality of R proves
primality of E. Goldie's theorem consequently applies to both R and E.
We use its standard consequences: regular elements form a right Ore set,
regular principal right ideals are essential, and an essential right ideal
contains a regular element.

If J is a nonzero two-sided ideal of R, then

    eJe != 0.                                            (3)

Choose j!=0 in J. Primality first gives r with erj!=0, then s with
erjse!=0. This element lies in eJe. In particular eJe is a nonzero
(two-sided) ideal of E even when e is not full.

If d is regular in E, the padded element

    D = d+(1-e)                                          (4)

is regular in R. To prove this, suppose Dx=0. Multiplication on the left
by 1-e gives x=ex and hence dx=0. If x!=0, primality supplies r with
xre!=0. Then xre is a nonzero element of E killed on the left by d, a
contradiction. If xD=0, similarly x=xe; choose r with erx!=0 and use
right regularity of d in E. Thus both annihilators of D are zero.

Two more facts are needed for the reverse direction. First, Re is a
finitely generated right E-module. The right ideal ReR of the right
Noetherian ring R has a finite generating family chosen from the elements
re: write ReR=sum_i r_i eR. Multiplication on the right by e gives

    Re=(ReR)e=sum_i r_i e E.                              (5)

Thus if M is finitely generated over R, Me is finitely generated over E.

Second, if M is Goldie-torsion over R, Me is Goldie-torsion over E.
For m in Me, its right annihilator A in R contains a regular element,
hence is essential. Given a nonzero right ideal X of E, choose 0!=x in X.
Essentiality supplies 0!=y=xr in A. Primality gives s with yse!=0.
Now yse=x(e r s e) belongs to X intersect A intersect E. Hence A intersect E
is essential in E, and contains a regular element of E. This element kills m.
The argument proves torsion after taking a corner; it does not assume it.

## 3. The scalar-to-module interface, with the ordinary annihilator

For a prime right Noetherian ring A, TA(A) is equivalent to:

    for every finitely generated Goldie-torsion C_A, x in C and t!=0,
    there are h in C and a nonzero two-sided ideal J of A such that
    CJ is contained in (x+ht)A.                           (TC-TA)

This is the specialization of [scalar compression](scalar-compression.md)
to the family of all nonzero ideals. Here is its ordered reconstruction.

For two torsion elements c,u, choose a common regular right annihilator b.
TA at (b,t,0) gives nonzero J contained in bA+HtbA. Put z=c+uHt.
If j=bv+Htbw is in J, then uj=uHtbw=zbw lies in zA. Since HtJ is
contained in J, cj=zj-uHtj also lies in zA. Replacing j by rj gives
(cA+uA)J contained in zA. Starting with x, merge a finite generating list.
The new vector always remains in x+Ct, and at each step the annihilating
ideal is the ordered product of the previous ideal and the new J.
It is nonzero by primality. This proves (TC-TA).

Conversely, take C=A/dA, x=Bd+dA and t=ad!=0. Write h=H+dA.
Then (TC-TA) says that a nonzero ideal annihilates
A/[dA+(B+Ha)dA]. Applying the annihilation statement to 1 gives precisely
the required containment. The zero module uses the ideal A.
No annihilator of a quotient-category object is substituted for the
ordinary two-sided annihilator in this argument.

## 4. Descent to a corner: the correct padded certificate

Assume TA(R). Given regular d in E, a!=0 in E and B in E, use the regular
D in (4). TA(R), with tail a and offset B, supplies H and a nonzero ideal J
contained in DR+(B+Ha)DR. Notice that a is usually SINGULAR in R; the
nonzero-tail quantifier is essential here.

Since aD=ad and BD=Bd, compressing each expression on both sides by e gives

    e[DR+(B+Ha)DR]e
       contained in dE+(B+(eHe)a)dE.                     (6)

For example, the two cofactors r,s become ere,ese, because

    eDr e=d(ere),
    e(B+Ha)Ds e=(B+(eHe)a)d(ese).

Consequently eJe is contained in the right-hand side of (6). It is nonzero
by (3), proving TA(E). For an exact identity the same calculation gives

    e=d(eUe)+(B+(eHe)a)d(eVe).                            (7)

This is valid because the padded anchor and corner-supported tail kill the
cross terms. It is not a claim that arbitrary matrix identities survive
compression of each factor separately.

## 5. Ascent from a non-full corner

Assume TA(E). Let C be a finitely generated Goldie-torsion right R-module,
x in C, and 0!=t in R. We prove (TC-TA) over R.

Primality gives r,s in R such that

    c=e r t s e != 0.                                    (8)

Indeed eRt is nonzero, and multiplying a chosen nonzero element by Re
is again nonzero. By Section 2, Ce is finitely generated Goldie-torsion
over E. Apply (TC-TA) over E to its offset xse and tail c. Obtain y in Ce
and a nonzero two-sided ideal J of E with

    (Ce)J contained in (xse+yc)E.

Define h=yr, z=x+ht, and the two-sided ideal K=RJR of R, where RJR denotes
finite sums of products. Since ye=y,

    zse=xse+y r t s e=xse+y(e r t s e)=xse+yc.             (9)

The ideal K is nonzero because it contains J. Moreover

    CK=C(RJR)=(Ce)JR
       contained in (zse)ER
       contained in zR.                                (10)

This is (TC-TA) over R, so TA(R) follows. Equations (8)--(10) are an
integral lift: h is an actual element of C, and all ring factors remain in R.
There is no idempotent lift from a localization, no arbitrary endomorphism
lift, and no cancellation of a singular element.

For the original scalar datum, apply this construction to C=R/dR,
x=Bd+dR and t=ad. A representative y=Ye+dR gives H=Yer in R.
The resulting K=RJR lies in dR+(B+Ha)dR. If R is simple, K=R, so
membership of 1 provides U,V in the original ring.

## 6. Matrices, projectives and Morita equivalence

The matrix ring M_n(R) is right Noetherian: its right ideals are right
R-submodules of the finite module M_n(R)_R, using diagonal scalar matrices.
It is prime: given nonzero matrix entries x_ij and y_kl, choose c with
x_ij c y_kl!=0 and multiply between the two matrices by the matrix with
sole entry c at (j,k). Apply (1) to the matrix idempotent E_11, whose
corner is R. This proves the matrix equivalence.

A nonzero finitely generated projective P is the image of a nonzero
idempotent e on R^n, and End_R(P)=e M_n(R)e. The matrix equivalence and (1)
prove the asserted projective equivalence, without requiring e to be full.
For a simple ring, nonzero idempotent corners are simple: if J is a nonzero
ideal of eAe with A simple, then AJA=A, and compressing this equality gives
J=eAe. Thus TA equals S at both endpoints. Together with the usual
progenerator description of Morita equivalence, this proves part 4.

### A rank-one correction and the actual transferred ideal

There is also a direct witness refinement. Assume TA(R), set E=End_R(P),
and fix regular d in E, nonzero a in E and B in E. One may choose H factoring
through R: H(q)=p_0 phi(q), with p_0 in P and phi in Hom_R(P,R).

First d is injective on P. If 0!=u were in its kernel, choose dual maps
psi,phi and v in P with psi(u)!=0 and phi(v)!=0. Primality gives r with
psi(u)r phi(v)!=0. The nonzero endomorphism q |-> ur phi(q) would be killed
by d, a contradiction. Exact Goldie localization makes d_Q an injection
on the finite-length semisimple Q-module P_Q, hence an isomorphism. Thus
C=P/dP is finitely generated Goldie-torsion.

Since ad!=0 in E, choose p with adp!=0 and a dual map phi with
c=phi(adp)!=0. Apply (TC-TA) to C, x=pi(Bdp), t=c. Lift its correction
y to p_0 in P and put H(q)=p_0 phi(q). For Psi=(B+Ha)d,
pi(Psi(p))=x+yc. If J is the resulting nonzero ideal, then

    PJ contained in N=dP+Psi(P).

Define L_J={T in E:T(P) is contained in PJ}. This is a two-sided ideal
of E because every endomorphism preserves PJ. It is nonzero. Indeed P is
faithful: a nonzero value of a dual map, together with primality, prevents
PJ from vanishing for nonzero J. Choose 0!=u in PJ, nonzero dual values
psi(u),phi(v), and r separating them as above. Then q |-> ur phi(q) is a
nonzero member of L_J. For every T in L_J, projectivity of P lifts T through
the surjection P direct_sum P -> N, (p,q) |-> dp+Psi(q). Therefore

    0!=L_J contained in dE+(B+Ha)dE.                     (11)

No projectivity of N or of dP is assumed. In the simple case J=R,
N=P and a section of this surjection reconstructs U,V with the exact
identity. This refinement specializes the earlier simple-ring projective
comparison, and explicitly supplies the ordinary annihilating ideal in
the prime case.

## 7. Why this does not complete the universal theorem

The finite-centre specialization note supplies certificates for diagonal
amplifications of scalar input triples. To use (6) in the reverse direction
one would need certificates at padded anchors and CORNER-SUPPORTED,
generally singular tails, not merely at dI,aI,BI. A certificate for one
input is not the universally quantified TA property.

Likewise, a generic division-coefficient representation is not a nonzero
idempotent corner in the original ring. No representation theorem placing
every simple right Noetherian ring in the proved crossed-product class,
or in its Morita closure, has been established. All the universal sources
remain unknown exactly where they were unknown before this transfer.

The first unsupported simple-ring implication is still

    I contains a regular element, R/I is critical, t!=0
       ==> there exists H with I+HtR=R.

For the prime version replace equality by containment of a nonzero
two-sided ideal. This note neither assumes these statements unconditionally
nor declares a proof of them. The principal-square, direct ideal-exchange
and additive Amitsur-source notes retain their separate, explicitly stated gaps.

## 8. Provenance and verification

The regular Ore and essential-ideal inputs are classical Goldie theory.
The exact scalar/module interface is proved in Section 3 and recorded in
scalar-compression.md. The earlier affine-projective-comparison.md supplies
a stronger marked-width theorem in the simple case; its regular-anchor
specialization is not claimed as new here. The current contribution is the
explicit prime non-full-corner equivalence and its ordered ideal witnesses.
No absence of a known citation establishes historical originality.

The companion research/check_corner_transfer.py verifies ordered Weyl matrix
certificates before and after noncentral conjugation, finite prime-matrix
sandwich selection, and a non-full corner in a polynomial matrix order.
It rejects missing padding, unsupported corner compression, and incorrect
factor-order controls. These are finite checks, not a universal proof of
Goldie theory, projectivity, or (1). The universal conclusions rest on the
written proofs above. No Lean build, axiom audit or independent review has
been performed for this note.
