# Effective certificates, reconstruction and quantitative limits

The target is to construct original-ring witnesses for
$1=dU+(B+Ha)dV$, together with degree, coefficient and whole-presentation
bounds. This note proves the finite algebraic reductions and exact formulas
below. It does not yet construct bounded sources under the full hypotheses
of the [structural theorem](proof.md).
For ordinary Weyl algebras, [the chart algorithm](effective-weyl-algorithm.md)
now supplies a terminating construction, while
[the predecessor-based baseline](affine-weyl-baseline.md) supplies explicit
global degree bounds. The wider ring classes and improved quantitative
guarantees remain open.

## 1. Primary-source audit

1. Aschenbrenner–Leykin, *Degree bounds for Groebner bases in algebras of solvable type*, arXiv:0710.4945v5, dated 19 November 2008, PDF p.3, Theorem 0.1 and Corollary 0.3; PDF p.32, Proposition 5.11. The published 2009 work is the same named source; the exact locally inspected version is v5. For a quadric solvable-type algebra on N PBW generators, a degree-compatible monomial order, and fixed generators f_i of degree at most d, a solvable left membership equation `sum y_i f_i=f` has a solution with

   `deg y_i <= deg f + D(N,d)`,

   where `D(N,d)=2(d^2/2+d)^(2^(N-1))`.

   Corollary 0.3 also gives homogeneous-solution generator degree `3D(N,d)`. Its proof does not justify a bound for unknown generators themselves. Their introduction pp.1–2 explicitly warns against naively importing commutative Groebner bounds through associated grading. URL: https://arxiv.org/abs/0710.4945v5 .

2. Leykin, *Algorithmic proofs of two theorems of Stafford*, local PDF identifies arXiv:math/0204303v2, 12 May 2002, with a separately generated cover date 23 October 2018. Do not call this inspected PDF a checked journal version. Theorem 3 establishes finite-length cyclicity constructively, Theorem 6 two-generation in polynomial Weyl algebras; Section 6 reports severe expression swell and small usable examples. The introduction says that selecting an irreducible submodule is a noneffective step of the original argument, which is repaired rather than supplied as an oracle. URL: https://arxiv.org/abs/math/0204303 .

3. Hillebrand–Schmale, *Towards an effective version of a theorem of Stafford*, JSC 32 (2001), 699–716, DOI 10.1006/jsco.2001.0491. Introduction pp.699–700: rational-function coefficient differential operator rings, effective base fields, no complexity bounds; explicitly warns that minimum-generator matrix simplification can be disadvantageous. Section 3, Theorem 3.5 / Algorithm 3.6 supplies the stated constructive procedure. This is not automatically a polynomial-coefficient Weyl algorithm; the coefficient-ring boundary matters. DOI: https://doi.org/10.1006/jsco.2001.0491 .

4. Quadrat–Robertz, *A Constructive Study of the Module Structure of Rings of Partial Differential Operators*, DOI 10.1007/s10440-013-9864-x, accepted December 2013, copyright 2014. Section 3.2 Definition 3, equation (7), defines a very simple ring via controlled three-to-two reduction. Lemma 4 gives two-generation and controlled source multipliers. Corollary 1, equation (11), is the weaker-looking quadratic certificate

   `y1 d1 z1 + y2 d2 z2 = 1`.

   It does not itself prescribe first left multiplier `y1=1`, and is not silently our same-divisor affine theorem. The abstract and subsequent algorithms give, among other things, TWO generators for finitely generated torsion modules; do not misquote this as cyclicity. Section 3.3 consumes the quadratic certificate to split unimodular summands. The named paper already develops reconstruction/module decompositions, so these are comparison obligations, not untouched novelty. DOI: https://doi.org/10.1007/s10440-013-9864-x .

All local texts: `literature/text/`, with corresponding PDF bytes and local manifest ignored.

## 2. Effective interfaces that must be named

Let k be a computable field with decidable equality and effective field operations. Let R have a computable PBW basis (or another finite effective coordinate model for each searched subspace), effective multiplication, and decidable equality. For degree bounds, require a finite-dimensional filtration F_t with an effectively listed basis, together with effective structure constants for multiplication into F_(s+t). This extra finite-dimensionality is an **effective-instance interface**, not a restriction to be slipped back into the abstract structural theorem.

Separate primitive contracts:

