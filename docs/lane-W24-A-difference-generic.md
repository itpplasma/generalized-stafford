# Lane W24-A: orbit identities and the difference-generic source

Lane W24-A (wave 24, Cell F), mode DISCOVER, 11 November 2026. Independent proof audit W24-A-R passed the orbit criterion, tensor-product criterion and crossed-product applications with the positive-characteristic convention below. Exact spot checks:
`python3 -I research/lane_W24_A_check.py` (77 checks, including negative controls).

Cited repository results: [L4c] = [lane L4c](lane-L4c-difference-generic-source.md)
Theorem 1 with hypotheses 1-3, Sections 2-5 and 7 (ledger PR-49); [W23-F] =
[lane W23-F](lane-W23-F-falsifier.md) at commit 7af3149: Theorem 2.1, Corollary
2.6(3), Example 2.5, Proposition 4.1 and Remark 4.2 (Theorem 2.1 and Corollary 2.6(3) are used in Theorem 3.1(ii));
[W23-C] = [lane W23-C](lane-W23-C-function-field-dichotomy.md) Theorem 3 (ledger
FA-20); [H] = [hereditary monoform](hereditary-monoform-obstruction-2026-10-31.md)
Sections 2 and 3 (finite-length Goldie-torsion modules satisfy `G`). Literature:
[MR] = J. C. McConnell and J. C. Robson, *Noncommutative Noetherian Rings*, revised
edition, AMS GSM 30, 2001; items 1.2.9(iv) (p. 17), 1.4.5 (p. 22), 1.5.8, 1.5.11,
1.5.12 (pp. 24-25), 2.2.17 (p. 57) and 2.3.5 (p. 59) were checked against the source.

## 0. Results

1. **The identity (Theorem 2.2, Corollary 2.3).** Hypothesis 3 of [L4c] Theorem 1
   (full orbit separation) holds for a field `K` with automorphism `sigma` if and only
   if no nonzero polynomial `D(X_0, ..., X_n)` over `K` satisfies
   `D(c, sigma(c), ..., sigma^n(c)) = 0` for all `c` in `K`. Such an identity exists
   if and only if `Fr^a sigma^k = Fr^b` on `K` for some `k >= 1` and `a, b >= 0`. For
   `sigma` of infinite order this says: `K` is perfect of characteristic `p` and
   `sigma^k = Fr^m` for some `k >= 1` and some integer `m != 0`. In characteristic 0,
   and for imperfect `K`, hypothesis 3 is equivalent to `sigma` having infinite order.
   Every orbit identity is therefore of Frobenius type: there is no identity of any
   other kind that could serve as a new covering candidate.
2. **Class theorem (Theorem 3.1).** Let `R = K*G` be a simple crossed product of a
   polycyclic-by-finite group over a field, with infinite cyclic image in `Aut(K)` and
   kernel `H`. Every `R`-module finitely generated over `K*H` satisfies `G`;
   unconditionally if no group element acts on `K` as a nonzero power of Frobenius,
   and, if one does, conditionally on [W23-F] Theorem 2.1, which then makes `H`
   finite and every such module of finite length. Theorem 3.2 extends case (i) to
   any normal subgroup `H'` with `G/H'` infinite cyclic, with the fixed field of `H'`
   as central subfield, when `K` has finite transcendence degree over that fixed field.
3. **Noetherian tensor products (Theorem 4.1).** For fields `k ⊆ K` and a rational
   function field `L = k(Z)`, `K ⊗_k L` is Noetherian if and only if `Z` is finite or
   `K` has finite transcendence degree over `k`.
4. **Tests (Section 5).** At `R_P` and at FA-20, hypothesis 3 follows from the
   imperfectness of `F_p(mu_1, mu_2)` alone. The family of [W23-F] Example 2.5 is
   never simple, for every action on `K`, Frobenius or not (Proposition 5.1), so it does
   not test Theorem 3.1. In the tensor class of [W23-F] Proposition 4.1, the diagonal
   module satisfies `G` when `K` has finite transcendence degree over `F_p`, and
   hypothesis 2 of [L4c] fails when it has infinite transcendence degree
   (Corollary 5.2).

## 1. Conventions and notation

Rings are associative and unital, modules are right modules, products keep their
displayed order. `G(M)` means: for every `x` in `M` and every nonzero `s` in `R`
there is `h` in `M` with `M = (x + hs)R`.

| Symbol | Meaning |
| --- | --- |
| `p` | characteristic exponent of the field: its characteristic if positive, `1` in characteristic 0 |
| `Fr` | the map `c -> c^p`, an injective ring endomorphism of the field commuting with every field endomorphism; bijective exactly when the field is perfect; the identity in characteristic 0 |
| `Gamma_n(K, sigma)` | the set of orbit tuples `(c, sigma(c), ..., sigma^n(c))`, `c` in `K`; an additive subgroup of `K^(n+1)` |
| orbit identity of length `n` | a nonzero `D` in `K[X_0, ..., X_n]` vanishing on `Gamma_n(K, sigma)` |
| Frobenius type | `(K, sigma)` with `Fr^a ∘ sigma^k = Fr^b` on `K` for some `k >= 1`, `a, b >= 0`; this includes `sigma` of finite order (`a = b = 0`) |
| additive polynomial | `D` with `D(X + Y) = D(X) + D(Y)` in the polynomial ring in two sets of variables |
| `K*G`, `tau`, `H`, `u_g` | crossed product as in [W23-F] Section 1: `u_g lambda u_g^{-1} = tau_g(lambda)`, `u_g u_h` in `K^× u_(gh)`, `H = ker tau` |
| Frobenius element | `g` in `G` with `tau_g = Fr^e` for an integer `e != 0`, with `K` perfect of positive characteristic |
| `tr.deg_k K` | transcendence degree of the field extension `K/k` |

