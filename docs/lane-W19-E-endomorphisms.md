# W19-E: endomorphisms of R/dR at the CF-42 instance

Task W19-E, mode DISCOVER, 10 November 2026, packet P-C1. Independent
proof-audit (task W19-E-R, at commit a1c08ad) of Sections 1-3 with the checker:
REPAIR, one false supporting sentence in Lemma 1.1 (`R/dR` is not free over
`T`, because `1+z` is not a unit), replaced below by the auditor's argument;
all other steps PASS. Remark 3 and the repaired Lemma 1.1 passed a scoped
re-audit at commit ebc1ae7 (wording repairs applied). Checker:
`python3 -I research/lane_W19_E_check.py` (17 exact checks, PASS).

**Question.** Theorem E of [W19-M](lane-W19-M-noncentral-merge.md) proves
prescribed affine cyclicity `G(N)` for a 1-critical module `N` from a commutative
ring `Lambda` of endomorphisms whose action on functionals to simple quotients is
wide (infinite span) or scalar (few residue classes). With finite `Lambda` it
gives nothing beyond the finite-head case. This note computes the endomorphism
rings at the named open instance of the testbed `R_P` (ledger CF-42).

**Results.** Let `R = R_P` with `P = [[2,1],[1,1]]`, any prime `p`, and
`d = w^2 + w(u_1 - 3 - z) + 1 + z`.

1. *Theorem 1.* `End(E_d) = F_p`, where `E_d = R_D/dR_D` over the localization
   `R_D = Frac(T)[w^{±1};alpha]`.
2. *Corollary 2.* `End_R(N) = F_p` for every nonzero submodule `N` of `R/dR`.
   Hence no simple quotient of such `N` is wide for any `Lambda ⊆ End_R(N)`,
   and Theorem E applies to `N` only when `N` has fewer than `p` simple
   quotients, each with a one-dimensional `Hom`. Such an `N` has finite head,
   so `G(N)` already follows from (A2) of W19-M.

3. *Remark 3.* Every subquotient `N_1/N_2` of `R/dR` with `N_2 != 0` already
   satisfies `G` by the finite-length transfer of W6-H (audited at PR-7 review
   level), without Theorem E.

So at `d`, Theorem E, directly or through W19-M Corollary 2.1, gives no input
beyond (A2) for finite-head modules: the endomorphism pencil adds nothing at
this instance. Nothing is claimed about
the affine identity at `d`.

## 0. Notation and inputs

Conventions are those of W19-M, Section 3.1. `K = F_p(mu_1,mu_2)`,
`C = K[u_1^{±1},u_2^{±1}]`, `T = C[z^{±1};theta]` with `z c = theta(c) z` and
`theta(u_i) = mu_i u_i`, and `R = T[w^{±1};alpha]` with `w t = alpha(t) w`,
`alpha(u^x) = u^{Px}`, `alpha(mu^m) = mu^{Pm}`, `alpha(z) = z`. Write
`A = alpha^{-1}`, `L_1 = Frac(C)`, `F_u = F_p(u_1,u_2) ⊂ L_1`, and `g = u_1 - 3`.
All modules are right modules.

The *z-free module* is `E_0 = L_1[w^{±1};A^{-1}]/d_0`, `d_0 = w^2 + w g + 1`,
with basis `e, ew` over `L_1`. In coordinates `x = e a + ew b`, the action of
`w` is `x·w = C_0 A(x)` with `C_0 = [[0,-1],[1,-g]]`. The module with `g`
replaced by `theta^k(g) = mu_1^k u_1 - 3` is `E_{0,k}`, with matrix `C_k`. The
same matrices over `F_u` define `E_0^u`, and `N_0 = [[0,-1],[1,3]]` defines the
module `V` over `F_u`. An `L_1`-linear map `psi: E_{0,k} -> E_0` commutes with
`w` iff `psi C_k = C_0 A(psi)`.

Inputs, each used as stated in the audited
[W12-C note](lane-W12-C-designed-counterexample.md):

