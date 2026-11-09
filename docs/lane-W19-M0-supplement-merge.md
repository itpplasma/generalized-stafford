# W19-M0: noncentral merge multipliers from the second-source ideal

Task W19-M0, mode FALSIFY, 9 November 2026. Scope: the merge step of the core
descent ([core theorem](core-theorem.md) Section 4, steps 5-7) with a
noncentral left multiplier `c` in place of the central scalar `lambda`.
Self-audited, exact checker; no independent audit yet.

**Result.** At the A_2(Q) example where every central scalar fails
([colon transversality §4](colon-transversality-2026-11-01.md#4-mechanism-4-total-failure-of-a-good-merge-at-e--0)),
every multiplier `c` from the second-source ideal `Q = I + gbR` whose image is
nonzero succeeds. The reason is slot absorption on the supplement `Q/I`
(Proposition 1). It gives a descent only if `Q/I` has smaller dimension than
`R/I`, which never happens when `R/I` is critical (Proposition 2). Since the
open gap reduces to critical `R/I` (ledger EQ-1), this mechanism does not
reach the open cases.

The merge lemma with a noncentral `c` is not new as a statement: it is
Proposition 1(ii) of the [finite-centre interface](finite-centre-interface-2026-11-01.md#1-the-exact-interface-of-e1)
(ledger CF-23), and at `delta = 1` it is the step FS there, which is
equivalent to S itself (CF-21). This note only tests which multipliers
satisfy it.

## Notation

Right modules, products in displayed order. For a right ideal `I` write
`M = R/I` and `m_h = h + I` for `h` in `R`.

## 1. Supplement merge

**Proposition 1.** Let `R` be any ring, `I` a right ideal and `f, g, b` in
`R` with `fb` in `I`. Put `Q = I + gbR`, `Y = Q/I` and `y = m_{gb}`, and
assume `Q + fR = R`. If `r` in `R` satisfies `Y = (yr)(gb)R`, then for every
`c` in `Q` with `c - gbr` in `I` the element `f' = f + cg` satisfies
`I + f'R = R`.

*Proof.* The strategy is the slot absorption of the core's Lemma 6.2. Write
`c = i + gbr` with `i` in `I`; then `ig` is in `I`, so
`m_{f'} = m_f + (yr)g`. Since `fb` is in `I`,
`m_{f'} b = (yr)(gb)`, hence `m_{f'}R` contains `(yr)(gb)R = Y`. Then
`m_f = m_{f'} - (yr)g` lies in `m_{f'}R + Y = m_{f'}R`. Finally
`Q + fR = R` gives `M = m_f R + Y`, which lies in `m_{f'}R`. `[]`

No centre, Noetherian or dimension hypothesis is used. With `g = H_2 t` the
new source `f' = x + (H + cH_2)t` stays in the affine class. Every `c` in `Q`
also gives `Q + f'R = Q + fR`, so the top-stratum condition of the core step
holds automatically.

## 2. Why this is no descent in the open case

**Proposition 2.** In Proposition 1 the hypothesis is property C for the
module `Y` with tail `gb` (some element of `Y` times `gb` generates `Y`;
ledger EQ-1). If `R` is right Noetherian and `M = R/I` is critical with
`Y != 0`, then `Kdim Y = Kdim M`.

*Proof.* Every nonzero submodule of a critical module has the same Krull
dimension as the module ([MR] 6.2.10 and the definition of critical). `[]`

So in the critical case, Proposition 1 replaces property C for `M` by property
C for a submodule of the same dimension: it is an instance of the two-slot
merge of ledger CF-27 and UM-8, not a reduction. It gives a descent exactly
when `m_f R` has a supplement `Y` inside `M·(Rtb)` with `Kdim Y < Kdim M`,
which needs `M` not critical.

## 3. The A_2(Q) example

`R = A_2(Q)` with `[d_i, x_i] = 1`, `I = x_1(x_1-1)R + x_1x_2R`,
`f = 1 - x_1`, `g = x_2 + x_1 - x_1x_2`, `b = x_1`. Here
`R/I = R/x_1R ⊕ N` with `N = R/((x_1-1)R + x_2R)` simple, `Q = x_1R`,
`Q + fR = R` and `Y = Q/I ≅ N`. Since `Y` is simple, Proposition 1 applies to
every `r` with `yr != 0`.

| Multiplier `c` | Image of `cg` in `Y` | `I + (f + cg)R` |
| --- | --- | --- |
| `1, 2, -1, 1/3, 7` (central) | not of the form of Proposition 1 | proper |
| `gx_1`, `gx_1d_2`, `gx_1(d_1 + x_2)`, `3x_1(x_1-1)d_2 + gx_1`, `x_1` (all in `Q`) | nonzero | `R` |
| `d_1` (not in `Q`) | outside Proposition 1 | `R` |
| `x_1^2x_2` (in `I`) | zero | proper |

Checker: `Singular -q research/lane_W19_M0_check.sing` (right ideals through
the anti-automorphism `x -> x, d -> -d`, with a convention control); PASS.
`x_1` is of the form of Proposition 1, since `x_1 - gx_1` lies in `I`.
`d_1` is not in `Q`; its success is not explained here.

## Cycle record

```text
TASK / MODE / RESULT: W19-M0 / FALSIFY / scoped obstruction to an inference
CLAIM AND SCOPE: Proposition 1 (any ring); Proposition 2 (right Noetherian, critical R/I)
EVIDENCE: written proofs above; exact Singular check of the A_2(Q) example
FIRST GAP: property C for Y = Q/I with tail gb, where Kdim Y = Kdim R/I if R/I is critical
SURVIVING CONDITIONAL SUFFIX: a noncentral merge works whenever m_f R has a lower-dimensional supplement in M·(Rtb)
NON-CLAIMS: no obstruction to S, to the noncentral merge lemma in general, or to other choices of c outside Q
LEDGER: CF-48
NEXT DISTINCT ACTION: a critical near-example where central scalars fail, preferably with finite centre
```
