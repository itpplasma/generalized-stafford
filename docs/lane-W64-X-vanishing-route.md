# Vanishing route with a fixed multiplier in generalized Weyl algebras

Task W64-X. Mode: DISCOVER.

Result. The Euler step of Stafford38 holds in every generalized Weyl
algebra whose translates of \(b\) are comaximal, which simplicity forces
(Proposition 1). The quotient \(Q\) is then a module over the skew Laurent
ring, and \(Q=0\) is a comaximality of two conjugates there (Proposition 2).
In rank one over a field the route closes without involutivity, with finite
centre allowed (Theorem 3). It closes only for monic \(d\). The normal form
that makes \(d\) monic is the step of Stafford38 that uses an infinite
field, and the finite-centre class has no substitute. Without the Bernstein
degree bound the fixed multiplier \(x_1^N\) fails already in \(A_2(k)\)
(Proposition 5). In a finite-centre ring of Krull dimension at least two the
rigidity statement is open (Section 5).

## Notation

Rings are unital, modules are right modules, products keep their order.

- \(C\) is a ring, \(\sigma\) an automorphism of \(C\), \(b\in C\) central
  and regular. \(R=C(\sigma,b)\) is generated over \(C\) by \(X,Y\) with
  \[
   Xc=\sigma(c)X,\quad Yc=\sigma^{-1}(c)Y,\quad YX=b,\quad XY=\sigma(b).
  \]
- \(R\) is \(\mathbb Z\)-graded with \(\deg X=1\), \(\deg Y=-1\),
  \(\deg C=0\). \(B=R_{\ge0}=C[X;\sigma]\) and \(R_X=C[X^{\pm1};\sigma]\).
