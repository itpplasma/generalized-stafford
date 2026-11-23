# Proof audit: affine recovery from residual head ranks

23 November 2026. **Integrated verdict: PASS for the written conditional result.**

Two independent model audits cover the [canonical note](lane-20261123-affine-recovery-heads.md):
Sections 1–2 and the [finite checker](../research/check_affine_recovery_heads.py) in the first scope;
Sections 3–4, applicability, provenance, and reader presentation in the second.
Their hypotheses and conclusions compose as stated. Neither audit supplies
the missing bound on the residual head multiplicities and test count.
No universal G1, G2, or G3 claim is promoted, and no human or formal verification
is claimed.

The exact reviewed local commit is `1e8ea086098e72a9bf2d4d52996a075a6340d479`.
The canonical note SHA256 is
`67820b8fff71e8ff47e1332003ca6148eed4327e8175b3d17c9e3113799d4edf`;
the checker SHA256 is
`fe5db00ace0bf60bf4ab0bf15e6fc61c7e9b5f536be0b58365d966f4d90d88a6`.
These bytes are unchanged in the integration. The original source snapshot is
`itpplasma/generalized-stafford@21f8dd75fa343f620c2460ed80e27d32d75c03c7`.
The repository's frontier-state check passes with 460 ledger rows. Integration
adds only the note, this audit, and the checker; the protected status files are
not edited.

## Audit A: recovery theorem and finite controls

# Independent audit: affine recovery and finite linear controls

AUDIT KIND: proof

VERDICT: PASS

## Frozen input

- Repository: `/workspace/scratch/cda97666c429/principle-review`.
- Immutable revision: `1e8ea086098e72a9bf2d4d52996a075a6340d479`.
- Candidate: `docs/lane-20261123-affine-recovery-heads.md`.
- Candidate SHA256: `67820b8fff71e8ff47e1332003ca6148eed4327e8175b3d17c9e3113799d4edf`.
- Oracle: `research/check_affine_recovery_heads.py`.
- Oracle SHA256: `fe5db00ace0bf60bf4ab0bf15e6fc61c7e9b5f536be0b58365d966f4d90d88a6`.
- Reviewer: independent linear-algebra and finite-oracle lane, 23 November 2026.

REVIEWED SCOPE:

Sections 1–2, including all hypotheses and quantifiers of Theorem 1,
equations (1)–(5), the sharper attainable-fiber bound, and the entire focused
finite oracle. Sections 3–4 are outside this review. In particular this
verdict does not independently certify the RC8-based construction.

FIRST BAD BRIDGE: none in the reviewed scope.

## EVIDENCE

### 1. Sidedness, the embedding, and the exact rank identity

All modules are right R-modules. For a simple target S, its division ring
D = End_R(S) acts on S and on Hom spaces on the **left**. Composition is
postcomposition: (a g)(m) = a(g(m)). The field k acts centrally in D,
because every R-linear endomorphism of S commutes with right multiplication
by each central scalar in k.

Fix 0 != g in W = Hom_R(V,S), viewed in Hom_R(M,S). The coordinate map

    i_g : D^r -> Hom_R(M^r,S),
    i_g(a_1,...,a_r)(m_1,...,m_r) = sum_j a_j(g(m_j))

is left-D linear and injective. If a_j g = 0 and a_j != 0, the inverse of
a_j would force g = 0. Hence its image, denoted (Dg)^r in the candidate,
has dimension exactly r over D.

Evaluation at u is left-D linear. A homomorphism f kills u exactly when
it kills uR, so its kernel is precisely
K = Hom_R(M^r/uR,S), embedded through the quotient map. On im(i_g),
evaluation has image span_D{g(u_1),...,g(u_r)}. Rank-nullity on this
r-dimensional subspace therefore gives

    rho_g = r - dim_D(K intersect (Dg)^r).