* **Fixed-source membership:** input g_1,...,g_r,f; decide membership and, when true, return coefficients c_i with f=sum g_i c_i. An effective right Groebner algorithm supplies this in appropriate PBW classes; leading-symbol commutativity alone does not supply one.
* **Source selection:** input d,a,B; return H for which 1 belongs to dR+(B+Ha)dR, preferably bounded. This is not fixed-source membership.
* **Ore matching:** input b,c nonzero; return nonzero p,q with bp=cq. In effective right Ore domains with a right syzygy algorithm this is obtained by computing a nonzero relation on [b,-c]; mere Ore existence is not the algorithm.
* **Module computation:** effective presentations, kernel/syzygy computations, annihilator witnesses for torsion elements, and exact ideal-membership conversions in the original ring.

Computable fields need not be countable with a given exhaustive enumeration in every chosen presentation convention. Where enumeration is invoked, require and name an effective enumeration. No such primitive is needed for bounded Gaussian elimination once sources are fixed.

## 3. Fixed-source certificates, degree bounds and bit heights

### Proposition 3.1: bounded membership is finite linear algebra

Let g_i in F_D be fixed. If `f=sum g_i c_i` is known to have a solution with c_i in F_T, expand in known bases. The multiplication maps give a finite k-linear map

`L: (F_T)^r -> F_(D+T)`.

Gaussian elimination decides whether f is in its image and constructs c_i. Correctness is coefficient comparison in an actual basis of R. The number of columns is r dim F_T; the number of rows is dim F_(D+T). No unknown source multiplier is present.

### Proposition 3.2: generic Weyl baseline

Let A_n(k), char k=0, use Bernstein degree. Let d be nonzero of degree m>=1, and suppose a specified linear element ell has the **fixed-source premise**

`1 in d A_n + ell^m d A_n`.

Then there exist U,V with

`1=dU+ell^m dV`,

`deg U,deg V <= T(n,m):=2(2m^2+2m)^(2^(2n-1))`.

Proof. The Weyl algebra has N=2n quadric PBW generators and a degree-compatible solvable order. Its opposite is degree-preservingly isomorphic to a Weyl algebra (send the derivative generators to their negatives). Apply Aschenbrenner–Leykin Corollary 0.3 with generator degree bound 2m and target degree zero, then translate back. If m=0, d is a nonzero scalar and U=d^(-1), V=0. This is a **baseline corollary**, not a new general degree-bound theorem.

Let S=binomial(T+2n,2n), M=binomial(T+2m+2n,2n). Once ell is supplied, Proposition 3.1 uses 2S columns and M rows. This is polynomial in m for fixed n with an enormous exponent, and doubly exponential in n; it is inaccurate to call the displayed expression doubly exponential in m.

### Proposition 3.3: explicit rational height bound

For an integer matrix equation A z=b with all entries of [A|b] bounded in absolute value by L>=1, if it is consistent over Q and has rank r>=1, it has a solution whose numerators and a common denominator have absolute value at most r! L^r.

Proof. Choose r independent columns and r rows giving a nonsingular square matrix C. Set all other unknowns to zero. Consistency implies that solving the chosen r row equations solves every row: the selected columns span the column space of A and the row projection is injective on this space. Cramer's rule gives the ratios det C_j/det C. The determinant expansion bounds each numerator and denominator by r!L^r. Rank zero is the trivial b=0 case. Reduced fractions only improve the bound.

The binary lengths of numerator and denominator are therefore at most `1+ceil(log2(r!)+r log2 L)`, up to a sign convention. For rational A,b, clear each row denominator effectively and apply the same bound to the resulting integer L. This gives a genuine coefficient-height theorem after the input coefficients and source ell are included; there is no uniform height bound independent of their heights.

For integer d and ell in A_n(Q), L can be bounded explicitly without Groebner arithmetic. For Bernstein degrees deg f<=p, deg g<=q, normal ordering gives

`||fg||_1 <= ||f||_1 ||g||_1 (1+q)^p`.

Indeed, on monomials use `partial^beta x^gamma=sum_k binom(beta,k)(gamma)_k x^(gamma-k)partial^(beta-k)`, whose coefficient sum is at most product_i(1+gamma_i)^(beta_i)<= (1+q)^p; sum over input coefficients. Consequently

`||ell^m d||_1 <= ||ell||_1^m 2^(m(m-1)/2) ||d||_1 (1+m)^m`.

A safe bound for the fixed-source coefficient matrix in Proposition 3.2 is

`L=max(1,||d||_1,||ell^m d||_1) (1+T)^(2m)`.

