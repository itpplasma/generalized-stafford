# Independent model audits: synchronized affine sources and joint eigenvalues

Research integration, 23 November 2026. Both scoped reviews returned PASS.
These are model proof audits, not human review or formal verification.

## Frozen candidate and dependencies

The [canonical note](lane-20261123-joint-eigenvalue-recovery.md) and
[exact checker](../research/check_joint_eigenvalue_recovery.py) were frozen
at local review commit `654dbf4628d08c0d905b0303869a7263e403c423`.
The published bytes are identified by SHA256:

- Proof: `bc260373f011c45a31c9d13a2cc550f773203fa46b87491a5c68075fc54bc591`.
- Checker: `a7012314f96ea8c1100ff9a97a98d94ed96a3ee5724362055b05dfc83d8e8de5`.

Integration base: `45aa5fdb58a5e149e7bd18e06c53a67d41fe6ba7` in
`itpplasma/generalized-stafford`. Exact dependency blobs at that base:

- RC8 compatible presentations and relative absorption:
  `a9cb82461c5bbb38c17aeec51bf4d69e937cf08c`.
- DI-86 whole fixed-retention fibre obstruction:
  `90528885e2b592ff2592332d597a09822c03b6a7`.
- Previous affine recovery lemma:
  `f61c580671f8ce8fa3f67cc62a57275c5a9037f8`.

## Integration finding

The new coordinate-image interpolation constructs the retained cyclic
source and the common regular annihilator together. In every prescribed
affine class x+Mt, with t nonzero and M Noetherian Goldie-torsion of Krull
dimension at most one over a simple right Goldie ring, it produces
u_j b=0, a finite-length F=M/(yb)R, and F^r=ubar R. Thus the simultaneous
residual Q vanishes; its multiplicities are no longer an unconstructed
input. The proof preserves right multiplication order and allows singular t.

Joint eigenvalue independence then counts failed parameter tuples directly,
with no finite-Schur-ring or finite-projective-test hypothesis. Over a
central field F_q, at most h(F) of the q^r tuples fail. The remaining
unsupported step is a construction with h(F)<q^r. The residual F depends
on r, and no such growth estimate follows from finiteness alone in the
present argument. No universal G1, G2, or G3 endpoint is promoted.

The full checker passed 70,656 exact affine maps at the frozen checker
blob. The final integration also reran its focused examples, including the
corrected comparison in which all old projective witnesses describe the
same nonempty bad fibre. The finite checks support the algebraic lemma;
the synchronized source construction rests on its written proof and the
cited RC8 input.

The two reports below are preserved together with only Markdown whitespace
normalized. Historical originality is not established. The new application
of finite-length absorption and the joint-eigenvalue count are distinguished
from their elementary or previously established ingredients.

---

## Review 1

# Final proof audit: joint eigenvalues and zero residual defect

AUDIT KIND: proof

VERDICT: PASS

REVIEWED SCOPE: the linear relation lemma, finite-length affine selection,
exact retained-source application, zero-residual-defect proposition, and
its head-count corollary in
`docs/lane-20261123-joint-eigenvalue-recovery.md` at local commit
`654dbf4628d08c0d905b0303869a7263e403c423` of `principle2-work/rank`.
The proof SHA256 is
`bc260373f011c45a31c9d13a2cc550f773203fa46b87491a5c68075fc54bc591`.
The working tree was clean at inspection. This is a model audit, not human
review or formal verification.

FIRST BAD BRIDGE: none in the reviewed claims.

## Previously reviewed argument

The linear relation lemma and its finite-length module application retain
the proof audited at commit `a82efd4711be736600eed8ef3d3c25621bc21325`.
The shortened exposition does not alter any inference. A coordinate set
J detects ker A; fixing its parameter values turns the remaining relation
into the graph of a left-D-linear map on a subspace X of W. Distinct joint
central eigenvalue tuples give linearly independent vectors by the
minimal-support-dependence argument. The coordinate maps need neither
commute nor preserve X. The bound is therefore valid for arbitrary Schur
division rings and arbitrary finite alphabets in a central field.

