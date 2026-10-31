# A common Stafford identity

## Compact abstract entry point

The [direct-quotient simple-ring proof](direct-quotient-descent-2026-10-31.md)
now gives a broader entry point to this dossier. If R is simple right
Noetherian over an infinite central field, d is regular, and R/dR has finite
integer right Krull dimension, then for every nonzero a and every B,

    1=dU+(B+Ha)dV.

The proof keeps d fixed and uses finite torsion-category strata and ordinary
scalar pencils. Its auxiliary quotient directly supplies the dimension bound,
so no colon comparison or activated-pencil lemma is needed. It proves the singular-tail case
internally. No filtration or symbol-domain assumption is needed for this
abstract statement. The [filtered lattice comparison](core-audit-2026-10-31.md#2-an-elementary-filtered-dimension-comparison)
supplies its finiteness hypothesis even when the actual symbols have zero
divisors or nilpotents and are finite over a central commutative Noetherian
ring of finite dimension. The earlier symbol-localization proof below is
retained in full, with its own carried-chart interfaces.

If R/dR has finite integer dimension for every regular nonunit d, the
[prime affine consumer](prime-affine-generation.md) also yields
`ceil(rho(M)) <= mu_R(M) <= floor(rho(M))+1` for finitely generated modules,
where rho is normalized Goldie rank. The new proof and consumers received
scoped model cross-review; no new Lean or independent human verification is
claimed. The [completion dependency graph](completion-proof-graph-2026-10-31.yaml)
records the additional entry point without replacing the original graph.

## The filtered formulation

Let $k$ be an infinite field and $U$ a nonzero simple unital $k$-algebra.
Suppose $U$ has an exhaustive increasing filtration by $k$-subspaces

$$
0=F_{-1}U\subseteq F_0U\subseteq F_1U\subseteq\cdots,
\qquad 1\in F_0U,\qquad F_iU F_jU\subseteq F_{i+j}U.
$$

Assume that the actual associated graded algebra
$G=\operatorname{gr}_F U$ is a commutative Noetherian domain of finite Krull
dimension. The field acts centrally. Neither $F_0U=k$ nor finite-dimensionality
of the filtration pieces is assumed.

**Theorem 1 (affine Stafford identity).** For every $d,a\in U\setminus\{0\}$
and every $B\in U$, there exist $H,u,v\in U$ such that

$$
\boxed{1=du+(B+Ha)dv.}
$$

A stronger theorem with noncommutative symbols finite over a central
Noetherian algebra is proved in [Section 5](#5-centrally-finite-symbols).
The [weighted-localization theorem](localization-theorem.md) supplies one
common proof for this filtered class and for simple crossed products
$D*\mathbb Z^m$; see [Section 6](#6-one-localization-theorem).

The opposite-handed conclusion is
$1=u'd+v'd(B+aH')$ for some $H',u',v'\in U$.

The proof below is complete as a written argument, with its two technical
parts given in full in the linked sections. The current review, application,
formal replay and correspondence states are recorded separately in
[PLAN.md](../PLAN.md). This is the research proof dossier; a publication
manuscript has not been prepared.
Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is the filtered-class affine identity with a fixed first divisor
and repeated right divisor. Literature comparisons, including the reported
Stafford (1978, 1982) inspections, are recorded in [PLAN.md](../PLAN.md);
the comparison is not exhaustive and priority remains open.

## 1. Proof of the affine identity

For a right ideal $I$ write $J(I)=\operatorname{gr}I\subseteq G$.
The [filtered localization argument](proof-filtered.md) proves the following
facts from precisely the hypotheses above.

1. Nonzero degrees add, so $U$ is a domain. Commutators lower degree.
   Every induced right-ideal filtration has finitely many homogeneous lifts
   with the degree-controlled decompositions of Lemma 2. In particular $U$
   is left and right Noetherian.
2. For every prime $\mathfrak p\subset G$, the set of nonzero elements whose
   principal symbols avoid $\mathfrak p$ is a right Ore set. Write
   $T_{\mathfrak p}$ for its actual fraction ring. This is a simple domain,
   contains $U$ injectively, and satisfies
   $IT_{\mathfrak p}=T_{\mathfrak p}$ exactly when
   $J(I)\not\subseteq\mathfrak p$.
3. If $\mathfrak p$ is minimal over $J(I)$, then
   $T_{\mathfrak p}/IT_{\mathfrak p}$ has finite length. If $d\ne0$ belongs
   to $I$ and $J(I)\subseteq\mathfrak p$, then $d$ is a nonunit of
   $T_{\mathfrak p}$. Consequently these test rings are not division rings.
4. $J(I)=G$ implies $1\in I$: lift the graded unit to $I\cap F_0U$ and use
   the injectivity of the degree-zero symbol map. Also $U$ is right Ore,
   by applying the localization construction at the zero prime. Applying it
   to the opposite ring supplies the left Ore condition.

The [source-selection argument](proof-source-descent.md), Sections 1–4,
proves a simultaneous assertion: given finitely many cyclic finite-length
modules over simple nondivision right-fraction rings of $U$, arbitrary
module offsets and nonzero prescribed right tails, one can choose a source
in $B+Ua$ that generates every test. The proof uses finite density over
Schur division rings and finite exceptional-scalar pencils. It uses no
finite-dimensionality over $k$.
Prescribed-right-tail affine unimodularity already occurs under different
hypotheses in Stafford (1977, Theorem 4.1, pp.254–255), and element-wise
dimension reduction in Proposition 2.1 (pp.247–249).

Set $I_d(F)=dU+FdU$ and let
$\delta(I)=\dim(G/J(I))$, with $\delta(I)=-\infty$ when $J(I)=G$.
Put $N=\dim G$. Sections 5–7 of source descent prove by induction on $h$:
for all nonzero $d,a$, all $B$, and all finite lists of admissible tests,
there is $F\in B+Ua$ satisfying those tests and

$$
\delta(I_d(F))+h\le N.
$$

For clarity, the successor uses two recursive calls. The first produces
$F$; a right Ore equation $FdL=dC$, $L\ne0$, changes the next divisor to
$dL$. The second call produces $G_0\in Ua$, carrying tests at the old
minimal support primes. The common right ideal

$$
J=\{dy+Fds:\ G_0ds\in dU\}
$$

lies in $I_d(F+\lambda G_0)$ for every central $\lambda$. The explicit
colon calculation shows that its support lies in the union of the two
recursive supports. At each minimal component, an ordinary or activated
pencil makes $F+\lambda G_0$ generate the local test, outside finitely many
scalars. A common scalar also preserves the carried tests. Thus the new
support omits every minimal prime over $J(J)$ and has dimension at least
one smaller. All noncommutative identities and the quantifier order are
proved in source descent; this step assumes no equality of localized
ideal intersections or associated graded localizations.

Take $h=N+1$ and no carried tests. A nonzero commutative quotient has
nonnegative dimension, so the displayed bound forces $J(I_d(F))=G$.
Fact 4 gives $1\in dU+FdU$. Writing $F=B+Ha$ proves the identity.
The opposite filtration has the same commutative symbols and satisfies all
hypotheses. Applying the result to $U^{\mathrm{op}}$ and reversing products
proves the opposite-handed statement. $\square$

## 2. The elementary module mechanism

The following deductions need only a right Ore domain $R$ with the property

$$
\tag{S1}\text{for every }e\ne0,\quad 1=eu+Hev
\quad\text{for some }H,u,v\in R.
$$

Equivalently, for every nonzero $d$, a single commutator suffices:
$dR+[H,d]R=R$. Indeed $Hd=dH+[H,d]$, so
$dR+HdR=dR+[H,d]R$ in every ring. Simplicity already gives
$1=\sum_i h_i d v_i$ and therefore
$dR+\sum_i[h_i,d]R=R$. The additional content of (S1) is the choice of
one $H$. The commutator image is generally not a right ideal, so the finite
family cannot be absorbed into one commutator merely by taking its sum.

A right-module element is torsion if it has a nonzero right annihilator.
The Ore condition makes torsion elements a submodule: annihilators have
nonzero common right multiples, and $rs=bt\ne0$ transfers an annihilator
$b$ of $x$ to an annihilator $s$ of $xr$ when $r\ne0$.

**Lemma 2 (compression with a prescribed tail).** For torsion elements $x,y$
and $t\ne0$, some $H\in R$ satisfies

$$
xR+yR=(x+yHt)R.
$$

**Proof.** Choose $b\ne0$ with $xb=0$ and $ytb=0$. Set $e=tb\ne0$ and
use (S1) to write $1=tbu+Htbv$. For $z=x+yHt$, direct calculation gives

$$
zbv=y,\qquad z(1-bvHt)=x.
$$

Both recovery formulas hold in the original module. $\square$

**Corollary 3.** Every finitely generated torsion right $R$-module is cyclic.
Every finitely generated right ideal containing a specified nonzero element
$a$ is generated by $a$ and one further element. If $R$ is right Noetherian,
every right ideal is therefore two-generated.

**Proof.** Iterate Lemma 2 on a finite generating list. For the ideal
assertion, $R/aR$ is torsion: for each $r\ne0$, the right Ore equation
$rs=ab\ne0$ kills $r+aR$. Thus $I/aR$ is torsion and is cyclic if it is
finitely generated. If $R$ is not assumed Noetherian, apply the finite-list
argument to every finitely generated ideal; the unrestricted ideal assertion
requires right Noetherianity. Under Theorem 1 that hypothesis was proved in
Fact 1. Lift a generator of $I/aR$ to obtain $I=aR+bR$. $\square$

Finite-length cyclicity over simple non-Artinian rings is prior
(Eisenbud–Robson 1970, Lemma 3.1, as cited by Robson 1976, p.151;
Robson 1976, Theorem 4.4, pp.166–167). The dimension-dependent bound
with a prescribed essential first generator is Stafford (1976,
Corollary 1.5, p.170), reproved by Robson (1976, Theorem 4.3, p.166).
S1 when $R/dR$ has finite length, hence in Krull dimension one, is
already deducible from Stafford (1977, Theorem 2.2, p.249).

**Corollary 4.** For right Ore domains, (S1) is equivalent to the affine
identity in Theorem 1 and to prescribed-tail compression
$xR+yR=(x+yHt)R$ for all torsion elements $x,y$ and every $t\ne0$.

**Proof.** The affine identity with $a=1,B=0$ gives (S1). Conversely, in
$R/dR$ put $x=Bd+dR$, $y=1+dR$ and $t=ad\ne0$. Lemma 2 gives a generator
$x+yHad=(B+Ha)d+dR$, since $y$ already generates the quotient. Hence
$1=d u+(B+Ha)dv$ for some $u,v$.

For the remaining converse, suppose prescribed-tail compression holds.
The cyclic module $R/dR$ is torsion by the right Ore property. Take
$x=0$, $y=1+dR$ and $t=d$. Compression gives
$R/dR=(Hd+dR)R$, hence $1=du+Hdv$. Thus the equivalence requires neither
left Ore nor Noetherianity. Restricting compression to finitely generated
torsion modules already suffices for this converse. $\square$

Corollary 4 concerns the identity alone; it does not preserve external
admissible tests. The test-carrying intrinsic result uses the actual
[fixed-anchor induction](fixed-anchor-gluing.md#3-induction-with-the-anchor-fixed).

Universal (S1) forces simplicity: any nonzero two-sided ideal containing
$d\ne0$ also contains $du+Hdv=1$. A broader nonsimple theory must therefore
modify the conclusion. Regular-element and projective versions retain their
own hypotheses in the application note.

**Corollary 5.** $R$ has right stable range at most two: if
$aR+bR+cR=R$, then for some $f,g$,
$(a+cf)R+(b+cg)R=R$.

**Proof.** If $a\ne0$, apply Lemma 2 to $b+aR,c+aR$ in the torsion
module $R/aR$, with tail $1$. This gives
$aR+bR+cR=aR+(b+cg)R$, so take $f=0$. If $a=0$, take $f=1,g=0$.
The resulting pair is $(c,b)$ and already generates $R$. $\square$

Theorem 1 gives (S1) for $U$ and its opposite. All these conclusions therefore
hold on both sides. The [rank and cancellation proofs](rank-consequences.md) give the remaining
splitting, stable-freeness and cancellation conclusions, with their one-sided
Ore and opposite-identity hypotheses stated explicitly.

## 3. Structural applications and transport

The [application proofs](applications.md) verify the structural inputs for
Weyl algebras, the old connected Symplectic class, smooth integral affine
rings of differential operators, and a Laurent–Euler family excluded from both
older structural classes. The stronger Stafford38 conclusion prescribing a
power of a symplectic linear coordinate as source is an additional theorem;
Theorem 1 supplies its qualitative endpoint only.

The same note proves a projective extension. If $R$ is a right Ore domain
with (S1), $P$ is a nonzero finite projective right $R$-module, and
$d,a\in\operatorname{End}_R(P)$ are injective, then for arbitrary $B$,

$$
\operatorname{id}_P=dU+(B+Ha)dV.
$$

This transports the identity to regular matrix inputs and to domain Morita
endpoints. It retains the module $P$ and its injective maps explicitly.
For the transport used here, the [integral projective construction](projective-anchored-width.md#2-integral-projective-reconstruction)
also requires left Ore to clear left denominators. Thus the supplied
construction supports the bilateral Ore version; the right-Ore-only
strengthening above is not derived here.

## 4. Bounds and the remaining extension problem

The [effective note](effective-construction.md) separates exact finite
reconstruction formulas from the missing algorithmic inputs. Scalar-exception
bounds in source descent do not yet bound the witnesses in the original input
size. Existing Weyl membership bounds already give a quantitative baseline
once an admissible source is fixed.

For ordinary Weyl algebras, [polarized normalization](effective-weyl-normalization.md)
now gives finite coordinate models detecting all top-dimensional subquotients.
[The constructive descent](effective-weyl-algorithm.md) uses these models,
bounded source grids and finite rank tests to return original-ring witnesses.
[Quantitative chart bounds](effective-weyl-bounds.md) identify localized rank
with Bernstein multiplicity and bound the normalizing coordinate search.
The shorter [affine baseline](affine-weyl-baseline.md) instead composes the
independent Stafford38 prescribed-source result with two bounded Ore matches.
It already yields explicit global degree bounds from published membership
bounds. Better estimates, computational performance and effective producers
for the broader ring classes remain separate questions.

The full twisted-symbol and intrinsic simple-Noetherian-domain statements are
not consequences of Theorem 1. Noncommutative quantum tori have no nonnegative filtration
with commutative domain symbols: their unit generators must all have degree
zero, forcing the whole noncommutative algebra into degree zero. Extending
the theorem requires another localization producer. The coordinate producer
in Section 6 supplies it for simple crossed products. The exact
research frontier and proof obligations are in [PLAN.md](../PLAN.md).

## 5. Centrally finite symbols

**Theorem 6.** In Theorem 1, replace the assumption that G is commutative by:
G is a domain finite as a module over a graded central commutative Noetherian
subring of finite Krull dimension. The same affine identity and its opposite
hold.

**Proof.** The [central-finite producer](central-finite-symbols.md) proves all
the required localization and support properties. Pass to the full graded
center Z(G), which remains Noetherian of finite dimension and over which G
is finite. Only denominators with central principal symbols are used; these
commute to lower order even though arbitrary symbols do not commute.

For a right ideal I, replace V(gr I) by the actual central module support
X(I)=Supp_Z(G/gr I). Detection is I T_p=T_p iff p is outside X(I).
At a minimal prime of X(I), saturated right ideals embed strictly into the
submodule lattice of the finite-length Z_p-module (G/gr I)_p. This constructs
the finite-length tests. Noetherianity gives the full right Ore condition
by the independent-sum argument in the producer; it is not inferred by
localizing at the zero prime of Z.

The colon calculation is unchanged and gives
X(J) subset X(I_d(F)) union X(I_(dL)(G_0)). The same two-call induction,
carried tests and activated pencils avoid the minimal primes of X(J).
The dimension falls, so dim Z+1 rounds give empty central support. Then
gr I=G and degree-zero lifting gives 1 in I. The producer supplies every
bridge, including full-center cancellation and support strictness.
The opposite construction proves the left identity. $\square$

For G commutative choose the central subring G itself, recovering Theorem 1.
For noncommutative G the stronger theorem is a written result; it is not
asserted to be present in the current Lean library. The intrinsic
finite-principal-quotient and $\operatorname{Kdim} R\le\omega$ results are
[written and model-audited, human review open](fixed-anchor-gluing.md).
The unrestricted ordinal and arbitrary twisted-symbol statements remain open.
Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is the affine identity for centrally finite domain symbols via
central-support gluing; the nonexhaustive literature comparison and open
priority gate are recorded in [PLAN.md](../PLAN.md).

## 6. One localization theorem

**Theorem 7 (weighted localizations).** Let $R$ be a simple right Ore domain
over an infinite central field. Give actual right Ore fraction rings
$T_\eta=RS_\eta^{-1}$ with integer weights $0\le w_\eta\le N$.
For every nonzero right ideal $I$, call a chart active when
$IT_\eta\ne T_\eta$. Assume:

1. No chart is active exactly when $I=R$.
2. Among active charts, those of maximum weight form a finite set and
   $T_\eta/IT_\eta$ has finite length at each of them.

Then, for $d,a\ne0$ and arbitrary $B$, there are $H,u,v\in R$ with
$1=du+(B+Ha)dv$.

The [complete proof](localization-theorem.md) uses the same finite-length
source lemma and colon identity as Theorem 1. It synchronizes the two
recursive calls at a common weight and removes all active charts at that
weight. Only the two stated localization properties enter the induction.
There is no cyclicity or generation assumption in them.
Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is constrained-source, synchronized one-slot gluing for the stated
weighted charts; the nonexhaustive literature comparison and open priority
gate are recorded in [PLAN.md](../PLAN.md).

For centrally finite symbols, take charts at primes $\mathfrak p$ of the
full graded center and weights $\dim Z/\mathfrak p$. Maximum-weight active
primes are minimal in the central support, where the filtered producer
already proves finite length. This recovers Theorems 1 and 6.

For coordinate rings, use all subsets of a fixed finite coordinate list,
weight a subset by its size, and invert every nonzero element of its
coordinate subring. At a maximum surviving chart, all one-coordinate
enlargements vanish. One-variable Ore division and ordered PBW spanning
then give finite dimension over the coefficient division ring. The
[coordinate producer](coordinate-producer.md) proves this step, including
Weyl algebras over arbitrary characteristic-zero division rings.

**Theorem 8 (simple crossed products).** Let $D$ be a division ring and
$R=D*\mathbb Z^m$ a simple crossed product containing an infinite central
field. Then the affine identity holds for all nonzero $d,a$ and all $B$.
The full opposite identity holds as well. Every finitely generated torsion
right or left module is cyclic.

The [crossed-product proof](crossed-products.md) constructs the actual
coordinate fraction rings and their nested localizations, then applies
Theorem 7. It uses no GK-dimension identification or parameter-genericity
assumption. Simple algebraic quantum tori are instances.

Jaikin-Zapirain already proves controlled two-generation throughout this
crossed-product class. The fixed-first-divisor identity and torsion cyclicity
require comparison with that stronger prior literature before any novelty
claim; see the [source ledger](../literature/SOURCES.md). These written
extensions are outside the present Lean theorem's scope.
Relative to Robson (1976) and Stafford (1976, 1977), the proposed additional
content is the crossed-product fixed-first-divisor identity and all-torsion
cyclicity; the nonexhaustive literature comparison and open priority gate
are recorded in [PLAN.md](../PLAN.md).

The [categorical version](categorical-localization.md) replaces fraction-ring
charts by exact Gabriel quotients. The application to finite integer
right Krull dimension is written in [the intrinsic theorem](intrinsic-finite-krull.md);
[fixed-anchor gluing](fixed-anchor-gluing.md) extends it to finite principal
quotients and to $\operatorname{Kdim} R\le\omega$. These results are written
and model-audited, human review open. Their separate formal-verification and
unresolved priority gates remain recorded in PLAN.

