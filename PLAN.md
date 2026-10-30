# Generalized Stafford: live research state

Updated: 30 October 2026. Private repository; work on `main`.

This is the sole live status authority. The complete previous plan is
preserved byte-for-byte as [PLAN.history-through-2026-10-21.md](PLAN.history-through-2026-10-21.md)
(original blob `5616c2f74f5b06d25d1aa436107fe6277e759f94`, from commit
`011bb2cc75021d9dabff1bf10bf739f465bc1a3c`). Its detailed job ledger,
examples, source boundaries, applications and paused tracks remain evidence;
it is not a competing live plan. This checkpoint consolidates the stale
status paragraphs instead of silently overwriting their history.

## 1. Current objective and 30 October result

Establish a torsion-sensitive local-to-global generation theorem whose
cost is not automatically one-sided Krull dimension. General C1 is still
open. The immediate test is relative compression outside the simple-ring
setting, with exact hypotheses and a sharp application.

The requested research attempt produced
[Relative Stafford compression through full Ore denominators](docs/relative-full-ore-2026-10-30.md).
**Status: complete written proof candidate, self-audited only; not a new
independent model audit, not human-reviewed, not Lean-verified, and not an
established novelty claim.** The note develops the relative idea already
reported for RC_1/RC_2 in jobs 73/77, rather than claiming that idea is new.
The ignored job proof packets were not available during this attempt.

### Relative theorem A

Let R be right Noetherian with an infinite central field, and S a right Ore
denominator set of regular, full elements (R s R=R for s in S). If d in S
has finite integer Kdim(R/dR), then for every a in S and B in R,

    1 = d U + (B + H a) d V

has witnesses in R. The proof carries finite epic-germ tests. If all
principal S-quotients have finite integer dimension, finitely generated
S-torsion modules are cyclic and

    mu_(R S^-1)(M tensor_R R S^-1) <= mu_R(M)
                                  <= mu_(R S^-1)(M tensor_R R S^-1)+1.

The argument takes Gabriel quotients INSIDE the S-torsion category. Their
section modules are S-torsion by construction. Because R is not an object
of that category, F(R) is deliberately not used: source maps are epic
module germs. A new explicit subquotient proof of the mixed-anchor colon
bound keeps every quotient in the torsion category. These are the first
interfaces requiring independent audit.

### Local-centre theorem LC

For every nonzero commutative Noetherian local Q-algebra (C,m) of finite
Krull dimension and R=A_n(C), put

    kappa=C/m, A=A_n(kappa), D=Frac(A),
    z(M)=dim_D((M/Mm) tensor_A D).

The note derives, for every finitely generated right M,

    z(M) <= mu_R(M) <= z(M)+1.

The proof covers every finite n and every finite central dimension at once,
including singular/nonreduced C. In particular it covers all
k[t_1,...,t_m]_(t_1,...,t_m), not only m=1,2,3. For n>=1,
R^z direct_sum R/x_1R proves sharpness at every z>=0. At n=0 ordinary
Nakayama improves the result to equality.

The application checks S=R\mR: fullness by PBW coefficient extraction,
regularity through the m-adic layers, and Ore localizability by the
classical polycentral-prime theorem. Nakayama is used over R S^-1, NOT
over R. No flatness of M over C or generic openness of successful
corrections is assumed. Tails must belong to S; the central tail t gives
an explicit negative control.

**This does not prove global C1.** It does not glue different central
maximal ideals, remove noncentral prime links, settle all ordinal
strata, or solve comparison for arbitrary singular matrix inputs.

## 2. Evidence and completion gates

| Item | Status at this checkpoint | Remaining obligation |
| --- | --- | --- |
| Relative full-Ore theorem A | WRITTEN CANDIDATE; SELF-AUDITED | Independently reconstruct the restricted quotient category, epic-germ criterion, escape, second call and extraction. |
| Local-centre theorem LC | WRITTEN CONSEQUENCE OF A | Independently audit PBW fullness, Ore regularity/localizability, dimension finiteness, local residue ring, lifting and sharpness. |
| Exact finite regressions | PASSED: 1,052 assertions | These check identities and examples, not abstract categories or universal correctness. |
| New Lean implementation | NOT STARTED | Implement only in generalized-stafford-formal after the written audit; existing formal statements do not cover nonsimple relative R. |
| New semantic correspondence | OPEN | Independent concrete definitions of S-torsion, full denominator sets, local-centre Weyl algebras and residue rank. |
| Novelty/priority | OPEN | Compare the relative statement and local-centre count against Stafford/Robson, general generator bounds and differential-operator literature. |
| Human review | OPEN | No human or editorial acceptance is inferred. |
| Publication/Palomar | DEFERRED | No submission, release or registration authorized/performed. |

