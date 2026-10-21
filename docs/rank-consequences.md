# Rank, stable freeness, splitting and cancellation

These are full algebraic consequences of the [torsion-compression mechanism](proof.md).
They apply independently of a filtration. The hypotheses are separated by side;
in the common filtered theorem they hold for the ring and its opposite.

## Exact hypotheses and theorem inventory

Throughout R is a domain. S1(R) means that for every d!=0 there are F,u,v
with 1=du+Fdv. Right and left Ore conditions have their usual nonzero common
multiple meanings. Q is the right division ring of fractions. Modules are
right modules and rank means dim_Q(M tensor_R Q), finite in every stated
finite-generation application. Only the already established torsion-compression
lemma, elementary localization, and vector-space linear algebra are inputs.

| Conclusion | Exact extra inputs |
| --- | --- |
| Rank invariant; rank(M directsum N)=rank M+rank N | right Ore; finite localized ranks for the numeric formula |
| Retain any set spanning after localization, add one generator | right Ore, S1(R), M finitely generated |
| rank M<=minimum generators<=rank M+1 | right Ore, S1(R), M finitely generated |
| rank M generators imply M free | right Ore; neither S1 nor torsionfree M needed |
| Integral diagonal functionals on finite ambient N, rank M>=2 | bilateral Ore; N finitely generated, M any submodule |
| A unimodular x in M; simultaneous split in N and M | preceding hypotheses plus S1(R) |
| Finite rank r>=1 module N is R^(r-1) directsum N1, rank N1=1 | bilateral Ore, S1(R), N finitely generated |
| Same with N1 a nonzero right ideal | preceding plus N torsionfree |
| Surjective row R^n->R completes to a basis, n>=3 | right Ore, S1(R) |
| M directsum R^m=R^n and n-m>=2 implies M free | right Ore, S1(R); M finite automatically |
| Unimodular correction in M directsum R, rank M>=2 | bilateral Ore, S1(R^op), M finitely generated |
| M directsum P=N directsum P implies M=N | bilateral Ore, S1(R^op), M finite of rank>=2, P finitely generated projective |

The intrinsic right-dimension hypotheses supply right Ore and S1(R) in
their stated scope, but do not supply left Ore or S1(R^op) here. Bilateral
Noetherianity supplies left Ore; cancellation still requires a separate
opposite dimension bound or independent proof of opposite S1.

No theorem in this table needs Noetherianity. The separate claim that EVERY
right ideal is two-generated needs all ideals finitely generated, e.g. right
Noetherianity. Only the right-ideal residual description needs torsionfreeness.
The written argument below removes left Ore from row completion and stable
freeness; the current Lean declarations retain that extra hypothesis. S1 itself forces
simplicity: a nonzero two-sided ideal containing d also contains du+Fdv=1.

## 1. Localization facts and retained generators

Localize all nonzero elements on the right. A module element maps to zero
exactly when mc=0 for some c!=0: this follows directly from equality of Ore
fractions. Thus localization is injective on a torsionfree module. An
injection of modules localizes to an injection: if f(m)/s=0, then
f(m)c=f(mc)=0 for some nonzero c, so mc=0 and m/s=0. Localizing a finite
generating family gives a spanning family, since every fraction is m/s.
A finite sum of fractions can be represented with one common right
denominator. These facts also prove that finite products localize componentwise.
For instance a pair (m/s,n/t) can be rewritten with a common denominator,
which gives the inverse to the map induced by the two projections. Hence
localized rank is invariant under equivalence, additive on finite direct
sums, and rank R=1.

Suppose x_i in M have images spanning M_Q, and put P=sum_i x_i R. Every
class in M/P is torsion: write the localized image of m as a finite sum
of x_i q_i and clear a common right denominator, including any residual
torsion error. Equivalently, the localized quotient map is zero since it
kills a spanning family. If M is finite, M/P is finite, hence cyclic by
torsion compression. Lift its generator to z in M. Then M=P+zR.

Now choose a Q-basis from the images of a finite generating family of M.
Its r chosen lifts are retained and one more element suffices. Every finite
generating family has at least r elements by vector-space dimension. If
exactly r elements generate, their images form a basis and the map R^r->M
is injective: a relation becomes a Q-linear relation and every coefficient
must be zero in Q, hence R. It is already surjective, so M=R^r. In particular,
the minimal generator number is r or r+1, except that M=0 has number zero.
For r=0 a nonzero finite torsion module has minimum one.

