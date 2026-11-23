# The quotient carried by a complete finite grid

Task P-G2 / FALSIFY. Research note, 23 November 2026.

Rings are nonzero and unital. All modules and ideals are right modules and
right ideals. Regular means
two-sided regular. Krull dimension is right Gabriel--Rentschler dimension;
`h(F)` denotes the composition length of the semisimple head
`F/rad(F)` of a finite-length module `F`, where `rad(F)` is the
intersection of its maximal proper submodules.

Inputs: the joint-eigenvalue lemma and zero-residual construction in
[the affine recovery note](lane-20261123-joint-eigenvalue-recovery.md);
relative dimension drop and finite-length absorption in
[RC8, Lemma 1](lane-RC8-G2-compatible-presentations.md); and the
simple-quotient interpolation argument in
[RC1-M, Lemma 2](lane-RC1-M-finite-recovery-menus.md).

## 1. An actual quotient of all candidate cokernels

**Proposition 1.** Let `k` be a central field in `R`, let `F` be any
right `R`-module, and suppose

\[
 F^r=(v_1,\ldots,v_r)R,\qquad r\ge1.
\]

Fix any finite set `Theta` in `k^r`. For `v_0 in F` and `lambda in Theta`, put
`z_lambda=v_0+sum_j v_j lambda_j` and `P_lambda=F/z_lambda R`.
The diagonal quotient map is onto:

\[
 \pi:F\twoheadrightarrow P:=\bigoplus_{\lambda\in\Theta}P_\lambda.
                                                               \tag{1}
\]

If `F` has finite length, consequently

\[
 \sum_\lambda\operatorname{length}(P_\lambda)
       \le\operatorname{length}(F),\qquad
 \sum_\lambda h(P_\lambda)\le h(F).                            \tag{2}
\]

When `k=F_q` and `Theta=k^r`, on `P` there are commuting `R`-linear operators `C_j` with
`C_j^q=C_j`, whose joint eigensummands are the `P_lambda`. If all
candidates fail, all these summands are nonzero and the induced map

\[
 k[X_1,\ldots,X_r]/(X_1^q-X_1,\ldots,X_r^q-X_r)
       \longrightarrow\operatorname{End}_R(P)                \tag{3}
\]

is injective.

**Proof.** Dualize (1) to each simple target. Joint-eigenspace
independence makes the dual map injective, excluding a nonzero cokernel.

For a simple `S`, set `D=End_R(S)` and `W=Hom_R(F,S)`, a left
`D`-space. The map

\[
 A:W^r\longrightarrow S,\qquad A(g_1,\ldots,g_r)=\sum_jg_j(v_j)
\]

is injective because `(v_1,...,v_r)` generates `F^r`. Write `T(g)=g(v_0)`
and `X={g in W : -T(g) in im A}`. The unique solution of
`A(B_1g,...,B_rg)=-T(g)` defines `D`-linear maps `B_j:X -> W`.
The subspace

\[
 E_\lambda=\operatorname{Hom}_R(P_\lambda,S)\subseteq W
\]

is the simultaneous eigenspace `B_jg=lambda_j g`. These eigenspaces
have direct sum: in a minimal nontrivial dependence between their
nonzero vectors, apply a coordinate distinguishing two tuples and
subtract one eigenvalue times the dependence. Centrality yields a
shorter nontrivial dependence. Applying `B_j` is legitimate because
all those vectors and their span lie in `X`.

Thus `Hom_R(P,S) -> Hom_R(F,S)`, the sum map on the `E_lambda`, is
injective. Projection to one coordinate makes `F` cyclic, so `P` and
`coker pi` are finitely generated. A nonzero finitely generated module
has a simple quotient, contradicting that injectivity. This proves (1)
without chain conditions or a finite-dimensional Hom-space hypothesis.
When `F` has finite length, composition length and the dimensions of
Hom to each simple give (2).

Define `C_j` to be the central scalar `lambda_j` on `P_lambda`.
They commute and satisfy the stated Frobenius identities. The elements

\[
 e_\lambda=\prod_{j=1}^r
       \bigl(1-(C_j-\lambda_j)^{q-1}\bigr)                    \tag{4}
\]

are its coordinate projectors. The algebra on the left of (3) is the
product of copies of `k` indexed by `k^r`; every coordinate idempotent
acts nontrivially if every `P_lambda` is nonzero. Hence (3) is injective.

**Retained-source form.** For the finite-field grid `k=F_q` and
`Theta=k^r`, if `u_jb=0`, `C=(yb)R` has finite colength
in `M`, and `(M/C)^r=bar uR`, then `z_lambda b=yb` for
`z_lambda=y+sum_j u_j lambda_j`. Therefore (1) becomes