Take `r<=min(2S,M)` in Proposition 3.3. For rational d,ell clear the relevant denominators first. This is deliberately loose; it is an explicit checkable baseline for distinguishing better special-certificate bounds from generic membership.

This fixed-source proposition alone does not select a source. The separate
[affine Weyl baseline](affine-weyl-baseline.md) supplies that step using our
unpublished Stafford38 theorem. A practical runtime guarantee and sharp
height bounds remain open; the linear-system dimensions show why effective
construction need not be useful computation.

## 4. Exact reduction of bounded affine source search to rank-one feasibility

### Proposition 4.1

Let R be a domain. Fix nonzero nonunit d and nonzero a, arbitrary B, and finite-dimensional search spaces Uspace,Hspace,Vspace in R. Choose bases u_l, h_i (i=1,...,p), v_j (j=1,...,q). Then the existence of

`1=dU+(B+Ha)dV`

with U,H,V in those spaces is equivalent to the following finite-dimensional problem over k:

1. Solve the linear coefficient equation

   `sum_l u_l^* (d u_l) + sum_j v_j^* (Bd v_j) + sum_ij w_ij (h_i a d v_j) = 1`.

2. Require that the (p+1)-by-q matrix Z with first row `(v_j^*)` and remaining rows `(w_ij)` has rank at most one, and that its first row is nonzero.

Proof. A certificate gives `w_ij=h_i^* v_j^*`, hence the rank condition. V cannot vanish, since dU=1 in a domain forces d to be a unit: from dU=1, `(Ud-1)U=0` and U!=0, hence Ud=1. Conversely, if the first row is nonzero and rank Z<=1, every later row is a unique scalar multiple h_i^* of that row. Thus w_ij=h_i^*v_j^*, and the linear equation is exactly the required identity. The scalar coefficients commute because k is central. A nonzero pivot of the first row reconstructs H by division.

All 2-by-2 minors express rank<=1. Splitting into q pivot charts and adjoining an inverse to the pivot converts nonvanishing into polynomial equations. Over an effective algebraically closed field with constructive polynomial solving, the bounded problem is decidable and witnesses can be returned. Over Q this reduction does **not** automatically give an algorithm deciding rational solvability; no general rational-point oracle is available from Groebner bases alone. We make no undecidability claim about this particular structured family.

This exact reduction identifies a possible new mechanism to seek: a geometric theorem forcing the affine linear certificate space to meet the marked rank-one locus with controlled parameters. Merely linearizing by making the w_ij independent drops the rank-one constraint and proves a different, weaker statement involving a sum of several H_i a d V_i terms.

## 5. An effective generic-source lemma

### Proposition 5.1: rational generic certificate gives a bounded good specialization

Let k be an effective characteristic-zero field. Let g_i(t) be a polynomial source family in s central parameters, lying in a fixed filtered piece of an effective algebra with parameter-independent PBW basis. Let target f be fixed. Suppose bounded coefficient degree T is fixed, and the associated linear coefficient matrix A(t) has entries of parameter degree at most e. Assume `A(t)z=b` is consistent over k(t).

Let r=rank A(t). If r>0, choose an r-by-r nonzero minor Delta. Cramer's rule on the corresponding rows and columns, setting other variables to zero, gives a solution z(t) whose coordinates have common denominator Delta. Its numerators and Delta have total parameter degree at most r e (target b constant). Every specialization lambda with Delta(lambda)!=0 therefore gives a valid certificate. Gaussian elimination over k(t) computes these objects.

Proof. The selected columns span the generic column space, and their selected-row projection is injective; as in Proposition 3.3, consistency gives the full rational identity. Multiply that identity by Delta to obtain a polynomial identity, valid under every specialization. If Delta(lambda)!=0, divide by its value. The determinant degree bound is immediate. Rank zero gives the trivial target-zero case.

A nonzero polynomial of total degree delta over a characteristic-zero field cannot vanish on all of `{0,...,delta}^s`. Proof by induction on s using the univariate root bound. Consequently an explicit search through this finite grid produces a source with parameters bounded by r e, once Delta is computed. Each candidate is checked by exact evaluation.

This is potentially a useful route to **small source parameters**: establish generic membership in a finite family, compute a generic bounded certificate, and specialize away from one determinant. It works in the original algebra if the polynomial identity was computed there.

**Critical boundary.** Existence of a good specialization does not prove generic consistency. Example: A(t) is the column `(t,1)^T`, b=(0,1)^T. The system has a solution exactly at t=0 and no solution over k(t). Thus 'one source works, therefore a general source works' is false even for linear membership systems.