Since dim_D K = e_S, rho_g >= r-e_S. Since g kills C and M=L+C, the
vanishing of all g(u_j) would make g zero. Thus rho_g >= 1. This proves
all of (1), with the claimed ordering of scalar actions.

No finite-dimensionality of S or Hom_R(M^r,S) is used. D can be infinite
and noncommutative. Finite length of U ensures the relevant e_S are finite;
rank-nullity itself is applied only to the explicitly embedded D^r.

### 2. Retention, quotient detection, and affine counting

For lambda in k^r, centrality gives

    (sum_j u_j lambda_j)b = sum_j (u_j b)lambda_j = 0.

Thus z b = y b for the **same common b**, and C=(yb)R is contained in
zR. Consequently M/zR is a quotient of V. If M/zR is nonzero it has a
simple quotient, since V has finite length. Composing with M -> M/zR
gives a nonzero g in some W_S with g(z)=0. Conversely such a map rules
out zR=M. This proves the exact generator test used in Section 2.

The parameter map B_g(lambda)=sum_j g(u_j)lambda_j is k-linear. Its image
is finite-dimensional even when S is not. If sigma_g is its k-dimension,
a k-basis of that image spans its D-span; the latter is exactly the
D-span of the g(u_j). Therefore

    1 <= rho_g <= sigma_g <= r.

The bad fiber is B_g^{-1}(-g(y)). It is empty if the target is not attained;
otherwise it has q^(r-sigma_g) elements. Its fraction among all q^r
parameters is exactly q^(-sigma_g), bounded by q^(-rho_g). This checks
both the minus sign and the direction of the field/division-rank comparison.

For delta in D^*, B_(delta g)=delta B_g. The action of delta is an invertible
k-linear map, so the bad set and sigma_g are unchanged. Also
span_D{delta g(u_j)}=span_D{g(u_j)}, by absorbing delta into the left
coefficients, so rho_g is unchanged even for noncommutative D. Thus
projective classes are legitimate tests.

There are finitely many simple quotient types because V has finite length.
For each listed type d_S is positive and finite. If D is infinite and
d_S >= 2, the left lines through (1,a,0,...) for a in D are all different;
hence the stated finiteness criterion for projective tests is exact.
For d_S=1 there is one line even when D is infinite. When D is finite,
the free action of D^* on nonzero vectors gives
(|D|^d-1)/(|D|-1). No finiteness of S is required.

The finite union bound proves (2)–(3) with a strict inequality. It requires
neither independent coordinates nor disjoint bad fibers. Formula (1) gives
(4), and its sum is at most P q^(E-r), proving (5). The sharper bound
correctly omits unattained affine targets and uses sigma_g.

### 3. Indices and zero cases

The theorem uses 1 <= j <= r with r >= 1. Repeated and zero u_j are allowed.
If V=0, M=C is contained in yR, so lambda=0 works, including M=0. The
quantities P, E and log_q P are invoked only when V is nonzero. If u=0,
M=L+C forces V=0, so no nonzero test is incorrectly assigned positive
rank. Zero U or individual e_S=0 create no problem. The theorem itself
does not require regular b, a simple R, or Noetherianity.

### 4. Exact finite oracle and independent model reconstruction

The frozen Python checker completed successfully with **55 parameter
checks**. It uses exact integers and fractions. Its modular Gaussian
elimination is called only with prime moduli 2 and 3. The finite controls
are algebraic checks of the bare lemma, not instances of the simple-Goldie
application.

The principal models have

    R = (product_{0 <= s < r} M_r(F_q)) x F_q,
    M = (direct sum of the r simple row modules) plus F_q.

The code uses zero-based indices. In block s, u_j=e_j for j != s and
u_s=0; all u_j have last component zero. The block of b is E_ss and its
last component is 1. The vector y has basis vector of index 1 in block 0,
zero in the other matrix blocks, and last component 1. Therefore yb is
the nonzero last component, while u_j b=0. L contains all matrix simple
summands and C is the last summand, verifying M=L+C.

