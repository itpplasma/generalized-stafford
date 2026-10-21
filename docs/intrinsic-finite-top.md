# Finite-top compression and an intrinsic obstruction

All rings are unital and modules are right modules. The module radical
rad(M) is the intersection of maximal submodules. For a simple module S,
Delta=End_R(S) acts on its left by evaluation. The results below require no
central field. They give a local structural theorem, but do not prove the
[full intrinsic conjecture](../PLAN.md).

The density input is Jacobson's finite density theorem; see
[Jacobson, Trans. AMS 57 (1945), 228–245](https://doi.org/10.1090/S0002-9947-1945-0011680-8).
For finite-length prescribed-tail predecessors, compare Stafford,
*Generating modules efficiently over noncommutative rings* (1982),
Proposition 1.3. Finite semisimple top is an explicit hypothesis below.

## 1. Infinite Schur rank of every nonzero ring element

**Lemma 1.1.** Let R be simple and non-Artinian, S a nonzero simple right
R-module, and 0!=t in R. Then the Delta-linear map `T_t:S->S`, `s |-> st`,
has infinite-dimensional image over Delta=End_R(S).

**Proof.** The action of each ring element is Delta-linear because every
Delta-element is an R-module homomorphism. Suppose `St` has finite Delta
dimension. Simplicity gives `1=sum_i a_i t b_i`. Thus every s is a sum of
`(s a_i)t b_i`, so S is contained in the finite sum of finite-dimensional
subspaces `(St)b_i`. Consequently S is finite dimensional over Delta.
The annihilator of S is a proper two-sided ideal, hence zero. Jacobson density
now identifies R^op with all Delta-linear endomorphisms of the finite-dimensional
left Delta-space S: choose a Delta-basis and prescribe its images. Therefore R
is simple Artinian, contradiction. This proof uses neither Goldie nor Noetherian
hypotheses and no central field. QED.

The exclusion of simple Artinian rings is essential for the general module
claim: a two-dimensional vector space over a division ring is not cyclic.
For the ring identities over a division ring, the input d is invertible and
the conclusion is instead immediate.

## 2. Semisimple generators and sidedness

We use the finite simultaneous form of Jacobson density: for pairwise
nonisomorphic simple right modules S_i and finitely many Delta_i-independent
vectors in each S_i, one element of R sends those vectors to any prescribed
targets in their respective modules. The simultaneous form is standard density
for a finite semisimple module; it does not assert interpolation on infinite
sets or on non-simple modules.

**Lemma 2.1.** An element `(s_1,...,s_n)` of `S^n` generates `S^n` iff its
coordinates are left Delta-independent. For a finite direct sum of distinct
isotypic components, it generates iff this condition holds in each component.

**Proof.** Dependence gives a nonzero R-linear map `S^n->S`, of the form
`(v_j)|->sum_j lambda_j(v_j)`, which kills the element, so it cannot generate.
Conversely independence and simultaneous density send the coordinate vectors
to the coordinate vectors of any desired target. This is exactly cyclicity.
The coefficients lambda_j act on the left; ring elements act on the right.
QED.

**Lemma 2.2.** For a finitely generated module M, `rad M` is superfluous:
`N+rad M=M` implies `N=M`.

**Proof.** If N is proper, finite generation implies it is contained in a
maximal submodule L (apply Zorn to proper submodules containing N; a chain
with union M would contain all of a finite generating set at one stage).
Since rad M is contained in L, the asserted equality is impossible. QED.

## 3. Field-free tail compression with finite semisimple top

**Theorem 3.1.** Let R be simple non-Artinian, let M be finitely generated,
and suppose `T=M/rad M` is a finite direct sum of simple modules. For every
nonzero t in R and x in M, the translate `x+Mt` contains a generator of M.

**Proof.** Write `T=direct_sum_i S_i^(n_i)`, with S_i pairwise nonisomorphic.
Let x_ij denote the coordinates of the image of x. For each i, Lemma 1.1
allows a choice of w_i1,...,w_in_i in S_i t, independent modulo the finite
Delta_i-span of all x_ij. Choose v_ij with v_ij t=w_ij, form v in T, and lift
v to m in M. The coordinates x_ij+w_ij are Delta_i-independent: a relation
would first give a relation among the w_ij modulo the x-span. Thus x+mt
generates T by Lemma 2.1 and generates M by Lemma 2.2. QED.

**Theorem 3.2 (affine two-generator compression).** Under the same ring and
module hypotheses, if `M=xR+yR`, then for every nonzero t there exists H in R
such that `M=(x+yHt)R`.

**Proof.** Work first in T. In each component S_i^(n_i), make an R-module
automorphism given by a matrix over Delta_i so that the y-coordinate tuple
has Delta_i-independent coordinates y_i1,...,y_ir_i and zero coordinates for
j>r_i. Such row operations on coordinate vectors are legitimate precisely
because Delta_i consists of R-linear maps. Since x,y generate T, the vectors
x_i,r_i+1,...,x_in_i are independent. Indeed, a relation among them, extended
by zero coefficients on the first r_i positions, would give a nonzero map
S_i^(n_i)->S_i killing both x and y.

Choose w_i1,...,w_ir_i in S_i t independent modulo the Delta_i-span of all
x_ij. Choose v_ij with v_ij t=w_ij. Simultaneous density gives H with
`y_ij H=v_ij` for all i and j<=r_i. The coordinates of x+yHt are then
x_ij+w_ij for j<=r_i and x_ij for j>r_i. A relation first vanishes on the
first r_i coefficients by independence modulo the x-span, and then on the
remaining coefficients by independence of the remaining x's. It therefore
generates T, hence M. Transforming coordinates back preserves this statement.
QED.

Finite length is sufficient but stronger than the stated finite-top
hypothesis. For comparison, Stafford's 1982 chapter,
Proposition 1.3, already gives a prescribed-tail finite-length generation
statement over simple Noetherian non-Artinian rings. The point here is the
complete minimized proof and an explicit boundary for its use.

## 4. Absorbing one finite-top summand into an arbitrary cyclic summand

**Theorem 4.1.** Let R be simple non-Artinian. Let x,y belong to any right
module. Suppose `N=yR` has finite semisimple top. Given t, assume there is
r with `xr=0` and `q=tr!=0`. Then some H satisfies
`xR+yR=(x+yHt)R`.

**Proof with recovery coefficients.** Theorem 3.1 applied to N and q gives
n in N such that `nq` generates N. Write `n=yH`. Put `z=x+yHt`. Then
`zr=ntr=nq`, which generates N. Choose c with `y=nq c`; then

`y=z r c`,

`x=z(1-r c H t)`.

The second identity follows by substituting the first into
`z-yHt=x`. The reverse containment is immediate from the definition of z.
If N=0 use H=0. Every multiplication order is fixed above. QED.

In a domain, nonzero t and a torsion x provide the premise by choosing any
nonzero r in ann_R(x). The rest of xR need not have finite length or finite
top. This is the useful local absorption suffix; it does not construct a
finite-top submodule in a general torsion module.

## 5. Intrinsic dimension-one checkpoint and local ring formulation

**Corollary 5.1.** Let R be a simple domain. Suppose every R/dR, d!=0, has
finite semisimple top. Then for d,a!=0 and B arbitrary there are H,U,V with
`1=dU+(B+Ha)dV`. No central-field assumption is needed.

**Proof.** Division rings are immediate. Otherwise R is simple non-Artinian.
In M=R/dR take `x=overline(Bd)`, `y=overline(1)`, `t=ad!=0`. Theorem 3.2
makes `overline((B+Ha)d)` a generator of M. Thus its right multiple equals
overline(1), giving the asserted identity. If M=0, use the inverse of d.
QED.

Even more locally, no domain assumption is needed for this argument at a
particular input: it suffices that R be simple non-Artinian, R/dR have finite
semisimple top, and ad!=0. It does not extend to all d in matrix rings.

**Corollary 5.2.** A simple right Noetherian domain of right
Gabriel--Rentschler Krull dimension at most one satisfies the affine identity
in Corollary 5.1. This is one-sided: the opposite identity follows separately
if the opposite ring satisfies the same hypothesis.

**Proof.** For d nonunit the descending chain
`R > dR > d^2 R > ...` is strict, and all successive factors are isomorphic
to R/dR by injective left multiplication by d^n. The definition of Krull
dimension <=1 forces their common dimension to be <=0, so R/dR is Artinian.
It is also Noetherian as a quotient of R, hence has finite length. Apply
Corollary 5.1. If R has dimension zero it is right Artinian and a domain,
hence a division ring. QED.

## 6. Exact intrinsic evaluation obstruction

For any finitely generated M and simple S, let
`E_S(M)=Hom_R(M,S)`, a left End_R(S)-vector space. For m in M, evaluation
`ev_m:E_S(M)->S` is Delta-linear. Then

`mR=M iff ev_m is injective for every simple S`.

Indeed a nonzero map killing m obstructs generation, while a proper mR is
contained in a maximal submodule and hence gives such a simple quotient map.
For a prescribed affine candidate one has exactly

`ev_(x+yHt)=ev_x + T_t T_H ev_y`,

where operator composition is read right-to-left. Thus the unknown H must
make simultaneous evaluation maps injective. Finite top reduces this to
finitely many finite-dimensional interpolation problems. For a general
Noetherian torsion module, neither finiteness statement follows from density.
This is a diagnostic reformulation, not a new independent hypothesis solving
the terminal conjecture.

## 7. A Weyl A2 counterexample to fixed finite simple-quotient detection

Let k have characteristic zero. Let A=A1(k), with [partial,x]=1, let B be
another A1(k), and set R=A tensor_k B=A2(k). Take the right module
`S=A/xA` and `M=S tensor_k B=R/x1 R`. The class s0 of 1 in S generates S.
The module S identifies with k[partial], with right partial acting by
multiplication and right x by differentiation. It is simple and
End_A(S)=k: an endomorphism sends s0 to a polynomial killed by x, hence to
a scalar multiple of s0.

**Lemma 7.1.** Every R-submodule of M is uniquely `S tensor I`, where I is
a right ideal of B.

**Proof.** For a submodule N put `I={b : s0 tensor b in N}`. This is a right
ideal. Given any element of N, write it as sum_j s_j tensor b_j with the s_j
k-linearly independent. Density of A on S gives, for each j, a ring element
a_j satisfying `s_l a_j=delta_lj s0`. Therefore `s0 tensor b_j` lies in N.
Since s0A=S, this gives `S tensor b_j B subset N`. Conversely any element
of S tensor I belongs to N by that same cyclicity. Uniqueness follows from
the definition of I. QED.

Consequently rad M = S tensor J(B)=0, since B is simple non-Artinian and its
Jacobson radical is zero. M does not have finite semisimple top: otherwise
M itself would be finite semisimple. But the strictly descending right ideals
`x2^n B` give a strictly descending chain of submodules of M. Tensoring over
the field preserves the strictness. In particular M has infinite length.
It is nevertheless a cyclic torsion R-module, generated by g0=s0 tensor 1.
For torsion: g0 x1=0 and R is an Ore domain, so the cyclic torsion module
R/x1R is torsion.

**Proposition 7.2.** For every finite family of maximal submodules N_j of M
there is a nongenerator g whose images equal those of g0 in all M/N_j.

**Proof.** By Lemma 7.1 write N_j=S tensor I_j with I_j maximal right ideals
of B. For an empty family choose b=1+x2 and g=s0 tensor b; it is a nongenerator and the quotient conditions are vacuous. Otherwise each I_j is nonzero (a zero maximal ideal would make B a division ring). Since B is a right Ore domain, their finite intersection K is nonzero:
choose a nonzero principal right ideal in each I_j and take common nonzero
right multiples successively. K is proper, so every nonzero k in K has
positive Bernstein degree (a nonzero scalar would make K=B). Put b=1+k.
It has the same positive Bernstein degree as k, hence is not a unit: the
associated graded Weyl algebra is a domain, so degrees of nonzero products
add and every unit has degree zero. Set g=s0 tensor b. Then g-g0 belongs
to every N_j, but

`gR=S tensor bB != S tensor B=M`.

The inequality holds because bB=B would make b right-invertible, hence
invertible in a domain. Thus g fails to generate despite matching a genuine
generator in every prescribed finite simple quotient. QED.

This refutes a **fixed finite simple-test detector** for global generation,
even for a cyclic torsion module over Weyl A2. It does not refute geometric
support tests that detect only top-dimensional obstructions, followed by an
additional induction. Nor does it refute S1 or any target structural theorem.


## 8. Local projective identity without a domain hypothesis

**Theorem.** Let R be any simple non-Artinian ring, P a finitely generated projective right R-module, and d,a in End_R(P). Suppose ad!=0 and the cokernel T=P/dP has finite semisimple top. Then for every B in End_R(P) there exist H,U,V in End_R(P) with

    id_P=dU+(B+Ha)dV.

Composition is read right-to-left. No domain, Ore, Noetherian, central-field, filtration or geometric condition is needed.

**Proof.** T is finitely generated. Theorem 3.1 with x=0 and tail 1 gives a cyclic generator y of T. Choose p0 in P with adp0!=0. A finite dual basis for P supplies phi in Hom_R(P,R) with

    c=phi(adp0)!=0:

otherwise every dual-basis coordinate of the nonzero vector adp0 would vanish. Let pi:P->T be the quotient map and x=pi(Bdp0). Since y generates T, T=xR+yR. Theorem 3.2 with tail c gives h in R such that x+yhc generates T. Lift y to p_y in P and define the rank-one R-linear endomorphism

    H(q)=p_y h phi(q).

Then

    pi((B+Ha)dp0)=x+y h phi(adp0)=x+yhc,

which generates T. Consequently the map

    P direct_sum P -> P,  (u,v) -> du+(B+Ha)dv

is surjective: its image contains dP and maps onto P/dP. Projectivity of P splits this surjection. Writing its right inverse as (U,V) gives the asserted identity. If T=0, d is already onto and projectivity splits it, giving the identity with H=V=0. QED.

The assumption ad!=0 is weaker than injectivity of a and d. It is needed only to obtain one nonzero dual coordinate c. Domainhood is not needed for that step: finite projectivity separates nonzero vectors by functionals over arbitrary rings. This minimizes the earlier suggested projective formulation.

The theorem specializes to the finite-top affine ring identity by taking P=R_R and left-multiplication endomorphisms. It is therefore a genuinely geometry-free local structural theorem. Its finite-top hypothesis remains a structural assumption on this particular cokernel, not an assertion about all torsion modules. The Weyl A2 example shows that even a cyclic torsion cokernel occurring in the established Stafford setting can fail this hypothesis. It therefore does not subsume the filtered theorem or settle the intrinsic summit.

Its priority has not been established: it is a short consequence of finite-top density and projective splitting. Any publication claim must compare it with existing finite-length Stafford/projective results.
