# Generalized Stafford: live research state

Updated: 30 October 2026. Private repository; work on `main`.

This is the sole live status authority. The complete previous plan remains
in [PLAN.history-through-2026-10-21.md](PLAN.history-through-2026-10-21.md)
(original blob `5616c2f74f5b06d25d1aa436107fe6277e759f94`, from commit
`011bb2cc75021d9dabff1bf10bf739f465bc1a3c`). Its results, source boundaries
and paused tracks remain evidence, not a competing live plan.

## 1. Current objective and 30 October results

Seek a simpler proof of a more general relative basic-element theorem:
compress full-denominator torsion in a fixed generator slot, then account
sharply for gluing across prime strata. The two-sided-spectrum generation
conjecture C1 remains open.
The aim is an independently useful mechanism, not another list of simple
algebras satisfying the same Stafford identity.

Chris accepts the written candidates as working premises for discovery.
Research on simplification and gluing proceeds alongside independent
validation and priority checks; those checks still gate promotion, not
exploration. No formal, semantic, human-review or originality evidence is
inferred from this working premise.

The current relative argument is
[Relative Stafford compression through full Ore denominators](docs/relative-full-ore-2026-10-30.md).
**Status: complete written proof with an independent mathematical model
audit of Sections 2--6, including theorem A and its generator consequence.
Not human-reviewed, Lean-verified or an established novelty claim.**
The audit covers the restricted quotient categories, source selection,
colon bound, finite fixed-anchor induction, torsion cyclicity and generator
lifting. It does not audit Section 7's concrete Weyl adapter. The argument
develops an earlier relative-compression idea; unavailable earlier proof
packets are not evidence for this audit.

### Relative theorem A

Let R be right Noetherian with an infinite central field, and S a right Ore
denominator set of regular, full elements (R s R=R for s in S). If d in S
has finite integer right Krull dimension Kdim(R/dR), then for every a in S
and B in R,

    1 = d U + (B + H a) d V

has witnesses in R. Write mu_R(M) for the least number of right generators
of M. The proof carries finite epic-germ tests. If all
principal S-quotients have finite integer dimension, finitely generated
S-torsion modules are cyclic and

    mu_(R S^-1)(M tensor_R R S^-1) <= mu_R(M)
                                  <= mu_(R S^-1)(M tensor_R R S^-1)+1.

Gabriel quotients and their section modules stay inside the S-torsion
category. R is not an object there, so F(R) is not used: source maps are
epic module germs. An explicit subquotient proof of the mixed-anchor colon
bound keeps its quotients S-torsion. These interfaces are included in the
independent core audit.

### Local-centre theorem LC

For every nonzero commutative Noetherian local Q-algebra (C,m) of finite
Krull dimension, let R=A_n(C) be the Weyl algebra on n pairs and put

    kappa=C/m, A=A_n(kappa), D=Frac(A),
    z(M)=dim_D((M/Mm) tensor_A D).

The note derives, for every finitely generated right M,

    z(M) <= mu_R(M) <= z(M)+1.

