# Why finite-layer corrections need an integral comparison

Replacing scalar coefficients by all operators preserving the anchor ideal
does not always make a valid auxiliary correction generate the colon
quotient. The counterexample below is a simple left and right Noetherian
principal ideal domain R over the two-element field. For every nonzero s in R,
the right quotient R/sR has finite length. Thus the obstruction already occurs
where [relative compression has a direct field-free proof](relative-full-ore-2026-10-30.md#31-finite-source-selection-without-a-central-field).
It concerns activation of a fixed correction, not compression itself or
the possibility of choosing the correction and its coefficient together.

Right-coefficient completion has a separate limitation. Section 6 gives
an explicit output satisfying all the finite-layer conditions in
[joint-germ completion](controlled-lifting-frontier.md#42-joint-germ-completion-retains-the-affine-source-and-old-tests),
including the dimension bound, while leaving a nonzero residual. Thus
those conditions do not replace the missing integral comparison.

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

## 6. A right-completion output can retain the top obstruction

Keep the ring R, field K, automorphism theta and simple module H from
Section 2. In this section reset the anchor and all its associated data:
take X=H direct_sum H and q=(1,x_0), rather than the nonsplit module
of Section 3. For an ordinal alpha, F_alpha denotes the torsion-category
Gabriel quotient killing dimensions below alpha, as in the controlled
lifting argument. Define

    Delta=x_0+x_(-1),
    A=(x_0+x_(-2))/Delta,    B=(x_(-1)+x_(-2))/Delta,
    d=t^2+tA+B.

The coefficients lie on the right of t. They satisfy A+B=1, and direct
calculation gives qd=0: its coordinates are 1+A+B and
x_(-2)+x_(-1)A+x_0B. The vectors q and qt=(1,x_(-1)) are right
K-linearly independent, so qR=X. Width-two Laurent reduction gives
dim_K(R/dR)<=2; the surjection R/dR -> X is therefore an isomorphism.
Identify X=R/dR and q=1+dR. In particular d is nonzero and is not a unit.

Define elements s,z of the simple module H=K by its right action:

    s=x_10d=x_8+x_9A+x_10B,
    z=x_20d=x_18+x_19A+x_20B.

They are nonzero and k-linearly independent. The coefficients A,B use
only variables with indices -2,-1,0; the two positive-index windows are
disjoint, and the coefficients of x_8 and x_18 are one. Since the fixed
field of theta is k=F_2, their ratio s/z is not theta-fixed.

The following actual elements of R have the indicated images:

    c=x_20/Delta,                  f=tc+c,
    c_1=x_0x_10/Delta,
    c_0=x_(-1)x_10/Delta,          g=tc_1+c_0,
    qf=(0,x_20),                  qg=(x_10,0).

Thus v=qfd=(0,z), u=qgd=(s,0), and, for I=dR+fdR,

    I/dR=0 direct_sum H,       R/I isomorphic to H,
    e=Kdim(R/I)=0.

For nonzero y in H put p_y=t+theta(y)/y. Its right action kills y.
The width-one reduction identifies R/p_yR with yR=H, so
ann_R(y)=p_yR. Therefore the colon data are

    K_0={r:gd r belongs to dR}=ann_R(u)=p_sR,
    z p_s=theta(z)+z theta(s)/s != 0,
    vK_0=0 direct_sum H,
    J=dR+fdK_0=I.

Here the nonzero value z p_s follows from the ratio calculation, and
its cyclic submodule is H by simplicity. In particular R/J is H.
Write q_I=1+I and q_J=1+J for their canonical germs.

Choose the controlled-lifting denominator explicitly. Put

    L_0=p_z,       w=sL_0,
    r=x_10/w,      T=L_0r,       L=Td=L_0rd.

The element w is nonzero because s/z is not theta-fixed. Thus r,T,L
are nonzero, and T,L belong to the denominator set S=R\{0}. Their
actions give

    zL=0,       sL=(sL_0)rd=x_10d=s.

Consequently fdL belongs to dR and uL=u. For Q=dR+gdLR one has
R/Q=X/uLR isomorphic to H, so Kdim(R/Q)=0=e. In R/I the germ
q_IgdL is the nonzero first coordinate s and generates that quotient.
The ordered source f_2=gdT also satisfies f_2d=gdL and belongs to
R(dT). These are the controlled-lifting data used by the completion.

Now take affine tail a=1, no old tests, and the actual right coefficient
h=x_20/s in K. The source

    F=f+gdLh

has exactly the factorized form of joint-germ completion. Nevertheless,

    qFd=v+uLhd=(0,z)+(s,0)(x_20/s)d=(z,z).

Let I_F=dR+FdR. Modulo J/dR=0 direct_sum H the first coordinate z
is nonzero, so q_JFd generates R/J. Equivalently,

    I_F+J=R,       F_0(R/(I_F+J))=0.

But the new image and residual are

    I_F/dR={(y,y):y in H},       R/I_F isomorphic to H.

Thus the residual still has dimension e=0. The diagonal submodule does
not contain 0 direct_sum H, so J is not contained in I_F.

All optional higher tests hold as well. The anchor X has length two,
hence F_1(X)=0. Let q_X be its canonical germ at stratum one; it and
the germs q_XgdL and q_XFdL in that zero target are epic. Moreover
qFdL=(z,z)L=(0,0), giving
dR+FdLR=dR. Both R/(dR+FdLR)=X and R/I_F have dimension zero,
as required by the higher-quotient bound. The original affine class can
be 0+R1=R, so the displayed F also satisfies that requirement.

The coefficient h is eligible in the actual finite-basis selection:
on R/J=H the activated pair is (0,s), its offset space is zero, and
s h d=z is nonzero. The higher zero object contributes no additional
basis vector. Thus the failure is not caused by ignoring a restriction
of the selection construction.

This example refutes the inference from vanishing after adding J and
the bound Kdim(R/I_F)<=e to vanishing of the e-top of R/I_F itself.
It does not show that every coefficient is bad, exclude a stronger test
or a joint choice of g and h, or refute compression. It leaves the
joint-germ theorem and all its stated finite-layer conclusions intact.

## 7. Finite higher length does not bound the intersection of colons

A simple higher quotient does not ensure that the intersection of all
controlled-source colons still has low-dimensional quotient. In fact the
failure below persists even if the intersection is restricted to sources
whose corrections already succeed.

Reset the ring and notation for this example. Let k be a field of
characteristic zero and let R=A_2(k), with Weyl pairs (x,D) and (y,E):

    [D,x]=[E,y]=1,

and all other generator commutators zero. Put B=A_1(k)=k<y,E>, the
second Weyl factor, and S=R\{0}. The Poincare--Birkhoff--Witt (PBW)
basis and the total-degree filtration, whose associated graded ring is
k[x,D,y,E], prove that R is a bilateral Noetherian domain by leading
terms and lifting generators of leading ideals; the same argument applies
to B with graded ring k[y,E]. For simplicity, choose
a nonzero element of least total degree in a nonzero two-sided ideal:
its generator commutators lower degree and hence vanish; PBW and
characteristic zero then force all polynomial derivatives to vanish,
leaving a nonzero scalar. Thus S is regular and full, and the
Noetherian-domain Ore theorem makes it bilateral Ore.

We use right Gabriel--Rentschler Krull dimension. The classical equality
Kdim A_n(k)=n in characteristic zero is stated in
[Stafford, 1977, p.245](https://doi.org/10.1016/0021-8693(77)90224-1);
in particular Kdim B=1. Fix

    d=L=x,       f=yD,       a=1,
    I=dR+fdR=xR+yR,       X=R/xR,       q=1+xR.

Indeed fd=xyD+y and fdL=x^2yD+2xy belongs to xR. PBW identifies
X with k[D] tensor_k B: right x differentiates in D, right D multiplies
by D, and B acts by right multiplication on the second factor. In X
the element qfd is v=y.

Submodules of X correspond exactly to right ideals A of B through
A -> k[D] tensor_k A. To prove this, for a finite polynomial
p=sum_j D^j b_j in a submodule, right xD has the distinct eigenvalues
j on its homogeneous terms. Lagrange interpolation in xD extracts
each D^j b_j, and right x^j/j! then extracts b_j. Conversely right
D reconstructs every D-power of a constant coefficient. The constant
coefficients form a right ideal of B. This proves the entire submodule
lattice correspondence, including intersections and quotient intervals.

Consequently Kdim X=Kdim B=1. The regular B-module is 1-critical:
for a nonzero nonunit c, the strict chain c^mB has every successive
factor isomorphic to B/cB, so deviation dimension one forces
Kdim(B/cB)<1. Every nonzero right ideal contains some cB, hence every
nonzero proper quotient of B has dimension zero. The lattice
correspondence makes X 1-critical too. Therefore F_1(X) is simple of
length one, so the finite-higher-length hypothesis holds.

The residual Y=R/I is k[D,E], with x,y acting by partial differentiation
and D,E by multiplication. Differentiating a maximal-degree monomial
of a nonzero polynomial yields a nonzero constant, so Y is simple and

    e=Kdim(R/I)=0.

For a source g in R define

    Q_g=xR+gx^2R,
    K_g={r:gx r belongs to xR},       J_g=xR+fdK_g.

Let C be the controlled-source class for this fixed L=x: its members
have Kdim(R/Q_g)<=e and the image of gx^2 generates Y. For every
integer n>=1 put

    c_n=E^n,       g_n=(1/2)D^2c_n+D.

The actions in X give

    u_n=qg_nd=Dc_n+1,       u_nL=c_n,
    Q_(g_n)/xR=k[D] tensor_k E^nB.

The quotient B/E^nB has length n: its filtration by the E^jB has
successive factors B/EB, the simple polynomial module k[y] with right
E equal to negative differentiation. The lattice correspondence gives
length(R/Q_(g_n))=n. In Y the image of g_ndL is E^n, which is nonzero
and generates that simple module. Thus every g_n belongs to C. The
affine tail a=1 imposes no restriction, and there are no old tests.

The colon can be calculated exactly. Fix c=E^n and u=Dc+1. Write
an arbitrary element in PBW order as

    r=sum_(i,j>=0) x^i D^j r_ij,       r_ij in B,

with finite support. Since ux=c and ux^i=0 for i>=2, the coefficient
of D^j in ur is

    c r_0,(j-1)+r_0j+c r_1j,       r_0,-1=0.

Its vanishing forces every r_0j into cB. Conversely, any finite choice
r_0j=c t_j is completed to an annihilator by
r_1j=-r_0,(j-1)-t_j, padding the sequences with zeros and setting all
other r_ij to zero. In particular the next index after the last r_0j
is retained, so the highest-degree term cancels. Since
v r=sum_j D^j y r_0j, these two implications give

    vK_(g_n)=k[D] tensor_k yE^nB,
    J_(g_n)/xR=k[D] tensor_k yE^nB.                    (7.1)

One can also see surjectivity directly: for j>=0 and t in B, the element

    r=(D^j c-xD^j-xD^(j+1)c)t

satisfies ur=0 and vr=D^j y c t. Left multiplication by y gives the
right-B-linear exact sequence

    0 -> B/E^nB -> B/yE^nB -> B/yB -> 0.

The first map is injective by cancellation of y, and its image is
yB/yE^nB. Since B/yB is simple, (7.1) yields
length(R/J_(g_n))=n+1. These finite lengths have no common bound.

In PBW order E^i y^j, the right ideal E^nB consists of terms whose
E-exponent is at least n. Thus intersection_n E^nB=0. Injectivity
of left multiplication by y gives intersection_n yE^nB=0; coefficient
extraction in X and (7.1) then give

    intersection_(n>=1) J_(g_n)=xR.

Every controlled-source colon contains xR, and the class C contains
all g_n. Hence

    intersection_(g in C) J_g=xR,
    Kdim(R/(intersection_C J_g))=1>e.

For any g in C the mixed-anchor colon bound gives Kdim(R/J_g)<=e=0;
Noetherianity makes that quotient finite length. Every finite intersection
therefore has finite-length quotient, by its diagonal embedding into the
corresponding finite sum of quotients. It is the infinite intersection
that loses the required dimension bound.

This also gives a correctly typed failure of localization to preserve
the infinite intersection. Put M_n=J_(g_n)/xR, actual S-torsion
submodules of X. The quotient X/M_n has finite length, so exactness
identifies each canonical inclusion F_1(M_n) -> F_1(X) with an
isomorphism. Yet intersection_n M_n=0. Therefore

    F_1(intersection_n M_n)=0,
    intersection_n im[F_1(M_n) -> F_1(X)]=F_1(X)!=0.

No quotient functor is applied to the usually nontorsion ideal J_(g_n).

Finally, the displayed corrections already succeed individually. For
F_n=f+g_n their germ in X is

    p_n=qF_nd=y+1+DE^n,
    p_nx=E^n,       p_n(1-xD)=y+1.

The right ideal E^nB+(y+1)B equals B: if E^j belongs to it for j>=1,
right-ideal closure puts both E^j(y+1) and (y+1)E^j in it, and their
difference is jE^(j-1). Descending from j=n, characteristic zero gives
1. Hence p_nR=X and R=dR+F_ndR for every n. The intersection of
colons is therefore xR even when restricted to successful controlled
sources. The uniform-intersection condition is not necessary for these
successful corrections. Its failure refutes neither finite fixed-quotient
fusion nor compression; it rules out deriving that condition merely
from Noetherianity and finite higher length.
