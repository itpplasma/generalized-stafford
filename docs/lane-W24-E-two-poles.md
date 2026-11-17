# Möbius frames: the affine identity at x + gamma with two moving poles

In the Nagata differential ring T, the fixed-ideal theorem, and hence the
prescribed affine identity for every nonzero tail and every offset, holds at

```
d = x + z_3/(z_1 - z_2) + z_5/(z_1 - z_4),
```

the two-pole anchor named in packet P-Dω. More generally it holds at every
`x + gamma` with gamma a rational function of `z_1` over the tail ring `C_b`
whose poles lie at two nonzero points `p_1, p_2` of `C_b` with unit
difference, of any orders, together with a polynomial part; and at
`x + sum_{i<=3} beta_i/(z_1 - p_i)` when the residues sum to zero. All these
anchors have quotient dimension at least omega (FA-18), so Theorem A does not
reach them.

The mechanism is a change of slice. The derivation x of T has a slice for every
coordinate `u = (alpha z_1 + beta)/(gamma z_1 + delta)` with coefficients in
`C_b`, with unit determinant and `delta != 0`. After rescaling x to `x_u = epsilon(u)^(-1) x` and
correcting `theta'` to `b_u`, T is again a two-sided localization of a Weyl
algebra over a copy of the simple ring `S_1`, now with Weyl pair `(u, x_u)`. For
`u = (z_1 - z_2)/(z_1 - z_4)` the two moving poles and the point `z_1 = infinity`
go to `u = 0`, `u = infinity` and `u = 1`, and the anchor becomes a unit multiple
of the rational Fuchsian anchor `x_u + z_3/u - (z_3 + z_5)/(u - 1)`, which the
regular-point window of [W9-T](lane-W9-T-regular-window.md) settles.

11 November 2026. Task W24-E, mode DISCOVER. Independent proof audit W24-E-R passed the slice and two-pole results with the denominator condition of Lemma 2.
Checker: `python3 -I research/lane_W24_E_check.py`.

## 1. Notation and inputs

Use the rings of [W15-T, Section 1](lane-W15-T-invariant-ideals.md):
`P = Q[z_1, z_2, ...]` with blocks of sizes 1, 2, 3, ...; `p_m` the ideal of
block m; `E = P \ union_m p_m`; `C = E^{-1}P`; `n_m = p_m C`, which are exactly
the maximal ideals of C ([W5-T, Lemma 1.1](lane-W5-T-transfinite-testbed.md));
`epsilon = partial/partial z_1`, `delta(z_i) = 1 + z_{i+1}`,
`eta = delta - (1 + z_2) epsilon`, and

```
A = C[b; eta],  T = A[x; epsilon],   [b, c] = eta(c),  [x, c] = epsilon(c),  [x, b] = 0,
```

with `b = theta'`. T is a simple Noetherian domain. `C_b = C ∩ ker(epsilon)`
is the Nagata ring of the blocks m >= 2; it is delta-simple, `eta = delta` on
`C_b`, and `S_1 = C_b[b; delta]` is a simple ring with Q central
([W6-T, Lemmas 2.1-2.2](lane-W6-T-localization-transfer.md)). Write
`K = Frac(C_b) = Q(z_2, z_3, ...)`. *Fixed-I at dT* means: every f in T and
every nonzero t in T admit H in T with `dT + (f + Ht)T = T`. (H_res) for
rational functions `g_1, ..., g_s` of one variable u means: no nontrivial
Q-linear combination of the `g_i` is the u-derivative of an element of Q(u).

Inputs, all audited:

* (W6) [W6-T](lane-W6-T-localization-transfer.md), Lemma 3.1: for a simple ring
  S' with Q central and `A_1(S') = S'<z, x>`, `[x, z] = 1`, fixed-I holds at
  `x A_1(S')`; Theorem 4.1 and the remark after it: fixed-I at `dR_0` passes to
  `dR` when R is a two-sided localization of the subring `R_0` at a
  multiplicative set of elements of `R_0` that are units of R.
* (W9) [W9-T](lane-W9-T-regular-window.md), Theorem 3.1: for S' simple with Q
  central, `L = Q[z]_(z)`, `R_0 = (S' ⊗ L)[∂; d/dz]`, `g_i` in L with (H_res),
  and pairwise commuting `beta_i` in S' with `ad_{beta_i}` locally nilpotent,
  fixed-I holds at `(∂ + sum beta_i ⊗ g_i) R_0`.