## 2. Prescribed-tail triple reduction, proved from torsion compression

We record this prerequisite explicitly rather than invoke a stable-range
theorem. If a!=0, R/aR is torsion by right Ore. Applying prescribed-tail
torsion compression to b-bar,c-bar gives, for every t!=0,
 aR+bR+cR=aR+(b+cHt)R.
Consequently, with right Ore and S1(R), for any a,b,c and nonzero t1,t2,
 aR+bR+cR=(a+c f t1)R+(b+c g t2)R.                 (2.1)
If a!=0 take f=0 and compress b,c modulo aR with tail t2. If a=0,b!=0,
reverse those roles and take g=0. If a=b=0,c!=0, take a nonzero common right
multiple e=t1 p=t2 q. Apply S1 to e: 1=e u+H e v. Multiplying by c gives
 c=c t1(pu)+c H t2(qv),
so f=1,g=H works; the reverse ideal containment is immediate. If c=0
as well, choose f=g=0. This proves (2.1), including its degenerate cases.
Setting t1=t2=1 gives right stable range at most two directly.

## 3. Completion of unimodular rows and stable freeness

First extend (2.1) to any unimodular finite row (a_i) of length n>=3: any
chosen entry a_j can be absorbed, leaving the entries a_i+a_j g_i, i!=j,
unimodular. Here is a full induction. The n=3 case is (2.1). For n>3 choose
j'!=j and write 1=a_j b+a_j' b'+sum_{i!=j,j'} a_i c_i. The shorter row
(w,a_i: i!=j,j'), where w=a_j b+a_j' b', is unimodular. By induction absorb
w, obtaining generators a_i+w h_i. Each belongs to the right ideal generated
by a_j' together with a_i+a_j b h_i. Thus these latter n-1 entries generate
R. Take g_j'=0 and g_i=b h_i. This proves the claimed absorption.

Let psi:R^n->R be onto, n>=3, with row (a_i). Absorb a_j by elementary
column operations e_i->e_i+e_j g_i for i!=j, fixing e_j. Their simultaneous
matrix has square-zero off-diagonal part, hence inverse obtained by changing
its sign. The new off-j entries generate R. Choose v with v_j=0 and
psi(v)=1-psi(e_j). The shear x->x+v x_j changes the j-th entry to 1 and
fixes the others. Finally apply e_i->e_i-e_j psi(e_i), i!=j. The resulting
row is the coordinate projection at j. Each shear has square-zero correction,
so is invertible with the explicit negative shear as inverse. Its kernel is
therefore free of rank n-1, on the other coordinates.

Given M directsum R=R^n with n>=3, transport the projection to the last
summand to a surjective functional on R^n. Its kernel identifies with M,
so M=R^(n-1). Repeatedly apply this observation to M directsum R^m=R^n.
At each cancellation the free rank on the right is at least three because
n-m>=2. After m steps, M=R^(n-m). No Noetherian, torsionfree or opposite-S1
hypothesis has been used. This proves the stable-freeness assertion with only right Ore and (S1).

## 4. Integral diagonal functionals

Let N be a finite right R-module and M<=N a submodule with rank at least
two. Bilateral Ore allows any finite set of fractions in Q to have a common
LEFT denominator delta!=0: for a right fraction a s^-1 choose delta,b with
delta a=b s by left Ore, and iterate for a finite set. Thus delta q_j lies
in R for each fraction q_j in the set.

Choose x1,x2 in M whose images in M_Q are independent; their images in N_Q
remain independent by the injection-localization argument above. Extend
them to a basis of N_Q and take coordinate right-Q-linear functionals c1,c2
with c_i(x_j)=Kronecker_ij. For a finite generating family n_j of N, choose
nonzero left denominators delta_i for all c_i(n_j). Define
 phi_i(n)=delta_i c_i(n/1).
Its values lie in R for all n because it is right-linear and integral on
those generators. Thus phi_1(x2)=phi_2(x1)=0 and phi_i(x_i)=delta_i!=0.
No torsionfree hypothesis is needed; the functionals automatically kill
torsion. The submodule M itself need not be finite, since the two vectors
and the finite ambient N suffice.

## 5. Residual splitting and the rank-one remainder

For nonzero d1,d2 choose a common right multiple e=d1 p=d2 q!=0. Applying
S1 gives 1=e u+F e v=d1(pu)+F d2(qv). Thus there are f1,f2,u1,u2 with
 1=f1 d1 u1+f2 d2 u2.                            (5.1)
Apply this to d_i=phi_i(x_i) from Section 4, and put
 x=x1 u1+x2 u2 in M,       psi=f1 phi_1+f2 phi_2.
The cross terms vanish and (5.1) gives psi(x)=1. Hence for every n in N,
 n=x psi(n)+(n-x psi(n)),
where the second term lies in ker psi. If xr lies in ker psi, applying psi
gives r=0. Consequently
 N=xR directsum ker psi,   M=xR directsum (M intersect ker psi).
The isomorphism is explicitly n->(psi(n),n-x psi(n)), inverse (r,k)->xr+k.

Apply this repeatedly with M=N. A finite module of rank r>=1 splits as
 R^(r-1) directsum N1,
where N1 is finite of rank one: each kernel is the image of a projection
from the preceding finite module and therefore finite without Noetherianity.
Ranks drop by one by additivity. This statement permits torsion in N1.

If N is torsionfree, so is N1. Identify (N1)_Q with Q and clear a common
left denominator on a finite generating set to obtain phi:N1->R. The
resulting map is injective, because its rational extension is multiplication
by a nonzero scalar followed by an isomorphism, and N1->(N1)_Q is injective.
Its image is a nonzero right ideal I, so N=R^(r-1) directsum I. This is the
only step in this splitting suffix requiring torsionfreeness.

## 6. Opposite prescribed tails and unimodular correction

Reverse every product in (2.1), using S1(R^op) and bilateral Ore. For all
a1,a2,t and nonzero d1,d2 there are f,g,l1,l2 such that
 t=l1(a1+d1 f t)+l2(a2+d2 g t).                   (6.1)
Indeed the opposite triple identity equates the left ideal generated by
a1,a2,t with that generated by the two displayed terms; membership of t
is exactly the displayed equation. No relationship between S1(R) and
S1(R^op) is assumed.

Let M be finite of rank at least two and let (a,t) in M directsum R be
unimodular, witnessed by chi(a)+q t=1. Use Section 4 in M to obtain diagonal
x1,x2,phi1,phi2, with d_i=phi_i(x_i)!=0. Apply (6.1) with a_i=phi_i(a).
Set u=x1 f+x2 g and a'=a+ut. Then
 phi_1(a')=a1+d1 f t,  phi_2(a')=a2+d2 g t.
Put q'=q-chi(u) and
 psi=chi+q' l1 phi_1+q' l2 phi_2.
All summands are right-linear because coefficients multiply on the LEFT.
Now psi(a')=chi(a)+chi(u)t+q't=chi(a)+q t=1. Thus the correction a+ut is
unimodular in M. This proves the unimodular correction with the displayed handedness.

## 7. Cancellation by explicit shears

Suppose E:M directsum R -> N directsum R is an isomorphism, M finite of
rank at least two. Put (a,t)=E^-1(0,1). The second coordinate of E witnesses
unimodularity of (a,t), so Section 6 gives u,psi with a'=a+ut and psi(a')=1.
The two successive shears
 S1(m,r)=(m+ur,r),        S2(m,r)=(m,r-t psi(m))
send (a,t) to (a',0). Their correction maps square to zero, so they are
invertible by changing the correction signs. Similarly
 T1(m,r)=(m+a'r,r),       T2(m,r)=(m,r-psi(m))
send (0,1) to (a',0). Therefore W=T^-1 S sends (a,t) to (0,1), and
E W^-1 fixes (0,1). By right-linearity it fixes (0,r) for every r. Passing
to the quotients by these free summands gives M=N. Equivalently, project the
first coordinates of E W^-1 and its inverse restricted to (m,0) and (n,0);
the two resulting maps are inverse because all discrepancies lie in the
fixed summand. This proves cancellation against a free rank-one summand.

Cancel one free summand repeatedly to cancel R^n. The finite-generation and
rank>=2 hypotheses persist because the first side is M directsum R^k.
For a finite projective P, choose a split finite free presentation
 f:R^n->P, g:P->R^n, f g=id. The explicit maps
 (p,k)->g(p)+k,       v->(f(v),v-gf(v))
identify P directsum ker f with R^n. Add ker f to an isomorphism
M directsum P=N directsum P, reassociate, and cancel R^n as just proved.
This gives cancellation against every finite projective summand. The target N need not be separately
assumed finite: it is a direct summand of the finite module N directsum P,
which is isomorphic to finite M directsum P.
