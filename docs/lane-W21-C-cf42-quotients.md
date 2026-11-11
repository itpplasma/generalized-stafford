# W21-C: the chart module at the CF-42 instance has length two

Task W21-C, mode FALSIFY, 11 November 2026, packet P-C1. Two independent proof-audits at 09b7565: Sections
1-3 PASS (task W21-C-RA), Sections 4-7 with Corollary 7.2 and the checker PASS (task W21-C-RB); wording and
statement-scope repairs from both applied, no proof step changed. Corollary 7.2 (2) inherits the PR-7 review
level of the imported transfer. Not formalized, no novelty or priority claim.
Checker: `python3 -I research/lane_W21_C_check.py` (21 exact identity checks; separately, 8 assertions of a finite-field control that is not part of any proof).

**Question.** In the test ring `R_P` (`P = [[2,1],[1,1]]`, any prime `p`) let
`d = w^2 + w(u_1 - 3 - z) + 1 + z` and `M_2 = R_{C2}/dR_{C2}`. The affine identity S at `d` follows from the
recorded finite-length transfer once `M_2` has finite length (ledger CF-42, CF-44). Does `M_2` have a
finite-dimensional quotient other than its natural one-dimensional quotient `N0`?

**Results.**

1. *Theorem 7.1.* For every prime `p`, every finite-dimensional quotient of `M_2` has dimension at most one.
2. *Corollary 7.2.* The submodules of `M_2` are exactly `0`, `K_0` and `M_2`. So `K_0` is simple, `M_2` has
   length two, `Hom(K_0, S) = 0` for every finite-dimensional module `S`, and (by the imported transfer, at its
   recorded review level) `G(R/dR)` holds, where `G(X)` means: for every `x in X` and every `t != 0` there is
   `h in X` with `X = (x + ht)R`. By W3 Proposition 6 this gives S at `d`: for all `a != 0` and all offsets
   `B_0` there are `H, U, V` with `1 = dU + (B_0 + Ha)dV`.
3. *Reusable.* Theorem 3.1: for every finite-dimensional right `R_{C2}`-module `V`, the completion of `V` at
   `z = infinity` has a `K`-form stable under all `u^x` and under `w`. Lemma 2.2 with Corollary 2.3: a point of
   the torus `Spec K[u^{±1}]` whose orbit under the twisted action of `w` is finite is, up to a root of unity
   and a root extraction, a monomial point `u^x = mu^{Cx}` (Lemma 2.2), with `CP = PC` and no slope
   (Corollary 2.3).

The proof of Theorem 7.1 uses the valuation at `z = infinity` only; no lattice at `z = 0` and no global
constant form is used there. Corollary 7.2 (1) imports W12-C Theorem 1, whose proof reduces at the valuation
`ord_z`.

## 1. Notation, conventions, imported results

Right modules; products in the order written. `p` is a prime, `P = [[2,1],[1,1]]`, `e_1 = (1,0)`, `e_2 = (0,1)`.

* `K = F_p(mu_1, mu_2)`, `F = F_p[mu_1^{±1}, mu_2^{±1}]`, `mu^m = mu_1^{m_1} mu_2^{m_2}`; `sigma` is the
  automorphism of `K` with `sigma(mu^m) = mu^{Pm}`.
* `L2 = K(z)`; `tau_y` is the `K`-automorphism of `L2` with `tau_y(z) = mu^y z`; `sigma` is extended by
  `sigma(z) = z`. `t = z^{-1}`. Both extend to `K((t))` coefficientwise (`tau_y(t) = mu^{-y} t`).
* A right `R_{C2}`-module structure on an `L2`-space `V` consists of additive bijections `U_x` (`x in Z^2`,
  `tau_x`-semilinear) and `W` (`sigma^{-1}`-semilinear) with `U_x U_y = U_{x+y}` and `W U_x = U_{P^{-1}x} W`;
  `v·u^x = U_x(v)`, `v·w = W(v)` (W7-P2, Section 0). "Finite-dimensional" means over `L2`.
* `d = w^2 + w(u_1 - 3 - z) + 1 + z`, so `v·d = W^2 v + U_{e_1} W v - (3+z) W v + (1+z) v`.
  `M_2 = R_{C2}/dR_{C2}` with generator `ē`; `N0 = L2` with `U_x = tau_x`, `W = sigma^{-1}` is a quotient of
  `M_2` by `ē -> 1`; `K_0 = ker(M_2 -> N0)` (W12-C).
* `C1 = K[u_1^{±1}, u_2^{±1}]`. `alpha` is the ring automorphism of `C1` with `alpha(u^x) = u^{Px}`,
  `alpha|K = sigma`; `theta` is the `K`-automorphism with `theta(u^x) = mu^x u^x`. They commute.
* A **constant module** is a finite-dimensional `K`-space `V_0` with `K`-linear automorphisms `U_x`
  (`U_x U_y = U_{x+y}`) and a `sigma^{-1}`-semilinear bijection `W` with `W U_x = U_{P^{-1}x} W`. It is a right
  `C1`-module by `s·(u^x k) = U_x(s) k`, and, since `W(U_x(s) k) = U_{P^{-1}x}(W s) sigma^{-1}(k)`,
  `W(s·c) = W(s)·alpha^{-1}(c)` for `c in C1`.                                                        (1.1)
  A submodule is a `K`-subspace stable under all `U_x` and `W` (hence under `W^{-1}`). `K_triv` is `K` with
  `U_x = 1`, `W = sigma^{-1}`.
* For a constant module `V_0`, `V_0((t)) = V_0 ⊗_K K((t))` with `U_x(s ⊗ f) = U_x(s) ⊗ tau_x(f)`,
  `W(s ⊗ f) = W(s) ⊗ sigma^{-1}(f)`, and `v·d` defined by the formula above. Its elements are written
  `v = sum_{k <= n} s_k z^k`, `s_k in V_0`; if `s_n != 0`, `n` is the degree of `v`. A **solution** is a `v`
  with `v·d = 0`. For a submodule `V_0'`, the image of `v` in `(V_0/V_0')((t))` is again a solution.

Imported results (all for right modules):

