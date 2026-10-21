# Source selection and support-dimension descent

This proves the source-selection and induction part of the
[main theorem](proof.md), using exactly the localization lemmas proved in
[the filtered engine](proof-filtered.md). No connectedness or local
finite-dimensionality of the filtration is used.

## 1. Finite pencils, including quantitative versions

Throughout, k is an infinite central field in the simple domain U.
All modules are right modules; field elements act centrally. Schur vector
spaces are left vector spaces over the endomorphism division ring. Let M be Artinian over A, x in M, c in A. Suppose N_lambda is a
submodule containing x(1+lambda c), but not x. There are finitely many such
lambda. Here is the full argument. They are nonzero. For distinct bad values
lambda_0,...,lambda_{m-1}, put P_m(X)=product_{i<m}(1+lambda_i X) and
K_m=intersection_{i<m} N_lambda_i. Then x P_m(c) belongs to K_m. It does not
belong to N_lambda_m: divide P_m by X+lambda_m^{-1}; the nonzero remainder
P_m(-lambda_m^{-1}) is a central scalar, so membership would imply x belongs
to N_lambda_m. Thus K_{m+1} is strictly smaller than K_m. Artinianity forbids
an infinite sequence. If M has length ell, the first m bad values give m
strict drops from K_0=M, and therefore there are at most ell bad values.

Consequences, with their exact proofs:

(1) If xA=M, write y=xc. The proper submodules (x+lambda y)A satisfy the
chain lemma because x lies in none of them. Hence at most ell scalars fail.
The reversed pencil y+lambda x also has at most ell failures. For this,
write y=xc and run the same chain proof with polynomials product(X+lambda_i)
in place of product(1+lambda_i X). Division by X+lambda_m gives nonzero
remainder product_{i<m}(lambda_i-lambda_m). No exclusion of zero is needed.
This direct argument avoids the extra possible zero arising from inversion.

(2) Activated pencil. Suppose eA=M, vL=0, and e=vB+uL. Write u=ec. For
lambda nonzero, W=(v+lambda u)A contains uL by multiplying its generator by L,
and then contains (v+lambda u)B+uL=e(1+lambda cB). If W is proper it excludes
e. The chain lemma bounds nonzero failures by ell; including zero gives at
most ell+1 failures. Multiplication order cB is essential for right modules.

(3) Division pencil. Let E be a division ring with central embedded k,
D finite-dimensional over E, P:D->Z injective, and W:D->Z linear. Choose a
left inverse pi of P. A nonzero kernel vector of P+lambda W, lambda nonzero,
is an eigenvector of pi W with central eigenvalue -lambda^{-1}. Distinct
central eigenvalues have linearly independent eigenvectors: apply A-mu_j to
a shortest putative dependence and induct. Consequently at most dim_E D
scalars make P+lambda W noninjective. For the reversed pencil W+lambda P, a kernel vector is an eigenvector
of pi W with central eigenvalue -lambda. Thus it too has at most dim_E D
failures in total, including zero.

## 2. No finite-rank traps: complete algebraic proof

Let U and T be simple rings, T a nondivision domain and a ring of right
fractions of U through an injective map iota. Let Q be a simple right
T-module, E=End_T Q. Its annihilator is a two-sided ideal of simple T and is
not all T, so Q is faithful.

The finite density fact used here says: if y is outside the E-span X of
finitely many vectors, some t in T kills X but not y. For completeness, induct
on the number of spanning vectors. When inserting x outside the earlier
span X, evaluation Ann_r(X)->Q at x is a nonzero T-map, hence surjective.
If every element in its kernel also killed y, evaluation at y would factor
through evaluation at x, defining f in E. Then every element of Ann_r(X)
would kill y-fx. The induction hypothesis forces y-fx in X, a contradiction.
The empty family is handled by t=1. This proves precisely the density needed.

Every nonzero y in Q has a nonzero annihilator. Otherwise evaluation T->Q
at y is injective. Take a nonzero nonunit t. Since yt is nonzero and Q simple,
y=yt r for some r; injectivity gives tr=1, and the domain condition implies
rt=1, contradiction. If Q had a finite E-basis, density would supply t which
kills all but one basis vector but does not kill that one. A nonzero s killing
its image would make ts kill the entire basis, hence Q. Faithfulness and the
domain condition contradict ts=0. Thus dim_E Q is infinite.

Now fix g nonzero, b in U nonzero, and finite-dimensional E-subspace Y of Q.
The vectors g iota(ub), u in U, cannot all lie in Y. Otherwise write
1=sum alpha_j b c_j by simplicity of U. Then g iota(U) is contained in the
finite sum of the spaces Y iota(c_j), so W=span_E(g iota(U)) is finite-
dimensional and U-stable. For each denominator s, multiplication by iota(s)
is injective on W, hence surjective on W. Thus W is stable under iota(s)^-1
and all T. It contains g, so simplicity gives W=Q, contradicting infinite
dimension. This proves the escape lemma without assuming dimensions over k.

