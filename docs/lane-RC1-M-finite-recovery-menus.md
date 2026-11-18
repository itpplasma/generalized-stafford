# Finite correction menus can fail while the spanning equation holds

Task RC1-M / FALSIFY. Written method obstruction. No universal Stafford claim is made.

All modules are right modules. A regular element is a two-sided non-zero-divisor. A module is Goldie-torsion here if each element is annihilated by a regular element. The radical of a module is the intersection of its maximal submodules. All products below retain their order.

## 1. The finite-menu theorem

**Theorem.** Let R be a nonzero simple unital ring and K a right R-module with radical zero. Fix t != 0, and g in Kt such that gR has infinite composition length and Q=K/gR is nonzero of finite length and Goldie-torsion. Suppose b in R satisfies gb=0 and tb != 0. For every finite list c_1,...,c_m in Kt there is y in Kt such that

    K = gR + ybR,
    (y+c_i)R != K for every i.

The elements g,t,b and the entire correction menu are fixed before y is chosen. In particular, when the centre k=Z(R) is finite, the list c_lambda=g lambda for lambda in k gives

    gb=0,    K=gR+ybR,    (y+g lambda)R != K for every lambda in k.

The theorem preserves the exact spanning equation required by the recovery argument. It is stronger in this respect than merely choosing an offset which defeats a finite list of multipliers.

Since gR is proper, the finite-centre specialization also says that every central linear combination of g and y is a nongenerator: when the coefficient of y is nonzero, divide by that central scalar to obtain y+g lambda; when it is zero, the combination lies in gR.

### Lemma 1: finite-length affine selection

If R is simple and M is a finite-length Goldie-torsion right R-module, then for every x in M and nonzero s in R there is h in M such that M=(x+hs)R.

*Proof.* Induct on the length. The zero case is immediate. Choose a simple submodule S of a nonzero M. Induction on M/S supplies c=x+hs with M=cR+S. Choose regular d with cd=0. Since s != 0, sd != 0. The simple module S is faithful, because its annihilator is a proper two-sided ideal of the simple ring R. Thus some k in S has ksd != 0. Set z=c+ks. Then zd=ksd is a nonzero element of S, so S=(zd)R is contained in zR. Consequently c=z-ks also belongs to zR and M=zR. The required source is z=x+(h+k)s. Quotients of Goldie-torsion modules have the same property by choosing a lift of each element. This proves the induction. []

### Lemma 2: simple quotients independent of a finite residual

Let K have radical zero, let A be a submodule of infinite composition length, and let K/A have finite length. For every integer m>=0 there are maximal submodules N_1,...,N_m such that

    A -> (K/N_1) direct-sum ... direct-sum (K/N_m)

is onto. Consequently, if L is their intersection (L=K when m=0), then A+L=K and L maps onto K/A.

*Proof.* Suppose N_1,...,N_j have been chosen and the stated restriction is onto. Put L_j=intersection N_i. The quotient K/L_j has finite length, being a submodule of a finite direct sum of simples. Therefore A intersect L_j is nonzero; otherwise A would embed in this finite-length quotient. Choose a nonzero v in that intersection. Radical zero supplies a maximal submodule N_(j+1) not containing v. The nonzero image of A intersect L_j in the simple quotient K/N_(j+1) is the whole quotient. Given any prescribed old images, choose a in A with those images, then add an element of A intersect L_j to correct the new image. This proves the extended surjectivity. Finally K/L is the displayed direct sum, and the surjectivity of A to it gives A+L=K. []

### Proof of the theorem

Write c_i=v_i t. Apply Lemma 2 with A=gR and choose z_0 in K whose image in K/N_i equals the image of -v_i for every i. Such z_0 exists because the joint quotient map is onto. Put L=intersection N_i. By Lemma 2, L maps onto Q=K/gR.

In Q apply Lemma 1 with offset the image of z_0tb and tail tb, which is nonzero by hypothesis. It gives h in Q such that

    Q = (image(z_0tb) + htb)R.