- \(\beta_m=Y^mX^m=\prod_{i=0}^{m-1}\sigma^{-i}(b)\) and
  \(\beta'_m=X^mY^m=\prod_{i=1}^{m}\sigma^{i}(b)\).
- \(d\) is weakly monic of degree \(N\ge1\) if
  \(d=Y^N+\sum_{j<N}Y^ja_j\) with \(a_j\in B\).
- \(I=dR+X^NdR\), \(Q=R/I\), \(q=1+I\), \(g=dX^N\).
- Class \(\mathcal K\): \(K\) a field, \(\sigma\in\operatorname{Aut}K\),
  \(C=K[t]\), \(\sigma(t)=t+s\) with \(s\in K\), \(b=t\). Then
  \(XY-YX=s\), \(P=K[X;\sigma]\) and \(S_j=\sum_{l<j}\sigma^l(s)\), so
  \(\sigma^j(t)=t+S_j\). In \(A_1(k)\) one has \(K=k\), \(\sigma=1\),
  \(s=1\), \(P=k[x]\).
- \(d\) is strongly monic if it is weakly monic with \(a_j\in P\).

## 1. Euler step

**Proposition 1.** Let \(d\) be weakly monic of degree \(N\) and suppose
\[
 bC+\sigma^j(b)C=C\qquad(1\le j\le 2N-1).                           \tag{1}
\]
Then \(1+u_0X\in I\) for some \(u_0\in B\), and \(Q=QX\).

*Proof.* The argument is that of Stafford38, Lemma 4.2 and Proposition 4.3,
with (1) in place of distinct integer roots.

1. The factors of \(\beta_N\) and \(\beta'_N\) are central in \(C\) and
   are \(\sigma^{-i}(b)\), \(0\le i<N\), and \(\sigma^{i'}(b)\),
   \(1\le i'\le N\). Their index differences lie in \(\{1,\dots,2N-1\}\),
   so (1) gives \(u,v\in C\) with \(\beta_Nu+\beta'_Nv=1\).
2. \(dX^Nu+X^Ndv=1+w\) with
   \(w=\sum_{j<N}(Y^ja_jX^Nu+X^NY^ja_jv)\). Each term has only components
   of degree at least \(N-j\ge1\), and \(R_{\ge1}=BX\). Hence
   \(w=u_0X\) with \(u_0\in B\).
3. \(XB=BX\), so \(qB=q(-u_0X)B\subseteq qBX\subseteq qB\).
4. \(qB\) is stable under \(Y\): \(mXY=m\sigma(b)\). As \(R\) is generated
   by \(B\) and \(Y\), \(Q=qB=qBX=QX\). \(\square\)

Integers enter Stafford38 only through step 1. There \(b=E+1\),
\(\sigma^j(b)=b-j\), and (1) says that \(1,\dots,2N-1\) are invertible. In
\(A_n(F)\), \(\operatorname{char}F=p\), the step holds exactly for
\(2N-1<p\). In a simple \(R\), (1) holds for all \(j\ge1\)
([generalized Weyl lane, (3)](lane-W45-G-generalized-weyl.md)), so
simplicity replaces characteristic zero and no scalar is used.

## 2. Reduction to the skew Laurent ring

**Proposition 2.** Let \(C\) be right Noetherian, \(d\) weakly monic and
(1) hold. Then \(X\) acts bijectively on \(Q\) and
\[
 Q\cong R_X/\bigl(gR_X+\sigma^N(g)R_X\bigr),\qquad
 g=dX^N\in B,\quad g\equiv\beta_N \pmod{BX},                        \tag{2}
\]
where \(\sigma^N(g)=X^NgX^{-N}\) applies \(\sigma^N\) to the coefficients.
Hence \(1\in dR+X^NdR\) if and only if \(g\) and \(\sigma^N(g)\) are right
comaximal in \(R_X\).

*Proof.*

1. \(R=\sum_{i<N}Y^iB+dR\) by induction on the lowest degree, since
   \(Y^{N+k}c=dY^kc-\sum_jY^ja_jY^kc\) and the sum has components of
   degree above \(-(N+k)\). So \(Q\) is a Noetherian \(B\)-module.
2. \(\ker(X^n\text{ on }Q)\) is a \(B\)-submodule because
   \(cX^n=X^n\sigma^{-n}(c)\). The chain stabilizes, and a surjective map
   with stable kernel chain is injective.
3. \(\{X^n\}\) is a right Ore set of regular elements with localization
   \(R_X\), and a module on which \(X\) is bijective equals its
   localization. In \(R_X\), \(dR_X=gR_X\) and
   \(X^NdR_X=X^NgX^{-N}R_X\). \(\square\)

## 3. Rigidity in rank one

**Theorem 3.** Let \(R\) be a simple ring of class \(\mathcal K\). For every
strongly monic \(d\) of degree \(N\),
\[
 R=dR+X^NdR .
\]

*Proof.* \(Q\) is shown to be finite-dimensional over \(K\). Such a module
has a nonzero annihilator.

1. \(R=\bigoplus_{i\ge0}Y^iP\) as a right \(P\)-module, from
   \(XY=YX+s\) and the basis \(Y^iC\), \(CX^j\) of \(R\).
2. As \(a_j\in P\) and \(d\) is monic, \(R=\sum_{i<N}Y^iP+dR\). So \(Q\) is
   generated over \(P\) by \(q_i=qY^i\), \(i<N\).
3. \(Q=QX\) by Proposition 1 and simplicity. With \(PX=XP\) this gives
   \(q_i=\sum_lq_lXp_{li}\), \(p_{li}\in P\). So \(Q\) is a quotient of
   \(P^N/TP^N\), \(T=1-X(p_{li})\).
4. If \(Tv=0\) with \(v\in P^N\), then \(v=X(p_{li})v\) has larger
   \(X\)-adic order than \(v\), so \(v=0\). Over the division ring of
   fractions of the Ore domain \(P\), \(T\) is therefore invertible, and
   each basis vector satisfies \(e_if_i\in TP^N\) with \(0\ne f_i\in P\).
   Hence \(\dim_KQ\le\sum_i\deg_Xf_i<\infty\).
5. \(t\) commutes with \(K\), so \(m\mapsto mt\) is \(K\)-linear on \(Q\)
   and satisfies a nonzero polynomial over \(K\): \(Qf(t)=0\) with
   \(0\ne f\in K[t]\).
6. \(\operatorname{ann}_R(Q)\) is a two-sided ideal containing \(f(t)\).
   By simplicity it is \(R\), so \(Q=0\). \(\square\)

No central scalar, no dimension induction and no involutivity occur. Steps
5 and 6 replace Stafford38 Sections 5 and 6. The same proof with \(X\) and
\(Y\) exchanged gives \(R=dR+Y^NdR\) for \(d\) monic in \(X\) over
\(K[Y;\sigma^{-1}]\).

**Example E (finite centre, control).** \(K=\mathbb F_p(s_i:i\in\mathbb Z)\),
\(\sigma(s_i)=s_{i+1}\), \(s=s_0\). Then \(S_j=s_0+\dots+s_{j-1}\ne0\).

- \(\sigma\)-invariants. If \(f\in K[t]\) and \(\sigma(f)=f\), let \(v\) be
  the largest and \(u\) the smallest index of an \(s_i\) in the
  coefficients. If \(v\ge0\), then \(\sigma(f)\) involves \(s_{v+1}\),
  because the substitution \(t\mapsto t+s_0\) does not. If \(v<0\), then
  \(\sigma^{-1}(f)\) involves \(s_{u-1}\) for the same reason. So \(f\) has
  coefficients in \(\mathbb F_p\), and \(f(t+s_0)=f(t)\) forces
  \(f\in\mathbb F_p\).
- \(K[t]\) is \(\sigma\)-simple. In a nonzero stable ideal take \(f\) of
  least degree, monic. Then \(\sigma(f)-f\) has lower degree, so it is
  zero and \(f=1\).
- Simplicity. A nonzero ideal \(J\) contains an element of minimal
  support. Comparing \(ku\) with \(uk'\) for \(k,k'\in K\) makes it
  homogeneous, since \(\sigma\) has infinite order on \(K\), and multiplying by \(X^n\) or \(Y^n\) gives
  \(I_0=J\cap C\ne0\). From \(XI_0Y,YI_0X\subseteq I_0\) and
  \(\sigma\)-simplicity, \(I_0\) contains a product \(\omega\) of
  translates of \(t\). Then \(X^m\omega Y^m\) and \(Y^m\omega X^m\) lie in
  \(I_0\) and, for large \(m\), involve disjoint sets of translates, which
  are pairwise comaximal. So \(1\in J\).
- \(R=K[X;\sigma][Y;\sigma^{-1},\delta]\) is Noetherian on both sides, and
  its centre is \(C^\sigma=\mathbb F_p\).

\(R\) is covered by PR-94, so Theorem 3 gives a new mechanism on
a control, not a new instance of G3.

## 4. Two failures of the fixed multiplier

**Proposition 4 (weakly monic).** In every domain \(R=C(\sigma,b)\) put
\(d=(1-X)Y=Y-\sigma(b)\). Then \(d\) is weakly monic of degree 1,
\(Q=QX\) under (1), and for all \(n\ge0\)
\[
 dR+X^ndR\subseteq(1-X)R\ne R .
\]
The same holds for every multiplier commuting with \(X\). In class
\(\mathcal K\) with \(\sigma(k)\ne k\in K\), the unit multiplier \(F=k\)
repairs it: \(kd-dk=Y(\sigma(k)-k)\), so \(dR+kdR\) contains \(Y\), then
\(\sigma(b)=Y-d\) and \(b=YX\), and these are comaximal. In \(A_1(k)\) this is \(d=(1-x)\partial\).

**Proposition 5 (strongly monic, no degree bound).** In \(A_2(k)\),
\(\operatorname{char}k=0\), with \([\partial_i,x_i]=1\) and
\(\pi=x_2^2\partial_2\), let
\[
 d=(\partial_1-\pi)(\partial_1-\pi+x_2)
  =\partial_1^2+\partial_1(x_2-2x_2^2\partial_2)+\pi^2-\pi x_2 .
\]
Then \(d\) is monic in \(\partial_1\) with coefficients in
\(A_1(x_2,\partial_2)\), and
\[
 1\notin dA_2+(x_1^2+c)\,dA_2\qquad(c\in k).
\]

*Proof.* \(M=A_1[x_2^{-1}]\) is a right \(A_2\)-module: \(A_1\) acts by
right multiplication, \(x_1\) by left multiplication with
\(\lambda=x_2^{-1}\), \(\partial_1\) by left multiplication with \(\pi\),
and \([\lambda,\pi]=1\). For \(m=\lambda^n\),
\[
 m\cdot d=[\pi,[\pi,m]]+[\pi,m]x_2=n(n-2)\,x_2^{2-n}.                 \tag{3}
\]
So \(1\cdot d=0=1\cdot x_1^2d\), and \(r\mapsto1\cdot r\) maps \(Q\) onto
\(1\cdot A_2\ne0\). \(\square\)

\(M\) is cyclic over \(A_1[x_1]\) and \(x_1\) is bijective on it. So "a
module finitely generated over the centralizer of \(x_1\) with \(x_1\)
bijective vanishes" is false in \(A_2\). Stafford38 excludes \(d\) by the
bound \(\deg_Ba_j\le N-j\): here \(\deg_Ba_0=6\). By (3) the obstruction
\(M\) disappears for \(F=x_1^n\), \(n\notin\{0,2\}\). Generation by
\(d\) and \(x_1^nd\) is not decided.

## 5. A finite-centre ring outside the controls

Let \(K=\mathbb F_p(s_i,r_i:i\in\mathbb Z)\), \(\sigma_1\) the shift of the
\(s_i\) fixing the \(r_i\), \(\sigma_2\) the shift of the \(r_i\) fixing
the \(s_i\). \(R^{(2)}\) is generated over \(K\) by \(X_1,Y_1,X_2,Y_2\) with
\[
 X_ik=\sigma_i(k)X_i,\quad Y_ik=\sigma_i^{-1}(k)Y_i,\quad
 X_1Y_1-Y_1X_1=s_0,\quad X_2Y_2-Y_2X_2=r_0,
\]
and \(X_1,Y_1\) commuting with \(X_2,Y_2\).

**Proposition 6.** \(R^{(2)}\) is a simple Noetherian domain with centre
\(\mathbb F_p\) and Krull dimension at least two. As a generalized Weyl
algebra over \(C=S[t_1]\), \(S=K\langle X_2,Y_2\rangle\), it does not
satisfy the coefficient hypothesis of PR-94.

*Proof.*

1. It is an iterated Ore extension of \(K\), hence a Noetherian domain,
   and is \(\mathbb Z^2\)-graded over \(K[t_1,t_2]\), \(t_i=Y_iX_i\), with
   components free of rank one.
2. Simplicity and the centre follow as in Example E, with a minimal
   element of a stable ideal of \(K[t_1,t_2]\) chosen by total degree and
   then by number of top monomials, and the last step applied once per
   index.
3. \(R^{(2)}/t_1R^{(2)}=\bigoplus_nv_nS\) with \(v_n=X_1^n\) or
   \(Y_1^{-n}\). The images of \(X_2^mR^{(2)}\) are
   \(\bigoplus_nv_nX_2^mS\), a strictly descending chain. So the quotient
   is not Artinian.
4. \(S\) is simple with centre \(Z=\mathbb F_p(s_i)\), so every nonzero
   ideal of \(S[t_1]\) contains some \(0\ne f\in Z[t_1]\). The essential
   right ideal \(X_2C\) has degree-zero part \(\sigma_2(t_2)K[t_1,t_2]\),
   which contains no such \(f\). \(\square\)

\(R^{(2)}\) is not strongly graded, has finite centre and is outside PR-16.
A keyword search of rows PR-1 to PR-142 found no covering producer. This is
not a proof that none applies. Its localization at \(X_1,X_2\) is covered by
PR-139.

Propositions 1 and 2 apply to \(R^{(2)}\) with \(X=X_1\), \(b=t_1\): for
\(d=Y_1^N+\sum_{j<N}Y_1^ja_j\), \(a_j\in S[X_1;\sigma_1]\), the module \(Q\)
is finitely generated over \(S[X_1;\sigma_1]\), \(X_1\) is bijective on it,
and (2) holds.

**Rigidity statement (open).** Let \(a_j\) have total degree at most
\(N-j\) in \(X_1,X_2,Y_2\) over \(K\). Then \(g\) and \(\sigma_1^N(g)\) are
right comaximal in \(R^{(2)}_{X_1}\).

Theorem 3 does not transfer: \(Q\) is finite over \(S[X_1;\sigma_1]\), not
over a field, and \(t_1\) acts through an endomorphism ring that need not
be algebraic. Proposition 5 shows that the degree bound cannot be dropped
in the characteristic-zero analogue. One transplant of the module of
Proposition 5 was tested: on \(S[X_2^{-1}]\) let \(X_1\) act by
\(m\mapsto X_2\sigma_1^{-1}(m)\) and \(Y_1\) by
\(m\mapsto\sigma_1(\kappa X_2^{-1}m)\), \(\kappa\in K\). The relation
\(X_1Y_1-Y_1X_1=s_0\) becomes \(\sigma_1(\kappa)-\sigma_2(\kappa)=s_0\),
which has no solution in \(K\) by the index argument of Example E.

## 6. Checks

Exact arithmetic, scripts untracked. Finite computation is evidence only.

| Check | Result |
| --- | --- |
| \(XY-YX=s_0\), \(Y^mX^m=\beta_m\), \(X^mY^m=\beta'_m\) in Example E, \(p=3\), \(m\le4\) | hold |
| \(d=Y^2+1\), \(p=3\): \(1=dU+X^2dV\), \(U,V\) of degree at most 2 in \(X\) and in \(Y\) | solvable |
| \([\lambda,\pi]=1\) and (3) for \(0\le n\le6\) in \(A_1[x_2^{-1}]\) over \(\mathbb Q\) | hold |

## Cycle record

```text
TASK / MODE / RESULT: W64-X / DISCOVER / partial. Euler step and Laurent
  reduction proved for generalized Weyl algebras. Rigidity proved in rank
  one over a field (finite centre allowed, control ring). Fixed multiplier
  refuted for weakly monic d and, in A_2, for strongly monic d without the
  degree bound. Open in a finite-centre ring of dimension >= 2.
CLAIM AND SCOPE: Prop. 1, 2: R = C(sigma,b), b central regular, (1), d
  weakly monic (Prop. 2: C right Noetherian). Thm 3: simple R of class K,
  d = Y^N + sum Y^j a_j, a_j in K[X;sigma]: R = dR + X^N dR. Prop. 4: any
  domain C(sigma,b). Prop. 5: A_2(k), char 0. Prop. 6: R^(2).
EVIDENCE: written proofs above, no independent audit. Section 6 checks.
FIRST GAP: (a) normal form: "every regular d becomes monic in Y or X after
  an automorphism" has no proof and no candidate automorphisms in class K
  or R^(2). Stafford38 obtains it from a k-rational point off a
  hypersurface, which needs an infinite field. (b) rigidity in R^(2): from
  "Q finitely generated over S[X_1;sigma_1], X_1 bijective, degree bound
  on a_j" to "Q = 0".
SURVIVING CONDITIONAL SUFFIX: for weakly monic d in a simple C(sigma,b)
  with C right Noetherian, G3 at zero offset with F = X^N holds iff g and
  sigma^N(g) are right comaximal in C[X^{±1};sigma].
NON-CLAIMS: no instance of G3 outside the ledger producers. No claim for
  non-monic d. No claim that R^(2) is uncovered by every producer. No
  refutation of G3: Prop. 4 and 5 refute the multiplier X^N only, and both
  rings satisfy G3. Kdim R^(2) = 2 is not proved, only >= 2.
LEDGER (proposed):
  PR-new  Euler step in generalized Weyl algebras: comaximal translates of
          b replace invertible integers. Q = QX and Q is the Laurent
          quotient (2). PROVED-POSITIVE, weakly monic d.
  PR-new  Rigidity by a K-finite module in rank one over a field.
          PROVED-POSITIVE, strongly monic d, control (PR-94).
  DI-new  Fixed multiplier X^n at weakly monic d = (1-X)Y.
          PROVED-OBSTRUCTION. Reopen with a_j in the centralizer of X.
  DI-new  Fixed multiplier x_1^N at strongly monic d without the Bernstein
          bound, A_2, d = (p_1-pi)(p_1-pi+x_2). PROVED-OBSTRUCTION. Reopen
          with a filtration bound on a_j.
  CF-new  Normal form of Stafford38 uses an infinite field. The route is
          pencil-free only after d is monic. PROVED-OBSTRUCTION as a
          removal of E1 for all d. Reopen with a monic presentation of d.
  FA-new  R^(2): simple Noetherian, centre F_p, Kdim >= 2, not strongly
          graded. OPEN-UNTESTED.
NEXT DISTINCT ACTION: decide the rigidity statement of Section 5 at N = 2,
  d = Y_1^2 + Y_1 a_1 + a_0 with a_1 of degree <= 1 and a_0 of degree <= 2:
  either a module as in Prop. 5 over R^(2) (search for lambda, pi in a
  localization of S with the twisted relations), or a filtration argument
  on R^(2)/dR over S[X_1;sigma_1].
```