**Hypothesis 3 of [L4c] Theorem 1 (full orbit separation).** For every `r >= 1` and
every nonzero polynomial `D` over `K` in finitely many variables `X_(i,j)`,
`1 <= i <= r`, `j` in `Z`, there are `c_1, ..., c_r` in `K` with
`D((sigma^j(c_i))_(i,j)) != 0`.

Imported standard facts: Artin's lemma (distinct homomorphisms from a group into the
multiplicative group of a field are linearly independent over the field); Lucas'
theorem (`binom(m, l)` is `0` modulo `p` for all `0 < l < m` exactly when `m` is a
power of `p`; checker part 1); Cohen's theorem (a commutative ring whose prime ideals
are finitely generated is Noetherian); incomparability for integral extensions of
commutative rings. Their textbook locations were not rechecked here.

## 2. Orbit identities

**Lemma 2.1 (least identities are additive).** Let `F` be a field of characteristic
exponent `p`, `Gamma ⊆ F^N` an additive subgroup, and `D` a nonzero polynomial in
`F[X_1, ..., X_N]` that vanishes on `Gamma` and has least total degree among such
polynomials. Then `D` is additive, and `D = sum_i sum_(j >= 0) a_ij X_i^(p^j)` with
`a_ij` in `F` (in characteristic 0, `D = sum_i a_i X_i`).

*Proof.* Let `d = deg D`; `d >= 1`, because `0` lies in `Gamma` and a nonzero constant
does not vanish there. Put `E(X, Y) = D(X + Y) - D(X) - D(Y)` and write
`E = sum_beta E_beta(Y) X^beta`. Fix `gamma` in `Gamma`. As a polynomial in `X`,
`E(X, gamma)` vanishes on `Gamma`, because `x + gamma`, `x` and `gamma` lie in
`Gamma` for `x` in `Gamma`; its degree is at most `d - 1`, since the degree-`d` part
of `D(X + gamma)` equals that of `D(X)` and `D(gamma)` is a constant. By minimality
`E(X, gamma) = 0`, so `E_beta(gamma) = 0` for every `beta` and every `gamma` in
`Gamma`. For `beta != 0`, `E_beta` has degree at most `d - |beta| < d`, hence
`E_beta = 0`. Also `E_0(Y) = E(0, Y) = -D(0) = 0`, as `0` lies in `Gamma`. So `D` is
additive. Write `D = sum_alpha d_alpha X^alpha`. Then
`E = -d_0 + sum_alpha d_alpha sum_beta B(alpha, beta) X^beta Y^(alpha - beta)`, the
inner sum over `beta <= alpha` (componentwise) with `beta != 0, alpha`, and
`B(alpha, beta) = prod_i binom(alpha_i, beta_i)`. Distinct pairs `(alpha, beta)`
give distinct monomials, so `d_0 = 0` and `d_alpha B(alpha, beta) = 0` for all such
`beta`. If `d_alpha != 0` and `alpha` had two nonzero entries `alpha_i, alpha_i'`,
then `beta = alpha_i e_i` would give `B = 1`; so `alpha = m e_i`, and
`binom(m, l) = 0` in `F` for `0 < l < m`. In characteristic 0 this forces `m = 1`;
in characteristic `p` it forces `m = p^j` by Lucas' theorem. `[]`

**Theorem 2.2 (orbit identities).** Let `K` be a field, `sigma` an automorphism of
`K` and `n >= 0`. The following are equivalent.

(a) `(K, sigma)` has an orbit identity of length `n`.

(b) `(K, sigma)` has an additive orbit identity
`sum_(0 <= i <= n) sum_(j >= 0) a_ij X_i^(p^j)` of length `n`.

(c) There are pairs `(i, j) != (i', j')` with `0 <= i, i' <= n` and `j, j' >= 0` such
that `Fr^j ∘ sigma^i = Fr^j' ∘ sigma^i'` on `K` (in characteristic 0: `j = j' = 0`).

(d) For such a pair, `X_i^(p^j) - X_i'^(p^j')` is an orbit identity.

Consequently `(K, sigma)` has an orbit identity of some length if and only if it is of
Frobenius type. If `sigma` has infinite order, this holds if and only if `K` is perfect
of characteristic `p` and `sigma^k = Fr^m` in `Aut(K)` for some `k >= 1` and some
integer `m != 0`. In characteristic 0, and for imperfect `K`, `(K, sigma)` has an
orbit identity if and only if `sigma` has finite order.

*Proof.* (d) implies (a) trivially; (a) implies (b) by Lemma 2.1 applied to
`Gamma_n(K, sigma)`, an additive subgroup because every `sigma^i` is additive. (b)
implies (c): the identity says `sum a_ij (Fr^j sigma^i)(c) = 0` for all `c` in `K`.
Each `Fr^j sigma^i` restricts to a homomorphism `K^× -> K^×`; if the maps occurring
with `a_ij != 0` were pairwise distinct, Artin's lemma would force every `a_ij = 0`.
(c) implies (d) by evaluation at `(c, sigma(c), ..., sigma^n(c))`.

For the consequence: (c) for some `n` gives Frobenius type. If `i = i'`, then
`Fr^j = Fr^j'` on `sigma^i(K) = K` with `j != j'`, so `Fr^(|j - j'|)` is the identity,
`K` is finite and `sigma` has finite order `k`, which is Frobenius type with
`a = b = 0`. If `i > i'`, composing with `sigma^(-i')` on the right gives
`Fr^j sigma^(i - i') = Fr^j'`. Conversely `Fr^a sigma^k = Fr^b` with `k >= 1` is (c)
for `n = k` and the pairs `(k, a)`, `(0, b)`. Now let `sigma` have infinite order and
`Fr^a sigma^k = Fr^b`. Since `Fr` is injective: `a = b` would give `sigma^k = id`; if
`a < b`, then `sigma^k = Fr^(b - a)`, so `Fr` is surjective (as `sigma^k` is) and
`m = b - a > 0`; if `a > b`, then `Fr^(a - b) sigma^k = id`, so `Fr` is surjective and
`sigma^k = Fr^m` with `m = b - a < 0`. The converse is immediate. In characteristic 0
`Fr = id`, and for imperfect `K` no nonzero power of `Fr` is surjective, so only finite
order remains. `[]`