Run `python3 research/check_relative_full_ore.py`. The code uses only the
standard library and exact rational/PBW arithmetic. The tracked
[receipt](research/relative-full-ore-results-2026-10-30.json) records hashes,
seed, command and counts. Coverage includes coefficient extraction,
shifted/affine certificates, module recovery, an independent differentiation
cross-check of PBW multiplication, colon subquotients and activated pencils.
A fixed matrix example deliberately has quotient lengths 1,1,2: the
colon maximum is for Krull dimension, not composition length.

## 3. Next work, in order

1. **Try to break A before enlarging it.** Reconstruct Sections 2--5 of the
   note in a fresh context. In particular check that quotient-category
   subobjects lift inside T_S, that epic germs detect all simple quotients,
   and that no ambient regular object or exact section functor has slipped
   into the proof. If one implication fails, record the first gap and
   reopen A, B and LC rather than retaining their endpoint claims.
2. **Audit the concrete adapter and priority.** The original Smith paper
   and the relevant generator literature need inspection. Passman 1982,
   Lemma 1.4(i), was read in full context and page-inspected for the Ore
   input. Goodearl--Lenagan's 1983 abstract confirms the applicable
   dimension problem; the proof needs only the classical coarse filtered
   inequality. Do not claim these classical inputs as contributions.
3. **Formalize the relative producer and LC.** Keep R merely right
   Noetherian; make regularity, fullness, the S constraint on every tail,
   finite principal-quotient dimension and the infinite field explicit.
   The transfer from actual module germs to the restricted categorical
   proof needs its own correspondence audit. No modification of the formal
   repository was made in this research checkpoint.
4. **Move to semilocal/global centres, not another local dimension.**
   Determine whether finitely many local-centre choices can be retained
   simultaneously, and identify the precise global obstruction. Test
   projective complements, nonflat central presentations, and the previous
   disjoint-good-locus examples. Local LC by itself is not a Forster--Swan
   gluing theorem. A useful next theorem must retain integral modules and
   prescribed data, not just Goldie ranks.
5. **Return to C1 with a stated relative interface.** Produce a genuine
   prime-stratum fusion theorem (or a counterexample and corrected
   invariant). Distinguish nonlocal-centre patching from noncentral links
   and from the unresolved non-Morita simple-ring compression input.

## 4. Existing proved/formal scope: unchanged

The [formal PLAN](https://github.com/itpplasma/generalized-stafford-formal/blob/main/PLAN.md)
was re-read on 30 October and remains dated 21 October. Its evidence is
reported here, NOT re-executed or extended by this attempt.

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

The original dossier [docs/proof.md](docs/proof.md) and
[docs/proof-graph.yaml](docs/proof-graph.yaml) retain their baseline scope.
The new relative argument is a separate candidate with dependencies written
in its note; the old graph is not silently treated as its formal proof map.
Stafford38 and its prescribed-source result stay independent and unchanged.

## 5. The full programme remains open

C1 asks for a torsion-sensitive generation bound controlled by two-sided
prime data rather than automatically by one-sided Krull dimension. The
strict-count and sharper rounding variants, their classical fully bounded
branches and the Goldie-torsion counterchecks are preserved in
[the frontier note](docs/two-sided-dimension-frontier.md) and the history.
LC is a sharply scoped nonsimple application, not a proof of universal C1.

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
No background workers or scheduled continuation are asserted.

## 6. Publication and interpretation

The candidate principle now has a concrete formulation to test:

> Over a finite-dimensional Noetherian obstruction theory, torsion killed
> by full Ore denominators can be absorbed in one extra generator. In
> local-centre Weyl families, that excess is independent of the centre's
> dimension and is sharply necessary.

Only independent mathematical validation and a primary-source priority
audit can turn this candidate into an established new principle. General
nonlocal and noncentral gluing is still the summit, not a completed result.