* (W18) [W18-T4](lane-W18-T4-closed-shifts.md), Lemma 2 (automorphisms carry
  fixed-I) and the proof of Lemma 1 (an automorphism of an iterated Ore
  extension is given by images satisfying its relations).
* FA-18 ([W18-T2](lane-W18-T2-b-free.md)): `Kdim(T/(x + gamma)T) >= omega` for
  every gamma in C.

## 2. Frames

**Lemma 1 (frame of a coordinate).** Let u lie in C with `epsilon(u)` a unit
of C. Put

```
x_u = epsilon(u)^{-1} x,      b_u = b - eta(u) x_u,
∂_u = epsilon(u)^{-1} epsilon,  eta_u = eta - eta(u) ∂_u     (derivations of C).
```

(i) For c in C: `[x_u, c] = ∂_u(c)`, `[b_u, c] = eta_u(c)`, and
`[x_u, b_u] = 0`. In particular `[x_u, u] = 1` and `[b_u, u] = 0`.

(ii) `∂_u` and `eta_u` commute, `ker ∂_u = C_b`, and `eta_u = delta` on `C_b`.

(iii) `T = ⊕_{j,l} C b_u^j x_u^l = ⊕_{j,l} b_u^j x_u^l C`, and T is the
iterated Ore extension `A_u[x_u; ∂_u]` of `A_u = C[b_u; eta_u]`, with `∂_u`
extended to `A_u` by `∂_u(b_u) = 0`.

*Proof.* The rescaling of x keeps it a derivation in the direction of
`z_1`, and the correction of b by a multiple of `x_u` removes its component
along u; the commutator of the two is computed directly.

(i) Since `epsilon(u)^{-1}` commutes with c, `[x_u, c] = epsilon(u)^{-1}[x, c]
= ∂_u(c)`, and `[b_u, c] = eta(c) - eta(u) ∂_u(c)`. Next,
`[x_u, b] = epsilon(u)^{-1}[x, b] + [epsilon(u)^{-1}, b] x = eta(epsilon(u)) epsilon(u)^{-2} x`,
because `[b, epsilon(u)^{-1}] = eta(epsilon(u)^{-1})`. Also
`[x_u, eta(u) x_u] = ∂_u(eta(u)) x_u = epsilon(eta(u)) epsilon(u)^{-1} x_u`.
Since `[epsilon, eta] = 0` on C, the two terms cancel and `[x_u, b_u] = 0`.

(ii) By the Jacobi identity and (i),
`∂_u eta_u(c) - eta_u ∂_u(c) = [x_u, [b_u, c]] - [b_u, [x_u, c]] = [[x_u, b_u], c] = 0`.
`∂_u` is a unit multiple of epsilon, so its kernel is `C_b`, and on `C_b`
`eta_u = eta = delta`.

(iii) Every element of T is uniquely `sum c_{jl} b^j x^l` with c in C on the
left ([W18-T2, Section 1](lane-W18-T2-b-free.md)). Filter T by total degree in
b and x. Commutators with C lower the degree, so the associated graded ring is
the polynomial ring `C[θ, ξ]`. The symbols of `b_u` and `x_u` are
`θ - eta(u)epsilon(u)^{-1} ξ` and `epsilon(u)^{-1} ξ`, an invertible C-linear
change of variables. Hence the symbols of the `b_u^j x_u^l` with `j + l = n`
form a C-basis of the degree-n part, and induction on the degree gives
`T = ⊕ C b_u^j x_u^l`; with coefficients on the right the same symbols give the
second decomposition. The subring generated by C and `b_u` is therefore
`⊕ C b_u^j`, the Ore extension `C[b_u; eta_u]` by (i), and
`T = ⊕ A_u x_u^l` with `x_u a = a x_u + ∂_u(a)` for a in `A_u`, where `∂_u`
acts on `A_u` as the derivation with `∂_u(b_u) = [x_u, b_u] = 0`. QED.

**Lemma 2 (Möbius slices).** Let `alpha, beta, gamma, delta_0` lie in `C_b`
with `Δ = alpha delta_0 - beta gamma` a unit of `C_b` and `delta_0 != 0`. Put
`u = (alpha z_1 + beta)/(gamma z_1 + delta_0)` and `u_0 = beta/delta_0` in K.

