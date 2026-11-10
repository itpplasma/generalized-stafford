# Anchors monic in theta' have quotient dimension at most one

In the Nagata differential ring T, let d be monic in the operator
`b = theta'`, with lower coefficients in `C0[x;epsilon]`, where C0 is the
coefficient subring without mixed denominators defined below. Then
`Kdim T/dT <= 1`. In particular `d = x^2 + theta'` has quotient dimension
exactly one, and the prescribed affine identity holds there for every nonzero
tail and every offset. This covers every anchor `p + theta'` with p in
C0[x;epsilon], in every x-degree.

10 November 2026. Task W18-T-higher-x, mode DISCOVER. Independent
proof-audit (task W18-T-R, at commit 6b4bcba): REPAIR, no statement changed;
the injectivity argument for left multiplication by x (Section 4), a sign and
the Ore wording (Section 3) are replaced by the auditor's text. No all-anchor
or universal theorem, formalization or novelty claim.

## 1. Rings and statement

Modules are right modules and dimension is Gabriel--Rentschler Krull
dimension. Use C, eta, epsilon, b and T of
[W15-T, Section 1](lane-W15-T-invariant-ideals.md):

```
C = E^{-1} Q[z_1, z_2, ...],   A = C[b; eta],   T = A[x; epsilon],
epsilon = partial_1,   eta(z_1) = 0,   eta(z_i) = 1 + z_{i+1}  (i >= 2),
[x, b] = 0.
```

Here E is the complement of the union of the block primes p_m, the blocks
of variables having sizes 1, 2, 3, ..., so `p_1 = (z_1)`. Since
`eta = delta - (1+z_2) epsilon` and `delta(z_1) = 1+z_2`, on polynomials

```
eta = sum_{i>=2} (1 + z_{i+1}) partial_i,                         (1)
```

so eta does not involve z_1 and epsilon does not involve the tail variables.

**Tail ring.** Let `E''` be the polynomials in `z_2, z_3, ...` outside every
block prime `p_m`, m >= 2, and `C'' = E''^{-1} Q[z_2, z_3, ...]`. This is
Nagata's construction for the tail blocks, so C'' is a Noetherian domain
([W5-T, Lemma 1.1](lane-W5-T-transfinite-testbed.md) with the first block
removed). Put `K'' = Frac C''`.

**Separated subring.** Let `L = Q[z_1]_(z_1)`, the rational functions in z_1
regular at zero, and

```
C0 = L C'' subset C,     A0 = C0[x; epsilon],     T0 = A0[b; eta].
```

C0 is a localization of `C''[z_1]` at polynomials in z_1 with nonzero
constant term, so it is a Noetherian domain. Elements of L and of E'' lie in
E, so C0 is a subring of C, and by (1) both derivations preserve C0:
`epsilon(C'') = 0`, `eta(L) = 0`, `eta(C'') subset C''`. Hence T0 is a
subring of T, with

```
A0 = L[x; partial_1] (x) C'',      x commutes with C'',   b commutes with L and x.
```

**Theorem.** Every right T0-module that is finitely generated as an
A0-module has `Kdim_{T0} <= 1`.

**Corollary.** Let `d = b^n + sum_{i<n} b^i a_i` with n >= 1 and every
`a_i in A0`. Then `Kdim_T(T/dT) <= 1`. For every nonzero a and every B in
T there are H, U, V in T with `1 = dU + (B + Ha) dV`. For `d = x^2 + b`,
`Kdim_T(T/dT) = 1`.

## 2. Tail simplicity

**Lemma 1.** C'' has no nonzero proper eta-stable ideal.

*Proof.* Commuting tail partial derivatives past eta lowers their index.
This makes a nonzero stable ideal stable under all of them, and then it
contains a nonzero constant.

Let I be a nonzero eta-stable ideal of C''. As C'' is Noetherian, choose
finitely many generators, all of whose numerators and denominators involve
only `z_2, ..., z_N`. For `j > N`, `partial_j` kills these generators and is
a derivation of C'' (quotient rule), so `partial_j(I) subset I`. By (1),