For the Stafford theorem we still need an independently proved finite source family for which **generic** membership holds, or a source-selection proof returning an effective polynomial exceptional set. Base extension to k(t) must preserve all ring hypotheses used in that proof; simplicity under arbitrary scalar extension is not an automatic fact.

## 6. Explicit torsion compression and marked recovery

### Proposition 6.1: binary compression with prescribed tail

Let R be a domain, M a right R-module, x,y in M, and t nonzero. Suppose a nonzero a satisfies `xa=0` and `yta=0`. Put e=ta. Suppose a same-divisor certificate

`1=eU+HeV`

has been constructed. Define

`z=x+yHt`, `P=aV`, `Q=1-aVHt`.

Then `zP=y` and `zQ=x`. In particular zR=xR+yR, with explicit bidirectional conversion coefficients.

Proof. `zP=xaV+yHtaV=yHeV=y(1-eU)=y-ytaU=y`. Consequently `zQ=z-zPHt=x+yHt-yHt=x`. The reverse inclusion z in xR+yR is its definition. Every multiplication order is essential.

For filtered R, if deg a<=A, deg t<=T, deg H<=H0, deg V<=V0, then

`deg P<=A+V0`, `deg Q<=max(0,A+V0+H0+T)`.

The source coefficient Ht has degree at most H0+T. These bounds make clear that the cost of recovering x can greatly exceed the cost of writing z.

If annihilator witnesses xb=0 and yc=0 are supplied, an effective right Ore algorithm on tb and c returns nonzero q,w with `tbq=cw`. Then a=bq is nonzero and has both required annihilation properties. Thus the compression construction uses three explicit primitives: annihilator witnesses, Ore matching and the same-divisor certificate oracle. It does not require selecting a simple submodule.

Repeated binary compression gives an algorithm for a finitely generated torsion module provided these primitives are effective. Its formulas also give the reconstruction maps. If the old generators satisfy x_i=x C_i and x=zQ, update their reconstruction coefficients to Q C_i, since x_i=z(Q C_i); append P for the new generator. Degree growth is additive along these products, but no useful uniform bound follows unless annihilator/Ore/certificate outputs are quantitatively controlled.

This is a reusable constructive suffix. It does not establish the structural same-divisor certificate, and its historical priority has not been audited.

## 7. Whole-presentation transfer: exact generators, relations and costs

### Proposition 7.1

Let R be any unital ring. Let g be a 1-by-m row defining a right-module map R^m -> I by column multiplication. Let A be m-by-r, B be r-by-m, and h=gA, with g=hB. Suppose columns of K (an m-by-s matrix) generate ker g. Then columns of

`[ B K | I_r - B A ]`

generate ker h.

Proof. hBK=gK=0, and h(I_r-BA)=h-gA=0. Conversely if hz=0, then gAz=0, so Az=Kc for some c. Hence `z=BAz+(I_r-BA)z=BKc+(I_r-BA)z`, proving generation. No commutativity or domain assumption is needed. The maps A and B are actual conversions between presentations, and AB / BA differ from the respective identities by explicit relation-valued maps.

Under a multiplicative filtration, if g has entries of degree<=G, A<=alpha, B<=beta, and K<=kappa, then h<=G+alpha and the displayed new relations have degree

`<=max(beta+kappa,alpha+beta,0)`.

There are at most s+r displayed relation generators. Entry heights and sparsity admit direct product/sum bounds using the multiplication table; neither is controlled by generator count alone.

Thus a constructive paper should certify at least the tuple

`(number of generators, generator degrees, relation degrees/count, conversion-map degrees, coefficient heights, support sizes)`.

The componentwise order gives a natural Pareto comparison. A smaller generator count can lose in every other coordinate. Once A,B are known, this theorem avoids recomputing the entire syzygy module merely to produce a valid new presentation. It does not promise the transferred relation set is minimal or computationally optimal. Existing Quadrat–Robertz presentation algorithms must be compared before any novelty claim.

The certificate g=hB is the exact original-ring equality obligation. If only `s_i g_i` lies in the h-ideal after clearing localized denominators, that is a different conclusion; the above reconstruction does not follow.


## 8. A sharp-order model family with much smaller explicit certificates

This family is a **test of the source-order mechanism**, not a new general theorem and not evidence that generic certificates have these bounds. It supplies an exact oracle for checking proposed algorithms and shows a real cost of marked compression.

### Proposition 8.1

