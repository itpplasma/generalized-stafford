# Affine bad parameters counted by joint eigenvalues

Research note, 23 November 2026.

This strengthens the counting step of the
[previous affine recovery lemma](lane-20261123-affine-recovery-heads.md).

## Linear relation lemma

Let D be a division ring containing a central field k. Choose a finite set
Lambda in k of size q >= 2. Let r >= 1. Let W be a finite-dimensional left
D-vector space, of dimension d, and let S be any left D-vector space. Let

\[
 T:W\to S,\qquad A:W^r\to S
\]

be D-linear maps. Set K=ker A and e=dim_D K. For lambda in Lambda^r put

\[
 T_\lambda(w)=T(w)+A(\lambda_1w,\ldots,\lambda_rw).
\]

Then the number of lambda for which T_lambda is not injective is at most

\[
 d q^{\min(e,r)}.
\]

More precisely, if J is any set of coordinate indices for which the
coordinate projection K -> W^J is injective, the bound is d q^{|J|}.
Such a J exists with |J| <= min(e,r). No finiteness of D or S is required.

### Proof

First choose J. Start with no coordinates and the full space K. If the
common kernel of the selected coordinate projections is nonzero, some
unselected coordinate is nonzero on that common kernel. Add it; the
dimension of the common kernel decreases by at least one. This stops
after at most e steps, and in any case after r steps.

Fix a in Lambda^J. Consider the D-linear relation

\[
 H_a=\{(w,v)\in W\oplus W^r:
             T(w)+A(v)=0,\quad v_j=a_jw\ (j\in J)\}.
\]

Projection H_a -> W is injective: an element of its kernel has w=0,
v in K, and v_j=0 on J, hence v=0. Thus H_a is the graph of a D-linear
map B:X->W^r for a subspace X of W. Write B_j:X->W for its coordinates.

If lambda_J=a and T_lambda is not injective, some nonzero w_lambda in X
satisfies

\[
 B_j(w_\lambda)=\lambda_j w_\lambda\quad(1\le j\le r).
\]

Vectors chosen for distinct lambda in this slice are linearly independent
over D. Indeed, take a minimal nontrivial D-linear relation between them.
Choose a coordinate j distinguishing two of its joint eigenvalue tuples.
Apply B_j to the relation and subtract one of those central eigenvalues
times the original relation. The resulting relation is nonzero, but has
strictly fewer terms, a contradiction. Applying B_j is legitimate since
all the vectors and their linear span lie in X. Centrality permits moving
each lambda_j past the left D-coefficients.

Hence this slice contains at most dim_D X <= d bad parameters. There are
q^{|J|} slices. This proves the claim. If d=0 there are no bad parameters.

## Finite-length affine selection

Let R contain a central field k and let F be a finite-length right
R-module. Fix v_0,v_1,...,v_r in F and put

\[
 Q=F^r/vR,\qquad v=(v_1,\ldots,v_r).
\]

For each simple quotient type S of F, put

\[
 D_S=\operatorname{End}_R(S),\quad
 d_S=\dim_{D_S}\operatorname{Hom}_R(F,S),\quad
 e_S=\dim_{D_S}\operatorname{Hom}_R(Q,S).
\]

All Hom spaces are left D_S-spaces via postcomposition. Both displayed
dimensions are finite. Choose any finite Lambda subset k of size q>=2.
If

\[
 \sum_S d_S q^{e_S-r}<1,                                      \tag{1}
\]

then some lambda in Lambda^r makes

\[
 F=\left(v_0+\sum_jv_j\lambda_j\right)R.
\]

Indeed apply the linear relation lemma to

\[
 W=\operatorname{Hom}_R(F,S),\quad
 T(g)=g(v_0),\quad A((g_j))=\sum_jg_j(v_j).
\]

The kernel of A is precisely Hom_R(Q,S). The candidate fails to generate
F exactly when some simple-target map kills it, equivalently when one of
the T_lambda is noninjective. The lemma bounds bad parameters for type S
by d_S q^{min(e_S,r)}. A union bound over the finitely many simple types
proves (1). If F=0 there are no tests and every lambda works.

The Schur division rings and their projective spaces may be infinite.
The sufficient condition itself excludes a simple quotient killing all v_j.

## Exact retained-source application

Let M be any right R-module, let b in R and y,u_1,...,u_r in M satisfy
u_j b=0, and suppose F=M/(yb)R has finite length. Apply the selection
theorem to the images of y and the u_j in F. Every resulting candidate
z=y+sum u_j lambda_j satisfies zb=yb, so (yb)R is contained in zR.
Consequently a generator modulo (yb)R is an actual generator of M.

Neither finite length of U=M^r/uR nor M=sum u_jR+(yb)R is needed here.
When U has finite length, its natural quotient onto Q recovers the weaker
bound using multiplicities in U from the previous affine recovery lemma.

## Construction with zero residual defect

**Proposition.** Let R be simple and right Goldie, and let M be a
Noetherian Goldie-torsion right module of right Gabriel--Rentschler Krull
dimension at most one. Fix x in M, nonzero t in R, and r>=1. There exist
u=(u_1,...,u_r) in (Mt)^r, a regular b in R, and y in x+Mt such that

\[
 u_jb=0,\qquad U=M^r/uR\text{ has finite length},\qquad
 F=M/(yb)R\text{ has finite length},\qquad F^r=\bar uR.       \tag{2}
\]

In particular \(Q=F^r/\bar uR=0\). No central-field hypothesis is needed.