```
[partial_{j+1}, eta] = partial_j        (j >= 2).
```

If `partial_{j+1}(I) subset I`, then `partial_j(I) subset partial_{j+1}
eta(I) + eta partial_{j+1}(I) subset I`. Descending from N+1 gives
`partial_j(I) subset I` for every j >= 2. Clearing a denominator from E''
puts a nonzero polynomial F in I. For a monomial `z^alpha` of maximal total
degree in F with coefficient f_alpha, `partial^alpha F = alpha! f_alpha` is a
nonzero rational number. Hence `I = C''`. QED.

This is the argument of [W15-Q, Lemma 2](lane-W15-Q-quadratic-residue.md)
without the variable z_1.

## 3. Torsion-freeness and the dimension bound

**Lemma 2.** Let P be a T0-module that is finitely generated over A0. Then
no nonzero element of P is killed by a nonzero element of C''.

*Proof.* The torsion part is a T0-submodule; its annihilator in C'' is
eta-stable and nonzero, hence everything.

C'' is central in A0, since it commutes with z_1 and with x. Let
`P_t = {p : pc = 0 for some nonzero c in C''}`. It is an A0-submodule:
`(p+p')cc' = 0` and `(pa)c = (pc)a`. It is stable under x because
`(px)c = (pc)x`. It is stable under b: from `bc = cb + eta(c)` and `pc = 0`,
`(pb)c = p eta(c)`, hence `(pb)c^2 = p eta(c) c = (pc) eta(c) = 0`.

A0 is Noetherian, so P_t is generated over A0 by finitely many p_k with
`p_k c_k = 0`. Centrality gives `P_t c = 0` for `c = prod c_k`, which is
nonzero. The annihilator `{c in C'' : P_t c = 0}` is an ideal, and it is
eta-stable: if `P_t c = 0` then `p eta(c) = (pb)c - (pc)b = 0` for p in P_t.
Lemma 1 makes it all of C'', so `P_t = P_t 1 = 0`. QED.

*Proof of the theorem.* Inverting the central tail ring separates the
infinite-dimensional coefficients from the Weyl direction, and Lemma 2 makes
this localization faithful on submodule lattices.

Let `B = A0 (x)_{C''} K'' = (L (x) K'')[x; partial_1]`. It is the
localization of the Weyl algebra `A_1(K'') = K''[z_1][x; partial_1]` at the
polynomials in z_1 with rational coefficients and nonzero constant term; these form an Ore set because
for such s, `ad_s` kills `K''[z_1]` and lowers x-degree by one, so `ad_s` is
locally nilpotent on `A_1(K'')`. So `Kdim B <= Kdim A_1(K'') = 1` (Weyl algebra
over a field of characteristic zero, [MR 6.6.15]; contraction of right ideals
is strictly order preserving under Ore localization).

Let P be finitely generated over A0 and `N < N'` T0-submodules. Then N'/N is
a nonzero T0-module, finitely generated over the Noetherian ring A0. By
Lemma 2 it is C''-torsion-free, so `(N'/N) (x)_{C''} K'' != 0`. Localization
at the central set `C'' \ {0}` is exact, so `N K'' < N' K''` strictly, and
these are B-submodules of the finitely generated B-module `P K''`. The map
`N -> N K''` is therefore strictly order preserving, and

```
Kdim_{T0} P <= Kdim_B (P K'') <= Kdim B <= 1.
```

QED.

## 4. The anchors

*Proof of the corollary.* Right division by d, whose leading b-coefficient
is 1, identifies `M0 = T0/dT0` with `sum_{i<n} b^i A0` as a right
A0-module, so M0 is finitely generated over A0 and the theorem gives
`Kdim_{T0} M0 <= 1`.