For a matrix type s, the rows u_j in that block have rank r-1. Hence the
multiplicity of that type in U is e_S=1, and rho_g=sigma_g=r-1. The last
scalar type has multiplicity r in U but is absent from V. The oracle thus
tests the restriction to overlapping head types rather than silently using
the largest multiplicity in all of U.

Independently, the bad set for block 0 is the affine line through -e_1
parallel to e_0; for s >= 1 it is the s-th coordinate axis. Each has q
points. Their union has 1+r(q-1) points: the axes share the origin, and
the shifted line meets their union exactly at -e_1. This reconstructs the
oracle counts without relying on its Gaussian elimination.

| Exact instance | Parameters | Bad union | Generators | Sum of bad-fiber bounds |
| --- | ---: | ---: | ---: | ---: |
| q=2, r=4 | 16 | 5/16 | 11 | 1/2 |
| q=3, r=3 | 27 | 7/27 | 20 | 1/3 |

The q=3 case explicitly checks lambda_1=-1=2 when block 0 vanishes, so
the affine target sign is tested in non-binary characteristic.

The repeated-type controls use R=M_2(D), M=S^2, k=F_2, r=2,
u_1=(e_1,0), u_2=(0,e_2), and y=b=0, for D=F_2 and F_4.
Here V=M has d=2, and U=M^2/uR has e=2. The projective representatives
are (1,a) and (0,1). The two axis representatives have rho=sigma=1 and
bad fraction 1/2; every other representative has rho=sigma=2 and bad
fraction 1/4. The actual bad union is 3/4 in both cases, while the sums
are 5/4 and 7/4. These controls correctly demonstrate that the sufficient
union criterion is not necessary. Only multiplication by binary scalars
is needed in the F_4 control, so its compact encoding omits no operation
that the asserted computation needs.

Finally k=F_2, R=M=F_4, u=(1,w), y=b=0, and g=id give rho_g=1 over
D=F_4 but sigma_g=2 over k. The four parameter values are exactly
0,1,w,1+w, and the zero fiber has fraction 1/4, below the bound 1/2.
This is an exact nontrivial test of the inequality sigma_g >= rho_g.

## REPLACEMENT ARGUMENT

None needed. The reconstruction above verifies the frozen argument under
its stated hypotheses without adding a finiteness assumption on D or S.

## CONDITIONAL SUFFIX THAT SURVIVES

All of Theorem 1 and the sharper attainable-fiber criterion survive as
stated. Any separately verified construction producing its hypotheses
may invoke it, but this review does not certify such a construction or
produce the strict numerical inequality.

## UNNECESSARY DEPENDENCIES

The reviewed theorem needs no simplicity, Noetherianity, regularity,
Goldie localization, stable-freeness, cancellation, or lifting of module
endomorphisms. It does not need finite-dimensional S or ambient Hom
spaces. For the rank bound, finiteness of the relevant e_S is the only
use of finite length of U. The finite checker is corroboration, not a
premise of the proof.

## NON-CLAIMS

This is not an audit of Sections 3–4, a historical novelty verdict, or a
proof that the projective sets or the numerical bounds exist in every
torsion instance. It proves no universal G1, G2, or G3 claim. The finite
models do not verify an infinite family of simple right Goldie rings.

## REOPENING CONDITION

No correction is needed in the reviewed scope. Re-audit any change to
the left/right action convention, the common annihilator b, the central
parameter field, the finite projective-test hypothesis, or the frozen
rank and counting statements. A universal application requires additional
input that supplies finite tests and controls the overlapping multiplicity
and test count strongly enough to make the displayed bound strict.


## Audit B: construction, applicability, and scope

# Independent audit: affine recovery, construction and scope

**TASK / MODE:** AFFINE-RECOVERY / REVIEW.

**AUDIT KIND:** proof.