## 3. Simultaneous preservation of Schur-independent vectors

Let P:D->Q be E-linear injective, dim_E D=n, and b nonzero in U. There is
u in U for which Q_u(d)=P(d)iota(ub) is injective. Choose u_0 maximizing its
rank r. If r<n, choose d_0 nonzero in its kernel. The escape lemma supplies
u with h=Q_u(d_0) outside Y=im Q_u0. Choose a linear section s:Y->D of Q_u0.
For lambda nonzero restrict Q_{u0+lambda u} to vectors
s(y)+alpha lambda^-1 d_0. Its value is
  y+alpha h+lambda Q_u(s(y)).
The unperturbed map (y,alpha)->y+alpha h is injective. The division pencil
therefore makes this restriction injective outside at most r+1 exceptional
values; excluding zero costs one more. This contradicts maximal rank r.

Equivalently, one can start with u_0=0 and perform at most n strict rank
improvements. Each improvement needs at most r+3 distinct scalar candidates
once an escape witness and the section are supplied. This is a bounded number
of mathematical rank improvements, not a computational complexity theorem.

## 4. One test, finitely many tests, and affine sources

An admissible test is (T,V,e,b,z): T as above, V finite-length cyclic right
T-module generated by e, b nonzero in U, and z arbitrary. Satisfaction means
(z+e iota(Fb))T=V. Note the tail b is prescribed, not chosen by the proof.

First prove: for each t nonzero, some H makes e iota(Ht) generate V. Among
submodules K for which x=e iota(Ht) satisfies xT+K=V, choose a minimal K;
K=V,H=0 shows existence. If x does not generate, choose maximal M containing
xT. Necessarily K is not contained in M. Put Q=V/M and E=End_T Q. The space
D=Hom_T(V,Q) has finite E-dimension, at most length(V): induction through a
composition series proves this, since Hom of a simple factor into Q has
E-dimension zero or one and restriction is left exact. Evaluation phi->phi(e)
is injective, because e generates V. Section 3 gives H_1 such that evaluation
at x_1=e iota(H_1t) remains injective.

Choose lambda so that (i) x+lambda x_1 still generates V/K and (ii) evaluation
at x+lambda x_1 is injective on D. The generating and division pencils leave
only finitely many exceptions. If x'T+(K intersect M) were proper, put it in
a maximal M'. Since x'T+K=V, K is not contained in M'. The onto maps
K->V/M and K->V/M' have maximal kernels K intersect M and K intersect M'.
Containment of the former in the latter forces equality, so their simple
quotients are isomorphic. Composing V->V/M' with this isomorphism gives a
nonzero phi:V->V/M killing x', contradicting injective evaluation. Hence
x'T+(K intersect M)=V, and K intersect M is strictly smaller than K, a
contradiction. This completes the one-test proof.

A descending implementation of K takes at most length(V) reductions, provided
one can compute maximal submodules and the preceding data. At each reduction,
a safe scalar exclusion bound is
  length(V/K)+dim_E Hom_T(V,Q).
The needed scalar sample has one more point than that bound.

For finitely many tests with tails t_i=a b_i, first choose H_i solving each
one without offset. Inductively combine a solution for preceding tests with
H_i along H_old+lambda H_i. Ordinary generating pencils preserve preceding
tests; the reversed generating pencil handles the new test. One scalar
avoids all failures. This gives H_0 for which every e_i iota(H_0 a b_i)
generates. Finally, in each test apply the reversed generating pencil to
z_i+e_i iota(B b_i)+lambda e_i iota(H_0 a b_i). A common lambda gives
F=B+(lambda H_0)a satisfying every test. Nonzero a b_i follows from the
domain condition on U. No forbidden movement of a across another factor
occurs. The resulting theorem quantifies over every finite test list.

## 5. Exact localization interface consumed by descent

Let G be a commutative Noetherian domain of dimension N and associate a
homogeneous ideal gr(I) to each right ideal I of U, monotonically. For every
prime p assume a right fraction ring T_p with denominators the nonzero
principal symbols outside p, and the following proved inputs:

L1: U is a simple domain over infinite central k; T_p is a simple domain
and U->T_p is an injective k-algebra map.
L2: 1 belongs to I T_p iff gr(I) is not contained in p.
L3: if p is minimal over gr(I), then T_p/I T_p has finite length.
L4: gr(I)=G implies 1 in I (degree-zero symbol injectivity suffices).
L5: U is a right Ore domain; in particular Fd L=d C with L nonzero.