* (W7-P2 L3) [W7-P2](lane-W7-P2-chart-C2-simple.md), Lemma 3 (audited): every finite-dimensional right
  `R_{C2}`-module has a lattice `Lambda` over `O = K[t]_{(t)}` with `U_x(Lambda) = Lambda` for all `x`.
* (W12-C) [W12-C](lane-W12-C-designed-counterexample.md), Theorem 1 with Corollary 3 (audited): every nonzero
  `R_{C2}`-submodule of `M_2` has finite `L2`-codimension. The proof of Corollary 3 uses W8-P Theorem M1
  ([W8-P](lane-W8-P-end-dominance.md); finitely generated torsion modules with bijective `w`-action over
  `L2*Z^2` are finite-dimensional).
* (Transfer) [W6-H](lane-W6-H-horizontal-anchors.md), Theorem A, C2 version (audited at PR-7 review level): a
  finitely generated Goldie-torsion right `R_P`-module `D` with `D_{C2}` of finite length satisfies `G(D)`
  (for every `x in D` and `t != 0` some `h in D` has `D = (x + ht)R`); and W3, Proposition 6: `G(R/dR)` is
  equivalent to S at `d` for all `a != 0` and all offsets.
* Standard facts on valuations, integral closure and derivations of function fields, named where used.

## 2. Monomial calculus and equivariant points

**Lemma 2.1.** Let `𝔽` be a finite field, `F_𝔽 = 𝔽[nu_1^{±1}, nu_2^{±1}]`, `K_𝔽 = 𝔽(nu_1, nu_2)`,
`Q in GL_2(Z)` without an eigenvalue that is a root of unity, `rho` the `𝔽`-automorphism with
`rho(nu^a) = nu^{Qa}`, and `lambda in 𝔽^×`.

* (M) If `f in F_𝔽 \ 0` and `rho^j(f) in f F_𝔽` for some `j != 0`, then `f` is a unit (a monomial).
* (F1) If `y in K_𝔽` and `y - lambda rho(y) in F_𝔽`, then `y in F_𝔽`.
* (F2) If `y in F_𝔽` and `f = y - lambda rho(y) = sum_a f_a nu^a`, then `f_0 = (1 - lambda) y_0` and
  `sum_{j in Z} lambda^{-j} f_{Q^j a} = 0` for every `a != 0`.
* (F3) `{y in K_𝔽 : y = lambda rho(y)}` is `𝔽` if `lambda = 1` and `0` otherwise.

*Proof.* (M) Write `rho^j(f) = eps f`. Since `rho^j` is an automorphism of the factorial ring `F_𝔽`, `f` and
`rho^j(f)` have the same number of prime factors, so `eps = c nu^b` is a unit, and `Q^j N(f) = N(f) + b` for
the Newton polygon `N(f)`. If `N(f)` is not a point, `Q^j` permutes the finitely many directions of its edges
(of the segment itself, if it is a segment), so a power of `Q` fixes a nonzero integer vector up to sign,
against the hypothesis on `Q`. (F1) Write `y = a/b` in lowest terms in `F_𝔽` and suppose `b` is not a
unit. Let `Sigma` be the finite set of prime factors of `b` up to units. By (M) the primes `rho^j(pi)`,
`j in Z`, are pairwise non-associate; take `pi in Sigma` and `j >= 0` maximal with `rho^j(pi) in Sigma`. Then
`rho^{j+1}(pi)` divides the denominator of `rho(y)` but not that of `y`, so `y - lambda rho(y)` is not in
`F_𝔽`. (F2) `(rho y)_a = y_{Q^{-1}a}`, so `f_{Q^j a} = y_{Q^j a} - lambda y_{Q^{j-1} a}`, and the finite sum
telescopes. (F3) By (F1) `y in F_𝔽`, and `y_a = lambda y_{Q^{-1}a}`; the orbit of `a != 0` is infinite and
the support finite, so `y = y_0` and `y_0 = lambda y_0`. `[]`

For `𝔽 = F_p`, `nu = mu`, `Q = P^j` (`j != 0`): `K^{sigma^j} = F_p`. The eigenvalues of `P` are
`(3 ± sqrt 5)/2`, so Lemma 2.1 applies to every `Q = P^j`, `j != 0`.

**Lemma 2.2 (equivariant points).** Let `K'` be a finite extension field of `K`, `kappa'` the algebraic closure
of `F_p` in `K'`, `j != 0`, `phi` an automorphism of `K'` with `phi|K = sigma^j`, and `xi: Z^2 -> K'^×` a
homomorphism, written `x -> xi^x`, such that `phi(xi^x)` lies in `kappa'^× · mu^{Z^2} · xi^{Z^2}` for every
`x`. Then there are `N >= 1` and `C in M_2(Z)` such that `xi^{Nx} mu^{-Cx} in kappa'^×` for all `x`.

*Proof.* The strategy is to show that the `xi^x` are units over the torus, that the unit group modulo constants
is finitely generated, and that logarithmic derivatives bound the rank of the group generated by `mu` and `xi`.

*Reduction to a separable extension.* Let `K'_s` be the separable closure of `K` in `K'`; `phi(K'_s) = K'_s`,
and `xi^{p^e x} in K'_s` for some `e`. The hypotheses hold for `(K'_s, phi, xi^{p^e})` (note `kappa' ⊆ K'_s`: `kappa'` is perfect,
hence separable over `F_p` and over `K`), and the conclusion for
it gives the conclusion for `xi` with `N` replaced by `p^e N`. So assume `K'/K` separable. Elements of `K'`
fixed by a power `phi^r`, `r >= 1`, lie in `kappa'`: the minimal polynomial over `K` of such an element is
fixed by `sigma^{jr}`, so its coefficients lie in `K^{sigma^{jr}} = F_p`.