**VERDICT:** PASS for Sections 3–4, conditional on the independent audit of
Theorem 1 and its proof in Sections 1–2.

**READER VERDICT:** PASS in the reviewed scope.

**PROVENANCE / NOVELTY-SCOPE VERDICT:** PASS for the stated comparison with
the frozen predecessor. The result adds a specified residual-Hom rank
comparison and a construction of the algebraic data; it does not introduce
new retention or counting mechanisms, supply the missing numerical bound,
or establish historical originality.

**FIRST BAD BRIDGE:** none in the reviewed claims.

## Frozen input and division of scope

The canonical input is `docs/lane-20261123-affine-recovery-heads.md` at
commit `1e8ea086098e72a9bf2d4d52996a075a6340d479` of the local immutable
repository `/workspace/scratch/cda97666c429/principle-review`.
Its SHA256 is
`67820b8fff71e8ff47e1332003ca6148eed4327e8175b3d17c9e3113799d4edf`.
I checked the commit, hash, and clean worktree before issuing this report.

This audit reconstructs Proposition 2, the necessary inequalities in
Section 4, their boundary cases, and the stated relationship to the older
affine-window method. Theorem 1's linear-algebra and counting proof belongs
to the other reviewer; it is treated as the provisional input to the
contraposition here. The superseded matrix and coordinate versions are not
the reviewed canonical statement.

The frozen dependencies checked are:

| File | Git blob |
| --- | --- |
| `docs/lane-RC8-G2-compatible-presentations.md` | `a9cb82461c5bbb38c17aeec51bf4d69e937cf08c` |
| `docs/lane-W21-E-window-sieve.md` | `8610187b2c58e93b5eec1692547e3d54f1132bd7` |
| `docs/projection-lifting-descent.md` | `ab000e2d73b769f12838ad27d9f332e26bc35103` |

## 1. Proposition 2 supplies exactly the asserted data

Fix a finite integer \(r\ge1\). The right module \(M^r\) is Noetherian
and has Krull dimension at most one. It is Goldie-torsion: the regular
right Ore condition supplies a common regular annihilator for any finite
list of torsion elements.

RC8, Lemma 1, applies with correction module \(M^r\), initial vector
zero, level \(\delta=1\), and tail \(1\). Its starting quotient is zero.
It gives a tuple \(u=(u_1,\ldots,u_r)\) with
\(\operatorname{Kdim}(M^r/uR)<1\). The quotient is Noetherian, so it
is Artinian and has finite composition length. Thus the claimed
finite-length property of \(U\) follows at its exact stated strength.

Goldie torsion gives a regular \(b\) satisfying \(u_jb=0\) for all
\(j\). Set \(L=\sum_j u_jR\). For any fixed coordinate
\(i\in\{1,\ldots,r\}\), the map

\[
M^r\longrightarrow M/L,\qquad (m_1,\ldots,m_r)\longmapsto m_i+L
\]

is onto and kills \(uR\), since \(u_i a\in L\) for every \(a\in R\).
It therefore induces the asserted epimorphism \(U\twoheadrightarrow M/L\).
This is a valid coordinate map, not an identification of the two quotients.
Consequently \(M/L\) has finite length and remains Goldie-torsion.

The element \(b\) is nonzero, since it is regular in the nonzero ring.
RC8, equation (2), therefore applies to \(M/L\) and provides
\(\bar y_0\in M/L\) with
\(M/L=(\bar y_0b)R\). Choosing a lift \(y_0\in M\) gives
\(M=L+(y_0b)R\).

For the final RC8 application, the correction module is \(L\), the
initial vector is \(y_0b\), the level is one, and the tail is \(b\).
The module \(L\) is Noetherian as a submodule of \(M\), has dimension
at most one, and the starting quotient
\(M/((y_0b)R+L)\) is zero. All hypotheses are present. The result is an
\(l\in L\) such that \(M/(y_0b+lb)R\) has finite length. With
\(y=y_0+l\), this is precisely \(V=M/(yb)R\).