* (I1) Theorem 1: `E_d` has no `w`-stable line over `Frac(T)`.
* (I2) Step 1: the valuation `v_0 = ord_z` extends to `Frac(T)` and is
  `alpha`-invariant, and its graded ring is `L_1[z^{±1};theta]`.
* (I3) Steps 2-5: `c A(c) - c g + 1 = 0` has no solution `c` in `L_1`. A
  `w`-stable line `(e c + ew) L_1` of `E_0` would give such a `c`, and
  `e L_1` is not stable. So `E_0` is irreducible, and so is every `E_{0,k}`,
  which is the twist of `E_0` by the automorphism `theta^k`, which commutes
  with `A`.
* (I4) The parenthetical in the proof of (F1) of Theorem 2, stated there for
  the `mu`-variables and valid verbatim for `u` because `P` has no eigenvalue
  that is a root of unity: a Laurent polynomial `D` with `A(D) = eps u^x D` is
  a monomial.

## 1. From submodules to the generic fibre

**Lemma 1.1.** For every nonzero submodule `N` of `R/dR`, restriction to
`N ⊗ R_D` gives an injective ring map `End_R(N) -> End(E_d)`.

*Proof.* `T \ 0` is an `alpha`-stable Ore set, so `R_D` is a localization of
`R`. `R/dR` is `T`-torsion-free. Indeed, with `R_+ = T[w;alpha]`, right
division by the `w`-monic `d` gives `R_+ = dR_+ ⊕ (T + wT)`, so `R_+/dR_+` is
free over `T` on `e, ew`, and right multiplication by `w` is injective on it
(its matrix `[[0,-(1+z)],[1,-(u_1-3-z)]]` has nonzero determinant `1+z`).
Since `w` is normal, `R/dR = (R_+/dR_+)[w^{-1}]`, so `R_+/dR_+` embeds in
`R/dR`, and `m w^{-n} t = 0` with
`t != 0` gives `m alpha^{-n}(t) = 0`, so `m = 0`. Hence `N` is
`T`-torsion-free. Then `N ⊗ R_D` embeds in `E_d`, and an endomorphism that vanishes after
localization has image in the torsion of `N`, which is zero. The image of `N`
is a nonzero `w`-stable `Frac(T)`-subspace of `E_d`, so it has dimension 1 or
2, and by (I1) it is `E_d`. `[]`

`E_d` is cyclic on `e`, so `phi |-> phi(e)` identifies `End(E_d)` with
`Sol = {x in E_d : x d = 0}` as `F_p`-spaces.

## 2. Leading forms at `v_0`

Put `v_0(e beta + ew gamma) = min(v_0(beta), v_0(gamma))`. The coefficients of
`d` have `v_0(1+z) = v_0(u_1-3-z) = 0`, with initial forms `1` and `g`.

**Lemma 2.1.** Let `x` be in `Sol` with `v_0(x) = k`, and let `y` be its
degree-`k` component, written `y = y' z^k` with `y'` in `E_0`. Then
`y'·theta^k(d_0) = 0`. So `y'` lies in
`H_k = Hom(E_{0,k}, E_0)`, identified with the vectors killed by `theta^k(d_0)`.

*Proof.* The strategy is to read off the lowest component of `x d = 0`. The
degree-`k` component of `x d` is `y d_0` (I2), and
`y d_0 = y' z^k d_0 = (y' theta^k(d_0)) z^k` because `z` commutes with `w` and
`z^k g = theta^k(g) z^k`. Right multiplication by `z^k` is injective. `[]`

**Lemma 2.2.** `H_k = 0` for every `k != 0`.

*Proof.* The strategy is to expand a hypothetical isomorphism in the variables
`mu` and to show that its constant term would be an isomorphism `V -> E_0^u`,
which does not exist (Lemma 2.3).