\[
 M\twoheadrightarrow\bigoplus_{\lambda\in k^r}M/z_\lambda R.  \tag{5}
\]

This is stronger than the bound on the number of bad parameters. The
operators (4) live on a quotient; they are not automatically operators
on `M` or elements of `R`.

**Full-annihilator form.** Put `J=ann_R(u_1,...,u_r)` and `N=yJ`.
The right ideal `J` contains `bR`, so `C` is contained in the submodule
`N` and `M/N` has finite length. Centrality gives

\[
 z_\lambda J=yJ,\qquad (M/yJ)^r=\bar uR.
\]

Thus Proposition 1 also gives the stronger bound

\[
 \sum_\lambda\operatorname{length}(M/z_\lambda R)
       \le\operatorname{length}(M/yJ),\qquad
 \sum_\lambda h(M/z_\lambda R)\le h(M/yJ).                    \tag{5a}
\]

Every member has exactly the same image of `J`; these equalities do
not furnish descent while the annihilator is fixed.

## 2. Synchronized all-grid failure in dimension one

**Theorem 2.** Let `R` be simple and right Goldie, and let `M` be
Noetherian, Goldie-torsion, of Krull dimension at most one and infinite
composition length, with `rad M=0`. Fix `t!=0`, `r>=1`,

\[
 u\in(Mt)^r,\quad U=M^r/uR\text{ of finite length},
 \quad b\text{ regular},\quad u_jb=0.
\]

For every finite list `c_1,...,c_m in Mt` with `c_i b=0`, there is
`y in Mt` such that

\[
 F=M/(yb)R\text{ has finite length},\quad F^r=\bar uR,
 \quad (y+c_i)R\ne M\ (1\le i\le m),\quad h(F)\ge m.          \tag{6}
\]

Repetitions in the list are permitted. If `R` contains a central field
`F_q`, all `q^r` central grid candidates may fail; repeating that list makes the heads
unbounded while keeping `M,t,r,u,b` fixed.
For that central grid the stronger heads `h(M/yJ)`, with the same
fixed `J=ann_R(u)`, are unbounded as well.

**Proof.** Impose the bad-candidate conditions independently of the
finite residual, then correct in their common kernel.

Let `E_j:M -> U` insert into coordinate `j` and pass to `U`, and put

\[
 E(m)=(E_1(m),\ldots,E_r(m)),\quad L=E(M),\quad A=\ker E.
\]

The module `L` has finite length, whereas `A` has infinite length.
By the interpolation lemma there are simple quotients
`g_i:M -> S_i` whose joint restriction `A -> direct-sum_i S_i` is
onto. To recall the argument, after finitely many choices the
intersection of their kernels with `A` is nonzero, since its quotient
in `A` has finite length. Radical zero gives a new maximal submodule
omitting some nonzero vector of that intersection. Its new simple
coordinate can be adjusted without changing any earlier coordinate.
Consequently

\[
 (E,g_1,\ldots,g_m):M\twoheadrightarrow
                   L\oplus\bigoplus_i S_i.                  \tag{7}
\]

Write `c_i=a_i t`. Since `tb!=0`, finite-length absorption supplies
`ell in L` with `L=(ell tb)R`. Use (7) to choose `h in M` with
`E(h)=ell` and `g_i(h)=-g_i(a_i)`. Set `y_0=ht`, `c_0=y_0b`.
Then

\[
 L=E(c_0)R,\quad g_i(y_0+c_i)=0,
 \quad g_i(c_0)=-g_i(c_i)b=0.                                \tag{8}
\]

Set `A_*=ker E intersect intersection_i ker g_i`. It is Noetherian of
dimension at most one and finite colength. In particular
`M/(c_0R+A_*)` has finite length. Relative dimension drop with initial
vector `c_0`, correction module `A_*`, level one and tail `tb` yields
`n in A_*` such that `M/(c_0+ntb)R` has finite length. Put
`y=y_0+nt`. All equalities (8) persist. Thus `F` is finite-length,
the joint simple quotient in (7) factors through `F`, and its `i`th
coordinate kills `y+c_i`. This gives nongeneration and `h(F)>=m`.

Finally `L=E(yb)R` gives `E_j(M)=E_j(yb)R` for all `j`, and hence

\[
 U=\sum_j E_j(yb)R,\qquad
 M^r=uR+\bigl((yb)R\bigr)^r.
\]