*Step 1 (units).* Let `𝒱` be the set of discrete valuations of `K'` that extend `ord_pi` for an irreducible
non-unit `pi` of `F`, and `𝒪'` the integral closure of `F` in `K'`. Each `f in K'^×` has `v(f) != 0` for only
finitely many `v in 𝒱`, and `f in 𝒪'^×` iff `v(f) = 0` for all `v in 𝒱` (`F` is the intersection of the
valuation rings of the `ord_pi`; an element of `K'` integral over every localization `F_(pi)` has a minimal
polynomial over `K` with coefficients in the intersection of the `F_(pi)`, which is `F`; this holds for every
finite extension, separable or not). `v -> v∘phi` permutes `𝒱`, and `v∘phi^r` extends `ord_{sigma^{-jr} pi}`, so by
(M) every orbit is infinite. The set `Sigma = {v in 𝒱 : v(xi^{e_1}) != 0 or v(xi^{e_2}) != 0}` is finite, and
`v in Sigma` implies `v∘phi^{-1} in Sigma`, because `xi^{e_i} = phi^{-1}(phi(xi^{e_i}))` and `phi(xi^{e_i})` is
a product of a constant, a unit `mu^b` of `F` and some `xi^y`. A finite set stable under a permutation with
infinite orbits is empty. So `xi^x in 𝒪'^×`.

*Step 2 (finite generation).* Let `𝒱_0` be the finite set of valuations of `K'` extending the monomial
valuations `val_eta(sum c_b mu^b) = min{eta·b : c_b != 0}` of `K`, `eta in {±e_1, ±e_2}`. The map
`𝒪'^× -> prod_{v in 𝒱_0} v(K'^×)` (the product of the value groups), `f -> (v(f))_v`, has kernel `kappa'^×`: if `f in 𝒪'^×` is not algebraic over `F_p`, its
minimal polynomial over `K` has coefficients in `F` (`F` is integrally closed) and a coefficient `c` outside
`F_p`; `c` has a nonzero exponent `b` in its support, and `eta·b < 0` for one of the four `eta`, so
`val_eta(c) < 0`; then some root of the polynomial has negative value at an extension of `val_eta` to a normal
closure, and transporting by the corresponding embedding gives `v in 𝒱_0` with `v(f) < 0`. Hence
`𝒰 := 𝒪'^×/kappa'^×` is a finitely generated free abelian group, on which `phi` acts.

*Step 3 (logarithmic derivatives).* Let `H ⊆ 𝒰` be the subgroup of all classes `f` with `f^r` in the image of
`mu^{Z^2} · xi^{Z^2}` for some `r >= 1`. It is finitely generated, `phi(H) ⊆ H`, and `f^p in H` implies
`f in H`. Let `D_a` (`a in F_p^2`) be the derivation of `K'` extending `mu^b -> (a·b) mu^b` on `K` (unique,
since `K'/K` is separable algebraic). The elements `mu^b`, `0 <= b_i < p`, form a basis of `K'` over `K'^p`,
`D_a` is `K'^p`-linear and `D_a(h^p mu^b) = (a·b) h^p mu^b`. Uniqueness gives
`phi D_a phi^{-1} = D_{a'}` with `a' = (P^{-j})^T a`. The set
`𝒟 = {D_a(f)/f : a in F_p^2, f in 𝒪'^× with class in H}` is finite, because `(a, f) -> D_a(f)/f` is
biadditive, vanishes on constants and on `p`-th powers, and `H/pH` is finite; and `phi(𝒟) ⊆ 𝒟`,
because `phi(D_a(f)/f) = D_{a'}(phi f)/phi(f)`. So every element of `𝒟` is fixed by a power of `phi` and
lies in `kappa' ⊆ K'^p`. Thus each such `f` is a simultaneous eigenvector of the `D_a` with eigenvalues in
`K'^p`; in the basis above this forces `f = h^p mu^b` for exactly one basis exponent `b`, with eigenvalues
`a·b in F_p`. The map `H -> F_p^2`, `f -> b mod p`, is a homomorphism with kernel `pH`: if `b = 0`, then
`f = h^p`, `h` is a unit of `𝒪'`, and its class lies in `H`. So `H/pH` embeds in `F_p^2` and `H` has rank at
most two. The image of `mu^{Z^2}` in `H` has rank two (`mu^b` is constant only for `b = 0`), hence finite
index: some `N >= 1` has `xi^{Nx} in kappa'^× mu^{Z^2}` for all `x`, and the exponent is additive in `x`. `[]`

**Corollary 2.3.** Let `𝔪` be a maximal ideal of `C1`, `K' = C1/𝔪`, `xi^x = u^x + 𝔪`, and suppose
`alpha^{-m}(𝔪) = theta^k(𝔪)` with `m != 0`, `k in Z`. Then `k = 0`, and there are `N >= 1` and
`C in M_2(Z)` with `CP = PC` such that `xi^{Nx} mu^{-Cx}` is a root of unity for every `x`.

*Proof.* `beta = theta^{-k} alpha^{-m}` fixes `𝔪` and induces an automorphism `phi` of `K'` with
`phi|K = sigma^{-m}` and `phi(xi^x) = mu^{-k P^{-m} x} xi^{P^{-m} x}`. Lemma 2.2 gives
`xi^{Nx} = c_x mu^{Cx}` with constants `c_x`. Applying `phi` to both sides and comparing the monomials in `mu`
(a monomial `mu^b` is constant only for `b = 0`) gives `-kN P^{-m} + C P^{-m} = P^{-m} C`, i.e.
`P^{-m} C P^m = C - kN`. Traces give `kN = 0`, so `k = 0` and `C` commutes with `P^m`. The commutant of the
non-scalar matrix `P^m` in `M_2(Q)` is `Q[P^m] = Q[P]`, so `CP = PC`. `[]`

## 3. Formal constant form at infinity

**Theorem 3.1.** Let `V` be a finite-dimensional right `R_{C2}`-module and `V̂ = V ⊗_{L2} K((t))`, with `U_x`
and `W` extended semilinearly. There is a `K`-subspace `V_0 ⊆ V̂` with `U_x(V_0) = V_0` for all `x`,
`W(V_0) = V_0`, such that `V_0 ⊗_K K((t)) -> V̂` is bijective. So `V_0` is a constant module and
`V̂ = V_0((t))` compatibly with `U_x`, `W` and `d`. For every `n in Z`, `V_0 z^n` has the same properties.