Let `psi` be nonzero in `H_k`. It is an isomorphism by (I3), and
`psi' = psi^{-1}` satisfies `psi' C_0 = C_k A(psi')`. Let `phi` be the linear
form on `Z^2` with `phi(Pn) = nu phi(n)`, `nu = (3+sqrt 5)/2`, signed so that
`phi(k e_1) > 0`. Since `phi` is irrational, it is injective on `Z^2`. Embed
`L_1` in the Hahn field of series `sum_n c_n mu^n` with `c_n` in `F_u` and
support well ordered by `phi`. `A` extends by
`A(sum c_n mu^n) = sum A(c_n) mu^{P^{-1} n}`, which preserves the order because
`phi(P^{-1}n) = phi(n)/nu`. Write `C_k = N_0 - mu^{k e_1} E` with
`E = [[0,0],[0,u_1]]`, and `C_0 = N_0 - E`. Comparing coefficients of `mu^n`
gives

    psi_n N_0 - psi_{n - k e_1} E = C_0 A(psi_{P n}),
    psi'_n C_0 = N_0 A(psi'_{P n}) - E A(psi'_{P(n - k e_1)}).

Let `n_0` minimize `phi` on the support of `psi`, and suppose `phi(n_0) < 0`.
Then `phi(P n_0) = nu phi(n_0) < phi(n_0)` and
`phi(n_0 - k e_1) < phi(n_0)`, so the first identity at `n_0` gives
`psi_{n_0} N_0 = 0`, which is impossible. The same argument works for `psi'`,
because `phi(P(n_0 - k e_1)) < phi(P n_0)`. Hence both minima are `>= 0`. Their
sum is at most the minimum for `psi psi' = 1`, which is `0`, so both are `0`.
Thus `n_0 = 0`, and the first identity at `n = 0`, where
`phi(-k e_1) < 0`, reads `psi_0 N_0 = C_0 A(psi_0)` with `psi_0 != 0` in
`M_2(F_u)`. This contradicts Lemma 2.3. `[]`

**Lemma 2.3.** No nonzero `psi_0` in `M_2(F_u)` satisfies
`psi_0 N_0 = C_0 A(psi_0)`, for any `p`.

*Proof.* The strategy is to clear denominators, bound the Newton support and
solve on the bounded support. Write `psi_0 = Y/D` with `Y` a Laurent polynomial
matrix and `D` coprime to the gcd of the entries of `Y`. Then
`Y N_0 A(D) = C_0 A(Y) D`. Since `N_0` and `C_0` have determinant 1, the gcd of
the entries does not change when one multiplies by them. Hence `D | A(D)` and
`A(D) | D`, so `D` is a monomial (I4), and `psi_0` is a Laurent polynomial
matrix with support `S`.

From `A(psi_0) = C_0^{-1} psi_0 N_0`, where `C_0^{-1} = [[-g,1],[-1,0]]`, and
from `psi_0 = C_0 A(psi_0) N_0^{-1}`, we get

    P^{-1} S ⊆ S ∪ (S + e_1),       S ⊆ P^{-1} S ∪ (P^{-1} S + e_1).

Let `phi_+ = (1, -phi_g)` and `phi_- = (1, phi_g - 1)`, where `phi_g` is the
golden ratio. These satisfy `phi_± P^{-1} = lambda_± phi_±` with
`lambda_± = (3 ± sqrt 5)/2`, and `phi_±(e_1) = 1`. The first inclusion gives
`0 <= phi_+ <= 1/(lambda_+ - 1)` on `S`, and the second gives
`0 <= phi_- <= 1/(1 - lambda_-)`. The only lattice point in this parallelogram
is `0` (checker (1)). So `psi_0` is constant. Comparing the coefficients of `u_1`
gives `E_1 psi_0 = 0` with `E_1 = [[0,0],[0,1]]`, so `psi_0 = [[a,b],[0,0]]`.
Then `psi_0 N_0 = N_0 psi_0` gives `b = 0` and `3b - a = 0`, hence
`psi_0 = 0` (checker (2), mod every prime). `[]`

**Lemma 2.4.** `H_0 = End(E_0) = F_p`.

*Proof.* The strategy is to remove `mu` with the same expansion and then solve
over `F_u`. For `psi` in `End(E_0)` the coefficients satisfy
`A(psi_{P n}) = C_0^{-1} psi_n C_0`, so the support is stable under `P` and
`P^{-1}`. A point `n != 0` of the support would give an infinite strictly
decreasing sequence `phi(P^{-j}n)` (if `phi(n) > 0`) or `phi(P^j n)` (if
`phi(n) < 0`) inside a well-ordered set. So `psi` lies in `M_2(F_u)`. As in
Lemma 2.3, `psi` is a Laurent polynomial, and the inclusions now have shifts
`{0, e_1, 2e_1}`. Hence its support lies in the parallelogram
`0 <= phi_+ <= 2/(lambda_+ - 1)`, `0 <= phi_- <= 2/(1 - lambda_-)`, whose
lattice points are `(0,0), (1,0), (2,1)` (checker (1)). On this support the
linear system `psi C_0 = C_0 A(psi)` has integer Smith invariants all equal to
`1`, with nullity one, so its solution space is `F_p · 1` modulo every prime
(checker (3)). `[]`

## 3. Theorem 1 and Corollary 2

**Theorem 1.** For every prime `p`, `End(E_d) = F_p`.

*Proof.* Every nonzero `x` in `Sol` has a leading form in some `H_k`
(Lemma 2.1). By Lemma 2.2 that form lies in `H_0`, so `v_0(x) = 0`. The map
that sends `x` to its degree-0 component is `F_p`-linear on `Sol` and
injective, because its kernel consists of solutions of positive valuation,
which are zero. Its image lies in `H_0 = F_p` (Lemma 2.4). Since `F_p` acts on
`E_d` by central scalars, `End(E_d) = F_p`. `[]`

**Corollary 2.** For every nonzero submodule `N` of `R/dR`,
`End_R(N) = F_p`. If `Lambda ⊆ End_R(N)`, then `D_S h Lambda = D_S h` for every
simple quotient `S` and every `h`, so no simple quotient is `Lambda`-wide. The
hypotheses of Theorem E then require every simple quotient to be scalar, with
fewer than `p` isomorphism classes, so `N` has finite head. The same holds for
every nonzero submodule of `R_{C2}/dR_{C2}` in the notation of W12-C.

*Proof.* Lemma 1.1 and Theorem 1. For the last sentence, the same localization
argument applies to `R_{C2}/dR_{C2}`, which is free over `B` because `1+z` is a
unit there. `[]`

**Remark 3 (the subquotients with nonzero bottom are already good).** Let
`N_2 ⊊ N_1` be submodules of `R/dR` with `N_2 != 0`. Then `G(N_1/N_2)` holds.
This is the argument of [W10-R1](lane-W10-R1-rank-s.md), Proposition RR (1).
`N_2` is `T`-torsion-free (Lemma 1.1), so `(N_2)_{C2}` is a nonzero
`R_{C2}`-submodule of `M_2 = R_{C2}/dR_{C2}`. By W12-C, Theorem 1, it spans
`E_d`, so `M_2/(N_2)_{C2}` is `B`-torsion, finitely generated over `B` and has
bijective `w`; by [W8-P](lane-W8-P-end-dominance.md), Theorem M1, it is
finite-dimensional over `L_2`. Hence `(N_1/N_2)_{C2}` has finite length, and
`G(N_1/N_2)` follows from [W6-H](lane-W6-H-horizontal-anchors.md), Theorem A,
C2 version (audited at PR-7 review level). With Corollary 2: at `d`, Theorem E,
directly or through W19-M Corollary 2.1, gives no input beyond (A2) for
finite-head modules.

## 4. Scope and limits

* The subquotients `N_1/N_2` with `N_2 != 0` are good by Remark 3; their
  endomorphism rings are not computed and are not needed.
* The argument uses the instance at three places: `v_0`-initial forms
  `1` and `u_1 - 3` with `mu`-free coefficients, the support parallelograms of
  `P = [[2,1],[1,1]]`, and the irreducibility (I1), (I3). It does not transfer
  to other anchors without these.
* Corollary 2 is a method-level obstruction for Theorem E. It says nothing about
  `G(R/dR)` or the affine identity at `d`. The W12-C/W13-C question (a simple
  finite-dimensional `S` with `Hom(K_0, S) != 0`) is untouched.

## 5. Checks

`python3 -I research/lane_W19_E_check.py` verifies the following exactly, in
`Q(sqrt 5)` and over `Z`:

1. The eigen-covectors, the vertices of the two parallelograms, and their
   lattice points `{0}` (width 1) and `{(0,0),(1,0),(2,1)}` (width 2).
2. Lemma 2.3: the integer system for `psi_0` on support `{0}` has full rank
   with unit Smith invariants, hence only the zero solution mod every prime.
3. Lemma 2.4: the integer system on the width-2 support has nullity 1 with unit
   Smith invariants, so its solutions are `F_p · 1` mod every prime.
4. Convention controls: `det C_0 = 1`, the stated `C_0^{-1}`, and that the
   identity is a solution.

The written steps (Lemmas 1.1, 2.1, 2.2 and the reductions in 2.3 and 2.4) are
not machine-checked. A bounded probe of polynomial solutions of
`psi C_k = C_0 A(psi)` with `mu`- and `u`-exponents in `[-2,2]` found only the
identity at `k = 0` and nothing for `k = ±1, ±2, 3`, for `p = 2, 3, 5`. This
probe is consistent with Lemma 2.2 but is not used in the proof.

## 6. Cycle record

```text
TASK / MODE / RESULT: W19-E / DISCOVER / route-changing obstruction for the
  endomorphism pencil (Theorem E of W19-M) at the CF-42 instance.
CLAIM AND SCOPE: R_P, P = [[2,1],[1,1]], every p, d = w^2 + w(u1-3-z) + 1 + z:
  End(E_d) = F_p; End_R(N) = F_p for every nonzero submodule N of R/dR (and of
  R_{C2}/dR_{C2}); Theorem E applies to such N only with finite head.
  Remark 3: every subquotient N1/N2 with N2 != 0 satisfies G already (W10-R1
  Prop. RR, W8-P M1, W6-H Theorem A at PR-7 review level).
EVIDENCE: written proofs Sections 1-3, independent audit REPAIR (Lemma 1.1
  torsion-freeness argument replaced); inputs W12-C Theorem 1, Steps 1-5, (F1);
  W6-H Theorem A (C2 version); scoped re-audit of Lemma 1.1 and Remark 3;
  research/lane_W19_E_check.py, 17 exact checks.
FIRST GAP: none for this mechanism at d; the open question at d remains G on
  the submodules of R/dR (W10-R1 residue (ii), W12-C/W13-C).
SURVIVING CONDITIONAL SUFFIX: Theorem E (CF-49) at any anchor whose 1-critical
  subquotients carry an endomorphism transcendental over F_p.
NON-CLAIMS: nothing on G(R/dR) or S at d; no other anchor; the probe is not
  proof.
LEDGER: proposed CF-51 below.
NEXT DISTINCT ACTION: none on this route at d; CF-49 needs an anchor whose
  1-critical subquotients carry a transcendental endomorphism.
```

## 7. Ledger row (integrated as CF-51)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| CF-51 | Endomorphism pencil (CF-49) on the subquotients of R/dR at the CF-42 instance | PROVED-OBSTRUCTION | End(E_d) = F_p for every p (v_0 leading forms; mu-Hahn expansion reduces shifts k != 0 to an isomorphism V -> E_0^u, which a support parallelogram excludes); hence End_R(N) = F_p for every nonzero submodule N of R/dR, no wide quotients, Theorem E only at finite head; subquotients N1/N2 with N2 != 0 are good (W10-R1 Prop. RR with W8-P M1 and W6-H Theorem A, C2 version, the latter at PR-7 review level); at d Theorem E gives nothing beyond (A2) for finite-head modules; no reopen at d; audited (W19-E-R: REPAIR applied; scoped re-audit of Lemma 1.1 and Remark 3) | W19-E |