(i) `gamma z_1 + delta_0` and `alpha - gamma u = Δ/(gamma z_1 + delta_0)` are
units of C, u lies in C, `epsilon(u) = Δ/(gamma z_1 + delta_0)^2` is a unit of
C, and `z_1 = (delta_0 u - beta)/(alpha - gamma u)`.

(ii) u is transcendental over K, and `C = Σ^{-1} C_b[u]` with
`Σ = C_b[u] ∩ C^×`.

(iii) A nonzero `q` in `Q[u]` is a unit of C if and only if `q(u_0) != 0` in K.
Consequently the ring `L_u` of rational functions of u regular at `u_0` lies
in C; it is all of `Q(u)` if `u_0` is not rational, and `Q[u]_(u - u_0)`
otherwise.

*Proof.* Everything follows from a unit criterion for elements of `C_b[z_1]`,
read off at the block-1 point `z_1 = 0` and at the other blocks.

*Unit criterion.* Let f lie in `C_b[z_1]`. Then f lies in `n_1` if and only if
`f(0) = 0`, and for m >= 2, f lies in `n_m` if and only if every
`z_1`-coefficient of f lies in `n_m ∩ C_b`. Indeed `C/n_m` embeds in the residue
field `Q(z_j : j not in block m)` of `P_{p_m}`. For m = 1 the map restricted to
`C_b[z_1]` is evaluation at `z_1 = 0` followed by the inclusion of `C_b` in K
(an element of `C_b` has `z_1`-adic valuation 0, so `n_1 ∩ C_b = 0`). For
m >= 2, `z_1` is transcendental over the image of `C_b`, which involves only
`z_j` with j >= 2. Since the `n_m` are all the maximal ideals, f is a unit of C
if and only if it avoids every `n_m`.

(i) `gamma z_1 + delta_0` has value `delta_0 != 0` at 0, and for m >= 2 its
coefficients `gamma, delta_0` are not both in `n_m ∩ C_b`, because Δ is a unit.
So it is a unit. The identity
`alpha(gamma z_1 + delta_0) - gamma(alpha z_1 + beta) = Δ` gives the formula
for `alpha - gamma u` and, after differentiation, for `epsilon(u)`; solving
`u(gamma z_1 + delta_0) = alpha z_1 + beta` gives `z_1`.

(ii) `z_1` lies in `K(u)`, so u is transcendental over K. The `z_j` with
j >= 2 lie in `C_b`, so by (i) `P ⊆ C_b[u][(alpha - gamma u)^{-1}]`. Write
`c = p/e` in C with p in P and e in E, and choose k with
`r = p(alpha - gamma u)^k` and `s = e(alpha - gamma u)^k` in `C_b[u]`. Then
`c = r/s` with s in `Σ`. The reverse inclusion is clear.

(iii) Let q have degree n and `Q_h(X, Y) = Y^n q(X/Y)`. Then
`q(u)(gamma z_1 + delta_0)^n = f := Q_h(alpha z_1 + beta, gamma z_1 + delta_0)`,
an element of `C_b[z_1]`. Fix m >= 2 and reduce modulo the prime
`n_m ∩ C_b`. Over an algebraic closure of the residue field, `Q_h` is a
product of n nonzero linear forms, and each stays nonzero after the
substitution, because the reduced matrix `[[alpha, beta], [gamma, delta_0]]` is
invertible. So the reduction of f is a nonzero polynomial in `z_1`, and f
avoids `n_m`. Finally `f(0) = Q_h(beta, delta_0) = delta_0^n q(u_0)`. Hence
`q(u)` is a unit if and only if `q(u_0) != 0`. Q is algebraically closed in the
purely transcendental extension K, so if `u_0` is not rational, no nonzero q
vanishes at it. QED.

## 3. The producers in a Möbius frame

Fix u as in Lemma 2, with `x_u, b_u, ∂_u, eta_u` as in Lemma 1, and let `S_u` be
the subring of T generated by `C_b` and `b_u`.

**Proposition 3.** (a) `S_u` is isomorphic to `C_b[t; delta]`, hence simple
with Q central. The subring `R_u` generated by `S_u`, u and `x_u` is
`A_1(S_u)` with `[x_u, u] = 1`, and `T = Σ^{-1} R_u = R_u Σ^{-1}`.

(b) Fixed-I holds at `x_u T`.