For a proper-support old prime p containing gr(I_d(F)), image(d) is a
nonzero nonunit of T_p: a unit in the proper ideal I_d(F)T_p would contradict
L2. Thus all test nondivision hypotheses follow. Division localizations at
other primes are harmless because the proof does not use them as tests.

## 6. Colon support union, with exact noncommutative identities

Write I_d(F)=dU+FdU. Given FdL=dC, put d_1=dL and
  J={d y+Fd s : G_0 d s=d c for some c}.
For every central lambda,
  J subset I_d(F+lambda G_0),
because d y+Fd s=d(y-lambda c)+(F+lambda G_0)d s.
Also J subset I_d(F).

If a prime q contains gr(J), it contains gr(I_d(F)) or gr(I_d1(G_0)).
Otherwise L2 gives local certificates, writing v=Fd,w=G_0d,
  d a+v b=1,       d c+w L z=1,       vL=dC.
Define beta=b-L z w b, alpha_0=a+C z w b, alpha_1=-c w b. Direct expansion
gives d alpha_0+v beta=1 and d alpha_1+w beta=0. Clear one common right
denominator s in these three coefficients. Injectivity gives
s=d A_0+Fd S and G_0 d S=-d A_1. Thus s belongs to J, impossible since its
symbol avoids q. This proof uses certificates, not an unjustified equality
of localized ideal intersections.

## 7. Full strengthened induction and extraction

Assign delta(I)=dim G/gr(I), with delta(U)=-infinity. P_h says: for every
nonzero d,a, every B, and every finite list Omega of admissible tests, there
is F=B+Ha satisfying Omega and delta(I_d(F))+h<=N. Its quantifier order is
essential. P_0 follows from Section 4 and delta<=N.

Assume P_h. First apply it to (d,a,B,Omega), producing F=B+H_1a. Choose
FdL=dC with L nonzero and put d_1=dL. For each minimal prime p over
 gr(I_d(F)), form the admissible test
  (T_p, T_p/I_d(F)T_p, 1-bar, d_1, 0).
Apply P_h a second time, to (d_1,a,0,Omega_new), obtaining G_0=H_2a.
There is no need for the second call to carry Omega: its satisfaction is
preserved later from F along a generating pencil.

Form J from Section 6. The support union and the two recursive bounds give
 delta(J)+h<=N. For each minimal prime q over gr(J), let M=T_q/JT_q,
e=1-bar, v=Fd-bar, u=G_0d-bar. This is finite length by L3. There are two
cases. If gr(I_d(F)) is not contained in q, then v generates M by L2 and
 d-bar=0. If it is contained, q is an old minimal prime: any smaller old
prime would also contain gr(J), contradicting minimality of q. Its new test
gives a local equation
  1=d alpha+Fd beta+G_0d L tau.
In M, v(L tau)=0 and e=v beta+u(L tau). The activated pencil therefore
makes v+lambda u generate outside finitely many scalars. In the other case
use the ordinary generating pencil. Also exclude the finitely many failures
of each carried test along F+lambda G_0. A common lambda exists because k
is infinite and both lists of primes and tests are finite.

Now F'=F+lambda G_0=B+(H_1+lambda H_2)a. Since J subset I_d(F'), generation
of M by F'd-bar implies I_d(F')T_q=T_q, so gr(I_d(F')) avoids every minimal
prime of gr(J), by L2. This gives delta(I_d(F'))+1<=delta(J): append a
strictly smaller minimal prime of gr(J) below the first prime in any chain
above gr(I_d(F')). Thus P_{h+1} follows.

At h=N+1 the inequality forces delta(I_d(F))=-infinity. Hence gr(I_d(F))=G,
and L4 gives 1=dR+FdS. This is the desired affine identity, with the exact
prescribed right tail a. L4 uses neither F_0=k nor units of F_0: lift the
graded unit to u in I intersect F_0; then sigma_0(u)=sigma_0(1), and injectivity
of sigma_0 since F_{-1}=0 gives u=1.

## 8. Quantitative induction corollary and non-claims

At one successor scalar choice, safe exclusion bounds are
 sum_{q minimal over gr(J)} (length(T_q/JT_q)+1)
 +sum_{tau in Omega} length(V_tau).
For the first sum the +1 is needed only in the activated old-component case;
keeping it for all q is a harmless uniform bound. Thus one more distinct
central scalars than this number guarantees success. This follows from Section 1. It is not a bound in terms of the original degrees or bit sizes.

The recursion tree for P_h has 2^(h+1)-1 recursive nodes when every successor
expands into its two recursive calls; precisely 2^h leaves invoke P_0 and
its finite-test source-selection procedure. The crucial unbounded parameters are lengths of local
modules and the actual algebraic complexity of localization and escape
witnesses. These scalar and recursion bounds do not supply an effective witness
algorithm or a bound in the original input size. The missing operations are
identified in the [effective construction note](effective-construction.md).
