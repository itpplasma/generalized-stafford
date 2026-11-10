# Closed shifts of x and the affine identity at x + gamma

In the Nagata differential ring T, the fixed-ideal theorem, and hence the
prescribed affine identity for every nonzero tail and every offset, holds at
`x + gamma` for every gamma of the form `sum_i beta_i g_i(z_1)` with `beta_i`
in the tail ring `C_b` and `g_i` rational functions of `z_1` regular at zero.
More generally the identity at `x + gamma_0` implies it at `x + gamma_0 + gamma`
whenever `eta(gamma)` is a `z_1`-derivative of an element of C. The proof is an
automorphism of T that shifts x by gamma, combined with the regular-point window
of [W9-T](lane-W9-T-regular-window.md). This supersedes the polynomial case
([W18-T3](lane-W18-T3-shifted-x.md), PR-56).

10 November 2026. Task W18-T4-closed-shifts, mode DISCOVER. Independent
proof-audit (W18-T4-R, at commit 3849f54): mathematics of Lemmas 1-2,
Theorem 3 and Corollary 4 PASS, with an independent check of Lemma 1 in the
Ore normal form of T; REPAIR of citations, of the statement of Corollary 4 and
of the scope section, applied. The automorphism family of Lemma 1 already
appears in [W8-T, Section 4](lane-W8-T-euler-window.md) (non-isomorphism
paragraph). No formalization or novelty claim.

## 1. Notation and inputs

Use the rings of [W15-T, Section 1](lane-W15-T-invariant-ideals.md) with
`b = theta'`: `T = A[x; epsilon]`, `A = C[b; eta]`, where epsilon is extended to
A by `epsilon(b) = 0`; `[x, c] = epsilon(c) = partial_1 c`, `[b, c] = eta(c)` for
c in C, `[x, b] = 0`. `C_b = C cap ker(epsilon)` and `S_1 = C_b[theta'; delta]`
as in [W6-T](lane-W6-T-localization-transfer.md); on `C_b`, eta equals delta,
and `eta(z_1) = 0`. Put `L = Q[z_1]_(z_1)`, the rational functions of z_1
regular at zero; `L subset C` and `C_b L subset C` (W9-T, proof of Theorem 4.1(a)).
*Fixed-I at dT* means: every f in T and every nonzero t in T admit H in T with
`dT + (f + Ht)T = T`.

* (W6) W6-T, Theorem 4.2: fixed-I at xT.
* (W9) W9-T, Theorem 3.1 together with steps (a) and (c) of the proof of
  Theorem 4.1: if `g_1, ..., g_s` in L satisfy
  (H_res) *no nontrivial Q-linear combination of the g_i is the derivative of an
  element of Q(z_1)*,
  and `beta_1, ..., beta_s` lie in `C_b`, then fixed-I holds at
  `(x + sum beta_i g_i)T`. Step (b) of that proof checks the hypotheses of
  Theorem 3.1 for arbitrary `beta_i` in `C_b` (they commute, and `ad_{beta_i}`
  is locally nilpotent on S_1); steps (a) and (c) use only `g_i` in L.
* (W8) [W8-T](lane-W8-T-euler-window.md), Theorem 4.1: fixed-I at
  `(x + beta (z_1 - c)^{-1})T` for beta in `C_b` and c in `P_b \ {0}` (the
  audited scope; the note states it for c in `C_b` with `z_1 - c` in E, a
  version not separately audited).

## 2. The automorphism

**Lemma 1.** Let gamma and h lie in C with `epsilon(h) = eta(gamma)`. There is a
ring automorphism `phi` of T that fixes C and satisfies `phi(x) = x + gamma` and
`phi(b) = b + h`.

*Proof.* The images satisfy the defining relations of the iterated Ore
extension, and the same construction with `-gamma, -h` inverts it.

A = C[b; eta] is the Ore extension, so a ring map out of A is determined by the
identity on C and an image b' of b with `b'c - cb' = eta(c)`; `b' = b + h`
qualifies because C is commutative. This gives `psi : A -> T`. T = A[x; epsilon],
so psi extends to T once `x' = x + gamma` satisfies
`x' psi(a) - psi(a) x' = psi(epsilon(a))` for all a in A. The set of a with this
property is a subring, so it suffices to check generators:

```
[x + gamma, c]     = epsilon(c)                                   (c in C),
[x + gamma, b + h] = [x, h] + [gamma, b] = epsilon(h) - eta(gamma) = 0 = psi(epsilon(b)).
```

Here `[x, b] = [gamma, h] = 0`. The map `phi'` built from `-gamma, -h` (which
satisfy the same equation) fixes C, gamma and h, so `phi' phi` and `phi phi'`
fix the generators C, b, x. QED.

**Lemma 2.** If `phi` is a ring automorphism of T and fixed-I holds at dT, then it
holds at `phi(d)T`, and the affine identity holds at `phi(d)`.

*Proof.* Given f and nonzero t, apply fixed-I at dT to `phi^{-1}(f)` and
`phi^{-1}(t)` and apply phi. The affine identity follows from fixed-I with
`f = B phi(d)`, `t = a phi(d)`, which is nonzero because T is a domain
([W15-T, Section 1](lane-W15-T-invariant-ideals.md)). QED.

## 3. The theorem

**Theorem 3.** Let `gamma = sum_{i=1}^s beta_i g_i` with `beta_i` in `C_b` and
`g_i` in L. Then fixed-I holds at `(x + gamma)T`, and for every nonzero a and
every B in T there is H with `1 in (x+gamma)T + (B + Ha)(x+gamma)T`.