**Proof.** Encode all coordinate residuals in one finite-length image,
choose a common generator there, then correct inside the kernel of that
encoding to make its retained source have finite colength.

[RC8, Lemma 1](lane-RC8-G2-compatible-presentations.md), with X=M^r,
initial vector zero, correction module M^r, level one and tail t, gives
u in (Mt)^r with U=M^r/uR of finite length. Goldie torsion and the regular
right Ore property give a common regular b with u_jb=0. Since b is regular
and t is nonzero, tb is nonzero even when t is singular.

For 1<=j<=r let E_j:M->U insert an element in coordinate j and pass to U.
Define the right-linear map

\[
 E:M\longrightarrow U^r,\qquad E(m)=(E_1(m),\ldots,E_r(m)),
 \qquad L=E(M),\quad N=\ker E.
\]

The image L has finite length and is Goldie-torsion. Apply the
finite-length affine absorption following RC8 Lemma 1 (its level-zero
case) inside L, with initial vector E(x)b and tail tb. Some l in L gives
L=(E(x)b+l tb)R. Lift l=E(h) with h in M and put y_0=x+ht and c_0=y_0b.
Then

\[
 E(M)=E(c_0)R,\qquad M=c_0R+N,\qquad
 U=\sum_jE_j(M)=\sum_jE_j(c_0)R.                            \tag{3}
\]

The last equality follows by projecting E(M)=E(c_0)R onto each of its
r coordinates and using the coordinate inclusions that generate U.

The submodule N is Noetherian with Krull dimension at most one. Apply
RC8, Lemma 1, with X=M, initial vector c_0, correction module N, level
one and tail tb. It gives n in N such that M/(c_0+ntb)R has dimension
below one, hence finite length. Set y=y_0+nt in x+Mt. Since
E(ntb)=E(n)tb=0, equations (3) retain exactly the same coordinate values:

\[
 U=\sum_j E_j(yb)R,\qquad M^r=uR+\bigl((yb)R\bigr)^r.
\]

Passing to F^r proves (2). If M=0 one may take u=0, y=0 and b=1.

**Corollary.** Suppose additionally that R contains a central finite field
F_q. For every datum in (2), write h(F) for the composition length of the
semisimple head of F. At most h(F) of the q^r candidates

\[
 z_\lambda=y+\sum_j u_j\lambda_j,\qquad \lambda\in\mathbb F_q^r,
\]

fail to generate M. Indeed Q=0 makes every e_S zero in the affine
selection theorem, and every candidate retains z_lambda b=yb. Centrality
also gives u_j lambda_j in Mt, so every z_lambda lies in x+Mt. Thus

\[
 h(F)<q^r\quad\Longrightarrow\quad
 \text{some generator of }M\text{ lies in }x+Mt.              \tag{4}
\]

If the prescribed affine class contains no generator, every such datum
must therefore satisfy h(F)>=q^r. Taking x=0 and t=1 gives this necessary
condition for noncyclic M. The construction eliminates all residual
overlap multiplicities, but does not bound the resulting head size.

## Strict improvement control

Let k=F_2, D=F_4, R=M_5(D), and S=D^{1x5} the simple row module. Let
M=S^3, write e_i for the standard row vectors, and take

\[
 u_1=(e_1,e_2,0),\quad u_2=(e_3,e_4,0),\quad
 y=(0,0,e_5),\quad b=E_{55}.
\]

Here u_j b=0 and C=(yb)R is the third copy of S. Thus F=M/C=S^2.
The tuple of the two residual sources generates F^2, so Q=0 and e_S=0.
Our bound is d_S/q^r=2/4=1/2. Every nonzero parameter tuple generates M;
only lambda=(0,0) fails, so the actual bad fraction is 1/4. Each source
u_j and y is itself nongenerating.

In the previous projective union bound, every nonzero g:F->S has source
rank rho_g=2 and field rank sigma_g=2. All five projective classes exclude
the same nonempty singleton {(0,0)}. Thus even screening empty fibres and
using exact field ranks gives the old sum 5/4, which does not establish
existence. Replacing D by F_2(t) gives the same explicit behavior, with
infinitely many nonempty projective tests all excluding that singleton.
These controls concern the bare recovery theorem: b is not regular, so they do not verify
the simple-Goldie torsion application.

## Exact boundary

The result replaces separate tests for every projective map by the
independence of distinct joint central eigenvalues. It removes the old
finite-projective-test hypothesis and replaces the projective point-count
cost by the finite head length of one quotient.

The construction supplies Q=0 within every prescribed affine class
x+Mt, t!=0, in the stated dimension-one torsion setting. The remaining step is to obtain a datum
with h(F)<q^r, for example through a subexponential upper bound on the
minimum achievable head length as r increases. Merely taking r large
does not prove (4): the constructed y,b and residual F also depend on r.

Moreover, [DI86, Theorem 1](lane-RC2-A-adaptive-recovery.md) constructs
an eligible cyclic torsion module and a regular b for which the entire
fixed fibre {z : zb=yb} contains no generator, despite the spanning
condition. Better counting cannot repair an arbitrarily fixed fibre:
the retained source and its annihilator must be chosen jointly or changed
adaptively. No historical originality or universal Stafford endpoint is
claimed.

The [exact checker](../research/check_joint_eigenvalue_recovery.py) tests
the linear relation lemma and the displayed finite control. The
construction in (2) is proved above; these finite checks do not establish
the remaining head-growth estimate or universal cyclicity.