For finite-length F, evaluation at v has kernel Hom_R(Q,S), with Hom
spaces on the left over End_R(S). Failure of generation is equivalent to
one noninjective simple-target evaluation map. The finite union over simple
types gives the selection criterion. Right multiplication order gives
u_j lambda_j b=u_j b lambda_j=0, hence zb=yb; generation modulo (yb)R
then gives actual generation. No hidden dimension bound for S, finiteness
of its division ring, or finite length of M is used.

## New construction reconstructed independently

The first application of RC8, Lemma 1 has X=M^r, correction module M^r,
initial vector zero, level one, and prescribed nonzero tail t. Finite direct sums preserve
Noetherianity, Goldie torsion and the stated Krull-dimension bound. Its
quotient condition is the zero module, so it supplies u with finite-length
U=M^r/uR, with every coordinate u_j in Mt. The regular right Ore property
gives a common regular b killing all finitely many coordinates u_j. The
product tb is nonzero because t is nonzero and b is regular; no regularity
of t is needed. The construction never treats the additive set Mt as an
R-submodule.

Each coordinate insertion E_j:M->U is right-R-linear. The product map
E:M->U^r is therefore right-R-linear, and its image L has finite length
and is Goldie-torsion. It need not equal U^r, and no such equality is
assumed. The level-zero affine case of RC8, Lemma 1 applies inside L with
initial vector E(x)b, correction module L, and nonzero tail tb. It gives
L=(E(x)b+l tb)R for some l in L. Lift l=E(h) and put y_0=x+ht. Then

    E(M)=E(y_0 b)R,       M=(y_0 b)R+ker E.

Projection onto each coordinate yields
E_j(M)=E_j(y_0 b)R. Summing these identities is legitimate because the
coordinate images E_j(M) generate all of U. This is exactly the missing
simultaneity in separate choices of residual generators.

Put N=ker E. It is a submodule of the Noetherian module M and has Krull
dimension at most one. The second use of RC8, Lemma 1 has X=M,
initial vector c_0=y_0b, correction module N, level one and tail tb.
Its quotient hypothesis is again the zero module, because M=c_0R+N.
It gives n in N with M/(c_0+ntb)R of dimension below one. This quotient
is Noetherian, so it has finite composition length. With y=y_0+nt,

    E(yb)=E(y_0b)+E(n)tb=E(y_0b).

Thus all coordinate residual generators are retained simultaneously.
The resulting equality in U lifts to

    M^r=uR+((yb)R)^r.

Quotienting by ((yb)R)^r proves F^r=ubar R and Q=0. Moreover y is in
x+Mt. No cyclicity of M, generator of F, finite field, or bound on the
eventual head was assumed.

## Corollary and edge cases

With Q=0, all e_S are zero, so at most d_S parameter tuples are bad for
one simple quotient type S. Summing gives at most
h(F)=sum_S d_S bad tuples. Writing u_j=m_jt, centrality gives
u_j lambda_j=(m_j lambda_j)t, so all candidates remain in x+Mt.
This proves both the sufficient strict inequality h(F)<q^r for a
generator in the prescribed affine class and the necessary contraposition
if that class contains no generator. Noncyclic M is the special case
x=0,t=1.
The bound counts parameter tuples; repeated candidates do not invalidate
it. In fact, when F is nonzero, Q=0 already prevents a nontrivial central
linear relation among the residual source coordinates.

The zero module is treated explicitly with b=1. If U=0, the image L=0
and N=M; the finite-length affine absorption and the second dimension-drop
call remain valid.
If F=0, all candidates generate M because (yb)R=M, and h(F)=0. Regular b
is nonzero in the nonzero ring. The construction preserves right order:
only E(ntb)=E(n)tb and yb=y_0b+ntb are used.

The independent signed F_3 and non-field-alphabet Q controls recorded in
the preceding audit still check the unchanged linear proof. The final
semisimple strict-improvement example and updated checker are assigned to
the other reviewer; the earlier shifted example was not silently used as
validation of the revised numerical claim.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the input construction is unconditional
in its stated simple right Goldie, Noetherian torsion, dimension-at-most-one
scope, with arbitrary prescribed x and nonzero, possibly singular t.
The head inequality remains sufficient for an actual generator in x+Mt
with the exact retained source.

