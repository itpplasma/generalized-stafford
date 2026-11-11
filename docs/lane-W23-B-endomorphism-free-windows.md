# Lane W23-B: which endomorphisms organize the places of a window, and transverse windows at the anchor w - 1 of R_P

Lane W23-B (wave 23, Cell F), mode DISCOVER, 11 November 2026. Written proofs. Two independent
proof-audits at 745b533 (W23-B-R1: Sections 0-2; W23-B-R2: Section 3 onward): both REPAIR (the
End_Q clause of Proposition 2.3 narrowed to submodules without finite-length submodules; the
Euler-product comparison proved for n >= 2, and for n = 1 when |E'| <= 2); all repairs applied. Not
formalized, no novelty or priority claim. Mechanism: the first-moment window sieve ([W21-E],
ledger SJ-18) when the windows are not built from endomorphisms. Exact checker:
`python3 -I research/lane_W23_B_check.py`.

Cited repository results: [W21-E] = [lane W21-E](lane-W21-E-window-sieve.md) (Lemma 2.0, Theorem 2.1,
Section 3 with facts (R1)-(R5), (3.1), Lemmas 3.1-3.3, Theorem 4.1, "Points of `C_0`");
[W19-E] = [lane W19-E](lane-W19-E-endomorphisms.md) (Lemma 1.1, Theorem 1, input (I1));
[W19-M] = [lane W19-M](lane-W19-M-noncentral-merge.md) (F4); [W21-C] =
[lane W21-C](lane-W21-C-cf42-quotients.md) (Corollary 7.2); ledger rows by id from the
[idea ledger](idea-ledger.md).

## 0. Results

Claim C is not proved in any open case, and no counterexample is given. Terms are defined in Section 1.

(A) **`End_R(N) = F_p` does not remove the curve (Proposition 2.2).** At the anchor `w - 1` of `R_P`, the
submodule `J = 𝔪T` of `N = R/(w-1)R`, `𝔪 = (u_1 - 1, u_2 - 1)C`, has `End_R(J) = F_p` for every `p`. Its
places nevertheless include the places `J ∩ πT`, one for every monic irreducible `π != z` in `F_p[z]`, with
quotient `T/πT` and `X^J_π = J ∩ πT`; left multiplication by Laurent polynomials in `z` embeds
`F_p[z^{±1}]` into `End_Q(J)`, the endomorphism ring of `J` in the quotient category modulo finite-length
modules. So the family of places of [W21-E] Theorem 4.1, parametrized by the closed points of
`Spec F_p[z^{±1}]`, survives at a module with `End_R = F_p`. Reading (not a result): the invariant that
organizes these places is `End_Q`, not `End_R`.

(B) **The CF-42 modules are endomorphism-free in a stronger sense (Proposition 2.3).** At
`d = w^2 + w(u_1 - 3 - z) + 1 + z`, for nonzero submodules `N_1, N_2` of `R/dR` every `R`-linear map
`N_1 -> N_2` is `x -> cx` with `c` in `F_p`, and `c = 0` unless `N_1 ⊆ N_2`. Hence `End_R(N') = F_p` for
every nonzero submodule `N'` of `R/dR`, and `End_Q(N') = F_p` for every nonzero `N'` that has no nonzero
finite-length submodule.

(C) **Right windows meet finitely many places (Theorem 3.2).** At `w - 1`, for a
tail `t` in `C_0 = F_p[u_1^{±1}, u_2^{±1}]` lying in no maximal `α`-stable ideal, and the *right windows*
`W^r_{n,B} = sum_{l<n} U_B z^l` (the module action of `z`, not the endomorphism), the places meeting the
window are: the polynomial places only through the component of `u^0` (none if `0 ∉ B`), and the finitely
many point places `oT` with `(o : t) ∩ U_B != 0`, a set independent of `n`, each of rank at least `n`.
The elements `h` with `htR = N` are determined exactly, and their proportion tends to `1` whenever
`0 ∉ B` or `|B| >= 2`. For `|B| = 1`, `B != {0}`, every nonzero element of the window generates, whereas
in the left windows of [W21-E] with `|B| = 1` only the monomials `λ z^i u^b` can generate.

(D) **Closed formulas for two exponents (Lemma 3.3, Corollary 3.4).** For `B = {b_1, b_2}`,
`β = b_1 - b_2`, and `t = 1` or `t = u_1 - τ` with `τ` in `F_p \ {0, 1}`, the non-generators of
`W^r_{n,B}` with `0 ∉ B` are the subspace `W^r_{n,B} ∩ 𝔪T` of dimension `n` and at most `p - 2` lines in
degree `0`; there are `p^{2n} - p^n - (p - 1)e'` generators, with `e' <= p - 2` read off a finite set of
torsion orbits. The `ν_1 >= 1` places through `u^β - 1` all cut out the same subspace. If `ν_1 >= 2`, the
proportion of generators exceeds the Euler product (Section 1) for every `n >= 2`, and for `n = 1` when
`e' <= 2`; for `p <= 3` this covers every `n` (Corollary 3.5).

(E) **Reading.** At `w - 1`, the structured part of the window problem (the Euler product over the closed
points of `Spec F_p[z^{±1}]`, and the exact cover at `|B| = 1`) is carried by the left windows, built from
`End_R(N) = F_p[z^{±1}]`; the transverse windows `W^r_{n,B}`, `0 ∉ B`, see zero place entropy and ranks
growing with `n`, and the criterion of [W21-E] Theorem 2.1 holds on `W^r_{n,B}` for all large `n` whenever
`B != {0}`. Whether windows at a module with `End_Q = F_p` (as in (B)) meet only finitely many places, or a
family parametrized by some other variety, is not decided; Section 5 states the first gap.

## 1. Conventions and notation

Rings are associative and unital, modules are right modules, products keep their displayed order.
`R = R_P` with `P = [[2,1],[1,1]]`, any prime `p`, `K = F_p(μ_1, μ_2)`, `C = K[u_1^{±1}, u_2^{±1}]`,
`C_0 = F_p[u_1^{±1}, u_2^{±1}]`, `T = C[z^{±1}; θ]`, `θ(u^x) = μ^x u^x`, `α(u^x) = u^{Px}`,
`α|_K = σ`, `α(z) = z`, and `N = R/(w-1)R = T` with `x·w = α^{-1}(x)`, all as in [W21-E] Section 3.
Every `x` in `T` is uniquely `sum_l z^l x_l`, `x_l` in `C`; `c z^l = z^l θ^{-l}(c)`; by [W21-E] (3.1),
`z^k I T = θ^k(I)T = {x : x_l ∈ θ^{k-l}(I) for all l}` for an ideal `I` of `C`.

| Term | Meaning |
| --- | --- |
| place, `X_j`, rank `r_j(W)`, first moment | as in [W21-E] Section 1: a maximal submodule `N_j`; `X_j = {y : ytR ⊆ N_j}`; `dim_{F_p}` of the image of `W` in `N/X_j`; `sum_j (|W ∩ X_j| - 1)` |
| polynomial place, point place | `πT` with `π != z` monic irreducible in `F_p[z]`; any other place ([W21-E] (R4)) |
| `o`, `Z_o` | a maximal `α`-stable ideal of `C_0`; its orbit of torsion points under `Γ`, the group generated by Frobenius and `a -> (a^{Pe_1}, a^{Pe_2})` ([W21-E] "Points of `C_0`") |
| `ν_0(c)` | the number of `o` containing `c` |
| `(o : t)` | `{c ∈ C_0 : ct ∈ o}` |
| `U_B`, `Δ` | `sum_{b ∈ B} F_p u^b` for a finite nonempty `B ⊂ Z^2`; `Δ = |B|` |
| left window `W_{n,B}` | `sum_{i<n} z^i U_B` ([W21-E] Section 4), the translates of `U_B` under the endomorphism `z` (R5) |
| right window `W^r_{n,B}` | `sum_{l<n} U_B z^l = {sum_l g_l z^l : g_l ∈ U_B}`, the translates under the module action of `z` |
| transverse window | a right window `W^r_{n,B}` with `0 ∉ B` |
| `G_b` | for `h = sum_l g_l z^l` in `W^r_{n,B}` and `g_l = sum_b g_{l,b} u^b`: `G_b(Z) = sum_l g_{l,b} Z^l ∈ F_p[Z]` |
| Euler product of `W` | `prod_j (1 - |W ∩ X_j|/|W|)`, the product over the places `j` meeting `W` |
| `End_Q(M)` | for a module `M` without nonzero finite-length submodules: the direct limit of `Hom_R(M', M)` over the submodules `M'` of finite colength, with the restriction maps `Hom_R(M', M) -> Hom_R(M'', M)`, `M'' ⊆ M'`, as transition maps; two maps define the same element iff they agree on a submodule of finite colength. It is the endomorphism ring of `M` in the quotient category of modules modulo finite-length modules |

`h ∈ W^r_{n,B}` equals `sum_l z^l θ^{-l}(g_l)`, so its `z`-coefficients `θ^{-l}(g_l)` have scalars in `K`:
a right window is a left window whose coefficients are twisted by `μ^{-lb}`. `t != 0` is the tail, and C at
`(M, t)` means "some `h` in `M` has `htR = M`".

## 2. Which endomorphism ring organizes the places

**Lemma 2.1 (restriction of places).** Let `J ⊆ M` be modules and `M_j` a maximal submodule of `M` with
`J ⊄ M_j`. Then `J ∩ M_j` is a maximal submodule of `J` with `J/(J ∩ M_j) ≅ M/M_j`, and for `h` in `J`
and every right ideal `A`: `hA ⊆ J ∩ M_j` iff `hA ⊆ M_j`. If `M/M_j` is not isomorphic to a simple
quotient of `M/J`, then distinct such `M_j` give distinct `J ∩ M_j`.

*Proof.* `J + M_j = M`, so `J/(J ∩ M_j) ≅ M/M_j`; `hA ⊆ J` for `h` in `J`. If `J ∩ M_j = J ∩ M_k = J'`
with `M_j != M_k`, then `M_j/J'` and `M_k/J'` are two complements of the simple `J/J'` in `M/J'`; both are
isomorphic to `M/J`, and `M_k/J'` is the graph of a nonzero map `M_j/J' -> J/J'`, so `M/M_j ≅ J/J'` is a
quotient of `M/J`. `[]`

**Proposition 2.2.** Let `𝔪 = (u_1 - 1, u_2 - 1)C` and `J = 𝔪T`, a submodule of `N` (`α(𝔪) = 𝔪`).

1. `End_R(J) = F_p`.
2. For every monic irreducible `π != z` of `F_p[z]`, `J ∩ πT` is a place of `J` with quotient `T/πT`,
   whose endomorphism ring contains `F_p[z]/π`; distinct `π` give distinct places, and
   `{h ∈ J : htR ⊆ J ∩ πT} = J ∩ πT` for every `0 != t` in `C`.
3. `End_Q(J)` is defined, and left multiplication by `z` maps the submodule `J ∩ z^{-1}J` of finite
   colength into `J` and defines a non-scalar element of `End_Q(J)`. More generally, left multiplication
   by `f` in `F_p[z^{±1}]` maps `J_f = J ∩ ⋂_{k ∈ supp f} z^{-k}J` into `J`, and `f -> [x -> fx]` is an
   injective ring homomorphism `F_p[z^{±1}] -> End_Q(J)`.

*Proof.* The strategy for (1) is to write an endomorphism as left multiplication by a fraction, to expand
the fraction as a Laurent series in `z`, and to read off the coefficients from the vanishing pattern of
`J`.

(1) `T` is a Noetherian domain, hence has a division ring of fractions `Q(T)`, and every `T`-linear map
`φ: J -> J` is `x -> qx` with `q = φ(j_0) j_0^{-1}` for any `0 != j_0` in `J` (for `j` in `J` choose
`j_0 a = j b`, `b != 0`, by the Ore condition; then `φ(j) b = φ(j_0) a`). `R`-linearity gives
`q α^{-1}(x) = α^{-1}(qx)` for `x` in `J`, so `q = α^{-1}(q)` for the extension of `α` to `Q(T)`. Let
`D` be the division ring of series `sum_{l >= l_0} z^l q_l`, `q_l` in `Frac(C)`, with `z c = θ(c) z`;
`α` acts on `D` coefficientwise, and `T ⊆ D` extends to an embedding `Q(T) ⊆ D` compatible with `α`.
So every `q_l` is `α`-fixed and lies in `Frac(C)^α = F_p` ((R2)). Since `q(u_1 - 1) = sum_l z^l q_l (u_1 - 1)`
lies in `T`, only finitely many `q_l` are nonzero, and by (3.1) `q_l (u_1 - 1)` lies in `θ^{-l}(𝔪)`.
For `l != 0`, `θ^{-l}(𝔪)` is the ideal of the point `(μ_1^l, μ_2^l)`, where `u_1 - 1` does not vanish;
so `q = q_0` is in `F_p`.

(2) `πT` is a place of `N` ((R4)) not containing `J`, because `πT ∩ C = 0` ((R3)) while `J ∩ C = 𝔪`.
Apply Lemma 2.1: `N/J = T/𝔪T` is simple ([W21-E] Lemma 3.2(a)), so it is its own only simple quotient;
it is `C`-torsion, while `T/πT` is `C`-torsion-free by (R3). The equality of the sets is [W21-E]
Lemma 3.1 intersected with `J`. `F_p[z]/π` acts on `T/πT` by left multiplication.

(3) `N` is 1-critical, so its nonzero submodule `J` has no nonzero finite-length submodule and
`End_Q(J)` is defined. Left multiplication by `f` in `F_p[z^{±1}]` is `R`-linear on `N`, because
`α(z) = z` ((R5)). For `k != 0`, `z^{-k}J = θ^{-k}(𝔪)T` by (3.1), a point place of `N` different from `J`
([W21-E] Lemma 3.2(e)), so `J/(J ∩ z^{-k}J)` is simple by Lemma 2.1; a finite intersection of submodules
of finite colength has finite colength, so `J_f` has finite colength in `J`, and `fJ_f ⊆ J` because
`z^k J_f ⊆ J` for `k` in the support of `f`. The class of `x -> fx` depends only on `f`; it is additive in
`f`, and the maps `x -> f(gx)` and `x -> (fg)x` agree on `{x ∈ J_g : gx ∈ J_f}`, which has finite colength
in `J` (its quotient of `J_g` embeds in `J/J_f`). Two maps define the same element of `End_Q(J)` iff they
agree on a submodule of finite colength, which is nonzero; `fx = cx` for `c` in `F_p` and all `x` in a
nonzero submodule forces `f = c` in the domain `T`. So the homomorphism is injective, and `z` is not a
scalar. `[]`

**Proposition 2.3 (CF-42 instance).** Let `d = w^2 + w(u_1 - 3 - z) + 1 + z` and `N_1, N_2` nonzero
submodules of `R/dR`. Every `R`-linear map `φ: N_1 -> N_2` is `x -> cx` with `c` in `F_p`, and `c = 0`
unless `N_1 ⊆ N_2`. Hence `End_R(N') = F_p` for every nonzero submodule `N'` of `R/dR`, and
`End_Q(N') = F_p` for every nonzero `N'` that has no nonzero finite-length submodule.

*Proof.* Let `R_D = Frac(T)[w^{±1}; α]` and `E_d = R_D/dR_D`. By [W19-E] Lemma 1.1 and its proof, `R/dR` is
`T`-torsion-free and the localizations of `N_1` and `N_2` are both equal to `E_d` (a nonzero `w`-stable
`Frac(T)`-subspace of `E_d`, which is all of `E_d` by (I1)). The map `φ` localizes to an endomorphism of
`E_d`, which is a scalar `c` in `F_p` by [W19-E] Theorem 1. Let `ι: N_1 -> R/dR` be the inclusion. Then
`φ - cι: N_1 -> R/dR` vanishes after localization, so its image lies in the `T`-torsion of `R/dR`, which is
`0`. If `c != 0`, then `x = c^{-1}φ(x)` lies in `N_2` for every `x` in `N_1`.

For `End_Q`, let `N'` have no nonzero finite-length submodule. Then `N'` is not of finite length, so every
submodule `M'` of finite colength is nonzero, and `Hom_R(M', N') = F_p · incl` by the first statement.
Restriction to a smaller submodule `M''` of finite colength sends `c · incl` to `c · incl` and is injective,
since `cM'' = 0` with `M'' != 0` forces `c = 0`. So the direct limit is `F_p`, and composition is the
multiplication of `F_p`. `[]`

The restriction to `N'` without nonzero finite-length submodules is needed because nothing shown here
excludes such submodules in `R/dR` ([W21-C] gives length two for the localization `M_2`, not for `R/dR`).
A proof that `R/dR` at the CF-42 instance has no nonzero finite-length submodule, for instance that it is
critical, gives `End_Q(N') = F_p` for every nonzero submodule `N'`.

## 3. Right windows at the anchor `w - 1`

**Lemma 3.1 (contraction type of a finite orbit).** Let `O'` be a finite `α`-orbit of maximal ideals of `C`
and `j ∈ Z`. The property `θ^j(𝔪') ∩ C_0 != 0` is the same for all `𝔪'` in `O'`. If it holds, then
`θ^j(I_{O'}) = oC` for a maximal `α`-stable ideal `o` of `C_0`, and it fails for every other `j`.

*Proof.* `α` commutes with `θ` and preserves `C_0`, so `α(θ^j(𝔪') ∩ C_0) = θ^j(α𝔪') ∩ C_0`. If the
property holds for all members, `θ^j(I_{O'})`, the intersection of the finitely many `θ^j(𝔪')`, contains
a product of nonzero elements of `C_0`; it is `I_{θ^j O'}` for the finite `α`-orbit `θ^j O'`, so
[W21-E] Lemma 3.3(c) gives `oC`, and Lemma 3.3(b) excludes every other `j`. `[]`

**Theorem 3.2 (right windows).** Let `0 != t` in `C_0` with `ν_0(t) = 0`, `B` finite nonempty, `n >= 1`,
`W = W^r_{n,B}`, and `h = sum_l g_l z^l` in `W`.

(a) (Polynomial places.) For `π` of degree `m`: `h ∈ X_π` iff `G_b = 0` for all `b != 0` and `π | G_0`
(with `G_0 = 0` if `0 ∉ B`). So no polynomial place meets `W` if `0 ∉ B`; if `0 ∈ B`, then
`W ∩ X_π = {G(z) : π | G, deg G < n}` and the rank is `nΔ - max(n - m, 0)`.

(b) (Point places.) The point places meeting `W` are exactly the `oT` with `(o : t) ∩ U_B != 0`; they are
finitely many, pairwise distinct, and independent of `n`, and
`W ∩ X_{oT} = {sum_l g_l z^l : g_0 ∈ (o : t) ∩ U_B, g_l ∈ o ∩ U_B for 1 <= l < n}`,
of rank `(n - 1)(Δ - dim(o ∩ U_B)) + Δ - dim((o : t) ∩ U_B) >= n`.

(c) (First moment.) `sum_j (|W ∩ X_j| - 1) = [0 ∈ B] sum_{m<n} i_p(m)(p^{n-m} - 1)
+ sum_o (p^{dim((o:t) ∩ U_B) + (n-1) dim(o ∩ U_B)} - 1)`, where `i_p(m)` is the number of monic
irreducibles of degree `m` other than `z`.

(d) (Generators.) For `0 != h` in `W`: `htR = N` iff (if `0 ∈ B`) `h` is not of the form `G(z)` with `G`
divisible by some `π != z`, and there is no `o` with `g_0 t ∈ o` and `g_l ∈ o` for all `l >= 1`.

(e) (Density.) The number of `h` in `W` with `htR != N` is at most
`|{o : (o:t) ∩ U_B != 0}| p^{nΔ - n} + [0 ∈ B] p^n`. So the proportion of generators tends to `1` if
`0 ∉ B` or `Δ >= 2`. If `Δ = 1` and `B != {0}`, every nonzero element of `W` generates.

*Proof.* The strategy is to reduce `h` modulo `π` into `F(μ_1, μ_2)[u^{±1}]`, over whose coefficient field
`F(μ_1, μ_2)` the twists `ζμ^{-b}` are transcendental, and to show with Lemma 3.1 that a point place
containing `ht` must have its defining vector in a single degree, because the coefficients of `ht` are
`θ`-translates of elements of `C_0`.

(a) `X_π = πT` ([W21-E] Lemma 3.1). Let `F = F_p[z]/π`, `ζ` the class of `z`, and
`ρ: T -> F ⊗_{F_p} C`, `sum z^l x_l -> sum ζ^l ⊗ x_l`. `ρ(πq) = π(ζ)(...) = 0`, and on the remainders
`sum_{i<m} z^i r_i` of (R3) `ρ` is injective, as the `ζ^i` form a basis; so `ker ρ = πT`. Now
`h = sum_l z^l θ^{-l}(g_l)` and `F ⊗ C = F(μ_1, μ_2)[u^{±1}]`; the coefficient of `u^b` in `ρ(h)` is
`sum_l g_{l,b} ζ^l μ^{-lb} = G_b(ζ μ^{-b})`. For `b != 0`, `ζ μ^{-b}` is transcendental over `F_p`, so this
vanishes iff `G_b = 0`; for `b = 0` iff `π | G_0`.

(b) Let `J` be a point place and `x = ht` in `J`, `h != 0`; `x_l = θ^{-l}(g_l) t`. Take a finite `α`-orbit
`O` and `s = sum_k z^k s_k` with ends `k_0 <= k_1` as in [W21-E] Lemma 3.2(b), and let `l_0 <= l_1` be the
ends of the support of `x`. By Lemma 3.2(d) there, every `𝔪'` in `O' = θ^{-(k_1+l_1)}(O)` contains
`θ^{-l_1}(g_{l_1}) t`, hence contains `t` or `θ^{-l_1}(g_{l_1})`, so `θ^0(𝔪')` or `θ^{l_1}(𝔪')` meets
`C_0`. By Lemma 3.1 one of these holds for all of `O'`, for one exponent only. If it is the exponent `0` and
`l_1 != 0`, no member satisfies the other alternative, so `t` lies in `I_{O'} ∩ C_0`, a maximal `α`-stable
ideal: excluded by `ν_0(t) = 0`. Hence `θ^{l_1}(O') = θ^{-k_1}(O)` meets `C_0`. The bottom coefficient gives
the same for `θ^{-k_0}(O)`, and Lemma 3.1 forces `k_0 = k_1 =: k`. By [W21-E] Lemma 3.2(d),
`J = z^{-k} I_O T`, and with `θ^{-k}(I_O) = oC` (Lemma 3.1), `J = z^{-k} θ^k(oC)T = oT` by (3.1).

Conversely, `ht ∈ oT` iff `θ^{-l}(g_l)t ∈ θ^{-l}(oC)` for all `l`, iff `g_l θ^l(t) ∈ oC`. For `l != 0`,
`θ^l(t)` lies in no maximal ideal `𝔪''` over `oC`: otherwise `θ^{-l}(𝔪'')` meets `C_0`, and by Lemma 3.1
(the `𝔪''` form one `α`-orbit with intersection `oC`) both exponents `0` and `-l` would occur. As `oC` is
the intersection of the `𝔪''`, `g_l θ^l(t) ∈ oC` iff `g_l ∈ oC ∩ C_0 = o`. For `l = 0` the condition is
`g_0 ∈ (o : t)`. Since `o ⊆ (o : t)`, the place meets `W` iff `(o : t) ∩ U_B != 0`. Each nonzero `ct` lies
in finitely many `o` ([W21-E] Lemma 3.3(a), as in the proof of Theorem 4.1(c) there), and `U_B` is finite.
Distinctness is [W21-E] Theorem 4.1(b). The rank is `nΔ` minus the dimension of the intersection;
`(o : t) ∩ U_B != U_B`, because `u^b t ∈ o` for the unit `u^b` would put `t` in `o`, against
`ν_0(t) = 0`, and `o ∩ U_B ⊆ (o : t) ∩ U_B`; so the rank is at least `n`.

(c) and (d) follow from (a), (b), (R4) and [W21-E] Lemma 2.0. (e) Each `W ∩ X_{oT}` has at most
`p^{nΔ - n}` elements by (b); the polynomial places meet `W` only inside `F_p[z]_{<n}` by (a). For
`Δ = 1`, `B = {b}`, `b != 0`: `(o : t) ∩ F_p u^b != 0` would give `t ∈ o`. `[]`

**Lemma 3.3 (binomials).** Let `0 != β` in `Z^2`, `d(β) = β_1^2 - β_1 β_2 - β_2^2 = det(β, Pβ)`,
`ε` in `F_p^×`, `τ` in `F_p \ {0, 1}`, and `a` in `Z_o`.

1. `u^β - ε ∈ o` iff `ε = 1` and `Z_o ⊆ A_β = {a : a^β = a^{Pβ} = 1}`, a finite group of order dividing
   `|d(β)|`, which is nonzero for `β != 0` ([W21-E] Lemma 4.2(1)). The `Γ`-orbit `{(1,1)}` lies in `A_β`, so `ν_1(β)`, the number of `Γ`-orbits in `A_β`, is
   at least `1`.
2. If `(u^β - ε)(u_1 - τ) ∈ o`, then `a^{Lx} = 1` for all `x`, with `L = (p - 1) lcm(3, |d(β)|)`.
3. `ν_0(u_1 - τ) = 0`.

*Proof.* Put `χ_j = a^{P^j e_1}`, `ψ_j = a^{P^j β}`; from `P^2 = 3P - 1`, `ψ_{j+2} = ψ_{j+1}^3 ψ_j^{-1}` and
likewise for `χ`; and `f ∈ o` iff `(α^j f)(a) = 0` for all `j`. (1) `ψ_j = ε` for all `j` gives
`ε = ε^3 ε^{-1} = ε^2`, so `ε = 1`; then `a` is trivial on `Zβ + ZPβ`, which has index `|d(β)|` and is
stable under `P^{±1}` (`P^2β = 3Pβ - β`), so all `ψ_j = 1`. (3) `χ_j = τ` for all `j` gives `τ = τ^2`.
(2) For every `j`, `χ_j = τ` or `ψ_j = ε`; all these values are `(p-1)`-th roots of unity. If `χ` takes the
value `τ` at two consecutive indices, `a^{(p-1)x} = 1` (`det(e_1, Pe_1) = 1`); if `ψ` does, `a^{(p-1)d(β)x}
= 1`. Otherwise the two alternatives alternate, and `χ_j = χ_{j+2} = τ` for some `j` gives
`a^{3(p-1)x} = 1` (`det(e_1, P^2 e_1) = 3`). `[]`

**Corollary 3.4 (`Δ = 2`).** Let `B = {b_1, b_2}`, `β = b_1 - b_2`, and `t = 1` or `t = u_1 - τ` as in
Lemma 3.3. A nonzero element of `(o : t) ∩ U_B` is not a monomial, so `(o : t) ∩ U_B` is `0` or a line
`F_p u^{b_2}(u^β - ε_o)`. Let `O'` be the set of `o` with `(o : t) ∩ U_B != 0` and `u^β - 1 ∉ o` (empty for
`t = 1`), `ν' = |O'|`, and `E' = {ε_o : o ∈ O'} \ {1}`.

1. If `0 ∉ B`, the non-generators of `W^r_{n,B}` are `W^r_{n,B} ∩ 𝔪T = u^{b_2}(u^β - 1)F_p[z]_{<n}`,
   cut out by each of the `ν_1(β)` places `oT` with `Z_o ⊆ A_β` (rank `n`), and the lines
   `F_p u^{b_2}(u^β - ε)`, `ε ∈ E'`, in degree `0` (from the places of `O'`, rank `2n - 1`). There are
   `p^{2n} - p^n - (p-1)|E'|` generators, and the first moment is `ν_1(p^n - 1) + ν'(p - 1)`.
2. If `b_2 = 0`, add the polynomial places: `p^{2n} - 2p^n + n(p-1) + 1 - (p-1)|E'|` generators and first
   moment `ν_1(p^n - 1) + ν'(p-1) + sum_{m<n} i_p(m)(p^{n-m} - 1)`.

*Proof.* Theorem 3.2 with Lemma 3.3: two independent elements of `(o : t) ∩ U_B` would put a monomial,
hence `t`, in `o`. If `u^β - 1 ∈ o`, then `(o : t) ∩ U_B = o ∩ U_B` is the line of `ε = 1`. In (2) the
polynomial non-generators are the `G(z)` that are `0` or not monomials, `p^n - n(p-1)` elements, and the
three bad sets meet only in `0`. `[]`

**Corollary 3.5 (comparison with the Euler product).** In Corollary 3.4(1) let `ν_1 >= 2`. The Euler product
of `W^r_{n,B}` is `(1 - p^{-n})^{ν_1} (1 - p^{1-2n})^{ν'}`, and the proportion
`1 - p^{-n} - (p-1)|E'| p^{-2n}` of generators is strictly larger for every `n >= 2`, and for `n = 1` when
`|E'| <= 2`. Since `E'` is empty for `p = 2` and `|E'| <= 1` for `p = 3`, this holds for every `n` when
`p <= 3`.

*Proof.* The places meeting the window and their subgroups are those of Corollary 3.4(1), with
`|W ∩ X_j|/|W|` equal to `p^{-n}` and `p^{1-2n}`. Put `x = p^{-n}` and `e = |E'|`. As `ν_1 >= 2` and every
factor lies in `(0, 1]`, the product is at most `(1 - x)^2`, and
`1 - x - (p-1)e x^2 - (1-x)^2 = x(1 - x(1 + (p-1)e)) > 0`, because `e <= p - 2` gives
`1 + (p-1)e <= p^2 - 3p + 3 < p^2 <= 1/x` for `n >= 2`. For `n = 1` put `y = 1/p`; the proportion is
`(1 - y)(1 - ey)`, and since `ν' >= e` the product is at most `(1 - y)^{2+e}`. Now
`(1 - y)(1 - ey) > (1 - y)^{2+e}` for `e = 0` and `e = 1`, and for `e = 2` because
`1 - 2y - (1 - y)^3 = y(1 - 3y + y^2) > 0` for `y <= 1/3`. `[]`

The case `n = 1`, `|E'| >= 3` (possible only for `p >= 5`) is open; it is settled by an instance with
`ν_1 >= 2` and `|E'| >= 3`, or by a proof that `|E'| <= 2`. No such instance occurs in the computed range.

**Controls (finite computation).** By Lemma 3.3 the sets `A_β` and `O'` are found among torsion points of
order dividing an explicit `L`. The checker computes `ν_1`, `ν'` and `E'` there, and recomputes them in
larger groups of torsion points for 24 of the 28 cases (not for the four cases `p = 5`, `β = (1,3)`, where
the larger group exceeds the declared range); it enumerates the windows using the description in Theorem 3.2(a),(b), compares with
Corollary 3.4, and tests Theorem 3.2(a) without the classification by left division by `π` in `T` with
symbolic `μ`. The last column is the count of [W21-E] Theorem 4.1(e) for the left window with the same
`p, B, t, n`.

| `p` | `β` | `t` | `0 ∈ B` | `n` | `ν_1` | `ν'` | first moment | `|W| - 1` | generators in `W^r_{n,B}` | in `W_{n,B}` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | (1,0) | 1 | no | 5 | 1 | 0 | 31 | 1023 | 992 | 682 |
| 2 | (1,2) | 1 | no | 4 | 2 | 0 | 30 | 255 | 240 | 170 |
| 2 | (1,2) | 1 | yes | 5 | 2 | 0 | 93 | 1023 | 966 | 682 |
| 3 | (1,3) | 1 | no | 3 | 3 | 0 | 78 | 728 | 702 | 546 |
| 3 | (1,3) | `u_1 + 1` | no | 3 | 3 | 1 | 80 | 728 | 700 | 540 |
| 3 | (1,3) | `u_1 + 1` | yes | 3 | 3 | 1 | 102 | 728 | 680 | 540 |
| 5 | (1,0) | `u_1 + 1` | no | 2 | 1 | 3 | 36 | 624 | 592 | 504 |

## 4. Growth exponents and the answer at `w - 1`

For `0 ∉ B` the places meeting `W^r_{n,B}` form a fixed finite set (Theorem 3.2(b)): place entropy `0`, with
ranks at least `n` and a first moment at most a constant times `p^{-n}|W|`. For `Δ = 2` (Corollary 3.4) the
ranks are `n` for the `ν_1` places through `A_β` and `2n - 1` for those of `O'`, and the criterion of
[W21-E] Theorem 2.1 holds for all `n >= 2` in every row computed. The proportion of generators is
`1 - p^{-n} - (p-1)|E'| p^{-2n}`, and by Corollary 3.5 it exceeds the Euler product when `ν_1 >= 2`
(for `n >= 2`, and for `n = 1` when `|E'| <= 2`). The places through `A_β` have pairwise non-isomorphic
simple quotients but one common trace `W ∩ 𝔪T` on the window: an isomorphism `T/oT ≅ T/o'T` of
`T`-modules gives maximal ideals `𝔪_1 ⊇ oC`, `𝔪_2 ⊇ o'C` with `𝔪_2 = θ^b(𝔪_1)` ([W21-E] Lemma 3.2(a)),
then `b = 0` by Lemma 3.1, so `o = o'`. No family of places with isomorphic simple quotients covers the
window. With `0 ∈ B` the polynomial places return with entropy `1` but rank `n + m` at degree `m`, so their
contribution to the first moment is `O(n p^n)` against `|W| = p^{2n}`.

In the left windows of [W21-E] the same two kinds of places occur, but the polynomial places meet every
coordinate, with entropy `1` against rank rate `Δ`, which produces the limit density
`(1 - p^{1-Δ})/(1 - p^{-Δ}) < 1` and the exact cover at `Δ = 1`. Reading (not a result): at `w - 1` the
window problem is structured along `F_p[z^{±1}] ⊆ End_Q(N)` and, on transverse windows, behaves like a sieve
with zero place entropy. The object that parametrizes the places meeting a transverse window is the finite
set of `Γ`-orbits of torsion points of the torus `Spec C_0` on which `U_B t` degenerates (Lemma 3.3). The set
is finite because each nonzero `ct` lies in finitely many `o` ([W21-E] Lemma 3.3(a)), and it does not depend
on `n` because of the rigidity [W21-E] Lemma 3.3(b), through Lemma 3.1; no endomorphism is used.

## 5. First gap and non-claims

**First gap.** For a nonzero submodule `N'` of `R/dR` at the CF-42 instance (`End_R(N') = F_p`, and
`End_Q(N') = F_p` when `N'` has no nonzero finite-length submodule; Proposition 2.3), the implication not
proved is

    (windows of N' built from the module action of z, e.g. sum_{l<n} V z^l for a finite F_p-space V)
    => (only finitely many places of N' meet the windows, with ranks growing in n),

or its negation by a family of places parametrized by a variety. No analogue of the dichotomy (R4) into
polynomial and point places, and no classification of the maximal submodules of `N'`, is available there.

**Non-claims.**

- C, G1, G2, G3 are not proved in any open case; no counterexample is given. C at `w - 1` was known for
  all tails (ledger PR-27, PR-49, CF-49); new are the exact places and generators of the right windows.
- The requested near-example (a 1-critical module whose simple subquotients all have endomorphism ring
  `F_p`) is not worked out: `J = 𝔪T` has `End_R(J) = F_p`, but its places `J ∩ πT` have quotient
  `T/πT` with endomorphism field `F_{p^{deg π}}`; at the CF-42 instance the places are not classified.
- No exact count of generators is given for windows of `J`: its places that are not restrictions of places
  of `N` (Lemma 2.1) are not classified.
- Theorem 3.2 needs `t ∈ C_0` with `ν_0(t) = 0`. When `t ∈ o`, the subgroups `X` of the shifted places
  `z^k oT` contain `U_B z^k` for every `0 <= k < n` by (3.1), so the set of places meeting `W` grows with
  `n`; in the argument of Theorem 3.2(b) the only configuration with a two-degree vector `s` left open is
  `k_1 = k_0 + l_0` with `l_0 >= 1`. For `p = 2` the counts use `t = 1` only.
- Corollary 3.4 is for `Δ = 2`; for `Δ >= 3` only Theorem 3.2(e) is given.
- The table is a computation in a declared range; its enumeration presupposes Theorem 3.2(a),(b). Only
  Theorem 3.2(a) is tested independently, by division in `T`; no generation certificate in `R_P` is given.

## 6. Cycle record

```text
TASK / MODE / RESULT: W23-B / DISCOVER / exact place count on the right windows (module action
  of z) at R_P, w - 1; End_R = F_p separated from End_Q = F_p. C not proved in an open
  case; no counterexample.
CLAIM AND SCOPE: L2.1 (any modules): places of N not containing J restrict to places of J.
  P2.2 (R_P, w-1, every p): End_R(mT) = F_p, yet mT has the places mT ∩ πT for every monic
  irreducible π != z, and F_p[z^±] embeds in End_Q(mT). P2.3 (CF-42 instance): maps between
  nonzero submodules of R/dR are scalars (zero unless the source lies in the target);
  End_R = F_p, and End_Q = F_p on submodules without nonzero finite-length submodules.
  T3.2 (R_P, w-1, t in C_0 with nu_0(t) = 0, right windows): places, ranks (>= n), first moment,
  generators, density -> 1 when 0 ∉ B or |B| >= 2. L3.3, C3.4 (|B| = 2, t = 1 or u1 - tau):
  closed formulas. C3.5: proportion of generators above the Euler product when nu_1 >= 2, for
  n >= 2, and for n = 1 when |E'| <= 2.
EVIDENCE: written proofs Sections 2-3 (unaudited); research/lane_W23_B_check.py.
FIRST GAP: at a submodule N' of R/dR (End_R = F_p; End_Q = F_p when N' has no nonzero
  finite-length submodule), finiteness of the set of places meeting the windows built from the
  module action of z, or a variety parametrizing them, is not derived.
SURVIVING CONDITIONAL SUFFIX: T3.2, C3.4 and C3.5 at w - 1; P2.3 as the precise endomorphism-free
  input; End_Q = F_p on every nonzero submodule of R/dR once R/dR has no nonzero finite-length
  submodule.
NON-CLAIMS: Section 5.
LEDGER: nearest rows SJ-18, CF-43, CF-45, CF-49, CF-51, CF-32. Proposed row: window sieve
  on transverse windows at R_P, w - 1 (right windows, 0 ∉ B): finitely many places, density -> 1;
  End_R = F_p (mT) leaves the curve Spec F_p[z^±] in place; End_R = F_p holds on every nonzero
  submodule of R/dR at CF-42, End_Q = F_p on those without nonzero finite-length submodules
  (reopen: R/dR has no nonzero finite-length submodule).
NEXT DISTINCT ACTION: classify the places of R/dR at the CF-42 instance that meet the right
  windows sum_{l<n} (V_0 + V_1 w) z^l of its generator, starting from the T-torsion-free point
  places and the quotients through the chart C2.
```