Lift h to ell in L and set y=(z_0+ell)t. Then y belongs to Kt, and its right multiple yb generates Q. Thus K=gR+ybR.

For each i, z_0+ell+v_i belongs to N_i. Since N_i is a right submodule,

    y+c_i = (z_0+ell+v_i)t belongs to N_i.

Every N_i is proper, so none of these sources generates K. For the central-pencil specialization, write g=ut and use v_lambda=u lambda; centrality gives (u lambda)t=(ut)lambda. []

## 2. The critical-module case

Let R be simple right Noetherian, K a cyclic 1-critical Goldie-torsion module with radical zero, and t != 0. Every nonzero proper gR has infinite composition length and finite colength. For any such g in Kt, a regular b annihilating g exists by Goldie torsion; then tb != 0. Hence Theorem 1 applies.

Such g always exists for every t. Choose a maximal submodule N of K. It is nonzero since a 1-critical module is not simple. Its annihilator as an R-module is zero by simplicity of R, so Nt != 0. Any nonzero g in Nt lies in Kt and generates a proper submodule of K.

Thus, over a finite centre, even the complete central pencil may fail after one has already obtained the exact equation K=gR+ybR and a regular b killing g. This is a limitation of that recovery mechanism, not a counterexample to the existence of another permitted generator.

For noncentral right cofactors, define the subring

    Q_(t,b) = {q in R : tq belongs to Rt and qb belongs to bR}.

These are two differently sided idealizer conditions: the first is the right idealizer of the left ideal Rt, and the second is the left idealizer of the right ideal bR. If g=ut and tq=vt, then gq=(uv)t belongs to Kt. If qb=br, then gqb=gbr=0. Thus q in Q_(t,b) gives (y+gq)b=yb and y+gq in Kt. Applying the theorem to any fixed finite set of corrections gq shows that every member of this finite menu can still fail. The theorem does not defeat all q in an infinite family, and supplies no universal choice of q.

**Finite-image corollary.** If the set g Q_(t,b) is finite, apply the theorem with this entire finite set as the menu. There is y with the same spanning equation for which every correction y+gq, q in Q_(t,b), is a nongenerator, even though every such correction preserves yb and the prescribed source. Thus the whole family can fail under this explicit finite-image hypothesis. No assertion is made here that this hypothesis occurs at a particular additional critical-module example.

**Sidedness boundary.** The source condition tq in Rt cannot be replaced by qt in tR. For an exact control, take R=A_2(Q), K=R/x_1R=B[p_1] with B=A_1(Q) on the second Weyl pair, and [p_i,x_i]=1. Write x=x_2 and set

    t=p_1,    b=x_1^2,    g=x p_1,    q=p_1x_1^2.

Then g belongs to Kt, gb=0, qt belongs to tR, and

    qb=p_1x_1^4=x_1^2(x_1^2p_1+4x_1) belongs to bR.

Nevertheless gq=2x, which does not belong to Kt=p_1B[p_1]. The last identity follows because right x_1-action differentiates in p_1 twice. Thus intersecting the two left idealizers of the right ideals tR and bR would preserve the annihilator equation but can destroy the prescribed source. The two differently sided conditions in Q_(t,b) are essential for the stated algebraic argument.

## 3. An explicit finite-centre application

Use the established ring R_P and module N=R_P/(w-1)R_P=T from [W21-E, Section 3](lane-W21-E-window-sieve.md). In that source, R_P is a simple Noetherian domain of centre F_p and N is cyclic 1-critical and Goldie-torsion. The module is the skew Laurent coefficient ring T=C[z^+/-1;theta], with right w-action alpha^(-1), where alpha(z)=z. Its maximal submodules include pi T for every monic irreducible pi in F_p[z] other than z. The same source's (R3)-(R4) supplies pi T intersect C=0 and the simplicity of N/pi T.