The proof covers every finite n and every finite central dimension at once,
including singular/nonreduced C. In particular it covers all
k[t_1,...,t_m]_(t_1,...,t_m), not only m=1,2,3. For n>=1,
R^z direct_sum R/x_1R proves sharpness at every z>=0. At n=0 ordinary
Nakayama improves the result to equality.
The finite-dimensional qualification on local C is redundant by the
[local dimension theorem](https://stacks.math.columbia.edu/tag/00KQ);
removing it would simplify the statement, not extend its scope.

The application checks S=R\mR: fullness by Poincare--Birkhoff--Witt (PBW)
coefficient extraction,
regularity through the m-adic layers, and Ore localizability by the
classical polycentral-prime theorem. Nakayama is used over R S^-1, NOT
over R. No flatness of M over C or generic openness of successful
corrections is assumed. Tails must belong to S; a central nonunit tail
gives an explicit negative control.

### Global-centre Weyl generation

[Primitive Weyl localization and global generation](docs/primitive-ore-generation.md)
now gives the global bound for every nonzero commutative Noetherian
Q-algebra C of finite Krull dimension and every finitely generated right
M over R=A_n(C). For each maximal ideal m put

    D_m=Frac(A_n(C/m)),
    z_m(M)=dim_(D_m)((M/Mm) tensor_(A_n(C/m)) D_m),
    j=dim MaxSpec(C).

Here j is the dimension of the maximal spectrum with its Zariski topology,
not the length of chains of maximal ideals. Then

    sup_m z_m(M) <= mu_R(M) <= sup_m z_m(M)+j+epsilon_n,
    epsilon_0=0,    epsilon_n=1 for n>=1.

For n=0 the fibre count is dim_(C/m)(M/Mm), and the result is classical
Forster--Swan. For n>=1 the derivation uses relative theorem A's generator
consequence. The Weyl-specific localization and the global composition
have independent mathematical model audits; A itself retains its status
above. This is not new Lean, human-review or originality evidence.

The proof uses classical generation after an explicit localization.
An element is primitive when its PBW coefficients generate the ideal C.
Separating PBW supports by right multiplication produces one such element
in any right ideal whose collective coefficients generate C. These
primitive elements form a regular full Ore set S, independently of A
and without requiring finite Krull dimension of C. For T=RS^(-1), every
primitive factor is D_m, and its J-primes (prime intersections of maximal
ideals) correspond to those of C and are completely prime. The classical
Warfield generator estimates in Goodearl's stated generality apply to T;
relative compression adds one generator on return to R.

This also proves sharp semilocal generation with j=0 for any finite number
of central maximal ideals. No central flatness of M is assumed. Write
J-Spec(C) for the primes that are intersections of maximal ideals and
Jdim for the supremum of the numbers of strict inclusions in their chains.
Thus Jdim(C)=j; the global-centre proof identifies these chains with chains
of irreducible closed subsets of MaxSpec(C). For n>=1 the
support-sensitive refinement is

    mu_R(M) <= 1 + sup_{p in J-Spec(C), z_p(M)>0}
                         [z_p(M)+Jdim(C/p)],

where z_p(M)=dim_(D_p)(M tensor_R D_p),
D_p=Frac(A_n(Frac(C/p))), and the empty supremum is zero.
If all maximal-fibre ranks vanish, M is cyclic, even for a nonlocal centre.
The n=0 case retains the sharper classical bound above.

### Global-centre quantum-torus generation

[Global generation for quantum tori over a Noetherian centre](docs/quantum-centre-generation.md)
transports the same mechanism to a second family. Let k be any infinite
field, C a nonzero commutative Noetherian k-algebra, and
R=C^sigma[Z^d] for finite d>0. Here sigma is a fixed normalized scalar
2-cocycle with values in k*, and its commutator bicharacter
beta(a,b)=sigma(a,b)/sigma(b,a) is nondegenerate: if beta(a,b)=1 for all
b, then a=0. The cocycle values do not vary over Spec(C).

For any such C, primitive elements (those whose monomial coefficients
generate C) form a regular full Ore set, without a finite Krull-dimension
assumption. For the generator theorem assume dim C is finite and put

    D_p=Frac(Frac(C/p)^sigma[Z^d]),
    z_p(M)=dim_(D_p)(M tensor_R D_p),
    j=dim MaxSpec(C).

For every maximal ideal m of C, z_m is the corresponding closed-fibre
rank. Every finitely generated right M satisfies

    max_m z_m(M) <= mu_R(M) <= max_m z_m(M)+j+1,
    mu_R(M) <= 1 + sup_{p in J-Spec(C), z_p(M)>0}
                         [z_p(M)+Jdim(C/p)].

The empty supremum is zero. Vanishing of all maximal-fibre ranks makes
M cyclic. Semilocal C gives the sharp interval from max_m z_m to that
number plus one, including every nonnegative rank. No central flatness
is assumed, and the result includes positive characteristic.

The written adapter has an independent mathematical model audit.
Diagonal conjugation extracts coefficients; right monomial translation
separates finite supports. The remaining localization and classical
Warfield--Goodearl generation steps are the same as for Weyl algebras,
with relative compression supplying one reconstruction generator.
This does not cover parameters varying into roots of unity or degenerate
bicharacters, where the simple domain fibres used here can disappear.

**Universal C1 remains open.** The two families handle arbitrary central
geometry under their stated hypotheses; neither establishes noncentral
prime-stratum compatibility, all-ordinal descent or marked comparison.

## 2. Evidence and completion gates

| Item | Status at this checkpoint | Remaining obligation |
| --- | --- | --- |
| Relative full-Ore core, Sections 2--6 | INDEPENDENTLY MODEL-AUDITED WRITTEN PROOF | Human review, Lean implementation, semantic correspondence and priority remain open; the concrete adapter has separate evidence. |
| Primitive Weyl localization | INDEPENDENTLY MODEL-AUDITED WRITTEN PROOF | Classical polycentral localization is an attributed input; no Lean, human-review or novelty claim. |
| Local/semilocal and global-centre Weyl generation | INDEPENDENTLY MODEL-AUDITED CONSEQUENCES OF A | The relative core and these applications have distinct model audits; formal verification, human review and priority remain separate. |
| Fixed-parameter quantum-torus localization and global generation | INDEPENDENTLY MODEL-AUDITED WRITTEN PROOF | Any infinite base field; retain fixed scalar nondegenerate cocycle. Human review, Lean, semantic correspondence and priority remain separate. |
| Direct controlled lifting with finite higher quotient | INDEPENDENTLY MODEL-AUDITED PARTIAL RESULT | Construct the correction when the higher quotient is non-Artinian. |
| Exact finite regressions | PASSED: 1,052 assertions | These check identities and examples, not abstract categories or universal correctness. |
| New Lean implementation | NOT STARTED | The core written audit now permits scoped implementation in generalized-stafford-formal; existing formal statements do not cover nonsimple relative R. |
| New semantic correspondence | OPEN | Independent concrete definitions of S-torsion, full denominator sets, local-centre Weyl algebras and residue rank. |
| Novelty/priority | OPEN | Compare relative compression and its global-centre consequences against Stafford/Robson and the exact classical generator literature. Imported Warfield--Goodearl gluing is not new. |
| Human review | OPEN | No human or editorial acceptance is inferred. |
| Publication | DEFERRED | No submission, release or registration authorized/performed. |

Run `python3 research/check_relative_full_ore.py`; the tracked
[receipt](research/relative-full-ore-results-2026-10-30.json) records its
exact rational/PBW checks, command and counts. These include coefficient
extraction, certificates, module recovery, independent PBW multiplication,
colon subquotients and activated pencils. A matrix negative control has
quotient lengths 1,1,2: the colon maximum concerns Krull dimension, not length.

## 3. Active frontier after central-family generation

The global Weyl benchmark and its fixed-parameter quantum-torus transport
are now written consequences of relative compression. The remaining simplification problem requires a direct
improvement step that does not hide that theorem in an assumption.

### Direct controlled lifting

Keep R,S as in A and fix d in S with finite Kdim(R/dR). For every a in S,
f=B+Ha in R satisfying a finite admissible test list, and
e=Kdim(R/I)>=0 with I=dR+fdR, seek g in Ra and L in S such that

    fdL in dR,    Q=dR+gdLR,    Kdim(R/Q)<=e,

and q_I gdL is epic in the e-th Gabriel quotient of S-torsion modules;
q_I is the canonical source germ for R/I. A subsequent pencil f+lambda g
must retain the prescribed tests.
[Direct controlled lifting](docs/controlled-lifting-frontier.md) now
constructs g,L without invoking A when F_(e+1)(R/dR) has finite length;
F_alpha is the Gabriel quotient killing dimensions below alpha. This
condition holds if Kdim(R/dR)<=e+1, including ordinal e under the stated
quotient machinery. Two simultaneous finite source tests supply exactly
the colon and activated-pencil input, preserving the affine tail and
old tests.

The same note gives an A_3 example with simple residual R/I but
non-Artinian F_1(R/dR). Thus finite higher length is not automatic, even
under the existing finite-dimensional hypotheses.
**First gap:** directly construct g,L with the dimension bound and epic
top germ when this higher quotient is non-Artinian. Section 5 of A still
uses a second recursive Stafford call there. A finite critical filtration
at the ambient top does not close this lower-cutoff gap.

Invoking the full affine theorem A is circular as a simplification:
choose fdT in dR, L=Tad and a'=adTa; A at offset zero and tail a'
already supplies g with Q=R. The new lemma must avoid that invocation.
Well-founded minimality can replace finite induction only conditionally.
An ordinal extension needs an invariant detecting zero, the exact-sequence
maximum bound, and finite top tests detecting strict descent, including
at limit levels. Well-foundedness alone supplies none of these; composition
length does not satisfy the needed maximum bound.

### Transport the mechanism beyond these central families

The former semilocal and global-centre benchmark is closed by the
localization in Section 1, not by assuming local tuples glue. It preserves
a global free-source generator count. Classical Warfield--Goodearl
generation supplies the geometric cost; no new general excision theorem
has been proved.

The reusable sufficient conditions are now explicit: a regular full Ore
set with principal quotients of finite integer Krull dimension, and a localized ring
with Artinian primitive factors, generic regularity on its J-primes and
a controlled J-dimension. Verify these conditions in structural classes
rather than treating the desired generator bound as a hypothesis.
The fixed-parameter quantum-torus adapter now verifies these conditions
in a second family, using the same content, extraction and support-shift
mechanism. Generalizing the conclusion requires checking these structural
conditions, not merely listing more simple fibres.

Next, test a genuinely noncentral prime spectrum and determine which
compatibility condition lets this localization mechanism survive, or
produce a counterexample repairing C1. A test using Lorenz's simple-ring
constructions is in progress; no outcome is part of the written result yet. Marked free sources and projective
complements remain separate data; ordinary generator counts do not settle
anchored comparison. The Weyl--cusp kernel, nonflat specialization and
disjoint successful parameter sets remain falsifiers for proposed stronger
gluing statements.

Do not infer semilocality or radical containment for every central
localization of T from its closed division-ring fibres. Swan's weaker
central-localization criterion need not hold there. The successful bridge
uses the primitive-factor and J-prime structure required by Goodearl.

### Validation and integration alongside discovery

The relative core audit is complete; do not repeat it without changed
premises. Preserve its Sections 2--6 scope alongside the independent
localization, global-composition and partial-lifting audits. Next checks
concern new structural adapters and faithful integration, followed by
scoped formal implementation and its separate semantic correspondence.
The supplied Warfield original has been read: its stronger standing
hypotheses cannot replace Goodearl's explicit extension. Imported
localization, generation and filtered-dimension arguments retain their
attribution.
Record the first failed implication and reopen its descendants while
preserving valid work. Formalize an audited argument only in
generalized-stafford-formal, with a separate semantic correspondence audit.

Continue autonomous proof, falsification and repair attempts toward a
sharp structural theorem. Commit and push completed mathematical
checkpoints regularly: proofs, exact counterexamples, repaired statements
or a newly isolated first gap. Keep scratch and process logs untracked.
Marked rank-sensitive comparison remains a separate theorem and need not
block landing a substantial generation theorem. Publication is not
authorized by this research instruction.

## 4. Existing proved/formal scope: unchanged

The [formal PLAN](https://github.com/itpplasma/generalized-stafford-formal/blob/main/PLAN.md)
was re-read on 30 October and remains dated 21 October. Its existing
evidence is reported here without claiming a new execution or extension.

- The commutative-symbol affine theorem, both orientations and recorded
  module consequences have native build/axiom evidence. The actual
  associated graded is a commutative Noetherian domain of finite Krull
  dimension; connectedness and finite-dimensional pieces are not required.
- Conditional projective width over bilateral Ore domains assumes scalar
  S1 and gives floor(n/r)+1 terms, including rank two in M_3. The condition
  must not be dropped. Independent semantic/human review remains open.
- The fixed-anchor package has finite-deviation and DevLEOmega endpoints
  for simple right Noetherian DOMAINS and actual module-germ tests. This
  does not cover the nonsimple full-denominator theorem in Section 1.
- The formal ledger reports 87 declaration audits and 21 source-map
  cards. These are existing, scoped results, not new verification receipts.
- Central-finite symbols, general weighted/categorical localization,
  crossed products, concrete geometric adapters and constructive Weyl
  algorithms retain their separately recorded written/formal boundaries.

The dossier [docs/proof.md](docs/proof.md) and
[docs/proof-graph.yaml](docs/proof-graph.yaml) retain their baseline scope;
the relative candidate states its own dependencies. Stafford38 and its
prescribed-source result stay independent and unchanged.

## 5. The full programme remains open

C1 asks for a torsion-sensitive generation bound controlled by two-sided
prime data rather than automatically by one-sided Krull dimension. The
strict-count and sharper rounding variants, their classical fully bounded
branches and the Goldie-torsion counterchecks are preserved in
[the frontier note](docs/two-sided-dimension-frontier.md) and the history.
The global-centre Weyl and fixed-parameter quantum-torus theorems are
nonsimple central-spectrum cases, not a proof of universal C1.

U asks for sharp affine anchored comparison over arbitrary simple
bilateral Noetherian rings, beyond integral Morita partners of S1 domains.
Singular tails, integral reconstruction and marked projective complements
remain real obstructions. The conditional formal theorem is not universal U.

C2's original free-anchoring claim is refuted by the explicit idempotent
in M_2(A_1(Q)); the repaired comparison question remains separate. C3's
intrinsic local-to-global obstruction/reconstruction programme, the
semiclassical pole-order direction and the reported quantization-simplicity
work retain their precise historical evidence levels. None is promoted here.

All-ordinal descent beyond the existing finite-principal-quotient/Omega
scope, higher-dimensional finite-centre source selection, useful general
algorithms and sharp complexity bounds remain open. The prior literature
ledger, constructive work, physics-facing proposals and inversion-problem
boundaries are preserved in the history and linked tracked documents.

## 6. Publication and interpretation

The candidate principle is:

> Full-denominator torsion costs one generator to reconstruct. A suitable
> full Ore localization exposes a separate classical geometric generation
> problem. In Weyl and fixed-parameter quantum-torus families, the
> geometric cost is the maximal central spectrum's dimension, and the
> reconstruction cost is sharp semilocally.

The current synthesis composes relative compression with classical
Warfield--Goodearl generation after an explicit primitive localization.
It recovers sharp semilocal results and global Weyl and quantum-torus
bounds in one mechanism. Simplifying compression itself and extending the mechanism
to noncentral strata remain mathematical tasks. Human review, formal
verification with semantic correspondence and a primary-source priority
audit remain necessary for an established new principle; no landmark or
universal C1 claim is made.