T is the localization of T0 at E. For each e in E, `ad_e` lowers the total
degree in b and x, so `t e^N in e T0` for large N; this is the argument of
[W4-C, Theorem 2, Step 0](lane-W4-C-transfinite-testbed.md). Hence E is a
right Ore set of T0 and `T = T0 E^{-1}`, because `C = E^{-1} C0`. Then
`T/dT = M0 E^{-1}`. Contraction maps T-submodules N of `M0 E^{-1}` strictly
order preservingly to T0-submodules of M0 (preimages under `M0 -> M0 E^{-1}`),
since N is generated by its preimage after inverting E. So `Kdim_T(T/dT) <= 1`.

T is a simple Noetherian domain with infinite central field Q, d is
regular, and `Kdim(T/dT)` is a finite integer. The fixed-ideal theorem of
[the core note](core-theorem.md) at `I = dT`, offset Bd and tail ad, gives
`1 = dU + (B + Ha) dV`.

For `d = x^2 + b`, left multiplication by x is a T-endomorphism of
`M = T/dT` because `xd = dx`. It is injective. Since `T = A + xT` is a direct
sum (right division by x), suppose `xt = ds` and write `s = xq + r` with r in
A. Then `x(t - dq - xr) = br`, and br lies in `A cap xT = 0`, so `r = 0`
because T is a domain and b is nonzero. Hence `x(t - dq) = 0` and `t = dq`.
The cokernel is `T/(xT + bT)`, which is C with x acting as `-epsilon` and b
as `-eta` (`c x = x c - epsilon(c)`), hence nonzero. The chain `x^k M` strictly descends with nonzero factors, so M is
not Artinian and `Kdim M = 1`. QED.

## 5. Scope and where the mechanism stops

The bound is uniform: no denominator depends on the submodule. The rest of
this section is heuristic explanation, not proof. The mechanism needs a central subring of the module's coefficient ring on which
the module's operators act simply, here C'' with eta, and a Weyl-type
remainder of finite dimension after inverting it. For `d = x` the same
recipe fails, as it must since `Kdim T/xT = omega`
([W5-T](lane-W5-T-transfinite-testbed.md)): T/xT is A, finitely
generated over no subring of the form A0, and the central subring commuting
with b on which epsilon acts is only L, whose inversion leaves C''[b; eta]
of dimension omega.

The corollary covers every `p(z_1, x) + b` for p in A0, hence every
x-degree, and every b-monic polynomial of higher b-degree with such
coefficients. Anchors not covered here include `x^2 + gamma b` with gamma a
non-unit, coefficient-only residues `x + gamma` with gamma in C, and anchors
whose coefficients have mixed denominators outside C0, such as
`(z_1 + z_2)^{-1}`, unless they are reduced to C0 by multiplying d with
units. The theorem says nothing about Kdim T/dT for anchors with delta >= omega.

Oracle: [research/lane_W18_T_check.py](../research/lane_W18_T_check.py)
checks (1), `[epsilon, eta] = 0`, the commutator descent of Lemma 1, the
separation of variables and the Ore identity used in Lemma 2, with negative
controls.

```text
TASK / MODE / RESULT: W18-T-higher-x / DISCOVER / theorem, audited (REPAIR applied)
CLAIM AND SCOPE: T0-modules finitely generated over A0 have Kdim <= 1;
  every b-monic d with A0 coefficients has Kdim(T/dT) <= 1 and S;
  Kdim(T/(x^2+theta')T) = 1
EVIDENCE: eta-simplicity of the tail ring, torsion-freeness, localization
  to a Weyl algebra over K''; lane_W18_T_check.py PASS
FIRST GAP: none within the stated scope
SURVIVING CONDITIONAL SUFFIX: fixed-ideal theorem supplies every affine witness
NON-CLAIMS: no all-anchor or universal theorem; E2 not removed
LEDGER: PR-55; FA-15 target x^2+theta' closed
NEXT DISTINCT ACTION: coefficient-only residues x + gamma, gamma in C
```