Here rad N=0: a nonzero Laurent polynomial h has finite support width. If h=pi q with pi irreducible of nonzero constant term, extreme terms give width(h)=deg(pi)+width(q). Choosing pi of degree greater than width(h) proves h not in pi T. Since irreducibles have unbounded degrees, the intersection of these maximal submodules is zero.

There is also a direct formula for the failed full central pencil. Put

    t=1,    g=z-1,    b=w-1.

Then gb=0 and gR=(z-1)T is a maximal proper submodule. For each lambda in F_p choose a distinct monic irreducible pi_lambda other than z and z-1. Set F(z)=product pi_lambda. By the commutative polynomial Chinese remainder theorem, choose r(z) in F_p[z] with

    r(z) = -lambda(z-1) mod pi_lambda.

Let a=u_1 in C and y=r(z)+F(z)a. The fixed hyperbolic matrix P=[[2,1],[1,1]] gives alpha^(-1)(a)=u_1u_2^(-1), so delta=alpha^(-1)(a)-a is nonzero in C. Since alpha fixes F and r,

    yb=F(z)delta.

Modulo (z-1)T this is F(1)delta, which is nonzero: F(1) != 0 and (z-1)T intersects C in zero. The quotient N/(z-1)T is simple, so N=gR+ybR. On the other hand,

    y+lambda g belongs to pi_lambda T

for every lambda in the whole centre F_p. Thus every central member of the recovery pencil fails, even with the exact spanning equation in hand. All products and evaluations in this calculation take place in the right module N=T. The polynomial factors are on the left, as required for the right ideals pi_lambda T.

The full affine Stafford identity is already established in R_P by [W27-R](lane-W27-R-mixed-ends.md). This example is a positive control for G3 and a negative control for the proposed finite central recovery mechanism.

For a completely explicit instance, take p=2 and

    pi_0=z^2+z+1,    pi_1=z^3+z+1,
    F=pi_0 pi_1=z^5+z^4+1,
    r=pi_0^2=z^4+z^2+1,
    g=z+1,    b=w+1,    y=r+F u_1.

The two polynomials pi_0 and pi_1 are irreducible over F_2: their degrees are two and three, and neither has a root in F_2. The identity r+g=z pi_1 gives the explicit factorizations

    y=pi_0(pi_0+pi_1u_1),
    y+g=pi_1(z+pi_0u_1).

Thus neither y nor y+g generates N, while g itself also lies in its proper maximal submodule (z+1)T. On the other hand F(1)=1, and yb has the nonzero residue u_1u_2^(-1)+u_1 modulo (z+1)T, so N=gR+ybR. The three nonzero central linear combinations of g and y all fail. The exact polynomial identities are checked without truncation in the exact checker `python3 research/lane_RC1_check.py`; the ring and module hypotheses rest on the cited written proofs.

## 4. Relation to existing work and boundary

The interpolation part is the same elementary mechanism used in [W28-F](lane-W28-F-fixed-multipliers.md), which defeats finitely many multipliers by choosing an offset in a sufficiently large semisimple quotient. The additional conclusion here is that the bad offset can be chosen inside the prescribed source set while simultaneously enforcing K=gR+ybR for fixed g and b. Lemma 2 separates the finite nongeneration tests from the quotient on which this exact spanning equation is imposed.

The ring in the theorem need not be Noetherian or Goldie. Criticality is not needed once the explicit infinite-length/finite-colength hypotheses are supplied. Only Q=K/gR, not all of K, must be Goldie-torsion for the proof as written. In the intended critical-module application these hypotheses are automatic except radical zero, which is stated and verified in the explicit example.

FIRST GAP: no universal selector of a cofactor correction in an infinite family has been supplied.

SURVIVING CONDITIONAL SUFFIX: If gb=0, K=gR+ybR and y=ybq, then (g+y)bq=y, so g+y generates K. No part of this theorem denies that some other y or correction can supply recovery.

NON-CLAIMS: No universal counterexample to G3, no termination proof from ACC, no new formalization or manuscript promotion, and no novelty claim.