Since \(lb\in L\), reduction modulo \(L\) leaves the previous
generator unchanged. Therefore \(M=L+(yb)R\), as asserted.

### Sidedness, conventions, and endpoints

- These are right modules, with \(uR\subseteq M^r\) a single cyclic
  submodule and \(L\subseteq M\) the sum of the coordinate cyclic
  submodules. They are not interchangeable.
- The identities \(u_jb=0\) do **not** imply \(Lb=0\): a summand
  \(u_ja\) satisfies \((u_ja)b=u_jab\), which need not vanish.
  The proof correctly uses only \(Lb\subseteq L\), and hence
  \(lb\in L\).
- Regular means regular on both sides, as in RC8. The construction obtains
  such a regular \(b\); the finite-length absorption call needs only its
  nonvanishing.
- The restriction \(r\ge1\) is used in taking a coordinate epimorphism
  onto \(M/L\). No claim is made for an empty tuple.
- If \(M=0\), zero vectors and \(b=1\) supply all the data. If the
  intermediate quotient \(M/L\) is zero, RC8's finite-length assertion
  explicitly allows the zero vector, so that case also causes no problem.
- The finite-length conclusions use Noetherianity of the indicated
  modules. Neither left Noetherianity nor right Noetherianity of the ring
  is added silently.

Thus Proposition 2 proves its asserted construction for every finite
\(r\), with the advertised simple right Goldie hypotheses. It does not
construct a central finite field, finite projective test sets, or a
quantitative bound on the residual heads. All three distinctions are
explicit in the canonical note.

## 2. Section 4: the necessary inequalities and their limits

Assume that \(M\) is noncyclic and that the separate central-field and
finite-projective-test hypotheses hold. Then \(V\ne0\): if
\(M=(yb)R\), the element \(y\) would generate \(M\). Hence the set of
simple quotient types of \(V\) is nonempty, \(P\ge1\), and the maximum
\(E\) is defined.

No parameter \(\lambda\) can satisfy the generating conclusion (3).
Contraposition of Theorem 1 and its bound (1) gives

\[
1\le \sum_{S,[g]}q^{-\rho_g}
\le \sum_Sp_Sq^{-\max\{1,r-e_S\}}
\le Pq^{-\max\{1,r-E\}}.
\]

The direction of the last inequality follows from \(e_S\le E\), so
\(\max\{1,r-e_S\}\ge\max\{1,r-E\}\). This proves

\[
P\ge q^{\max\{1,r-E\}}.
\]

The claimed equivalence with \(P\ge q\) and
\(E+\log_q P\ge r\) is exact, including the cases \(E\ge r\) and
\(r=1\). The use of a maximum with one is necessary: the nonzero
evaluation rank still supplies the scalar-pencil lower bound when
\(r-E\le0\).

Here \(P\) counts tests for the **one module** \(V=M/(yb)R\); no factor
\(r\) from the superseded coordinate version belongs in this inequality.
The multiplicities defining \(E\) are those of the same simple types in
\(U=M^r/uR\). Types occurring only in \(U\) do not enter \(E\), and no
claim about their absence is used.

Finite length supplies finitely many simple types and finite
multiplicities. It does not imply finiteness of the projective test sets:
a type with \(d_S\ge2\) and infinite \(D_S\) still has infinitely many
tests. The note preserves this exception. Infinite \(D_S\) with
\(d_S=1\) is allowed, since the corresponding projective set is a
singleton.

The necessary bound is not an upper bound and does not force a
contradiction as \(r\) increases. The construction allows both the common
annihilator and the residual module \(V\) to change. Nothing in
Proposition 2 bounds \(P\) or the overlapping multiplicity \(E\) in the
direction required by the sufficient condition.