(c) Let `g_1, ..., g_s` lie in `L_u` and satisfy (H_res), and let
`beta_1, ..., beta_s` lie in `C_b`. Then fixed-I holds at
`(x_u + sum_i beta_i g_i(u))T`.

(d) For gamma and h in C with `∂_u(h) = eta_u(gamma)` there is a ring
automorphism of T that fixes C and sends `x_u` to `x_u + gamma` and `b_u` to
`b_u + h`.

*Proof.* The frame of u has every property of the frame of `z_1` that the
cited proofs use, so the proofs apply verbatim.

(a) `[b_u, c] = delta(c)` for c in `C_b` (Lemma 1) gives a ring map
`C_b[t; delta] -> T`, `t -> b_u`; it is injective because the `b_u^j` are
C-independent (Lemma 1(iii)). Simplicity with Q central is W6-T Lemma 2.2,
which concerns this Ore extension. The relations `[x_u, u] = 1`,
`[b_u, u] = [x_u, b_u] = 0` and `[x_u, c] = [u, c] = 0` for c in `C_b` give a
map `A_1(S_u) -> T`. A nonzero element `sum c_{jkl} b_u^j u^k x_u^l`
(`c_{jkl}` in `C_b`) of top total degree n has symbol
`sum_{j+l=n} (sum_k c_{jkl} u^k) θ_u^j ξ_u^l` in the graded ring of Lemma 1(iii),
which is nonzero because u is transcendental over `C_b` (Lemma 2(ii)); so the
map is injective. Its image `R_u` is the set of `sum c b_u^j x_u^l` with c in
`C_b[u]`, because `∂_u` and `eta_u` preserve `C_b[u]` (`∂_u(u) = 1`,
`eta_u(u) = 0`). Every r in T is `sum c_{jl} b_u^j x_u^l` and also
`sum b_u^j x_u^l c'_{jl}` (Lemma 1(iii)), with coefficients in
`C = Σ^{-1}C_b[u]` (Lemma 2(ii)); a common denominator s in `Σ` gives
`r = s^{-1} r_0 = r'_0 s'^{-1}` with `r_0, r'_0` in `R_u`.

(b) (W6) in `R_u = A_1(S_u)` with `(z, x) = (u, x_u)`, and the localization
transfer of (W6) with the multiplicative set `Σ ⊆ R_u` of units of T.

(c) Choose `c_0` in Q: `c_0 = u_0` if `u_0` is rational, and otherwise a
rational number that is not a pole of any `g_i`. Then
`L = Q[u]_(u - c_0)` lies in `L_u ⊆ C` and contains every `g_i`. Put
`z = u - c_0`; (H_res) is invariant under this translation. The beta_i commute,
and `ad_{beta_i}` is locally nilpotent on `S_u`: `[beta_i, b_u] = -delta(beta_i)`
lies in `C_b` and commutes with `beta_i`, so `ad_{beta_i}` lowers the
`b_u`-degree. So (W9) gives fixed-I at
`(∂ + sum beta_i ⊗ g_i) R_0`, `R_0 = (S_u ⊗ L)[∂; d/dz]`. The map
`R_0 -> T`, `s ⊗ g -> s g`, `∂ -> x_u`, is a ring map: `S_u` commutes with L
(`b_u` and `C_b` commute with u), `[x_u, g] = g'(u)`, and `S_u` commutes with
`x_u`. It is injective as in W9-T, proof of Theorem 4.1(a): a common
denominator q in `Q[u]`, `q(c_0) != 0`, is a unit of C (Lemma 2(iii)), `q r`
lies in `A_1(S_u)`, which embeds by (a), and q is a non-zero-divisor of `R_0`.
Since `R_u ⊆ R_0 ⊆ T` and T is the two-sided localization of `R_u` at `Σ`,
every f and nonzero t in T admit s, s' in `Σ` with `f s'` and `s t s'` in
`R_0` and `s t s' != 0`, which is the hypothesis (Sand) of W6-T Theorem 4.1;
it transfers fixed-I to `(x_u + sum beta_i g_i(u))T`.

(d) By Lemma 1(iii), T is the iterated Ore extension `C[b_u; eta_u][x_u; ∂_u]`
of the commutative ring C. As in W18-T4 Lemma 1, the images satisfy the
defining relations, `[b_u + h, c] = eta_u(c)`, `[x_u + gamma, c] = ∂_u(c)` and
`[x_u + gamma, b_u + h] = ∂_u(h) - eta_u(gamma) = 0`, and the images of
`-gamma, -h` give the inverse. QED.