*Proof.* The strategy is to decompose the vectors of `V̂` that are finite under the `U_x` by maximal ideals of
`C1`, to choose one ideal in every `theta`-orbit, and to make the choice `alpha`-stable by Corollary 2.3.

(a) `V̂` is a right `C1`-module by `v·(u^x k) = U_x(v) k`, and
`(vt)·c = (v·theta^{-1}(c)) t`, `W(v·c) = W(v)·alpha^{-1}(c)`.                                       (3.1)
For a maximal ideal `𝔪` of `C1` put `V̂[𝔪] = {v : v·𝔪^M = 0 for some M}`. By (3.1),
`V̂[𝔪] t = V̂[theta 𝔪]` and `W(V̂[𝔪]) = V̂[alpha^{-1} 𝔪]`, and the sum of the `V̂[𝔪]` is direct. `theta` acts
freely on maximal ideals: if `theta^j(𝔪) = 𝔪`, `theta^j` induces a `K`-automorphism `psi` of `C1/𝔪` with
`psi(xi^x) = mu^{jx} xi^x`; `psi` has finite order `r`, so `mu^{rjx} = 1` and `j = 0`.

(b) Let `Lambda` be as in (W7-P2 L3), `n = dim V`, and `Λ̂ = Lambda ⊗_O K[[t]] ⊆ V̂`: a free `K[[t]]`-module of
rank `n` with `U_x(Λ̂) = Λ̂` and `V̂ = ∪_k Λ̂ t^{-k}`. Each `Λ_j = Λ̂/Λ̂ t^j` is a `C1`-module of finite
`K`-dimension, hence the direct sum of its primary components `(Λ_j)_𝔪`, and taking components is exact. Put
`Λ̄ = Λ_1` and `Sigma_0 = {𝔪 : Λ̄_𝔪 != 0}`, a finite set. By (3.1), multiplication by `t^i` maps `Λ̄_𝔫`
bijectively onto the `theta^i 𝔫`-component of `Λ̂ t^i/Λ̂ t^{i+1}`. For fixed `𝔪` the set
`I(𝔪) = {i >= 0 : theta^{-i} 𝔪 in Sigma_0}` is finite (`theta` acts freely), and
`(Λ_{j+1})_𝔪 -> (Λ_j)_𝔪` is bijective for `j > max I(𝔪)`. So `P_𝔪 := lim_j (Λ_j)_𝔪 ⊆ lim_j Λ_j = Λ̂` has
finite dimension `sum_{i in I(𝔪)} dim Λ̄_{theta^{-i} 𝔪}`, maps onto `Λ̄_𝔪`, and equals `Λ̂ ∩ V̂[𝔪]` (one power
of `𝔪` kills `P_𝔪` modulo every `t^j`, because the transition maps `(Λ_{j+1})_𝔪 -> (Λ_j)_𝔪` are `C1`-linear
isomorphisms for `j > max I(𝔪)`).

(c) For a `theta`-orbit `Theta` put `r_Theta = sum_{𝔫 in Theta} dim Λ̄_𝔫`; then `sum_Theta r_Theta = n`. For
`𝔪 in Theta`, `V̂[𝔪] = ∪_k P_{theta^k 𝔪} t^{-k}` is an increasing union of spaces of dimension `r_Theta` for
large `k`, so `dim_K V̂[𝔪] = r_Theta`.

(d) Let `X` be a set of maximal ideals with exactly one element in every orbit `Theta` with `r_Theta != 0`, and
`V_X = ⊕_{𝔪 in X} V̂[𝔪]`. Then `dim_K V_X = n`, `U_x(V_X) = V_X`, and `V_X · K[t, t^{-1}]` contains
`⊕_𝔪 P_𝔪`, which maps onto `Λ̄`; by Nakayama's lemma it generates `Λ̂` over `K[[t]]`. So `V_X` spans `V̂` over
`K((t))`, and `V_X ⊗_K K((t)) -> V̂` is a surjection of `n`-dimensional spaces, hence bijective.

(e) The set `𝔖 = {𝔪 : V̂[𝔪] != 0}` is stable under `theta^{±1}` and `alpha^{±1}`, and `𝔖/theta` is finite (by (c), `𝔖` is the union of the `theta`-orbits that meet `Sigma_0`). As
`alpha` permutes `𝔖/theta`, every `𝔪 in 𝔖` has `alpha^{-m} 𝔪 = theta^k 𝔪` for some `m >= 1`, and `k = 0` by
Corollary 2.3: `alpha`-orbits in `𝔖` are finite. An `alpha`-orbit meets a `theta`-orbit at most once:
`alpha^{-m} 𝔪 = theta^k 𝔪` with `k != 0` needs
`m != 0`, against Corollary 2.3. So `X` can be chosen as a union of `alpha`-orbits, one above each orbit of
`alpha` in `𝔖/theta`. Then `W(V_X) = V_X`; put `V_0 = V_X`. Finally `V_0 z^n = V_{theta^{-n} X}`. `[]`

## 4. Expansions

**Lemma 4.1.** Let `V_0` be a constant module and `v = sum_{k <= n} s_k z^k in V_0((t))`. The coefficient of
`z^k` in `v·d` is
`A_k(s_k) + (1 - W)(s_{k-1})`,  `A_k := W^2 + mu_1^k U_{e_1} W - 3W + 1`  (`s_{n+1} = 0`).
In particular the leading coefficient of a nonzero solution is fixed by `W`.

*Proof.* `W(s z^k) = W(s) z^k` and `U_{e_1}(s z^k) = U_{e_1}(s) mu_1^k z^k`; collect powers of `z` in
`W^2 v + U_{e_1} W v - (3+z) W v + (1+z) v` (checker (2)). `[]`

**Lemma 4.2.** The solutions in `K_triv((t)) = K((t))` are the constants `F_p`.

