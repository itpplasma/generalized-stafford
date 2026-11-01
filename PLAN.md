# Generalized Stafford: current frontier

Updated: 1 November 2026. Mode: **INTEGRATE — reviewed research wave**.
Integration baseline: `be5adc93f2f8b7c2509b06608d9cc2ff882840f9`.
Private research; work on `main`.

**The unrestricted target is OPEN. This wave adds a scoped theorem and proved
method obstructions, not an unrestricted proof or counterexample. A hypothesis
used by our proof is not thereby necessary for the theorem.** Each removal below has a positive target and an
exact negative certificate. Neither unsuccessful search nor a broken method
settles that decision.

This is the sole live plan. The concurrent hypothesis-removal ledger and the
original two mechanism lanes are retained. The [active graph](docs/frontier-graph.yaml)
now includes the new scoped theorem and method obstructions.
Its preceding PLAN is archived [byte-for-byte](PLAN.history-through-2026-11-01-restriction-audit.md),
Git blob `73aff0f11dc45ceb8d95ac1f34c90fe9c5befabd`. The earlier
[result/evidence catalogue](PLAN.history-through-2026-11-01-frontier-audit.md),
blob `6695f148cf8cb4e4e95b49748c67ceef7d1a1112`, remains intact.
Archives and dated audits are evidence, not alternative live plans.

## 1. Frozen frontier packet

**TERMINAL CLAIM S.** For every nonzero associative unital simple right
Noetherian ring R, every two-sided regular d, every nonzero a (possibly
singular), and every B in R, construct H,U,V in R with

    1 = dU + (B+Ha)dV.

There is no characteristic, centre, filtration, dimension, domain,
left-Noetherianity, geometric or replacement hypothesis. Unit anchors are
immediate. Keep the first summand dU and every multiplication order.