**Corollary 2.3 (hypothesis 3 of [L4c]).** For a field `K` with automorphism `sigma`
the following are equivalent: (i) hypothesis 3 of [L4c] Theorem 1; (ii) `(K, sigma)`
has no orbit identity of any length; (iii) `(K, sigma)` is not of Frobenius type.
Moreover `(K, sigma)` is of Frobenius type if and only if `(K, sigma^(-1))` is.

*Proof.* (i) implies (ii): take `r = 1` and variables `X_(1,0), ..., X_(1,n)`.
(ii) implies (i): let `D` be nonzero in variables `X_(i,j)`, `1 <= i <= r`, `j` in a
finite set `J`. Choose `a >= 0` and `n` with `J + a ⊆ [0, n]`, and let `D'` be `D`
with `X_(i,j)` renamed `Y_(i,j+a)`. For `c'_i = sigma^(-a)(c_i)` one has
`D((sigma^j(c_i))) = D'((sigma^l(c'_i))_(i, 0 <= l <= n))`, and `c -> sigma^(-a)(c)`
is a bijection of `K`. Induct on `r`. For `r = 1` this is (ii). For `r > 1` write
`D' = sum_mu D'_mu Y_r^mu` with `D'_mu` in the variables of the first `r - 1` families
and some `D'_mu != 0`; by induction there are `c'_1, ..., c'_(r-1)` with
`D'_mu(orbits) != 0`, and then `D'` with these orbits substituted is a nonzero
polynomial in `Y_(r,0), ..., Y_(r,n)`, which (ii) does not let vanish on all orbits.
(ii) is equivalent to (iii) by Theorem 2.2. For the last sentence, `Fr^a sigma^k = Fr^b`
gives `Fr^b sigma^(-k) = Fr^a` after composing with `sigma^(-k)` on the right. `[]`