*Proof.* Here `A_k = sigma^{-2} + (mu_1^k - 3) sigma^{-1} + 1`. Let `h` be a nonzero solution of degree `m`.
By Lemma 4.1 and (F3), `h_m = gamma in F_p^×`, and the coefficient of `z^m` gives
`gamma (1 - mu_1^m) = (1 - sigma^{-1}) h_{m-1}`. By (F1) `h_{m-1} in F`, and by (F2) the constant term of the
left side vanishes, so `m = 0`. Constants are solutions, so `h - gamma` is a solution of negative degree, hence
zero. `[]`

## 5. Simple constant modules with a solution

**Proposition 5.1.** Let `V_0` be a simple constant module and `v in V_0((t))` a nonzero solution of degree
`n` with leading coefficient `f`. Then `V_0 = fK`, `U_x(f) = mu^{-nx} f`, `W(f) = f`, and `v = z^n f`.

*Proof.* The strategy is to show that `V_0` is a quotient of `C1` on which `W` acts through `alpha^{-1}`, to
evaluate the solution at the points of a finite `alpha`-orbit, which are monomial up to roots of unity by
Corollary 2.3, and to read the three top coefficients with Lemma 2.1.

*Step 1.* `W(f) = f` by Lemma 4.1. By (1.1), `W(f·c) = f·alpha^{-1}(c)`, so `f·C1` is a nonzero submodule and
`V_0 = f·C1 = C1/I` with `I = ann(f)`, `alpha(I) = I`, `f = 1̄`, `U_x` multiplication by `u^x` and `W` induced
by `alpha^{-1}`. `I` has finite codimension, and `alpha` permutes the finitely many maximal ideals containing
`I`. Fix one of them, `𝔪_0`, and `m >= 1` with `alpha^{-m}(𝔪_0) = 𝔪_0`.

*Step 2.* By Corollary 2.3 (`k = 0`) there are `N >= 1` and `C` with `CP = PC` such that
`xi^{Nx} mu^{-Cx}` is a root of unity, `xi^x = u^x + 𝔪_0`. In an algebraic closure of `C1/𝔪_0` choose `nu_i`
with `nu_i^N = mu_i`; then `zeta_x := xi^x nu^{-Cx}` is a root of unity, and `zeta: Z^2 -> 𝔽^×` is a character
with values in a finite field `𝔽`. Put `K_N = 𝔽(nu_1, nu_2) ⊇ K`, `F_N = 𝔽[nu^{±1}]`, and let `sigma_N` be the
`𝔽`-automorphism `nu^a -> nu^{Pa}`, which extends `sigma`. Let `omega_0: C1 -> K_N` be reduction modulo `𝔪_0`,
so `omega_0(u^x) = zeta_x nu^{Cx}`, and `omega_i := sigma_N^i ∘ omega_0 ∘ alpha^{-i}` for `i in Z`. Each
`omega_i` is a `K`-algebra homomorphism with kernel `alpha^i(𝔪_0) ⊇ I`, and
`omega_i(u^x) = zeta_{P^{-i}x} nu^{Cx}`,   `omega_i(alpha^{-1} c) = sigma_N^{-1} omega_{i+1}(c)`.
Let `L >= 1` with `zeta∘P^{-L} = zeta`; then `omega_{i+L} = omega_i`. Put `zeta^{(i)} = zeta_{P^{-i} e_1}` and
`g_{i,k} = omega_i(s_k) in K_N`, so `g_{i,n} = 1`. Applying `omega_i` to Lemma 4.1 gives, for all `i in Z/L`
and `k <= n` (write `sigma` for `sigma_N`; `mu_1 = nu^{N e_1}`):
`sigma^{-2} g_{i+2,k} + (zeta^{(i)} nu^{C e_1} mu_1^k - 3) sigma^{-1} g_{i+1,k} + g_{i,k}
   = sigma^{-1} g_{i+1,k-1} - g_{i,k-1}`.                                                            (5.1)
If `sigma^{-1} y_{i+1} - y_i = f_i` for all `i in Z/L`, then, applying `sigma^{-i}` and summing,
`y_0 - rho(y_0) = - sum_{i<L} sigma^{-i}(f_i)`,   `rho := sigma_N^{-L}`.                              (5.2)
Lemma 2.1 applies to `(𝔽, nu, Q = P^{-L}, rho, lambda = 1)`. For `a != 0` the vectors `P^{-i} a`,
`0 <= i < L`, lie in pairwise different `Q`-orbits.

*Step 3 (`k = n`).* With `c = (C + nN) e_1`, (5.1) reads
`sigma^{-1} g_{i+1,n-1} - g_{i,n-1} = zeta^{(i)} nu^c - 1`, and (5.2) gives
`g_{0,n-1} - rho(g_{0,n-1}) = sum_{i<L} (1 - zeta^{(i)} nu^{P^{-i}c})`. By (F1), `g_{0,n-1} in F_N`. If
`c != 0`, the `Q`-orbit of `c` carries the single coefficient `-zeta^{(0)} != 0`, against (F2). So `c = 0`.
Since `C = a + b(P - 1)` with `a, b in Z` (checker (1)), `C e_1 = (a+b, b) = (-nN, 0)` gives `C = -nN`. Hence
`omega_i(u^x) = zeta_{P^{-i}x} mu^{-nx}`, and with `h_{i,j} := g_{i,n+j}` (`j <= 0`, `h_{i,0} = 1`), (5.1) is
`sigma^{-2} h_{i+2,j} + (zeta^{(i)} mu_1^j - 3) sigma^{-1} h_{i+1,j} + h_{i,j}
   = sigma^{-1} h_{i+1,j-1} - h_{i,j-1}`.                                                            (5.3)

*Step 4 (`j = 0`).* (5.3) reads `sigma^{-1} h_{i+1,-1} - h_{i,-1} = zeta^{(i)} - 1`. By (5.2), (F1) and (F2)
(constant term), `sum_{i<L} (zeta^{(i)} - 1) = 0` and `h_{0,-1} = rho(h_{0,-1})`, so `h_{0,-1} in 𝔽` by (F3).
The recursion then gives `b_i := h_{i,-1} in 𝔽` for all `i`, with `b_{i+1} - b_i = zeta^{(i)} - 1`.