Therefore `F^r=bar uR`. For the central grid, take
`c_lambda=sum_j u_j lambda_j`. Centrality gives both `c_lambda in Mt`
and `c_lambda b=0`. Repetition proves the final assertion.
Moreover `c_lambda J=0`. Each imposed map kills `y+c_lambda`, hence
kills `yJ`; their joint semisimple quotient therefore factors through
`M/yJ`, proving the stronger unboundedness assertion.

**A fixed cyclic control and failed projector lifting.** The ring and
module of [W23-C, Theorem 3](lane-W23-C-function-field-dichotomy.md) give a
simple two-sided Noetherian domain with centre `F_p` and a cyclic
1-critical Goldie-torsion module `K`, with infinitely many pairwise
nonisomorphic simple quotients and

\[
 \operatorname{End}_R(J)=\mathbb F_p
       \quad\text{for every nonzero submodule }J\subseteq K.  \tag{9}
\]

The radical of `K` is zero: otherwise criticality makes its quotient
by the radical finite-length, although all its infinitely many simple
quotient types factor through that quotient. Theorem 2 applies to
this same cyclic module for every `r` and tail. Eligible `u,b` exist
by the first step of the zero-residual construction.

In fact one can make the grid the **entire retained fibre** for every
`r`. In the same example write `R=T[w^{+/-1};sigma]`, `K=T`, and
`D=Frac(T)`, with right action `h . w=sigma^(-1)(h)` on `D`.
For a nonzero Laurent operator, its **width** is its largest exponent
minus its smallest exponent with nonzero coefficient. Write
`D[b]={h in D : hb=0}` for its kernel under this action. The cited
construction proves `D^sigma=F_p`. For any
`u in K^r` with finite-length `U`, the coordinates `u_i` are
`F_p`-independent: a dependence would give a surjection `U -> K`,
impossible because `K` has infinite length. Solve the `r` homogeneous
right-`D` equations

\[
 \sum_{j=0}^r\sigma^{-j}(u_i)c_j=0\quad(1\le i\le r)
\]

in `r+1` unknowns, obtaining a nonzero solution. A common right
denominator `d` makes all `c_jd` lie in `T`. Then the nonzero operator
`b=sum_{j=0}^r w^j(c_jd)` kills all `u_i` and has width at most `r`.
The kernel bound of [RC2-A, Lemma 4](lane-RC2-A-adaptive-recovery.md) gives
`dim_{F_p} D[b] <= width(b)`. It follows that its width is exactly `r`
and

\[
 K[b]=\operatorname{span}_{\mathbb F_p}\{u_1,\ldots,u_r\}.
                                                               \tag{9a}
\]

The domain property makes `b` regular. Applying Theorem 2 to this
`b` makes every element of `{z in K : zb=yb}` nongenerating, with
finite `F` and `F^r=bar uR`. Thus the entire-fibre obstruction keeps
zero residual defect at every `r`; no larger fixed-fibre search can
repair these data.

In this example the `S_i` may be chosen pairwise nonisomorphic and
absent from the composition factors of `L`. Each `g_i(A)=S_i`, since
otherwise the quotient factors through `L`. A submodule of the sum
of these pairwise nonisomorphic simples is the sum of a subset of
them, so their joint restriction to `A` is onto, giving (7).

For `m>=2`, the resulting quotient `pi_0:K -> direct-sum_i S_i` has
nontrivial coordinate projectors. None lifts to `End_R(K)`: if
`e pi_0=pi_0 f`, then (9) makes `f` scalar, and surjectivity makes `e`
the same scalar on every summand. The same argument works on any
nonzero submodule `J` still surjecting to that whole quotient.
Discarding quotient coordinates by shrinking `J` does not preserve
the full pattern. This is an exact obstruction to the proposed
projector lift, within the dimension-one hypotheses.

## 3. Exact sharpness with nonzero retained source and regular b

**Proposition 3.** Suppose `R` is simple and right Goldie, contains
central `k=F_q`, and has a nonzero simple Goldie-torsion module `S`.
For every `r>=1`, with `N=q^r`, there are data satisfying

\[
 \begin{gathered}
 u_jb=0,\quad b\text{ regular},\quad C=(yb)R\cong S\ne0,\quad
 U=M^r/uR\cong S^r\ne0,\\
 F=M/C\cong S^N,\quad F^r=\bar uR,\quad h(F)=N,
 \quad M/z_\lambda R\cong S\quad(\lambda\in k^r).
 \end{gathered}                                             \tag{10}
\]

Every `u_j` and `y` is nongenerating. Thus all `q^r` candidates fail
at equality in the head bound, under the actual regularity and torsion
hypotheses.

**Proof.** Use independent coordinates of a simple module, one missing
coordinate for each parameter, and one extra retained coordinate.