UNNECESSARY DEPENDENCIES: finite Schur division rings or projective test
sets; finiteness of the central field in the input construction; the old
overlapping head multiplicities from U. No formal proof assistant is used.

NON-CLAIMS: the construction supplies no upper bound h(F)<q^r. The
residual F varies with r. Noetherianity or finite length alone does not
justify holding its head size fixed. The existing DI-86 fixed-fibre
obstruction is correctly cited, and the note does not claim that counting
repairs an arbitrary fixed fibre. No unrestricted G1/G2/G3 endpoint or
historical originality has been established.

REOPENING CONDITION: a source/annihilator construction controlling the
head size of its finite residual, or a distinct mechanism avoiding that
growth requirement.

---

## Review 2

# Scoped audit: joint-eigenvalue affine recovery

**Decision: PASS within the assigned scope.** No blocking finding remains
in the corrected examples, focused checker, dependency attribution,
repository comparison, reader pass, or statements of limitations.

Reviewed freeze: `654dbf4628d08c0d905b0303869a7263e403c423` in
`principle2-work/rank`, with a clean working tree. Reviewed files:

- `docs/lane-20261123-joint-eigenvalue-recovery.md`
- `research/check_joint_eigenvalue_recovery.py`

Canonical proof SHA-256:
`bc260373f011c45a31c9d13a2cc550f773203fa46b87491a5c68075fc54bc591`.
The change from the preceding reviewed freeze is the prescribed affine
class `x+Mt`, including singular nonzero `t`, and its corresponding proof
and consequence. The abstract counting lemma, examples, and checker are
unchanged.

The separate mathematical reviewer covers the complete abstract proof and
module construction. This report does not substitute for that review.

## 1. Corrected strict-improvement examples

The displayed `M_5(F_4)` example is correct. Right multiplication of a
three-row matrix by `M_5(F_4)` generates all three copies of the row module
exactly when the matrix has row rank three. The two sources have rank two,
while `y=(0,0,e5)` has rank one. Thus each is individually nongenerating.

Multiplication by `b=E55` kills both sources and fixes `y`. Its retained
cyclic submodule is exactly the third copy of the simple row module. The
residual module is `F=S^2`, its head length is two, and the four stacked
residual source rows are `e1,e2,e3,e4`. Their rank four proves `Q=0`.

The candidate at `(0,0)` has rank one. Each of `(0,1)`, `(1,0)` and `(1,1)`
has rank three: its first two rows have disjoint nonempty supports within
the first four coordinates, and the third row is `e5`. The actual bad
fraction is therefore `1/4`, while the new bound is `2/4=1/2`.

For a nonzero map `g:F->S` represented by `(alpha,beta)`, the source
evaluations are

\[
 (\alpha,\beta,0,0,0),\qquad(0,0,\alpha,\beta,0).
\]

They are independent over the Schur field, hence also independent over
`F_2`. The offset vanishes in `F`. Every projective witness therefore has
the same nonempty bad fibre `{(0,0)}` and exact field rank two. There are
five projective classes over `F_4`, so even the older refinement that
discards empty fibres gives sum `5/4`. This is a strict improvement over
that sufficient union-bound criterion, not just over an unnecessarily
coarsened version of it.

The same argument works verbatim over `F_2(t)`: there are infinitely many
projective witnesses, all with this same nonempty singleton bad fibre.
The binary matrix ranks persist over every characteristic-two field
extension. The new count remains finite. The example is correctly
identified as a control for the bare selection theorem; `E55` is not
regular, so it does not instantiate the torsion construction over a
simple Goldie ring.

The initial freeze used an offset with three empty projective fibres;
the current offset fixes that comparison issue. No such issue remains
at the reviewed hash.

## 2. Focused checker

The full checker passed all `70,656` enumerated affine maps:

| Coefficients | `r,d,e` | Affine maps | Maximum bad | Bound |
| --- | --- | ---: | ---: | ---: |
| `F_4`, scalars `F_2` | `2,2,0` | 65,536 | 2 | 2 |
| `F_2` | `3,2,1` | 1,024 | 3 | 4 |
| `F_2` | `4,2,2` | 4,096 | 3 | 8 |

It also passed the sharpness example, the corrected matrix-module and
projective-fibre checks, and the independent signed `F_3` control. The
checker blob is `1b3aae9d8511e0dacaccfeff9308dec4441c0396`, unchanged
between the full run at `26d48ab` and the final freeze. Its
`--examples-only` run at the preceding freeze `a04f5b9` also passed.
No rerun is needed for the byte-identical checker.

The `F_4` arithmetic and row reduction are exact. The nonzero-kernel
examples exercise relation kernels supported across different source
blocks, rather than only whole zero blocks. These finite controls support
the stated examples; they do not test all division rings or prove the
remaining universal claim. The note says this correctly.

## 3. Dependency and comparison pass

The new construction cites the correct existing inputs: RC8 Lemma 1 for
relative dimension drop and its explicitly stated level-zero affine
absorption consequence. That affine consequence, rather than only RC8
equation (2)'s zero-offset special case, is exactly the input needed for
the marked strengthening. Inside `L=E(M)` the initial vector is `E(x)b`,
the correction module is `L`, and the nonzero tail is `tb`. It gives
`L=(E(x)b+l tb)R`; lifting `l=E(h)` yields `y0=x+ht`.

The cited hypotheses match the present setting: `L` is a finite-length
Goldie-torsion module, and the final correction kernel is a Noetherian
submodule of dimension at most one. The first use of relative drop has
tail `t`, so `u` lies in `(Mt)^r`. Regularity of `b` ensures `tb!=0`
even if `t` is singular. The final correction has tail `tb`; since
`E(ntb)=E(n)tb=0`, it preserves the coordinate values and keeps
`y=y0+nt` in `x+Mt`. These are the appropriate dependencies and orders
for the stated marked quantifiers.

The old RC8 Theorem 2 already gives Cartesian coverage for an independently
prescribed finite-colength submodule. The additional synchronization is
that the current submodule is `C=(yb)R` for the very same regular `b`
annihilating the selected tuple `u`. Packaging all coordinate maps into
one finite-length image enforces that synchronization and gives `Q=0`.
The checked predecessors do not already state this conclusion.

The counting lemma also goes beyond the checked one-pencil eigenvalue
budget and projective first-moment notes: it chooses coordinate blocks
detecting the relation kernel, then counts entire exceptional parameter
tuples by joint eigenvectors. Independence of distinct central
eigenvectors is an existing elementary ingredient. The detailed source
comparison is in `scoped-source-comparison.md` in this directory.

**Historical novelty is not established.** No exact prior-art match was
identified in the checked primary sources; that absence is not evidence
of priority. The candidate makes no historical originality claim.

## 4. Reader and boundary pass

The final note correctly updates the frontier: `Q=0` is now constructed
inside every prescribed affine class `x+Mt`, `t!=0`, under the
dimension-one torsion hypotheses. It is no longer an unproved input.
Centrality of the counting scalars keeps every candidate in that class.
The remaining condition is a bound on the head of the resulting finite
quotient:

\[
 h(M/(yb)R)<q^r.
\]

The contrapositive `h(F)>=q^r` when the prescribed affine class contains
no generator is correct for every datum supplied by the construction.
The noncyclic-module consequence follows on taking `x=0`, `t=1`.
The note explicitly says that `F`, `y` and `b` vary with `r`, so finiteness
at each stage does not justify taking `r` large. It does not infer a
bound from Noetherianity alone.

The citation to DI-86 Theorem 1 is accurately described: it concerns a
cyclic critical torsion module with an entire unsuccessful fixed-retention
fibre. It blocks a repair claim for arbitrary fixed data, and is not a
counterexample to universal cyclicity. The new construction and numerical
condition do not contradict it.

The note claims neither universal torsion cyclicity nor the full Stafford
endpoint, and it distinguishes the written construction from the finite
checks. This is the correct scope for persistence.