**ESTABLISHED FOR THE NEXT STEP.** Goldie's regular right Ore property;
the [same-anchor zero-offset equivalence](docs/ideal-exchange-2026-10-31.md#1-remove-the-affine-offset-and-repeated-divisor-by-one-ore-equation);
finite cyclic-critical filtrations; and the
[ordered extension recovery](docs/cyclic-critical-reduction-2026-10-31.md#3-the-extension-calculation-retaining-the-affine-tail).

**FIRST GAP C.** For a proper right ideal I containing a regular element,
with R/I nonzero critical, and for every t!=0, must some H satisfy

    I + HtR = R?

Critical means every quotient by a nonzero submodule has strictly smaller
ordinal Gabriel--Rentschler dimension. It does not mean simple. This is an
EQUIVALENT target under the stated ring hypotheses, not a premise proving S.

**FALSIFIER.** Specify R,I,t, prove all retained hypotheses, and prove
I+HtR proper for EVERY H. Any regular d in I then gives an actual scalar
failure at a=t,B=0. Alternatively exhibit scalar inputs directly and exclude
all H,U,V. A bounded search or failure of a prescribed family of H is not enough.

**FORBIDDEN INFERENCES.** Full ordinal length means equality; finite tests
mean global generation; replacing a source enlarges its ideal; extension or
localization automatically descends a source; unmarked cyclicity fixes the
mark; a completely prime right ideal is two-sided. Section 5 records their
precise scopes and reopening conditions.

**CHECK.** Reconstruct actual witnesses in R, or a structural universal
nonmembership proof. Review an immutable candidate using the pinned
[proof-audit procedure](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/proof-audit/SKILL.md),
then independently check the return to S. Finite tests, formal statement
faithfulness, Lean verification, human review and novelty are distinct gates.

## 2. Hypothesis-removal ledger: exactly what must be decided

Put delta=Kdim_R(R/dR), the right Gabriel--Rentschler MODULE dimension, not
vector-space dimension. The [written baseline](docs/direct-quotient-descent-2026-10-31.md)
proves S at a fixed regular d when the centre is infinite and delta is a
finite integer. For a nonzero simple unital ring its centre is already a
field. Characteristic zero supplies central Q; the missing centre case is
finite centre in prime characteristic.

**New supported scope.** The [fixed-I theorem](docs/fixed-ideal-finite-dimension-2026-11-01.md)
keeps an arbitrary regular-containing right ideal I fixed through both calls.
With infinite centre and finite integer dim(R/I), it gives I+(x+Ht)R=R for
every x and t!=0, without bounding any principal presentation. Finite critical
assembly then gives M=(x+ht)R for EVERY finitely generated torsion M of finite
integer dimension. This retains the centre and actual-module dimension
hypotheses; it is not a removal from terminal S. An infinite-centre failure
admits a countable infinite-centre critical witness whose OWN dimension lies
in [omega,omega_1). Infinitude is deliberately preserved before constructing
the new witness; no preservation of the old module's dimension is assumed.

| Restriction | Decision, retaining the other baseline hypotheses | Status |
| --- | --- | --- |
| Infinite centre | S for every finite delta, allowing every finite centre, with no substitute structure | OPEN beyond supported classes; target C-fin |
| Finite integer delta | S for every ordinal delta, retaining infinite centre | OPEN beyond supported classes; target D-inf |
| Both restrictions | S for every simple right Noetherian ring | OPEN; the missing finite-centre/transfinite cell is not implied by solving the two isolated removals |
| Domainhood | Permit zero divisors; d remains regular, a merely nonzero | Already removed by the abstract written theorem |
| Filtration, commutative symbols, symplectic geometry, smooth affine origin, finite algebra generation | Do not impose these on R | Already absent from the abstract theorem; they are adapters, not outstanding restrictions |
| Characteristic zero and left Noetherianity | Allow positive characteristic; retain right Noetherianity only | Already absent from the abstract right-handed theorem; bilateral corollaries keep their own premises |
| Simplicity with the same equality conclusion | Replace by primality | False in general; Section 4D gives an actual counterexample and the distinct TA replacement |
| Regular d | Allow every nonzero singular d | False in general even for simple Artinian rings; Section 4D |
| Nonzero a; finite generation in torsion cyclicity | Delete either with unchanged conclusion | False; Section 4D |
| Right Noetherianity | Seek an explicitly weaker ambient class | Secondary separate question; some non-Noetherian positive examples exist, not a universal removal theorem |

The independent decision matrix is:

| Centre / principal quotient | delta<omega | delta>=omega |
| --- | --- | --- |
| Infinite | Written baseline | D-inf |
| Finite | C-fin | Joint target S |

A counterexample in the bottom-right cell does NOT prove either isolated
restriction necessary. Each negative answer must retain the other restriction.
Conversely, examples outside a hypothesis show it is not a necessary condition
for INDIVIDUAL positive cases; they do not prove its universal removal.

At delta=0 the field-free finite-length theorem already proves S. The first
unknown centre-removal test is **delta=1**. For dimension removal, the first
infinite quotient dimension is **delta=omega**. Do not confuse this with
Kdim(R)=omega: the existing regular-principal-quotient argument already gives
finite delta when Kdim(R)<=omega. Finite delta is also weaker than finite
Kdim(R); a counterexample satisfying only the former does not refute the
narrower finite-ring-dimension claim.

## 3. Next research wave: two distinct questions

The joint-exchange, finite-centre repair and marked-falsifier mechanisms were
executed, followed by independent review of the frozen candidates. The table
records their durable outputs. The remaining experiments below are future
restart tasks, not unattended workers continuing after this session.

| Mechanism | Reviewed result |
| --- | --- |
| Descent on the actual quotient | [Fixed-I / finite-module theorem](docs/fixed-ideal-finite-dimension-2026-11-01.md), retaining infinite centre and finite integer module dimension |
| Central matrix activation | [Every prescribed size bound fails on some valid auxiliary pair](docs/finite-centre-activation-obstructions-2026-11-01.md#1-every-prescribed-bound-on-central-matrix-size-can-fail); a different source still succeeds |
| Scalar-extension descent | [A good extended source has no good coefficientwise linear projection](docs/finite-centre-activation-obstructions-2026-11-01.md#2-a-good-extended-source-with-no-good-linear-projection); separate conjugate certificates need not share a cofactor |
| Integral additive invariants | [The principal square has the same additive torsion class as cyclic R/d^2R](docs/integral-marked-obstructions-2026-11-01.md#1-additive-torsion-invariants-cannot-obstruct-an-unmarked-square) |
| One-sided principal normal form | [Cyclic unmarked squares, but no proved unit-first-coordinate reduction](docs/integral-marked-obstructions-2026-11-01.md#2-a-one-sided-principal-class-has-cyclic-unmarked-squares) |
| Uniform minimum at a limit ordinal | [Actual attained source minima can have unattained supremum omega](docs/ordinal-source-minima-2026-11-01.md), retaining a faithful critical torsion module but using a nonsimple ring and nonfull tails |

Centre and dimension cases in Section 4 are settings for these mechanisms,
not duplicate restatements of the same gap. A proof may bypass both older
descent obstructions.

### A. Primary DISCOVER: choose source and retention together

For I containing a regular element and t!=0, put J_H=I+HtR. Strict enlargement
within this family requires precisely BOTH

    (H+K)tv-Ht in I,       Kt notin J_H.

The [equivalence](docs/ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation)
is proved; constructing K,v is not. ACC supplies a maximal J_H, not the
exchange. Obtain a genuinely weaker lemma from ring structure that constructs
both conditions jointly. Permit changed annihilators and mixed recovery;
separate recovery of the correction is not required.

**Exact outcome of the first experiment.** In M=R/I, let q=1+I, x=qHt and
N=xR proper. Choose regular b with xb=0. Fullness gives
1=sum_i u_i t b v_i; with y_i=q u_i t, therefore M=sum_i(y_i b)R and some
y_i b is outside N. This is activation, without recovery. A sufficient joint
construction is g=qKt outside N and r with gbr=g: then v=1-br gives
(x+g)v=x and strict exchange. Equivalently bR+ann_R(g)=R.

The missing implication is from the finite spanning family to ONE such
recoverable source. Neither ACC nor a finite avoidance lemma proves it.
Using S on tail tb to make gbR=M would invoke the target. The next experiment
must construct source and recovery together, test the mixed-commutator
controls, and permit a changed presentation only with a proved return to S.

**Accept:** an explicit joint construction, a reusable lemma reducing a named
first gap, or a structural counterexample to that proposed lemma.
**Reject:** assuming the exchange under a new name; avoiding finitely many
ideals alone; extra generators without a proved return to one; an unrelated
positive class. A killed lemma must trigger a changed mechanism, not another
cosmetic reformulation.

### B. Independent FALSIFY: an integral obstruction to a marked generator

With q=1+dR, test the equivalent [marked-square assertion](docs/principal-square-extension-route-2026-10-31.md):

    (R/dR)^2 = (q,q(B+Ha))R,
    equivalently I_2=(d I_2)W+c r, c=(1,B+Ha)^T.

Seek an invariant or exact module computation excluding every admissible
marked column, not just one choice of basis. Ordinary noncyclicity of one
principal square also suffices to refute S. The new exact sequence
0->R/dR->R/d^2R->R/dR->0 proves that even INTEGRAL additive invariants of the
unmarked torsion module cannot distinguish the square from a cyclic module.
A surviving invariant must retain source/extension data or be non-additive.

For simple right principal Bezout domains, Cohn's normal form makes every
unmarked principal square cyclic. For T=[[d,Bd],[0,ad]] it gives
1=pdu+(pB+qa)dv with a unimodular (p,q), but not p a unit. A unit p would
produce S by conjugation, with H=p^(-1)q. A nonunit p in one output does
not exclude every permitted reduction. This is an exact restricted
normal-form question, not a new construction.

**Candidate filter before computation.** Establish simplicity, right
Noetherianity, regularity and the desired centre/dimension cell. Check whether
the ring is already covered by the filtered, finite-stage, semilocal-head,
faithful field-crossed-product or corner-transfer producers. Covered examples
are controls, not counterexample candidates. Investigate division-coefficient
Ore/crossed-product examples outside those hypotheses and genuine non-domain
orders only after verifying their actual structure; a primitive factor is not
automatically simple and non-Morita-equivalence to a domain is not an obstruction.

The [combined witness reduction](docs/proof-search-audit-2026-11-01.md#3-a-single-sharper-counterexample-packet)
permits countable R and a cyclic critical monoform torsion K=R/J, zero socle,
infinite-length head, every nonzero submodule bad and every proper quotient
hereditarily good, with one t!=0 for which J+HtR is proper for all H. This is
conditional on a failure, not a construction of it. The new fixed-I note
explicitly preserves an infinite centre during countable reflection, then
proves that the critical witness has nonfinite dimension. For C-fin/D-inf,
continue to track the required principal-quotient dimension condition:
changing rings and anchors need not preserve a chosen finite bound.

A separate [fullness-length falsifier](docs/integral-marked-obstructions-2026-11-01.md#4-a-fullness-length-falsifier-and-its-finite-matrix-limitation)
would be a regular c requiring at least three two-sided multiples to sum
to 1, since S gives 1=cU+HcV. None was verified. Finite division-matrix
representations send every regular element of a simple right Goldie ring
to a unit, so rank-deficient matrix anchors cannot supply this example.

**Accept:** a full target counterexample, or an invariant proved to obstruct
all marked generators in a precisely specified candidate.
**Reject:** finite searches without a completeness bound, failed scalar/idealizer
families, singular anchors, nonsimple rings, or forgetting the affine mark.
Simplicity already makes KtR=K collectively; an obstruction claiming all Kt
lies in one fixed proper submodule is impossible.

## 4. Concrete tests for removing each remaining restriction

### A. C-fin: finite centre with finite principal-quotient dimension

**Positive target:** every simple right Noetherian R, every regular d with
finite delta, every a!=0 and B admit the SAME one-correction identity S.
**Negative target:** one such R with FINITE centre, finite delta, and admissible
inputs for which every H fails. Track finite Kdim(R) separately when claimed.

**First discriminating case C1:** delta=1, beginning with centre F_2 but without
assuming a field-crossed-product presentation. The existing field-free width
result gives two correction slots at this dimension. The task is to obtain one
or exclude every possible one; it is not legitimate to factor their two right
cofactors into a single product. Success for F_2 alone is not success for all
finite centres, nor is C1 the entire finite-dimensional theorem.

Use joint exchange as the primary construction. Two alternative repairs may
be reopened only with these explicit prerequisites:

- **Finite-algebra unit selection:** identify an actual finite-dimensional
  algebra, an admissible additive spanning family, why a unit solves the required
  generation problem, and an integral lift retaining the affine mark. A finite
  Hom-space does not make the whole section finite-dimensional. Lenstra-type
  unit selection is not applicable until these four objects/maps are supplied.
- **Extension or matrix descent:** produce original-ring witnesses from the
  extension certificate, or provide the padded-anchor and corner-supported
  singular-tail inputs required by the proved corner theorem. Diagonal-amplified
  certificates alone do not suffice. Trace, norm or averaging must preserve the
  single product, not merely produce a sum of products.

**New discriminator:** for every prescribed matrix-size bound, the
[activation obstruction](docs/finite-centre-activation-obstructions-2026-11-01.md)
provides valid auxiliary data defeating ALL central matrix pencils up to
that bound, already at delta=0. A good finite-extension source can also have
no good coefficientwise linear projection. Shared-cofactor weighted-trace
descent is proved, but its simultaneous-cofactor premise fails on that same
example. These are method refutations, not negative answers to C-fin.
A repair must use input-dependent larger data, another source, or a genuinely
new descent operation, with the actual containment and affine mark proved.

### B. D-inf: infinite centre with arbitrary ordinal quotient dimension

**Positive target:** retain infinite centre and remove the finite delta bound
without imposing finite-stage, filtration, countability or geometric structure.
**Negative target:** an actual failure with infinite centre and nonfinite delta.
A failure with finite centre would not settle this isolated removal.

**First discriminating case D-omega:** an actual principal quotient of dimension
omega outside the already supported finite-stage examples. Those positive
examples are mandatory calibration cases, not evidence all rings have eligible
stages. Prove the example's ordinal dimension, not just unbounded complexity
in finite computations. Success at omega must still be extended beyond omega.

The critical-factor route already has finite global assembly. Concentrate on
one critical factor. Any proposed invariant must name its ordered objects and
prove a strict decrease while retaining one affine source. A possible test is
minimizing the ordinal length of ACTUAL residual quotients; a minimum exists,
but constructing a source with smaller residual remains the required lemma.
Merely observing a smaller residual than the original module does not give it.

**Discriminator:** K=zR+yR obtained from a smaller quotient does not permit an
inductive call on zR: that submodule has the same critical dimension as K.
Likewise, the supremum of optimal residual dimensions over all tails need not
be attained. Either prove a uniform finite-data/attainment theorem applicable
here, or abandon that use of the old two-call induction. Do not approximate a
limit ordinal by integers and declare termination.

The new [ordinary source-minimum control](docs/ordinal-source-minima-2026-11-01.md)
has every beta(t)=min_H dim(R/(xR+HtR)) finite or -infinity, yet
sup_t beta(t)=omega.
Regular annihilators of actual minimizing sources can raise beta at every
step. Its ring is Noetherian and its torsion module faithful and omega-critical,
but the rising tails are nonfull and the ring nonsimple. A better annihilator
also succeeds in this example. Thus a simple-ring repair must actually use
fullness and a suitable annihilator choice, and preserve the second call's
epic-germ test. The example does not refute D-inf or the existence of that repair.

### C. Joint removal: neither centre nor dimension restrictions

Solving C-fin and D-inf separately leaves finite centre with nonfinite delta.
Prefer a source-exchange or minimal-obstruction theorem independent of both;
if obtained it supersedes the two older proofs. Otherwise explicitly address
this fourth cell. Countable reflection narrows the search but gives no finite
integer bound. Distinct formulations CC, marked squares and monoform witnesses
are interfaces to the SAME problem, not three completed pieces of its proof.

### D. Distinguish false enlargements from open ones

These controls are mathematical answers at their exact scopes, not reasons to
stop the main search. See [structural boundaries](docs/sharp-affine-structural-boundary-2026-10-31.md).

- **Drop simplicity but demand 1:** R=Q[x], d=x, a=1, B=0 is prime Noetherian,
  d is regular, but xU+HxV lies in xR for all H,U,V. Thus this enlargement is
  false. The distinct meaningful prime target TA asks instead for a nonzero
  two-sided ideal in dR+(B+Ha)dR. This example satisfies TA, so cannot refute it.
- **Permit every singular nonzero d:** in R=M_3(Q), d=E_11, a=1, B=0,
  rank(dU+HdV)<=2<3. This disproves universal deletion of regularity, not
  solvability for every individual singular anchor. The semilocal rank criteria
  provide a separate sharp corrected statement.
- **Permit a=0:** in A_1(k), characteristic zero, d=x and B=0 would require
  1=xU, impossible by PBW. **Drop finite generation of torsion modules:** the
  infinite direct sum of copies of A_1(k)/xA_1(k) is not cyclic, by finite support.
- **Drop right Noetherianity:** the infinite Weyl union has scalar certificates
  by finite-stage transfer, so Noetherianity is not necessary for every positive
  example. A possible secondary target is all simple right Goldie rings; do not
  change S to that target silently, and do not infer that all their right ideals
  are two-generated (that would itself imply right Noetherianity).

**Prime TA remains a separate research decision:** for prime right Noetherian R,
regular d, a!=0 and B, find H and a nonzero two-sided ideal J contained in the
right ideal, or exhibit inputs for which EVERY H has no such J. Negatively, the
residual ordinary annihilator must be zero for every H. A proper right ideal or
nonzero residual alone does not refute TA. Transfer through nonzero corners is
available for the FULL property, not for isolated amplified certificates.

## 5. Route ledger: keep the exact failure and its reopening condition

| Attempted inference | Evidence | Reopen only with |
| --- | --- | --- |
| Full ordinal length gives an actual generator | [Affine ordinal-length control](docs/affine-ordinal-length-2026-10-31.md); a proper submodule can be isomorphic to its ambient module | A source-preserving argument annihilating the actual residual |
| Bounded central matrix pencils always repair a valid pair | [Every prescribed size bound can fail](docs/finite-centre-activation-obstructions-2026-11-01.md#1-every-prescribed-bound-on-central-matrix-size-can-fail) | An input-dependent larger operation or new source, with containment proved |
| Finite avoidance solves all maximal-overideal tests | [Ideal exchange](docs/ideal-exchange-2026-10-31.md), Sections 3--5 | Original-ring compactness/attainment or strict exchange |
| ACC makes arbitrary source changes monotone | [Incomparable Weyl ideals](docs/ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation) | Retention equation AND an outside correction |
| Idealizer endomorphisms supply every source | [Critical Weyl control](docs/cyclic-critical-reduction-2026-10-31.md#7-a-critical-endomorphism-shortcut-already-fails-in-the-first-weyl-algebra) | Changed annihilators with an admissible new source |
| A good extended source descends by trace or separately chosen conjugate cofactors | [Actual failed projections and failed common-cofactor premise](docs/finite-centre-activation-obstructions-2026-11-01.md) | Joint source/cofactor construction or another proved integral descent |
| Diagonal amplification supplies corner descent | [Corner theorem](docs/corner-transfer-torsion-absorption-2026-10-31.md) | All padded-anchor and supported-tail inputs |
| Unmarked cyclicity or additive torsion data resolves the mark | [Exact-sequence and normal-form controls](docs/integral-marked-obstructions-2026-11-01.md) | A source-sensitive invariant or actual prescribed generator |
| One-sided prime/monoform contradicts simplicity | [Hereditary obstruction](docs/hereditary-monoform-obstruction-2026-10-31.md) | Exclude that precise witness or construct it |

Retire only the defeated inference, not all localization, homological algebra,
finite-field methods or categories. A finite simple ring has only unit regular
anchors and cannot itself refute S. Every finite oracle records its tested
range and explicitly excludes a universal conclusion beyond that range.

## 6. Historical strategy, made operational

The concurrent [primary-source audit](docs/proof-search-audit-2026-11-01.md)
uses Galois's permitted operations, Poincare's change of representation and
Wiles's repair of a failed approach. Preserve that audit and its limited
methodological claims. Supplement it with two direct problem-solving lessons:

**Hilbert — exact positive and negative alternatives.** His introductory
[Mathematical Problems](https://www.gutenberg.org/cache/epub/71655/pg71655-images.html)
discusses generalization, specialization and impossibility proofs. Here that
means a separate theorem and exact falsifier for each cell, not declaring an
assumption indispensable because the current method fails.

**Polya — work backwards and test the simplest unresolved instance.** The
[How to Solve It checklist](https://people.math.harvard.edu/~knill/teaching/math21b2001/polya/index.html)
asks for exact unknowns/conditions, related problems and verification of every
step. Here that means start from U,V or the marked generator, isolate the last
construction, test C1 and D-omega, then prove how the mechanism extends.
Equivalent restatement is not reduced difficulty by itself.

**Noetherian reasoning — exhibit the actual chain.** Use ACC only after proving
strict inclusions of right ideals, or use a different explicitly well-founded
invariant. Additive bad-source subgroups and decreasing left ideals are not
such a chain. These are mathematical instructions, not invented quotations
or claims about what any historical mathematician would certainly have done.

No prestige/citation argument selects the next lemma. Seek the shortest proof
of the strongest justified statement, and let a rigorous counterexample win.

## 7. Execution, stopping rules and promotion

Follow the pinned [math-frontier skill](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/math-frontier/SKILL.md).
One controller owns PLAN, graph and promotion; workers receive Section 1 plus
one mechanism and return evidence in assigned files. This wave executed
separate mechanisms and reviewed their frozen proofs; it does not imply
workers continue after the session. Joint recovery, a marked obstruction,
and genuinely full-tail control at D-omega remain unresolved.

Each attempt must record: exact claim/cell; established inputs; first gap;
proposed construction or invariant; falsifier; applicable primary theorem and
verified hypotheses; outcome. A repeated failed step is reopened only when the
new input is identified. Repair the first failure, preserve valid conditional
suffixes, and do not create another status note for an unchanged open question.

A bounded run may end OPEN, but that does not resolve its target. An exact
intermediate refutation changes a route, not the truth value of S. Special
classes and additional corollaries are persisted only if they test a named
universal mechanism or remove a genuine obstruction; routine probes stay ephemeral.

**PROVED gate:** full quantified theorem under the retained hypotheses, complete
written proof, actual reconstruction of H,U,V (or the TA ideal), independent
adversarial checks of different load-bearing steps, and the exact formal status.
After mathematical review, formalize the actual producer in the formal repository,
not an equivalent desired condition as a premise. A clean build and axiom/statement
audit are separate requirements before saying Lean-verified.

**REFUTED gate:** explicit ring and inputs; proofs of every retained hypothesis;
all-H structural obstruction; independent verification. Classify the precise
failed cell, and prove a corrected theorem only to the extent justified. Do not
claim a maximal possible boundary unless the remaining generalizations are settled.

Read the branch head before every write, preserve concurrent work, and integrate
one substantive wave with an expected-head non-forced update. Do not rewrite
history. No public release or manuscript modification is authorized here.

## 8. Surviving results, evidence and navigation

If C is proved, the existing finite assembly yields S and prescribed affine
cyclicity of finite Goldie-torsion modules. The [generator ledger](docs/proof-ledger-generators-2026-11-01.md)
retains the one-generator torsion / two-generator ideal distinction. Left,
projective, cancellation and K-theory consequences retain their separate
opposite-side and bilateral premises. S is stronger than the classical ideal
bound; no converse is claimed.

The [README](README.md), [older result catalogue](PLAN.history-through-2026-11-01-frontier-audit.md),
[core graph](docs/proof-graph.yaml), [completion graph](docs/completion-proof-graph-2026-10-31.yaml)
and [source ledger](literature/SOURCES.md) preserve the supported infinite-centre,
filtered, intrinsic, crossed-product, semilocal-head, finite-stage, corner and
geometric packages. Their proofs and original verification scopes are unchanged.
The principal qualitative Stafford38/Global/Symplectic identities are already
unified at the supported scope; specialised fixed-source statements keep their
own quantifiers. Their value does not depend on first completing S.

The combined-witness argument keeps its earlier scoped model-audit record.
This wave adds complete written proofs with separate model review of the
fixed-I induction and module/witness consequences, and the bounded-matrix /
trace and ordinary source-minimum obstructions. The controller checked the additive exact sequence,
the primary-author normal-form import, its integral deduction, and the
regular-anchor representation screen. Categorical inputs retain their prior
evidence; the entire dossier is not re-certified. Link, source and graph
checks validate integration, not the universal mathematics.

No new Lean build, human-review completion or priority claim is made.
Previous checker totals and formal head `5c92c4d014bbe4148e024e345ef73b5fc60767c5`
are dated records, not fresh verification. The universal simple-ring and
prime-TA verdicts remain OPEN.


## 9. Executed division-coefficient repair (1 November 2026)

The concurrent results above remain at their original review scope. A separate
[centrally finite division-coefficient theorem](docs/centrally-finite-division-mixing-2026-11-01.md)
now proves the actual affine identity for R=D*G when D is finite-dimensional
over K=Z(D), the induced G-action on K is faithful, and R is right Noetherian.
The grading group is automatically amenable by the checked strong-rank theorem.
More generally amenability alone suffices without Noetherianity. For any fixed
separable maximal subfield L of D, H can be chosen in L; one H serves any finite
list of inputs. L need not be G-invariant. There is no infinite-centre,
characteristic, domainhood-of-R or quotient-dimension hypothesis in this producer.

This is an executed repair of the finite-algebra / integral-descent mechanism,
not a new name for the critical-source assumption. Split the coefficient
algebra, select H through its distinct separable eigenline embeddings using a
multiaffine minor, then descend a nonzero intersection with a one-dimensional
right D-coordinate space. Faithful field extension preserves that intersection;
division makes it the full coordinate line. The final U,V are reconstructed
in R. No ring scalar extension R tensor_K Omega, trace of a product, or
factorwise corner compression is assumed. The note explicitly reconstructs
both conditions of joint exchange from this independent producer.

**Counterexample filter change:** a right Noetherian crossed product with
CENTRALLY FINITE division coefficients and faithful action on their centre is
now a positive control. Centrally infinite coefficients, nonfaithful centre
actions, and rings without such a grading are not covered by this argument.
It does not assert that arbitrary simple Noetherian rings have these structures.
C-fin, D-inf, joint S and arbitrary-prime TA remain OPEN.

A written positive-characteristic calibration has centre F_4, coefficient
central degree three, and a regular principal quotient of dimension exactly
one. Its short certificate is verified in characteristic two; this particular
calibration also has a field-crossed-product description and is not claimed
as a previously uncovered ring. The general lemma does not require a Galois
or G-invariant maximal subfield. A quaternion/two-shift example additionally
has a verified noncentral affine source, four-term U and two-term V.

Verification: `python3 research/check_division_coefficient_mixing.py` passes
562 exact assertions, including two displayed scalar certificates, original
D-coordinate recovery, two sets of 216 associativity controls, and negative
controls for commuting Ha, reversing the action, corrupting U, and mistaking
a split rank-one element for a unit. These test specified finite identities,
not the universal theorem or infinite-ring hypotheses. The new proof has
SELF-AUDIT only: no independent model review, human review, Lean build, or
historical-priority claim. Primary inputs and exact remaining assumptions are
in Sections 8-9 of the note. Integration preserves the prior PLAN byte prefix
from `6a91f58637718fcfc8aeda943aef3f5175e20b3c`; earlier review claims do not
transfer to this additional result.