## 4. The theorem

**Theorem 4.** Let u be as in Lemma 2, and let gamma in C have the form

```
gamma = epsilon(u) sum_i beta_i g_i(u),     beta_i in C_b,  g_i in L_u   (finitely many).
```

Then fixed-I holds at `(x + gamma)T`, and for every nonzero a and every B in T
there are H, U, V in T with `1 = (x + gamma)U + (B + Ha)(x + gamma)V`.
Moreover `Kdim(T/(x + gamma)T) >= omega`.

*Proof.* In the frame of u the anchor is a unit multiple of
`x_u + gamma_u`, `gamma_u = sum beta_i g_i(u)`; the exact part of `gamma_u` is
removed by Proposition 3(d), and the rest is Proposition 3(b) or 3(c), as in
W18-T4 Theorem 3.

Since `x = epsilon(u) x_u`, we have `x + gamma = epsilon(u)(x_u + gamma_u)`.
If fixed-I holds at `d'T` and `e` is a unit, it holds at `(e d')T`: for f and
t choose H' with `d'T + (e^{-1}f + H't)T = T` and multiply on the left by e.
So it suffices to treat `x_u + gamma_u`.

Choose `c_0` and `L = Q[u]_(u - c_0)` as in the proof of Proposition 3(c). Let
U be the Q-span of the `g_i` and `U_0` its subspace of u-derivatives of
elements of `Q(u)`. If `f'` lies in L for f in `Q(u)`, then f lies in L,
because a pole of order k >= 1 at `c_0` would give `f'` a pole of order `k + 1`.
Choose `f_1, ..., f_a` in L with `f'_1, ..., f'_a` a basis of `U_0`, and
`g'_1, ..., g'_m` completing it to a basis of U; the `g'_k` satisfy (H_res).
Rewriting gives `gamma_u = gamma_ex + gamma_res` with
`gamma_ex = sum_j c_j f'_j(u)` and `gamma_res = sum_k beta'_k g'_k(u)`,
`c_j, beta'_k` in `C_b`. Since `eta_u(u) = 0` and `eta_u = delta` on `C_b`,
`eta_u(gamma_ex) = sum_j delta(c_j) f'_j(u) = ∂_u(h)` with
`h = sum_j delta(c_j) f_j(u)` in C. Proposition 3(d) gives an automorphism phi
fixing C with `phi(x_u) = x_u + gamma_ex`, so `phi(x_u + gamma_res) =
x_u + gamma_u`. Fixed-I holds at `(x_u + gamma_res)T` by Proposition 3(c) if
m >= 1 and by 3(b) if m = 0, and W18-T4 Lemma 2 carries it to
`(x_u + gamma_u)T`.

T is a domain, so `t = a(x + gamma)` is nonzero; fixed-I with
`f = B(x + gamma)` gives the identity. The dimension bound is FA-18. QED.

**Corollary 5 (two moving poles).** Let `p_1, p_2` be nonzero elements of
`C_b` with `p_2 - p_1` a unit of `C_b`. Then fixed-I and the affine identity
hold at `x + gamma` for every gamma in the subring
`C_b[z_1, (z_1 - p_1)^{-1}, (z_1 - p_2)^{-1}]` of C. In particular they hold at
`d = x + z_3/(z_1 - z_2) + z_5/(z_1 - z_4)`, where, with
`u = (z_1 - z_2)/(z_1 - z_4)`,

```
d = epsilon(u) ( x_u + z_3/u - (z_3 + z_5)/(u - 1) ),     epsilon(u) = -(u - 1)^2/(z_4 - z_2).
```

*Proof.* Take `(alpha, beta, gamma, delta_0) = (1, -p_1, 1, -p_2)` in
Lemma 2: `Δ = p_1 - p_2` is a unit, `delta_0 != 0`, and
`u_0 = p_1/p_2` is neither 0 nor 1. So `1/u` and `1/(u - 1)` lie in `L_u`. The
subring `C_b L_u` generated by `C_b` and `L_u` consists of the finite sums
`sum beta_i g_i(u)` and contains

```
z_1 = (p_2 u - p_1)/(u - 1),  (z_1 - p_2)^{-1} = (u - 1)/(p_2 - p_1),
(z_1 - p_1)^{-1} = (u - 1)/(u (p_2 - p_1)),  epsilon(u) = -(u - 1)^2/(p_2 - p_1),
```

and `epsilon(u)^{-1} = -(p_2 - p_1)/(u - 1)^2`. (Each `z_1 - p_i` is a unit of C
by the unit criterion of Lemma 2: its `z_1`-coefficient is 1 and its value at
0 is `-p_i != 0`.) So `gamma/epsilon(u)` lies in `C_b L_u` for every gamma in
the ring, and Theorem 4 applies. For the named anchor, `p_1 = z_2` and
`p_2 = z_4`; `z_4 - z_2` lies in E (it is `z_4` modulo `p_2`, `-z_2` modulo
`p_3`, and itself modulo every other block), so it is a unit of `C_b`. Then
`gamma/epsilon(u) = -z_3/(u(u - 1)) - z_5/(u - 1) = z_3/u - (z_3 + z_5)/(u - 1)`.
QED.

In the frame of u the two poles `z_1 = z_2, z_4` and the point
`z_1 = infinity` sit at `u = 0, infinity, 1`, and `x_u + z_3/u - (z_3+z_5)/(u-1)`
is a rational Fuchsian anchor of exactly the type of W9-T Theorem 4.1, with
residues `z_3` and `-(z_3 + z_5)` in `C_b`. The window places its poles at
regular rational points c of u, that is, at the moving points
`z_1 = (c z_4 - z_2)/(c - 1)` of the original coordinate.

**Corollary 6 (three moving simple poles with zero residue sum).** Let
`p_1, p_2, p_3` be nonzero elements of `C_b` whose pairwise differences are
units of `C_b`, and `beta_1, beta_2, beta_3` in `C_b` with
`beta_1 + beta_2 + beta_3 = 0`. Then fixed-I and the affine identity hold at
`x + sum_i beta_i/(z_1 - p_i)`; for example at
`x + z_3/(z_1 - z_2) + z_5/(z_1 - z_4) - (z_3 + z_5)/(z_1 - z_7)`.

*Proof.* Put `kappa = (p_2 - p_3)/(p_2 - p_1)`, a unit of `C_b`, and
`u = kappa(z_1 - p_1)/(z_1 - p_3)`, that is
`(alpha, beta, gamma, delta_0) = (kappa, -kappa p_1, 1, -p_3)` with
`Δ = kappa(p_1 - p_3)` a unit. Then `u - 1 = (kappa - 1)(z_1 - p_2)/(z_1 - p_3)`,
since `kappa p_1 - p_3 = (kappa - 1) p_2`, and taking logarithmic derivatives,

```
epsilon(u)/u = 1/(z_1 - p_1) - 1/(z_1 - p_3),   epsilon(u)/(u - 1) = 1/(z_1 - p_2) - 1/(z_1 - p_3).
```

With `beta_3 = -beta_1 - beta_2` this gives
`sum_i beta_i/(z_1 - p_i) = epsilon(u)(beta_1/u + beta_2/(u - 1))`. Finally
`u_0 = kappa p_1/p_3 != 0` and `u_0 - 1 = (kappa - 1) p_2/p_3 != 0`, so `1/u`
and `1/(u - 1)` lie in `L_u`, and Theorem 4 applies. QED.

## 5. Scope and the next gap

1. *Reading of the class.* Write `omega_gamma = gamma dz_1`. Theorem 4 covers
   exactly the gamma for which `omega_gamma` is a `C_b`-combination of forms
   `g(u) du`, `g` in `L_u`, for one unimodular Möbius coordinate u over `C_b`.
   Corollary 5 contains PR-56 (polynomials in `z_1` over `C_b`), the
   one-pole anchors `x + beta/(z_1 - p)` of W8-T for every nonzero p in `C_b`
   and every pole order, and the two-point instances of W9-T; it does not
   contain all of PR-58, whose poles may sit at any number of rational points.
2. *Boundary of the method (not an obstruction to S).* (a) If `omega_gamma`
   has four poles that are K-points of the `z_1`-line, for instance the poles
   `z_2, z_4, z_7` and infinity of `x + z_3/(z_1 - z_2) + z_5/(z_1 - z_4) +
   z_8/(z_1 - z_7)`, and their cross-ratio is not rational, then gamma lies in
   no class of Theorem 4: the poles of `sum beta_i g_i(u) du` lie over poles
   of the `g_i` or over `u = infinity`, so their u-values are in
   `K ∩ Qbar ∪ {infinity} = Q ∪ {infinity}`, and four points of
   `P^1(Q)` have rational cross-ratio, which a Möbius map preserves. Here the
   cross-ratio `(z_7 - z_2)/(z_7 - z_4)` is not constant. In the frame
   `u = (z_1 - z_2)/(z_1 - z_4)` this anchor is a rational Fuchsian anchor plus
   one pole at the moving point `u_7 = (z_7 - z_2)/(z_7 - z_4)`, a unit of `C_b`
   with `eta_u(u_7) = delta(u_7) != 0`: the combination listed as open in W9-T,
   Section 5, item 3. (b) Two poles `p_1 != p_2` in `C_b` whose difference lies
   in some `n_m ∩ C_b`, for instance `z_2` and `z_2 + z_3`, are sent by no
   unimodular Möbius map over `C_b` to two distinct points of `P^1(Q)`: the
   images are unimodular `C_b`-points, so equal reductions modulo `n_m ∩ C_b`
   would force equal rational values. Denominators such as `1 + z_1 z_2`
   (pole `-1/z_2`, colliding with infinity modulo `n_2`, residue outside
   `C_b`) are also outside.
3. No statement about E2: like PR-58, the method is a symmetry of one testbed
   (here a change of presentation of T), not a descent step. The forcing
   hypothesis of W23-G Corollary 3.5 is not used.
4. Slices are abundant. The vector field x of T has a slice in every unimodular
   Möbius coordinate over `C_b` with nonzero denominator at zero (Lemmas 1-2), so the reopen condition of DI-41
   ("a unit-ideal vector field lacking a slice in every sandwich subring") is
   not met by T for any anchor `x + gamma`; what distinguishes the open
   anchors of item 2 is a pole configuration with a nonconstant modulus.

**First gap.** S at `x + gamma` when `omega_gamma` has at least four K-rational
poles with nonconstant cross-ratio, for example a rational Fuchsian anchor of
a Möbius frame plus one moving pole, such as
`x + z_3/(z_1 - z_2) + z_5/(z_1 - z_4) + z_8/(z_1 - z_7)`; and anchors with
colliding poles.

## 6. Checker

`research/lane_W24_E_check.py` (exact sympy arithmetic in the normal form of
T) checks the relations of Lemma 1 for
`u = (z_1 - z_2)/(z_1 - z_4)`, the identities of Corollaries 5 and 6, the
slice formula and instances of the unit criterion of Lemma 2 (including a
control with rational `u_0`, where `u - u_0` is not a unit), that `eta(gamma)`
at the named anchor has only a logarithmic `z_1`-antiderivative (so W18-T4
Corollary 4 does not reach it), and one certificate of the affine identity at
the named anchor. It supports the proofs and does not replace them.

```text
TASK / MODE / RESULT: W24-E / DISCOVER / theorem (self-audited, not yet independently audited)
CLAIM AND SCOPE: fixed-I and S at x + gamma in T for gamma = epsilon(u) sum beta_i g_i(u),
  u a unimodular Möbius coordinate over C_b with u_0 = u(0) defined, beta_i in C_b, g_i in L_u;
  contains every gamma in C_b[z_1, (z_1-p_1)^{-1}, (z_1-p_2)^{-1}] (p_i nonzero in C_b,
  p_2 - p_1 a unit), the named anchor x + z_3/(z_1-z_2) + z_5/(z_1-z_4), and three simple
  poles with zero residue sum; all of Kdim >= omega (FA-18)
EVIDENCE: Lemma 1 (frame change), Lemma 2 (Möbius slices, unit criterion),
  Proposition 3 (W6-T, W9-T, W18-T4 re-run in the frame), Theorem 4; checker
FIRST GAP: four or more K-rational poles with nonconstant cross-ratio; colliding poles
SURVIVING CONDITIONAL SUFFIX: none needed
NON-CLAIMS: no E2 removal, no universal statement, no audit yet
LEDGER: proposed new PR row (Möbius frames); relates to PR-33, PR-38, PR-48, PR-58, DI-41, FA-18
NEXT DISTINCT ACTION: a window for one moving pole added to a rational Fuchsian anchor
```