*Step 5 (`j = -1`).* (5.3) reads
`b_{i+2} - 3 b_{i+1} + b_i + zeta^{(i)} b_{i+1} nu^{-N e_1} = sigma^{-1} h_{i+1,-2} - h_{i,-2}`, and (5.2)
gives `h_{0,-2} - rho(h_{0,-2}) = - sum_{i<L} (b_{i+2} - 3 b_{i+1} + b_i) - sum_{i<L} zeta^{(i)} b_{i+1}
nu^{-N P^{-i} e_1}`. By (F1) and (F2), applied to the orbit of `-N P^{-i} e_1`, `zeta^{(i)} b_{i+1} = 0` for
every `i`. So all `b_i = 0`, hence all `zeta^{(i)} = 1`. As `e_1` and `P^{-1} e_1 = (1,-1)` generate `Z^2`,
`zeta = 1`.

*Step 6.* So `omega_0(u^x) = mu^{-nx}`. As `𝔪_0` was arbitrary, every maximal ideal containing `I` is the kernel
`𝔪_{(n)}` of
`u^x -> mu^{-nx}`, which is `alpha`-stable. `V_0·𝔪_{(n)}` is a submodule by (1.1), and it is proper because
`𝔪_{(n)}` is nilpotent modulo `I`; so it is zero, `I = 𝔪_{(n)}`, `V_0 = fK` and `U_x(f) = mu^{-nx} f`. The
map `K((t)) -> V_0((t))`, `h -> z^n f h`, intertwines `tau_x`, `sigma^{-1}` with `U_x`, `W`; by Lemma 4.2,
`v = gamma z^n f` with `gamma in F_p^×`, and `gamma = 1` because `f` is the leading coefficient. `[]`

## 6. Extensions of the trivial module

**Proposition 6.1.** Let `E` be a constant module and `S ⊆ E` a simple submodule with `E/S ≅ K_triv`. Let
`v in E((t))` be a solution whose image in `(E/S)((t))` is nonzero. Then `E = S ⊕ T` for a submodule `T`.

*Proof.* The strategy is to describe the extension by a pair `(delta, c)`, to split it when `S` has no
`U`-fixed vector, and otherwise to solve the coefficient equations of Lemma 4.1 in `S`, where `S` is `K` or a
field `𝔽(mu)` with a constant twist.

Choose `e in E` mapping to `1`, and put `delta_x = U_x(e) - e`, `c = W(e) - e`, both in `S`. Then
`delta_{x+y} = U_y(delta_x) + delta_y`, and `W U_{Py} = U_y W` on `e` gives
`c + W(delta_{Py}) = delta_y + U_y(c)`.                                                               (6.1)
The `U`-fixed vectors of `S` form a submodule, so either there is none except `0`, or all `U_x` are the
identity on `S`.

*Case 0: no nonzero `U`-fixed vector in `S`.* Let `𝔪_1 = (u_1 - 1, u_2 - 1)` and `J = ann_{C1}(S)`. If
`J ⊆ 𝔪_1`, the `𝔪_1`-primary part of `S` is nonzero and contains a `U`-fixed vector; so `J + 𝔪_1 = C1`, and
some `a = a_1 (u_1 - 1) + a_2 (u_2 - 1)` acts as the identity on `S`. Put
`h = delta_{e_1}·a_1 + delta_{e_2}·a_2`. The cocycle rule for `e_1 + e_2` gives
`(U_{e_1} - 1) delta_{e_2} = (U_{e_2} - 1) delta_{e_1}`, hence `(U_{e_i} - 1) h = delta_{e_i}·a = delta_{e_i}`,
and `e' = e - h` is fixed by all `U_x`. With `c' = W(e') - e'`, (6.1) gives `U_y(c') = c'`, so `c' = 0`, and
`T = e'K` is a submodule.

*From now on `U_x = 1` on `S`.* Then `delta` is additive and (6.1) is `W(delta_{Py}) = delta_y`. By Lemma 4.2
the image of `v` is a constant in `F_p^×`; scale it to `1`, so `v = e + g` with `g in S((t))`. A direct
computation (checker (4)) gives `e·d = W(c) - c - zc + delta_{e_1}`, so
`g·d = zc + c - W(c) - delta_{e_1}`,                                                                  (6.2)
and by Lemma 4.1 the coefficient of `z^k` in `g·d` is `A_k(g_k) + (1 - W) g_{k-1}` with
`A_k = W^2 + (mu_1^k - 3) W + 1` on `S`. Let `m` be the degree of `g` (`g = sum_{k <= m} g_k z^k`).

*Case 1: `delta = 0`.* If `m <= 0` or `g = 0` (put `g_0 = 0` if `m < 0`), the coefficient of `z` in (6.2) is
`(1 - W) g_0 = c`; then
`e' = e + g_0` is fixed by `W` and by all `U_x`, and `T = e'K`. If `m >= 1`, the coefficient of `z^{m+1}` gives
`W(g_m) = g_m`; then `g_m K` is a submodule, `S = g_m K ≅ K_triv`, and (6.2) becomes an equation in `K((t))`
with `W = sigma^{-1}`, `c in K`. For `m >= 2`, `g_m = gamma in F_p^×` and the coefficient of `z^m` is
`gamma (mu_1^m - 1) + (1 - sigma^{-1}) g_{m-1} = 0`, impossible by (F1), (F2) (constant term). For `m = 1`:
`g_1 = gamma in F_p^×`; `z^1`: `c = gamma (mu_1 - 1) + (1 - sigma^{-1}) g_0`; `z^0`, with
`A_0 = (1 - sigma^{-1})^2` and (F3): `g_{-1} = gamma (mu_1 - 1) + kappa_0`, `kappa_0 in F_p`; `z^{-1}`:
`A_{-1}(g_{-1}) + (1 - sigma^{-1}) g_{-2} = 0`, where (checker (3))
`A_{-1}(g_{-1}) = (gamma - kappa_0) + (kappa_0 - gamma) mu_1^{-1} + gamma mu_1 - 3 gamma mu_1 mu_2^{-1}
   + gamma mu_1^2 mu_2^{-3} + gamma mu_2^{-1}`.