*Remark 2.4 (literature).* When the fixed field `K^sigma` is infinite and the powers
`sigma^0, ..., sigma^n` are pairwise distinct, these maps are `K^sigma`-algebra endomorphisms of `K`, and the
absence of orbit identities is an instance of the classical algebraic independence of
distinct algebra homomorphisms over an infinite base field, usually attributed to
Artin; its location in the literature was not checked here. Over a finite base field
that statement fails exactly through Frobenius, and that is the case at hand: at
`R_P` and at FA-20, `K^sigma = F_p` (L4b Section 4, as cited in [W23-C]). Fixed fields
of `sigma^k Fr^m` are standard objects in the model theory of difference fields
(Chatzidakis and Hrushovski, Trans. AMS 351, 1999; Hrushovski's work on the Frobenius),
and R. M. Cohn's *Difference Algebra* (1965) treats difference polynomials. None of
these sources was consulted at a location, so no prior statement is attributed;
Theorem 2.2 is likely folklore.

## 3. Field crossed products with infinite cyclic image

**Theorem 3.1.** Let `K` be a field, `G` a polycyclic-by-finite group and
`R = K*G` a crossed product with action `tau : G -> Aut(K)` and kernel `H`. Assume
that `R` is simple and that `tau(G)` is infinite cyclic. Choose `g` in `G` with
`tau(G) = <tau_g>`, and put `sigma = tau_g`, `w = u_g` and `T = K*H`, the `K`-span of
the `u_h`, `h` in `H`. Let `M` be a right `R`-module that is finitely generated as a
right `T`-module.

(i) If `G` contains no Frobenius element, then `G(M)` holds, and the correction can be
taken as `h = sum_i m_i c_i` with `m_i` in `M` and `c_i` in `K`. There is no Frobenius
element when `K` has characteristic 0 or is imperfect.

(ii) If `G` contains a Frobenius element, then by [W23-F] Theorem 2.1, `H` is finite, `M` has finite length and `G(M)` holds; moreover every finitely
generated Goldie-torsion `R`-module has finite length and G3 holds in `R`
([W23-F] Corollary 2.6(3)).

In both cases, for every regular `d` in `R` such that `R/dR` is finitely generated
over `T`, every nonzero `a` and every `B` in `R`, there are `H_1, U, V` in `R` with
`1 = dU + (B + H_1 a)dV`. This applies to every `d = sum_(n_0 <= n <= n_1) w^n d_n`
with `d_n` in `T` whose extreme coefficients `d_(n_0)`, `d_(n_1)` are units of `T`.

*Proof strategy.* Write `R` as a skew Laurent ring over `T` with `K` central in `T`.
[L4c] Theorem 1 then needs only orbit separation, which Corollary 2.3 supplies
unless `sigma` is of Frobenius type; that case is a Frobenius element, which
[W23-F] Theorem 2.1 confines to a finite kernel.

*Proof.* *Presentation.* `G/H ≅ tau(G)` is infinite cyclic, generated by `gH`. By
[MR] 1.5.11(i) (p. 25; its proof takes the generator `u_g`), `R` is free as a
`T`-module on the powers of `w` and `wT = Tw`, so `R = T[w^±; alpha]` with
`alpha(t) = w t w^(-1)`, that is `wt = alpha(t)w`, the convention of [L4c]. For `h` in
`H` and `lambda` in `K`, `u_h lambda = tau_h(lambda) u_h = lambda u_h`, so `K` is a
central subfield of `T`; `alpha(K) = K` and `alpha|_K = sigma`, of infinite order. In
particular `K` is infinite.

*Case (i).* Hypothesis 1 of [L4c] is the simplicity of `R`. Hypothesis 2: for a field
`L` containing `K`, `T ⊗_K L` is a free `L`-module on the `u_h ⊗ 1`, `L` is central,
and `(u_h ⊗ 1)(u_h' ⊗ 1)` lies in `K^× (u_(hh') ⊗ 1)`; so `T ⊗_K L` is a crossed
product `L*H` in the sense of [MR] 1.5.8, and it is right Noetherian by [MR] 1.5.12
(p. 25), `H` being polycyclic-by-finite. Hypothesis 3: if `(K, sigma)` were of
Frobenius type, Theorem 2.2 would give `sigma^k = Fr^m` with `k >= 1`, `m != 0`, and
`g^k` would be a Frobenius element. So Corollary 2.3 gives hypothesis 3, and [L4c]
Theorem 1 gives `G(M)` with a correction of the stated form. If `tau_(g') = Fr^e` with
`e != 0`, then `Fr^(|e|)` equals `tau_(g')^(±1)`, which is bijective, so `K` is perfect
of positive characteristic.

*Case (ii).* Let `tau_(g') = Fr^e`, `e != 0`; `K` is infinite of characteristic `p`.
[W23-F] Theorem 2.1 (an infinite field of characteristic `p`, a polycyclic-by-finite
group and a Frobenius element) says that `R` is not simple when `H` is infinite. So
`H` is finite, `dim_K T = |H|`, and `M` is finite-dimensional over `K`. Its
`R`-submodules are `K`-subspaces, so `M` has finite length. `R` is right Noetherian
([MR] 1.5.12). `R` is not right Artinian: `w + 1` is regular in `T[w^±; alpha]` (the
highest and lowest `w`-terms of `(w + 1)r` and `r(w + 1)` are those of `r` up to
`alpha^(-1)` and a shift) and is not a unit (for `r != 0`, `(w + 1)r` has nonzero terms
in two distinct `w`-degrees), while in a right Artinian ring a regular `c` is a unit
(from `c^n R = c^(n+1) R` and left cancellation, `cr = 1`, and then `c(rc - 1) = 0`).
Hence every maximal right ideal `m` is essential: otherwise `R = m ⊕ J` with `J` a
minimal right ideal, the right socle would be a nonzero two-sided ideal, hence `R`,
and `R` would be right Artinian. For `x` in `R` the right ideal `x^(-1)m = {r : xr in m}`
is then essential (a nonzero right ideal `J` with `xJ = 0` lies in it, and otherwise
`xJ ∩ m != 0` gives a nonzero `j` in `J` with `xj` in `m`), so it contains a regular
element ([MR] 2.3.5(ii), p. 59, `R` being prime and right Noetherian). So simple
modules are Goldie-torsion, and so is `M`: in an exact sequence
`0 -> A -> M -> B -> 0` with `A`, `B` Goldie-torsion and `x` in `M`, a regular `b`
kills the image of `x`, then a regular `b'` kills `xb` in `A`, and `bb'` is regular.
[H] Section 3 gives `G(M)`. Finally `tau(G) ∩ <Fr>` contains `tau_(g') != id`, so it is
a nontrivial, hence finite-index, subgroup of the infinite cyclic group `tau(G)`, and
[W23-F] Corollary 2.6(3) applies.

*Anchors.* As in [L4c] Corollary 7.1: put `q = 1 + dR` and apply `G(R/dR)` to the
offset `qBd` and the tail `ad`, which is nonzero because `d` is regular. A generator
`q(B + H_1 a)d` gives `V` with `q = q(B + H_1 a)dV`, so `1 - (B + H_1 a)dV` lies in
`dR`. If the extreme coefficients of `d` are units, `d` is regular (compare extreme
terms), and the relations `d w^m t` reduce every `w`-degree to the interval
`[n_0, n_1 - 1]`, so `R/dR` is generated over `T` by the classes of
`w^(n_0), ..., w^(n_1 - 1)` ([L4c] Section 7). `[]`

**Theorem 3.2 (fixed-field form).** Let `R = K*G` be simple with `G`
polycyclic-by-finite, let `H'` be a normal subgroup of `G` with `G/H'` infinite cyclic,
generated by `gH'`, let `K_0` be the subfield of `K` fixed by `tau(H')`, and put
`sigma_0 = tau_g|_(K_0)`. Assume

(a) `tr.deg_(K_0) K` is finite, and

(b) `(K_0, sigma_0)` is not of Frobenius type (for `K_0` of characteristic 0 or
imperfect: `sigma_0` has infinite order).

Then every right `R`-module finitely generated over `T' = K*H'` satisfies `G`.

*Proof.* As before `R = T'[w^±; alpha]` with `w = u_g` ([MR] 1.5.11(i)). `K_0` is
central in `T'`: it commutes with `K`, and `u_(h') lambda = lambda u_(h')` for `h'` in
`H'`. `alpha(K_0) = K_0`, because for `lambda` in `K_0` and `h'` in `H'`,
`tau_(h')(tau_g(lambda)) = tau_g(tau_(g^(-1) h' g)(lambda)) = tau_g(lambda)`, and
likewise for `tau_g^(-1)`; `alpha|_(K_0) = sigma_0`. Hypothesis 1 of [L4c] is simplicity
and hypothesis 3 is (b) with Corollary 2.3. For hypothesis 2 let
`L = K_0(X_(i,j))`. `T' ⊗_(K_0) L` is free over `S = K ⊗_(K_0) L` on the `u_(h') ⊗ 1`;
since each `tau_(h')` is `K_0`-linear, `tau_(h') ⊗ id_L` is an automorphism of `S`, and
`T' ⊗_(K_0) L` is a crossed product `S*H'` ([MR] 1.5.8) with twisting in `K^×`. `S` is
Noetherian by Theorem 4.1 (with `k = K_0`) and (a), so `S*H'` is right Noetherian by
[MR] 1.5.12. [L4c] Theorem 1 applies. `[]`

For `H' = H` Theorem 3.2 is Theorem 3.1(i). Condition (a) holds whenever `tau(H')` is
finite, since `K` is then finite over `K_0`.

*Remark 3.3 (scope).* Both theorems reach only modules finitely generated over `K*H`
(respectively `K*H'`). The finite-generation step is [L4c] Lemma 3.2, the finite field
of definition of submodules of `M ⊗_K L`, and nothing here weakens it. For `H = 1`,
`R` is a faithful field crossed product, already covered by ledger PR-7. Theorem 3.1
adds no new mechanism to PR-49: it verifies hypotheses 2 and 3 for the whole class and
shows that, inside the class, hypothesis 3 can fail only through a Frobenius element.

## 4. Tensor products with a rational function field

**Theorem 4.1.** Let `k ⊆ K` be fields, `Z` a set (of variables; in this section `Z`
does not denote the integers) and `L = k(Z)` the field of rational functions in `Z`.
Then `K ⊗_k L` is a domain, and it is Noetherian if and only if `Z` is finite or
`tr.deg_k K` is finite.

*Proof strategy.* For infinite transcendence degree on both sides, pairs of
transcendental elements give a strictly ascending chain. For finite transcendence
degree `d`, the ring is integral over a localization of a polynomial ring over `L` in
`d` variables; a prime ideal is generated by its contraction there, which involves
finitely many variables of `Z`, together with a minimal prime of a Noetherian ring
obtained by extending scalars from those finitely many variables.

*Proof.* With `S = k[Z] \ {0}`, `K ⊗_k L = S^(-1) K[Z]`, a localization of a
polynomial ring over `K` at nonzero elements, hence a domain. If `Z` is finite it is
Noetherian.

*Not Noetherian when `Z` and `tr.deg_k K` are infinite.* Choose `t_1, t_2, ...` in `K`
algebraically independent over `k` and distinct `z_1, z_2, ...` in `Z`; put
`E = k(t_1, t_2, ...)`, `F = k(z_1, z_2, ...)` and
`I_n = (t_i ⊗ 1 - 1 ⊗ z_i : i <= n)` in `E ⊗_k F`. Let `Omega` be the rational function
field over `k` in variables `a_1, a_2, ...` and `b_(n+1), b_(n+2), ...`. The field
embeddings `E -> Omega`, `t_i -> a_i`, and `F -> Omega`, `z_i -> a_i` for `i <= n` and
`z_i -> b_i` for `i > n`, give a ring map `E ⊗ F -> Omega` that kills `I_n` and sends
`t_(n+1) - z_(n+1)` to `a_(n+1) - b_(n+1) != 0`. So `I_n ⊊ I_(n+1)`. Choosing a basis
of `K` over `E` and of `L` over `F`, both containing `1`, shows that
`K ⊗_k L = K ⊗_E (E ⊗_k F) ⊗_F L` is a free `E ⊗ F`-module with `E ⊗ F` as the
summand at `1 ⊗ 1`; hence `I_n (K ⊗ L) ∩ (E ⊗ F) = I_n`, and the chain
`I_n (K ⊗ L)` is strictly ascending.

*Noetherian when `d = tr.deg_k K` is finite.* Let `Xi` be a transcendence basis of
`K/k` (`d` elements), `A = K ⊗_k L` and `B = k(Xi) ⊗_k L = S_Xi^(-1) L[Xi]`,
`S_Xi = k[Xi] \ {0}`, a Noetherian ring. `A = K ⊗_(k(Xi)) B` is integral over `B` (`K`
is algebraic over `k(Xi)`)
and free over `B` with `B` a direct summand, so `qA ∩ B = q` for every ideal `q` of
`B`. By Cohen's theorem it suffices to show that every prime `P` of `A` is finitely
generated. Put `q = P ∩ B`, finitely generated. Its generators lie in
`B_0 = k(Xi) ⊗_k k(Z_0)` for a finite `Z_0 ⊆ Z`; with `q_0 = q ∩ B_0` we get
`q = q_0 B`, hence `qA = q_0 A`. Put `E_0 = k(Z_0)`, `F_0 = k(Z)`,
`A_0 = K ⊗_k E_0` and `R_0 = A_0 / q_0 A_0`. Then `A = A_0 ⊗_(E_0) F_0` and
`A/qA ≅ R_0 ⊗_(E_0) F_0`. `A_0 = S_0^(-1) K[Z_0]` is Noetherian, so `R_0` is
Noetherian with minimal primes `p_1, ..., p_s`, and a finite product of them, with
repetitions, is `0` ([MR] 2.2.17, p. 57: `0` is a finite product of primes, each of
which contains a minimal prime). `F_0` is the
rational function field over `E_0` in `Z \ Z_0`, so `(R_0/p_j) ⊗_(E_0) F_0` is a
localization of a polynomial ring over the domain `R_0/p_j` at nonzero polynomials
with coefficients in `E_0 ⊆ R_0/p_j`; it is a nonzero domain, and
`p_j (A/qA)` is prime. The corresponding product of the `p_j (A/qA)` is `0`, so every
prime of `A/qA` contains one of them, and the minimal primes of `A/qA` are among the
`p_j (A/qA)`. Now `P/qA` is minimal in `A/qA`: a prime `P'` with `qA ⊆ P' ⊆ P` has
`P' ∩ B = q`, and incomparability for the integral extension `B ⊆ A` gives `P' = P`.
So `P/qA = p_j (A/qA)` for some `j`, generated by the images of finitely many
generators of `p_j`, and `P` is finitely generated. `[]`

*Remark 4.2.* P. Vámos (Math. Proc. Cambridge Philos. Soc. 84, 1978, 25-35) studies the
minimal primes and the Noetherian property of tensor products of fields; only the
abstract was seen, so Theorem 4.1 is not compared with it and may be contained there.
The restriction to a rational function field `L` matters: for infinite algebraic
extensions, such as `K = L` an algebraic closure of `F_p`, `K ⊗_k L` is not Noetherian
although both transcendence degrees vanish.

The statement used below: for an infinite perfect field `K` of characteristic `p` and
`L = F_p(y_1, y_2, X_(i,j) : 1 <= i <= r, j in Z)`, `K ⊗_(F_p) L` is Noetherian if and
only if `tr.deg_(F_p) K` is finite.

## 5. Tests

**5.1. `R_P` at `w - 1`, and FA-20.** `R_P = K*G` with `K = F_p(mu_1, mu_2)`, kernel
`H = <u_1, u_2, z>` (conjugation by `z` and by `u_i` fixes `K`) and
`tau(G) = <sigma>`, `sigma(mu^m) = mu^(Pm)` (ledger FA-12). `sigma` has infinite order
because no power `P^k`, `k != 0`, is the identity, and `K` is imperfect (`mu_1` is not a
`p`-th power). By Corollary 2.3 hypothesis 3 holds; [L4c] Lemma 6.1 proves the same by
an explicit Vandermonde argument, which also locates the separating `c_i` among
powers of `1 + mu_1`. Theorem 3.1(i) gives `G` on every module finitely generated over
`T`, and at `R_P/(w - 1)R_P ≅ T_T` this is [L4c] Corollary 7.1. The ring
`R' = T[w^±; alpha']` of FA-20 has the same `K`, `H` and `sigma` (`w u_z w^(-1)` is
`(1 + mu_1) u_z`), and [W23-C] Theorem 3(e) is Theorem 3.1(i) applied to the
submodules of `X' = R'/(w - 1)R'`. Checker part 3 verifies absence of the collisions in Theorem 2.2(c) for
these `sigma` in a finite range (`i <= 12`, `j <= 6`, `p <= 7`); this is a spot check
only.

**5.2. The family of [W23-F] Example 2.5.**

**Proposition 5.1.** Let `K` be a field, `sigma` an automorphism of `K`, `c` in `K^×`,
`L = K[x^±, y^±]`, `sigma_h` the `K`-linear automorphism with `sigma_h(x) = c x^2 y`,
`sigma_h(y) = xy`, and `sigma_g` an automorphism of `L` with `sigma_g|_K = sigma`,
`sigma_g(x) = c_x x`, `sigma_g(y) = c_y y`, `c_x, c_y` in `K^×`. If
`sigma_g sigma_h = sigma_h sigma_g`, then `c_x = 1`, `c_y = c/sigma(c)`, and the maximal
ideal `m = (x - 1, cy - 1)` of `L` satisfies `sigma_h(m) = m = sigma_g(m)`. Hence a
ring `R_5 = L[v^±; sigma_h][w^±; sigma_g]` in which `w` and `v` commute is never
simple.

*Proof.* On `y`: `sigma_g(sigma_h(y)) = c_x c_y xy` and
`sigma_h(sigma_g(y)) = c_y xy`, so `c_x = 1`. On `x`:
`sigma_g(sigma_h(x)) = sigma(c) c_y x^2 y` and `sigma_h(sigma_g(x)) = c x^2 y`, so
`c_y = c/sigma(c)`. `m` is the kernel of evaluation at `(1, 1/c)`, and
`sigma_h(x - 1) = x^2(cy - 1) + (x^2 - 1)`, `sigma_h(cy - 1) = x(cy - 1) + (x - 1)`,
`sigma_g(x - 1) = x - 1`, `sigma_g(cy - 1) = sigma(c)(c/sigma(c)) y - 1 = cy - 1` lie in
`m`. An automorphism maps the maximal ideal `m` into `m` only if it maps `m` onto `m`.
Then `m R_5 = R_5 m` is the direct sum of the `m v^a w^b`, a proper nonzero two-sided
ideal.
(Checker part 4.) `[]`

With `K` the perfect closure of `F_p(s)`, `c = s` and `sigma = Fr` this is [W23-F]
Example 2.5 (`c_y = s^(1-p)`, the ideal `(x - 1, sy - 1)`). The stable ideal exists for
every `sigma`, Frobenius or not, so the example does not separate the two cases of
Theorem 3.1 and gives no simple member with a kernel that is not virtually abelian.
Theorem 3.1 places no condition on `H` beyond polycyclic-by-finite.

**5.3. The diagonal module of the tensor class.**

**Corollary 5.2.** Let `K` be an infinite perfect field of characteristic `p`, and let
`R = D ⊗_(F_p) A'`, `T_2 = D ⊗_(F_p) K'`, `g = (u ⊗ 1)(1 ⊗ v)^(-1)`, `alpha_2` and
`N_g = R/(u ⊗ 1 - 1 ⊗ v)R` be as in [W23-F] Proposition 4.1 and Remark 4.2, with
`K' = F_p(y_1, y_2)`.

(a) If `tr.deg_(F_p) K` is finite, every `R`-module finitely generated over `T_2`
satisfies `G`. In particular `N_g ≅ T_2` satisfies `G` for every offset and every
nonzero tail, and for every `d` in `R = T_2[g^±; alpha_2]` whose extreme
`g`-coefficients are units of `T_2`, every nonzero `a` and every `B`, some `H_1, U, V`
give `1 = dU + (B + H_1 a)dV`.

(b) If `tr.deg_(F_p) K` is infinite, hypothesis 2 of [L4c] fails for `T_2` with every
`alpha_2`-stable subfield `K''` of `K'` as central subfield.

*Proof.* (a) [L4c] hypotheses for `(T_2, K', alpha_2)`: (1) `R` is simple
([W23-F] Proposition 4.1(1)). (3) `K'` is central in `T_2` and `alpha_2|_(K')` is
`tau` or `tau^(-1)` ([W23-F] Remark 4.2); `K'` is imperfect and `tau` has infinite order
(`Q` has no root-of-unity eigenvalue), so Corollary 2.3 applies to either. (2)
`T_2 ⊗_(K') L = D ⊗_(F_p) L = (K ⊗_(F_p) L)[u^±; beta]`, `beta = Fr^(±1) ⊗ id_L`, an
automorphism because `K` is perfect. `K ⊗_(F_p) L` is Noetherian by Theorem 4.1, so the
skew Laurent ring is right Noetherian ([MR] 1.4.5 with 1.2.9(iv)). [L4c] Theorem 1
applies; `N_g ≅ T_2` as a right `T_2`-module ([W23-F] Remark 4.2); the anchor
statement follows as in Theorem 3.1 ([L4c] Section 7).

(b) Let `L'' = K''(X_(i,j))` and `W = K' ⊗_(K'') L''`, a localization of `K'[X_(i,j)]`
containing the field `F = F_p(X_(1,n) : n >= 1)`. With `t_n` algebraically independent
in `K`, `E = F_p(t_1, t_2, ...)` and `e_n = t_n ⊗ 1 - 1 ⊗ X_(1,n)`, the proof of
Theorem 4.1 shows that the ideals `I_n = (e_i : i <= n)` of `E ⊗ F` ascend strictly,
and `S'' = K ⊗_(F_p) W` is free over `E ⊗ F` with `E ⊗ F` as a summand, so
`e_(n+1)` is not in `I_n S''`. Now `T_2 ⊗_(K'') L'' = D ⊗_(F_p) W = S''[u^±; beta]`.
With `us = beta(s)u` one has `e_i u^m s = u^m beta^(-m)(e_i) s`, so the right ideal
`J_n = sum_(i <= n) e_i S''[u^±; beta]` is the direct sum of the `u^m I_n^(m)`, where
`I_n^(m)` is the ideal of `S''` generated by the `beta^(-m)(e_i)`, `i <= n`. Its
component in degree `0` is `I_n S''`, so `e_(n+1)` is not in `J_n`, and the `J_n`
ascend strictly. `[]`

So the Noetherian condition of [W23-F] Remark 4.2 holds exactly when
`tr.deg_(F_p) K` is finite, and `G` on `N_g` is proved for every infinite perfect `K` of
finite transcendence degree, for instance the perfect closure or the algebraic closure
of `F_p(s)`; for `K` algebraic over `F_p` the ring is already a field crossed product
([W23-F] Section 4). For infinite transcendence degree this presentation is outside the
method; that is a method boundary, not a counterexample. Whether `N_g` is
1-critical, or a tensor-product module, is not decided.

## 6. Non-claims and first gap

- No counterexample to C, G3, G2 or G1, and no universal positive statement.
- Theorem 3.1(ii) is conditional on [W23-F] Theorem 2.1, which is under audit;
  Theorem 3.1(i), Theorem 3.2, Theorem 4.1, Proposition 5.1 and Corollary 5.2 do not use
  it.
- Theorems 3.1 and 3.2 concern only modules finitely generated over `K*H`
  (respectively `K*H'`); the open anchors of `R_P` (PLAN P-C1) are untouched.
- Proposition 5.1 treats only the commuting diagonal shape of [W23-F] Example 2.5; group
  elements acting on `(x, y)` by other matrices commuting with `[[2,1],[1,1]]` are not
  treated, and no simple class member with a kernel that is not virtually abelian is
  exhibited.
- Corollary 5.2(b) concerns the presentation `R = T_2[g^±; alpha_2]` only.
- The literature in Remarks 2.4 and 4.2 was not checked at a location; no originality
  is claimed for Theorem 2.2 or Theorem 4.1.

**Answer to the deliverable.** Every orbit identity of every field is of Frobenius type
(Theorem 2.2); there is no identity of another kind, so this mechanism yields no new
covering candidate. In a simple skew Laurent ring `T[w^±; alpha]`, [L4c] hypothesis 3
fails for an `alpha`-stable central subfield `K` of `T` exactly when `alpha|_K` has
finite order or some power `alpha|_K^k`, `k >= 1`, is a nonzero power of Frobenius.
Within simple field crossed products with infinite cyclic image only the Frobenius
case remains, and there [W23-F] Theorem 2.1 (conditionally)
makes the kernel finite and the modules in question of finite length.

**First gap (towards Cell F through this producer).** Inside the class, the binding
hypothesis of [L4c] is finite generation over `K*H`, not orbit separation. The first
unproved implication is [L4c] Lemma 3.2 for a module finitely generated over `R` but
not over `T`: that every `R_L`-submodule of `M ⊗_K L` has a finite field of definition.

## 7. Checks

`python3 -I research/lane_W24_A_check.py` (77 checks, about two seconds): (1) Lucas'
characterization of `p`-powers for `m <= 400`, `p <= 7`; (2) Lemma 2.1 on finite
instances: over `GF(q)`, `q` in `{4, 8, 9, 16, 25}`, every least-degree vanishing
polynomial on the orbit groups of `Fr^a` and on random `F_p`-spans in `GF(q)^2` and
`GF(4)^3` is additive, with a negative control (a five-point set that is not a group
has a non-additive least-degree vanishing polynomial); (3) Theorem 2.2(c) for the
`sigma` of `R_P`, FA-20 and the tensor class in a finite range, with a negative control
(Frobenius on `GF(9)` and `GF(16)`); (4) Proposition 5.1 symbolically, for arbitrary
`sigma(c)`, and its specialization to [W23-F] Example 2.5. No check proves a universal
statement.

## 8. Cycle record

```text
TASK / MODE / RESULT: W24-A / DISCOVER / theorem (orbit-identity classification,
  class theorem for simple field crossed products with infinite cyclic image) and a
  route-changing obstruction: no orbit identity outside Frobenius type exists.
CLAIM AND SCOPE: Thm 2.2, Cor 2.3: for any field K and automorphism sigma, L4c
  hypothesis 3 <=> no nonzero D with D(c, sigma c, ..., sigma^n c) = 0 for all c
  <=> not (Fr^a sigma^k = Fr^b, k >= 1); for sigma of infinite order: <=> not
  (K perfect and sigma^k = Fr^m, m != 0); char 0 or K imperfect: <=> sigma of
  infinite order. Thm 3.1: R = K*G simple, G polycyclic-by-finite, tau(G)
  infinite cyclic: G(M) for every M finite over K*H; unconditional without a
  Frobenius element; with one, H finite and M of finite length, conditional on
  W23-F Thm 2.1. Thm 3.2: same with K*H', G/H' infinite cyclic, central subfield
  K_0 = K^{tau(H')}, if tr.deg_{K_0} K < infinity and (K_0, sigma_0) not of
  Frobenius type. Thm 4.1: K (x)_k k(Z) Noetherian <=> Z finite or
  tr.deg_k K finite. Prop 5.1: the W23-F Example 2.5 family is never simple, for
  every sigma. Cor 5.2: in the tensor class, G on every module finite over T_2,
  the diagonal module included, when tr.deg_{F_p} K < infinity; L4c hypothesis 2
  fails for T_2[g^±; alpha_2] when tr.deg K = infinity.
EVIDENCE: written proofs Sections 2-5; imported L4c Thm 1 and Sec. 7 (PR-49),
  MR 1.2.9(iv), 1.4.5, 1.5.8, 1.5.11, 1.5.12, 2.2.17, 2.3.5 (checked), W23-F
  Thm 2.1, Cor 2.6(3)
  (conditional, Thm 3.1(ii) only), W23-F Prop 4.1, Rem 4.2, Ex 2.5, W23-C Thm 3;
  research/lane_W24_A_check.py, 77 exact checks including negative controls.
FIRST GAP: none in the stated scopes. Towards Cell F: L4c Lemma 3.2 for M finite
  over R but not over T (finite field of definition of R_L-submodules of M_L).
SURVIVING CONDITIONAL SUFFIX: W23-F Thm 2.1 => Thm 3.1(ii) (finite kernel, finite
  length, G3 in the Frobenius case).
NON-CLAIMS: no counterexample, no universal C/G3/G2/G1; nothing for modules not
  finite over K*H; Prop 5.1 only for the commuting diagonal shape; no simple class
  member with non-virtually-abelian kernel exhibited; Cor 5.2(b) only for the
  presentation T_2[g^±; alpha_2]; 1-criticality of N_g not decided; literature
  (Artin's algebraic independence, Cohn, Chatzidakis-Hrushovski, Hrushovski,
  Vamos) not checked at a location; no originality claimed.
LEDGER: related PR-49, PR-7, PR-8, FA-12, FA-13, FA-19, FA-20, BD-20, BD-21,
  CF-55, SJ-24; proposed PR-63, FA-21 and notes below.
NEXT DISTINCT ACTION: the finite-generation gap: find a class member (for example
  R_P or R') and a cyclic 1-critical module finitely generated over R but not over
  T whose R_L-submodules nevertheless have a finite field of definition, or prove
  that L4c Lemma 3.2 fails there; separately, settle the tensor class with
  tr.deg K = infinity by a presentation other than T_2[g^±; alpha_2].
```

## 9. Proposed ledger rows

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| PR-63 (proposed) | Orbit separation is automatic outside Frobenius type; class theorem for simple field crossed products `K*G`, `G` polycyclic-by-finite, `tau(G)` infinite cyclic | PROVED-POSITIVE | `G` on every module finite over `K*H` (Thm 3.1): unconditional without a Frobenius element, conditional on W23-F Thm 2.1 with one (then `H` finite, finite length); fixed-field form over `K_0 = K^(tau(H'))` with finite `tr.deg_(K_0) K` (Thm 3.2); `K ⊗_k k(Z)` Noetherian iff `Z` finite or `tr.deg_k K` finite (Thm 4.1); tensor-class diagonal module for `tr.deg K < infinity` (Cor 5.2); SA | W24-A |
| FA-21 (proposed) | Difference identities on orbits as a source of covering failures (a nonzero `D` vanishing on all `(c, sigma c, ..., sigma^n c)` defeats L4c hypothesis 3) | PROVED-OBSTRUCTION | Every orbit identity of every field is of Frobenius type, `Fr^a sigma^k = Fr^b` (Thm 2.2); in simple field crossed products with infinite cyclic image this is a Frobenius element, whose kernel W23-F Thm 2.1 makes finite (conditional); the Example 2.5 family is non-simple for every `sigma` (Prop 5.1); reopen only with a simple skew Laurent ring whose usable central subfields all carry `alpha` of finite order or of Frobenius type, together with a module finite over `T` | W24-A |

Notes for existing rows: PR-49, hypothesis 3 is equivalent to the absence of orbit
identities, hence to "not of Frobenius type" (Cor. 2.3), and holds at `R_P` and FA-20
because `F_p(mu_1, mu_2)` is imperfect; hypothesis 2 holds for every `K*H` with `H`
polycyclic-by-finite and, in the tensor class, exactly when `tr.deg_(F_p) K` is finite
(Cor. 5.2). FA-13 (class K8), every simple member with infinite cyclic image satisfies
`G` on modules finite over `K*H` (Thm 3.1). FA-20, an instance of Thm 3.1(i).
