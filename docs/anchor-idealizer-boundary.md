# Why anchor-preserving operators do not always activate a correction

Replacing scalar coefficients by all operators preserving the anchor ideal
does not always make a valid auxiliary correction generate the colon
quotient. The counterexample below is a simple left and right Noetherian
principal ideal domain R over the two-element field. For every nonzero s in R,
the right quotient R/sR has finite length. Thus the obstruction already occurs
where [relative compression has a direct field-free proof](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field).
It concerns activation of a fixed correction, not compression itself or
the possibility of choosing the correction and its coefficient together.

## 1. The failed selection statement

All modules are right modules. For a regular element d of a ring R, its
left idealizer is

    I_d={h in R:h dR is contained in dR}.

An element h of I_d induces an endomorphism of X=R/dR by
phi_h(r+dR)=hr+dR. Suppose f,g belong to R and L is a regular denominator
with fdL in dR. Define the right ideals

    I=dR+fdR,             Q=dR+gdLR,
    K_0={r in R:gd r belongs to dR},
    J=dR+fdK_0.

For every h in I_d one has J contained in dR+(f+hg)dR. Indeed, if
r belongs to K_0, then

    fd r=(f+hg)d r-h(gd r),

and the last term belongs to dR. This preserves the anchor inclusion
used in the [mixed-anchor colon argument](relative-full-ore-2026-10-30.md#4-a-module-level-mixed-anchor-colon-lemma).
The inclusion does not ensure that some such h activates the correction.

**Proposition.** There are a simple bilateral Noetherian principal ideal
domain R, nonzero d,T in R, and f,g in R such that, with L=Td and the
ideals above,

    R/I is simple,        e=Kdim(R/I)=0,
    fdL belongs to dR,    Kdim(R/Q)<=e,
    (1+I)gdL generates R/I,

but no h in I_d makes (1+J)(fd+hgd) generate R/J. Here Kdim is right
Gabriel--Rentschler Krull dimension, with Kdim(0)=-infinity. For every
nonzero s in R, the right quotient R/sR has finite length. The set S=R\{0}
is a bilateral Ore denominator set of regular full elements, meaning RsR=R. The affine tail can be 1 and
there are no additional retained tests.

These are the auxiliary quotient and top-generation requirements in
[direct controlled lifting](controlled-lifting-frontier.md#1-conventions-and-the-direct-lifting-lemma).
The denominator has the ordered form used by the fixed-anchor induction:
f_2=gdT lies in the zero-offset source class R(dT) and f_2d=gdL.

## 2. A simple skew Laurent principal ideal domain

Let k=F_2 be the two-element field and let

    K=k(x_i:i in Z),     sigma(x_i)=x_(i+1),
    R=K[t,t^(-1);sigma],     tc=sigma(c)t for c in K.

The variables x_i are algebraically independent, and theta denotes
sigma^(-1). Each rational function has finite variable support. A
nonconstant rational function has a smallest and largest index on which
it depends, so no nontrivial shift fixes it. Therefore K^sigma=k and
sigma has infinite order.

Leading terms show that R is a domain. Cancelling leading coefficients
gives left and right Euclidean division for skew polynomials over K.
After normalizing lowest Laurent exponents, the same division argument
shows that every left or right ideal of R is principal: choose a nonzero
element of least width, where width is the difference between largest
and smallest exponents, and divide any other element after normalization.
A nonzero remainder would have smaller width. Hence R is left and right
Noetherian.

To verify simplicity, choose an element of least width in a nonzero
two-sided ideal. Multiplication by units normalizes its lowest exponent
to zero and its constant coefficient to one. Its commutator with any
c in K has zero constant coefficient, so if nonzero it has smaller
width. Thus every such commutator vanishes. A nonzero term of exponent
j!=0 would force sigma^j(c)=c for all c in K, which is impossible.
The normalized element is 1, proving simplicity.

Consequently every nonzero element is regular and full. The Ore condition
also follows directly from bounded-degree common multiples: for nonzero
skew polynomials s_1,s_2, the equation s_1u=s_2v is a right K-linear
system in coefficients of u,v. With sufficiently large degree bounds it
has more unknowns than equations and a nonzero solution. The domain
property makes both u and v nonzero. Laurent normalization gives right
Ore; the opposite calculation gives left Ore.

If a nonzero Laurent polynomial s has width n, normalize its lowest
exponent to zero. Modulo sR its nonzero lowest coefficient eliminates
negative powers, and its highest coefficient eliminates powers at least
n. Thus 1,t,...,t^(n-1) span R/sR as a right K-space. Every R-submodule
is a right K-subspace, so this quotient has finite R-module length, at
most n. Width zero gives a unit and a zero quotient.

Let H be the right R-module K, with its usual right K-action and
vt=theta(v). The relation tc=sigma(c)t holds on H. This module is simple
because it is one-dimensional over K, and

    End_R(H)=K^theta=k.

## 3. A cyclic anchor with only scalar actions on its head

Put a=x_0 and b=x_0^3. Their classes in the additive quotient
K/(theta-1)K are k-linearly independent. To see this, suppose
theta(c)-c=A(x_0), where A is a nonzero k-linear combination of x_0 and
x_0^3. For nonconstant c let m,n be its extreme dependence indices.
If m<=0, theta(c) depends on x_(m-1), while c and A do not. If m>0,
the variable x_n occurs in c but neither theta(c) nor A. Both are
impossible. A constant c gives zero instead.

Define X=K^3 with coordinatewise right K-action and

    (v_0,v_1,v_2)t=
      (theta(v_0)+a theta(v_1)+b theta(v_2),
       theta(v_1),theta(v_2)).

This invertible theta-semilinear map defines a right Laurent action.
The submodule N=K(1,0,0) is isomorphic to H, and X/N is H direct_sum H.
It is the whole socle of X, where the socle is the sum of simple
submodules. Indeed a simple submodule outside N would embed into X/N,
so would be isomorphic to H. An embedding H -> X sends 1 to a t-fixed
vector (c_0,c_1,c_2). Its last coordinates lie in k and satisfy

    c_0-theta(c_0)=a c_1+b c_2.

The independent classes force c_1=c_2=0, contradicting the assumed
embedding outside N. Every nonzero submodule of X contains a simple
submodule, since X has finite K-dimension. Thus N is essential: it meets
every nonzero submodule. It is also the radical, the intersection of
maximal submodules. A simple quotient not killing N would split N off
from X, contrary to essentiality; conversely X/N is semisimple. Hence
X/N is the head of X, its largest semisimple quotient.

An endomorphism phi of X acts on N by a scalar c in k and on X/N by a
matrix B in M_2(k). Write its first-coordinate off-diagonal entries as
l_1,l_2 in K. Commuting with t gives, modulo (theta-1)K,

    [a]B_11+[b]B_21=c[a],
    [a]B_12+[b]B_22=c[b].

The independent classes imply B=cI_2. Therefore every endomorphism acts
on the head by either zero or the identity. This does not assert that
End_R(X) itself has only two elements.

The vector q=(0,1,x_0) generates X. Its head and the head of qt are the
K-linearly independent pairs (1,x_0) and (1,x_(-1)). Hence qR maps onto
X/N. Essentiality gives N contained in qR, and therefore qR=X. Four
successive t-translates of q are right K-linearly dependent, so its
annihilator is a nonzero right ideal. Choose a principal generator d.
The map r -> qr then identifies

    X=R/dR,      q=1+dR,

with d a nonzero nonunit.

## 4. Valid controlled-lifting data

The k-space Hd has infinite dimension. Write d=sum_j t^j c_j with
finite coefficient support. Choose infinitely many integers M whose
index windows {M-j:c_j!=0} are pairwise disjoint and avoid every variable
in the coefficients. Then

    x_Md=sum_j x_(M-j)c_j.

In a nontrivial finite k-linear combination of these elements, a variable
in one chosen window has a nonzero coefficient and occurs nowhere else.
The combination cannot vanish. Choose independent s_1,s_2 in Hd and
y_i in H with y_id=s_i. Lift the head pairs (y_1,0) and (y_1,y_2) to X
and multiply by d. Since q generates X, this supplies f,g in R with

    v=qfd having head (s_1,0),
    u=qgd having head (s_1,s_2).

The head of u generates H direct_sum H: its pair and its t-translate
have nonzero determinant, since s_2/s_1 is not theta-fixed.
Essentiality then gives uR=X. Likewise vR contains N and has head
H direct_sum 0, so it has length two. Consequently X/vR is simple,
proving that I=dR+fdR is proper and e=0.

Set K_0=ann_R(u)={r:gd r belongs to dR}. If ur=0, both s_1r and s_2r
vanish. Thus vK_0 is a submodule of N. It is nonzero: otherwise
ur -> vr would define an endomorphism of X whose head sends
(s_1,s_2) to (s_1,0), impossible for a scalar head action. Simplicity
of N gives

    vK_0=N,       J/dR=N,       R/J=X/N=H direct_sum H.

There is L_0 in ann_R(v) with s_2L_0!=0. Otherwise ann_R(v) would be
contained in ann_R(s_2), defining a map vR -> H sending v to s_2.
Every such map kills N: a nonzero restriction would retract the simple
N from the nonsplit length-two module vR, contradicting essentiality.
The map therefore factors through vR/N=H and sends v to cs_1 for some
c in k, contrary to independence of s_1,s_2.

Put w=s_2L_0!=0. Fullness of d gives r in R with wrd!=0; otherwise
wRd=0 and RdR=R would force w=0. Set

    T=L_0r,       L=Td=L_0rd.

These elements are nonzero, hence belong to S. They satisfy vL=0 and
s_2L!=0, so fdL belongs to dR. The quotient R/Q is a quotient of the
finite-length X and therefore has Krull dimension at most zero. In the
simple quotient R/I=X/vR, the image of gdL has nonzero second head
coordinate s_2L, so generates R/I. All the stated controlled-lifting
conditions hold, with f_2=gdT and f_2d=gdL in the indicated order.

## 5. No idealizer coefficient activates this source

For h in I_d, the endomorphism phi_h(qr)=qhr acts on X/N by cI_2 for
some c in k={0,1}. In R/J=X/N the candidate generator is therefore

    (1+J)(fd+hgd)=head(v+phi_h(u))
                 =(s_1,0) if c=0,
                   (0,s_2) if c=1.

Neither vector generates H direct_sum H. At e=0 the Gabriel quotient
is the identity, so failure of generation here is exactly failure of
the epic-germ activation test. The anchor inclusion from Section 1
continues to hold for every h.

Thus a coefficient cannot always be selected after an arbitrary valid
auxiliary source g has been fixed. A joint construction of g and its
coefficient is not excluded. In particular, the counterexample does not
refute field-free finite-length compression, which holds for this ring,
or higher-dimensional compression as a theorem.