The form `q(x) = x_1^2 - x_1 x_2 - x_2^2` is `P`-invariant, and `(0,-1)` is the only exponent of this
polynomial with `q = -1`, with coefficient `gamma != 0`. By (F1) `g_{-2} in F`, and (F2) for the orbit of
`(0,-1)` gives a contradiction. So `m <= 0`, and `E` splits.

*Case 2: `delta != 0`; this case does not occur.* Put `D_i = delta_{e_i}`. By (6.1),
`W^{-1} D_1 = 2 D_1 + D_2` and `W^{-1} D_2 = D_1 + D_2`, so `D_1 != 0`, `D_2 = (W^{-1} - 2) D_1`, and
`(W^{-2} - 3 W^{-1} + 1) D_1 = 0`. The finite set `Q_0 = F_p D_1 + F_p D_2` is stable under `W^{±1}`. Let
`Q_1 ⊆ Q_0` be a minimal nonzero `W`-stable `F_p`-subspace. Since `W^{-1}` satisfies `X^2 - 3X + 1` on
`Q_0 = F_p[W^{-1}] D_1`, `𝔽 := F_p[W^{-1}|Q_1]` is a field `F_p(theta_0)` with
`theta_0^2 - 3 theta_0 + 1 = 0`, and `Q_1 = 𝔽 q_1`. The `K`-span of `Q_1` is a nonzero
submodule, hence `S`. The `K`-linear map `𝔽 ⊗_{F_p} K = 𝔽(mu) -> S`, `a ⊗ kappa -> (a q_1) kappa`, is onto and
carries `T_0 := theta_0^{-1} sigma^{-1}` (`sigma` extended `𝔽`-linearly) to `W`. Its kernel `X` is stable under
`T_0^r = 1 ⊗ sigma^{-r}`, `r` the order of `theta_0`; a vector of `X` of minimal support in an `F_p`-basis of
`𝔽`, with one coordinate `1`, is fixed by `sigma^{-r}` (the difference has smaller support), so `X` is spanned
by `X ∩ 𝔽`, which is stable under `theta_0^{-1}`, hence an `𝔽`-subspace of `𝔽`; as `S != 0`, `X = 0`. So
`S = 𝔽(mu)` with `W = T_0`, `U_x = 1`. An element of `𝔽(mu)` with finite `T_0`-orbit is fixed by a power of
`sigma^{-r}`, so lies in `𝔽` by (F3); hence `D_1 = a_1 in 𝔽^×`.

Now (6.2) is an equation for `g in 𝔽(mu)((t))`, `c in 𝔽(mu)`. `1 - T_0` is injective on `𝔽(mu)` by (F3)
(`theta_0 != 1`, since `1 - 3 + 1 != 0`). If `m >= 1`, the coefficient of `z^{m+1}` gives
`(1 - T_0) g_m = 0`; so `m <= 0`. `z^1`: `(1 - T_0) g_0 = c`. `z^0`, with `A_0 = (1 - T_0)^2`:
`(1 - T_0) g_{-1} = -a_1`, whose unique solution is the constant `y_0 = -a_1/(1 - theta_0^{-1}) != 0`. `z^{-1}`:
`A_{-1}(y_0) + (1 - T_0) g_{-2} = 0` with
`A_{-1}(y_0) = y_0 (theta_0^{-2} - 3 theta_0^{-1} + 1) + y_0 theta_0^{-1} mu_1^{-1} = y_0 theta_0^{-1} mu_1^{-1}`
(checker (4)). By (F1) for `(𝔽, mu, P^{-1}, sigma^{-1}, lambda = theta_0^{-1})`, `g_{-2} in 𝔽[mu^{±1}]`, and
(F2) for the orbit of `-e_1` gives `y_0 theta_0^{-1} = 0`, a contradiction. `[]`

## 7. The theorem

**Theorem 7.1.** For every prime `p`, every finite-dimensional quotient `V` of `M_2` has `dim_{L2} V <= 1`.

*Proof.* The strategy is to pass to the constant form of `V` at infinity and to apply Proposition 5.1 to its
simple quotients and Proposition 6.1 to its second layer.

Let `V != 0`, `v_0` the image of `ē`, and `V_0` as in Theorem 3.1, so `dim_K V_0 = dim_{L2} V`. In
`V̂ = V_0((t))`, `v_0` is a solution, and it generates: `V = sum_{x,j} U_x W^j(v_0) L2`, so
`V̂ = sum_{x,j} U_x W^j(v_0) K((t))`. Hence the image of `v_0` in `(V_0/V_0')((t))` generates in the same
sense, and is nonzero, for every proper submodule `V_0'`.

Let `V_0'` be a maximal submodule and `n` the degree of the image of `v_0` in `(V_0/V_0')((t))`. By
Proposition 5.1, `V_0/V_0' = fK` with `U_x(f) = mu^{-nx} f`, `W(f) = f`. Replacing `V_0` by `V_0 z^n` we may
assume `n = 0`, so `V_0/V_0' ≅ K_triv`. Suppose `V_0' != 0`,
let `V_0''` be a maximal submodule of `V_0'`, `E = V_0/V_0''`, `S = V_0'/V_0''`, and `v̄` the image of `v_0` in
`E((t))`. Proposition 6.1 gives `E = S ⊕ T`. Then `S ≅ E/T` is a simple quotient of `V_0`, so by
Proposition 5.1 the `S`-component of `v̄` is `z^{n'} f'` with `U_x(f') = mu^{-n'x} f'`, `W(f') = f'`; and the
`T`-component is a solution in `T((t)) ≅ K_triv((t))`, hence `gamma f_T` with `gamma in F_p`, `f_T` a
generator fixed by `U_x` and `W` (Lemma 4.2). Therefore `U_x(v̄) = v̄` and `W(v̄) = v̄`, and `v̄` generates
only the line `v̄ K((t))` of the two-dimensional space `E((t))`. This contradicts generation. So `V_0' = 0`
and `dim V = 1`. `[]`

**Corollary 7.2.** For every prime `p`:

1. The `R_{C2}`-submodules of `M_2` are `0`, `K_0`, `M_2`. In particular `K_0` is simple, `M_2` has length
   two, and `Hom(K_0, S) = 0` for every finite-dimensional `R_{C2}`-module `S`.