In A_n(k), char k=0, fix one Weyl pair x,partial with [partial,x]=1, and let d=x^m, m>=1. Then the smallest possible partial-order of a source H in an identity

`1=x^m U+H x^m V`

is exactly m. For the optimal source H=partial^m there are explicit witnesses with

`Bernstein deg U<=3m-2`, `Bernstein deg V<=2m-2`.

Over Q the coefficients of both can be chosen with common denominator dividing `(2m-1)!`.

Proof of necessity. Write H in normal form `sum_(j=0)^h a_j partial^j`, where the a_j are in the subalgebra generated by x and the other Weyl pairs and h=ord_partial H. If h<m, every term in the normal-order expansion of H x^m has a left factor x: indeed `partial^j x^m=sum_(k=0)^j binom(j,k)(m)_k x^(m-k)partial^(j-k)` and m-k>=1. The coefficient a_j commutes with x (it involves no partial of this chosen pair). Therefore x^m R+H x^m R is contained in the proper right ideal xR, which cannot contain 1. The ideal xR is proper by normal form: every element has its coefficient of x^0 equal to zero. Thus h>=m.

Construction. Put E=x partial and define polynomials

`F_m(z)=product_(i=0)^(m-1)(z-i)`,

`G_m(z)=product_(j=1)^m(z+j)`.

The Weyl relations give `F_m(E)=x^m partial^m` and `G_m(E)=partial^m x^m`, by induction. Let V_m(z) be the interpolation polynomial of degree at most m-1 with

`V_m(i)=i!/(i+m)!` for i=0,...,m-1.

Then 1-G_m V_m vanishes at the m distinct roots of F_m. Thus

`A_m(z)=(1-G_m(z)V_m(z))/F_m(z)`

is a polynomial of degree at most m-1, and `F_m A_m+G_m V_m=1`. Set

`U=partial^m A_m(E)`, `V=V_m(E)`.

The asserted identity follows by direct substitution. Since Bernstein deg E=2, the stated bounds follow. The source H has order m, attaining the lower bound.

For the denominator claim use the Lagrange formula

`V_m(z)=sum_(i=0)^(m-1) (-1)^(m-1-i) product_(0<=j<m,j!=i)(z-j) / ((i+m)!(m-1-i)!)`.

Each displayed denominator divides Q=(2m-1)!, since its two factorial arguments sum to 2m-1. Thus Q V_m has integer coefficients. Because F_m is monic, division of Q-G_m(QV_m) by F_m gives Q A_m with integer coefficients. The Weyl algebra's integer structure constants then preserve denominator Q when substituting E and multiplying by partial^m.

A further question is whether an analogous low-degree certificate exists for d=f(x) with arbitrary univariate f, and then for multi-variable principal symbols. The proof above uses the special Euler-polynomial factorization and does **not** establish that extension.

The [sharp univariate theorem](sharp-univariate-sources.md) extends this to
all nonzero f,g in k[x] and polynomial offsets B. The optimal source order
is the largest multiplicity of fg at a root of f, with a bounded linear
coefficient system for recovery. Its power-tail specialization gives exact
source order m+s for d=x^m and a=x^s, with linear recovery-degree bounds.

## 9. First hard gap and proposed next proof experiment

The fixed-source quantitative baseline is complete **conditional on the fixed-source existence premise and a supplied source**. For Weyl algebras,
[polarized normalization](effective-weyl-normalization.md) and
[the chart algorithm](effective-weyl-algorithm.md) now give a separate source
construction, with [chart bounds](effective-weyl-bounds.md). The shorter
[Stafford38-based route](affine-weyl-baseline.md) already gives global degree
bounds. The unresolved bridge for the broader structural classes is:

> From the structural support-descent proof, construct a finite computable family of admissible H (or Weyl source ell), prove generic membership over its parameter field with explicit degrees, and clear all localization denominators into a valid original-ring certificate without increasing a measured obstruction.

A meaningful next experiment is to run the structural proof on one explicit PBW/quantum example and track the source family and the exact lifting certificate. The theoretical success criterion is a proved source-selection lemma with a computable bad polynomial or an explicit finite candidate bound. An instance calculation only tests, and cannot prove, that lemma.

Potential higher-value theorem: under a transparent bound on the local obstruction length/support and on Ore matching, improve the generic Weyl coefficient degree bound for the marked pair `(d,ell^m d)`, or prove a sharp lower bound explaining why preserving low order requires extra generators. The preceding results do not supply a sharper universal bound.