Let `D=End_R(S)`. The finite-length module `S^{rN}` is cyclic by
absorption. Its generator has left `D`-linearly independent entries;
write them `s_{j,lambda}` for `1<=j<=r`, `lambda in k^r`. Choose a
common regular `b` killing these entries. Faithfulness of `S` gives
`w in S` with `wb!=0`; multiplying a dependence by `b` shows that
`w` is outside their left `D`-span.

In `M=S^N direct-sum S`, define

\[
 u_j=((s_{j,\lambda})_\lambda,0),\qquad
 y=((-\sum_j\lambda_j s_{j,\lambda})_\lambda,w).
\]

Then `yb=(0,...,0,wb)` and `C` is the extra simple summand. The
stacked tuple `u` generates all `rN` old summands of `M^r` and none
of its extra summands. This gives the asserted `U,F` and `F^r=bar uR`.
For `mu in k^r`, the old `lambda` coordinate of `z_mu` is

\[
 \sum_j(\mu_j-\lambda_j)s_{j,\lambda}.
\]

It vanishes exactly at `lambda=mu`; all other old coordinates and
`w` are independent over `D`. Indeed multiply a dependence by `b`
to eliminate the coefficient of `w`, then use independence of the
`s_{j,lambda}` and one nonzero difference coordinate for each
`lambda!=mu`. A vector in `S^a` generates it exactly when its entries
are `D`-independent: a proper submodule has a simple quotient, giving
a dependence, and conversely a dependence gives such a quotient.
Hence `z_muR` consists of every summand except the old `mu`th one.
Each `u_j` misses the extra summand; `y=z_0` misses the old zero
summand. This proves (10).
For `J=ann_R(u)`, all old coordinates of `yJ` vanish, while `b in J`
gives its nonzero extra coordinate. Thus `yJ=C`, so this control is
also sharp for (5a).

In this control the quotient projectors even lift to `End_R(M)`.
They commute with the `R` action and create no contradiction. There
is no general action of `R` on `Hom_R(F,S)`: the formula
`g -> (m -> g(m)a)` need not preserve `R`-linearity for noncentral
`a`. Also finite dimension over `D` does not give finite dimension
over `k`.

## 4. Exact boundary and cycle record

SJ-23 concerns covers of arbitrary windows and pencil rigidity.
Proposition 1 uses the stronger condition `F^r=bar uR` and constructs
the full direct-sum quotient of candidate cokernels. Theorem 2 shows
that even this stronger pattern occurs for every finite grid size in
one fixed cyclic 1-critical module; Proposition 3 attains the head
bound with regular `b`, nonzero `C` and nonzero `U`. Formula (9a)
also makes those critical grids exhaust their retained fibres.

The first unsupported implication is from the finite quotient
operators to a global operator or a bound on the optimal residual
head. The one-critical control excludes the projector lift; the
finite-length control shows that even a lift alone gives no
contradiction. Theorem 2 makes bad heads unbounded, but does not bound
the minimum over jointly chosen `u,b,y`, even when the residual is
strengthened to `M/y ann_R(u)`. It supplies no infinite
compatible family or ascending chain violating Noetherianity.

TASK / MODE / RESULT: P-G2 / FALSIFY / spectral quotient theorem,
synchronized all-grid obstruction, and sharp regular-annihilator
control.

CLAIM AND SCOPE: Propositions 1 and 3 and Theorem 2 above. Theorem 2
holds for the stated radical-zero module class with the menu, tuple
and annihilator fixed before the offset. Its fixed cyclic example
has dimension one as a module; no bound on the ring dimension is
asserted.

EVIDENCE: The written proofs and the cited RC8, RC1-M, W23-C and RC2-A
inputs. The [finite coordinate oracle](../research/check_spectral_quotient_obstruction.py) tests only the linear algebra of
Proposition 3, not ring regularity or criticality.

FIRST GAP: The finite-grid quotient operators imply neither a
projector lift to the original module nor a bound on the minimum head.

SURVIVING CONDITIONAL SUFFIX: A datum with `h(F)<q^r` contains a
generating candidate. Proposition 1 additionally gives the total
composition-length bound (2).

NON-CLAIMS: No universal G1--G3 proof or counterexample; no obstruction
to a jointly chosen good datum; no formalization or novelty claim.

LEDGER: Proposed synchronized-spectral obstruction, id for the
controller; distinct from SJ-23 and the one-source whole-fibre
obstruction DI-86. No protected state files were edited.

NEXT DISTINCT ACTION: Control the minimum head while changing the
annihilator or retained source, or use the additional noncyclic
normal-form hypotheses to force a useful lift. Generic finite-grid
structure alone does not supply either step.