*Proof.* Split the span of the `g_i` into exact derivatives and a complement
satisfying (H_res); the exact part is removed by Lemma 1 and the rest is (W9).

Let U be the Q-span of the `g_i` in L and `U_0` the subspace of elements of U
that are derivatives of elements of `Q(z_1)`. If `f' ` lies in L for f in
`Q(z_1)`, then f lies in L: a pole of order k >= 1 at zero would give f' a pole
of order k+1. Choose `f_1, ..., f_a` in L with `f_1', ..., f_a'` a basis of `U_0`,
and `g'_1, ..., g'_m` completing it to a basis of U. A Q-combination of the
`g'_k` that is a derivative lies in `U_0` and in the span of the `g'_k`, hence
is zero: the `g'_k` satisfy (H_res). Rewriting each `g_i` in this basis gives

```
gamma = gamma_ex + gamma_res,   gamma_ex = sum_j c_j f_j',   gamma_res = sum_k beta'_k g'_k,
```

with `c_j, beta'_k` in `C_b`. Since `eta(z_1) = 0` and eta equals delta on `C_b`,
`eta(gamma_ex) = sum_j delta(c_j) f_j' = epsilon(h)` for
`h = sum_j delta(c_j) f_j` in C (epsilon kills `C_b`). Lemma 1 gives phi with
`phi(x) = x + gamma_ex`; phi fixes C, so `phi(x + gamma_res) = x + gamma`.
Fixed-I holds at `(x + gamma_res)T` by (W9) if `m >= 1`, and by (W6) if `m = 0`.
Lemma 2 transfers it to `(x + gamma)T`. QED.

**Corollary 4.** Let gamma_0 lie in C and let fixed-I hold at `(x + gamma_0)T`, for instance by Theorem 3
or (W8), and let gamma in C satisfy `eta(gamma) in epsilon(C)`. Then fixed-I and
the affine identity hold at `x + gamma_0 + gamma`. This applies in particular to
every gamma in `epsilon(C)` (because `[epsilon, eta] = 0`) and to every gamma in
C killed by eta.

*Proof.* Lemma 1 with h chosen by `epsilon(h) = eta(gamma)`, and Lemma 2;
phi fixes `gamma_0`. For gamma = epsilon(g), take h = eta(g); for
`eta(gamma) = 0`, take h = 0. QED.

## 4. Scope

1. Theorem 3 contains PR-56 (polynomials in z_1 over `C_b`) and W9-T
   Theorem 4.1 (`g_i = 1/(z_1 - p_i)`, distinct `p_i` in Q \ {0}), and extends
   the latter to arbitrary `g_i` in L (higher-order poles, poles at irrational
   algebraic points, any Q-span), so the window's application to T no longer
   needs (H_res).
   All these anchors have quotient dimension at least omega
   ([theta'-free anchors](lane-W18-T2-b-free.md), FA-18).
2. What remains among the coefficient-only residues `x + gamma`, gamma in C, is
   the part of gamma that is not exact and whose poles depend on tail variables
   beyond the single pole of (W8), for example
   `x + z_3 (z_1 - z_2)^{-1} + z_5 (z_1 - z_4)^{-1}`, and denominators such as
   `1 + z_1 z_2`, whose zero `z_1 = -1/z_2` does not lie in `C_b`. The window of
   W9-T needs the pole functions `g_i` in L, that is, poles at points
   independent of the tail variables, and the Euler window of W8-T is centred
   at one pole. For the example, `eta(z_5 (z_1 - z_4)^{-1})` contains
   `(1+z_6)(z_1 - z_4)^{-1}`, which has no rational z_1-antiderivative, so
   Corollary 4 does not reach it from W8-T.
3. Lemma 1 also moves anchors that contain theta'. For gamma, h in `C_b L`
   (the case of Theorem 3) it maps the families PR-53 to PR-55 into themselves.
   For general gamma in C (Corollary 4) it does not: with
   `g = 1/(1+z_1 z_2)`, `gamma = epsilon(g)`, `h = eta(g)`, the image of the
   PR-55 anchor `b + x^2` has x-coefficient `-2 z_2 (1+z_1 z_2)^{-2}`, outside
   `C0`. S transfers to such images by Lemma 2, and the quotient dimension is
   preserved because phi carries submodules of `T/dT` bijectively to
   submodules of `T/phi(d)T`.
4. No statement about E2: the method is a symmetry of one testbed.

Oracle: [research/lane_W18_T4_check.py](../research/lane_W18_T4_check.py)
checks Lemma 1's relations in an operator model for exact shifts with
denominators in L and a mixed-denominator test coefficient, the decomposition
of one gamma into exact and residue parts, and, as a control, that the residue
part has only a logarithmic antiderivative.

```text
TASK / MODE / RESULT: W18-T4-closed-shifts / DISCOVER / theorem, audited (REPAIR applied)
CLAIM AND SCOPE: fixed-I and S at x + sum beta_i g_i(z_1), beta_i in C_b, g_i in
  Q[z_1]_(z_1); and at x + gamma_0 + gamma whenever gamma_0 in C, fixed-I holds at x + gamma_0
  and eta(gamma) lies in epsilon(C)
EVIDENCE: automorphism of T (Lemma 1); W9-T Theorem 3.1 with (H_res) after
  splitting off the exact part; W6-T, W8-T; lane_W18_T4_check.py PASS
FIRST GAP: none within the stated scope
SURVIVING CONDITIONAL SUFFIX: none
NON-CLAIMS: several tail-dependent poles; denominators whose zeros are not in
  C_b; E2 not removed
LEDGER: PR-58 (supersedes PR-56)
NEXT DISTINCT ACTION: residues with several tail-dependent poles (a new window)
```