2. At the recorded review level of the imported transfer (W6-H Theorem A, C2 version, hence W3 Lemma 3 and
   the PR-7 review level), `G(R/dR)` holds, and so does S at `d`: for all `a != 0` and all offsets `B_0`
   there are `H, U, V` with `1 = dU + (B_0 + Ha)dV`.

*Proof.* (1) Let `N` be a nonzero submodule. By (W12-C), `M_2/N` is finite-dimensional, so of dimension `0`
or `1` by Theorem 7.1. In the second case Proposition 5.1, applied to `V = M_2/N` as in the proof of
Theorem 7.1, gives `v_0 = z^n f` in `V̂ = fK((t))` with `U_x(f) = mu^{-nx} f`, `W(f) = f`. So
`U_x(v_0) = v_0`, `W(v_0) = v_0` and `M_2/N = v_0 L2`; hence `M_2/N -> N0`, `v_0 h -> h`, is an isomorphism.
The maps `M_2 -> N0` are given by the solutions in `L2 ⊆ K((t))`, so by Lemma 4.2 they are the
`F_p`-multiples of the natural one, and `N = K_0`. Let `S` be finite-dimensional and `K_0 -> S` a map. Its
kernel is a submodule of `M_2` inside `K_0`, so it is `0` or `K_0`. It is not `0`, because `K_0` has
codimension one in `M_2`, which is free of rank two over `B = L2*Z^2` and so of infinite dimension. Hence the
map is zero.
(2) `D = R/dR` is a finitely generated Goldie-torsion right `R_P`-module and `D_{C2} = M_2` has length two;
apply (Transfer). `[]`

## 8. Checks

`python3 -I research/lane_W21_C_check.py` verifies exactly, in characteristic zero (the identities are
polynomial in the structure constants; part 2 is one numeric instance, not an identity in symbolic
`zeta`, `N`, `C`):

1. `q(Px) = q(x)`, `P^{-1} e_1 = (1,-1)`, `P^{-2} e_1 = (2,-3)`, `det(P - 1) = -1`, the commutant of `P`.
2. For the module at the points `omega_i(u^x) = zeta_{P^{-i}x} nu^{Cx}` (`mu = nu^2`, `zeta` of order two with
   period three, `C = P`): the defining relations, their failure for a non-commuting `C`, and the agreement
   of the `z`-coefficients of `v·d` with (5.1).
3. The polynomial `A_{-1}(g_{-1})` of Case 1 and the fact that `(0,-1)` is its only exponent with `q = -1`.
4. The relations of the extension of Case 2, the formula for `e·d`, and
   `A_{-1}(y_0) = y_0 theta_0^{-1} mu_1^{-1}` modulo `theta_0^2 - 3 theta_0 + 1`.

Control with a declared range (not part of any proof): for `q in {4, 3, 5, 7, 9, 11, 13}` and every character
`zeta: Z^2 -> F_q^×`, the equations of Steps 4 and 5 are solvable by Laurent polynomials with exponents in
`[-2,2]^2` only for `zeta = 1`; for `q = 4` a nontrivial character passes Step 4 alone, so Step 5 is needed.
The written proofs of Sections 2 to 7 are not machine-checked.

## 9. Scope and non-claims

* The statement is for `R_P` with `P = [[2,1],[1,1]]`, every prime `p`, and the single anchor `d`. Sections 2
  and 3 use only (W7-P2 L3) and that no eigenvalue of `P` is a root of unity; Sections 5 to 7 use the
  coefficients of `d`, the facts that a matrix commuting with `P` and killing `e_1` is zero and that
  `Z^2 = Z e_1 + Z P^{-1} e_1`, the entries of `P` (Case 2) and the form `q` (Case 1).
* Corollary 7.2 (2) rests on the imported transfer at its recorded review level (W6-H Theorem A, C2 version,
  PR-7 level; W3 Proposition 6). No `H, U, V` are constructed.
* No global constant form is claimed: Theorem 3.1 is formal at `z = infinity`. No classification of
  finite-dimensional `R_{C2}`-modules, or of constant modules, is claimed.
* Nothing is claimed for other anchors, for G1 to G3, or for the cell F in general.
* The standard facts used in Lemma 2.2 (extension of valuations, integral closure of a factorial ring,
  derivations and `p`-bases of separable function fields) are quoted without source locators.
* No novelty claim. Theorem 3.1 follows the pattern of the reduction of regular singular `q`-difference
  systems to constant form; Lemma 2.2 is a rigidity statement for subvarieties of a torus stable under a
  hyperbolic monomial map.

## 10. Cycle record

```text
TASK / MODE / RESULT: W21-C / FALSIFY / goal (P): every finite-dimensional quotient of M_2 at the CF-42
  instance has dimension <= 1, for every prime p; M_2 has length two; S at d follows by the recorded transfer.
CLAIM AND SCOPE: R_P, P = [[2,1],[1,1]], every p, d = w^2 + w(u1-3-z) + 1 + z: Theorem 7.1, Corollary 7.2.
  Reusable: Theorem 3.1 (formal constant form at infinity for every finite-dimensional R_{C2}-module),
  Lemma 2.2 and Corollary 2.3 (finite alpha-orbits of points are monomial up to roots of unity; no slope).
EVIDENCE: written proofs, Sections 2-7; imports W7-P2 Lemma 3, W12-C Theorem 1 with Corollary 3, W6-H
  Theorem A (C2 version, PR-7 level), W3 Proposition 6; research/lane_W21_C_check.py, 21 identity checks
  and 8 control assertions.
FIRST GAP: none found in the note or by the two audits at 09b7565.
SURVIVING CONDITIONAL SUFFIX: none needed at d.
NON-CLAIMS: Section 9.
LEDGER: CF-42, CF-44, CF-47 (reopen input supplied in the formal form at infinity), CF-51, PR-30, PR-43.
NEXT DISTINCT ACTION: apply the same test (K-form at infinity plus the coefficient recursion) to the
  remaining unit-end anchors of w-length >= 2 with irreducible generic fibre.
```