## 3. Provenance and the precise mathematical addition

W21-E, Proposition 2.7, already proves the retention and affine-fiber
counting mechanism. For the present family, take that proposition's
right ideal \(A=R\), retained ideal \(A'=bR\), offset \(w_0=y\), and
finite window

\[
W=\operatorname{span}_{k}\{u_1,\ldots,u_r\}\subseteq M[bR].
\]

Centrality of \(k\) and \(u_jb=0\) give the displayed containment.
Its affine translates retain \((yb)R\), and the relevant places are
exactly the maximal submodules above that retained cyclic submodule.
The old proposition therefore already gives the counting framework used
here. The earlier projection-lifting note is compatible with this
retention principle, but no projection lifting or integral endomorphism
construction is required by the simplified proof.

The explicit new comparison within these cited notes is the use of the
second residual module \(U=M^r/uR\) to bound the evaluation rank of this
particular window at every test:

\[
\rho_g=r-\dim_{D_S}\bigl(\operatorname{Hom}_R(U,S)
\cap(D_Sg)^r\bigr)\ge r-e_S.
\]

This is a specified calculation of the ranks needed by the pre-existing
sieve, together with Proposition 2's construction of data having both
finite-length residuals. The frozen W21-E proposition does not contain
this coupling to \(U\). Neither that observation nor the comparison of
the three supplied repository files establishes historical novelty or
absence from other literature. The final note makes no such claim.

The reader-facing introduction and Section 4 now give the correct scope:
an explicit conditional recovery criterion and a necessary obstruction
for hypothetical noncyclic modules, with no assertion that the
construction satisfies the numerical criterion. The earlier misleading
four-type numerical calibration is absent.

## 4. Verification, dependencies, and final boundary

For the multiplication-order check, an exact polynomial-model calculation
used the right Weyl module \(\mathbb Q[t]\), with \(p\) acting by
multiplication and \(x\) by differentiation. Taking \(b=x^2\),
\(u=(1,t)\), \(l=t^2\), and \(y_0=t^3\) gives

\[
ub=0,\qquad lb=2\ne0,\qquad
(y_0+l)b=6t+2=y_0b+lb.
\]

These exact expanded identities confirm the side distinction on which
the final correction relies. The inequality equivalence was also
checked algebraically, with the previously run 32,000-point integer grid
covering \(q\in\{2,3,4,5\}\), \(1\le r\le8\),
\(0\le E\le9\), and \(1\le P\le100\). Such checks verify conventions
and endpoints, not universal module statements.

The companion checker was inspected only for its declared scope: it
tests the bare affine lemma on finite module models and does not claim
to test Proposition 2's simple-Goldie application. The detailed theorem
and checker audit remains with the other reviewer.

**REPLACEMENT ARGUMENT:** none needed.

**SURVIVING CONDITIONAL SUFFIX:** Whenever the algebraic data, central
finite field, finite projective test sets, and numerical inequality hold,
Theorem 1 supplies a generator retaining \(zb=yb\). Proposition 2
constructs the algebraic data in the stated torsion setting; the
quantitative selection step is still missing.

**UNNECESSARY DEPENDENCIES:** The construction uses RC8, Lemma 1, and its
finite-length absorption consequence. It does not use compatible
presentations across different \(r\), essential kernels, RC7 minimality,
a common dual lattice, a matrix endomorphism family, or projection
lifting. No endomorphism ring is assumed finite without the explicit
projective-test hypothesis.

**NON-CLAIMS:** No universal G1, G2, or G3 endpoint is established. No
finite computation proves the missing bound, and no matrix or
coordinate version is silently substituted for this canonical affine
statement. Historical originality is not asserted.

**REOPENING CONDITION:** Produce actual data for which the residual
test counts and overlapping multiplicities satisfy the sufficient
inequality, or directly establish the sharper rank-weighted condition.
The existence of finite-length residuals alone does not provide this
input.
