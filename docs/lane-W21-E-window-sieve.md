# Lane W21-E: a first-moment sieve over finite windows, and its exact place count at the anchor w - 1 of R_P

Lane W21-E (wave 21, Cell F), mode DISCOVER, 11 November 2026. Written proofs. Independent
proof-audit at 036578d (task W21-E-R): Section 2 REPAIR (every proof valid; the
comparison with [W12-B] Proposition 3.1 was wrong and is corrected; wording), Sections
3-4 PASS with an independent count of generators in 148 windows; all repairs applied.
Not formalized, no novelty or priority claim. Mechanism:
counting generators inside a finite-dimensional window, with every maximal submodule
weighted by its codimension in the window. Exact checker:
`python3 -I research/lane_W21_E_check.py`.

Cited repository results: [P] = [PLAN](../PLAN.md) Sections 1 and 4 (goals G1 to G3,
claim C); [core] = [core theorem](core-theorem.md) Lemma 3.4 (escape);
[L4] = [lane L4](lane-L4-rp-candidate.md) Section 2 (the ring `R_P`);
[L4b] = [lane L4b](lane-L4b-rp-critical-anchor.md) (Lemmas 2.1, 2.2, 3.2, Section 4,
Theorem 1); [W19-M] = [lane W19-M](lane-W19-M-noncentral-merge.md) Section 3.1 and
Proposition 3.2; [W19-E] = [lane W19-E](lane-W19-E-endomorphisms.md) Corollary 2;
[W12-B] = [lane W12-B](lane-W12-B-generic-Mt.md) Proposition 3.1 and Example 3.2;
[W21-D] = [lane W21-D](lane-W21-D-independence.md) Theorem 3.2; ledger rows by id from
the [idea ledger](idea-ledger.md).

## 0. Results

Claim C is not proved in any case in which it was open, and no counterexample is
given. Terms are defined in Section 1. The note proves:

(A) **First-moment criterion (Theorem 2.1).** For a finite subgroup `W` of `N`, the
number of nonzero `w` in `W` with `wA != N` is at most `sum_j (|W ∩ X_j| - 1)`, the sum
over the maximal submodules `N_j` of `N`, with `X_j = {y : yA ⊆ N_j}`. If the sum is
smaller than `|W| - 1`, then `W` contains `h` with `hA = N`. The sum is the number of
pairs (nonzero element `w` of `W`, maximal submodule containing `wA`). It counts maximal
submodules, whereas [W12-B] Proposition 3.1 (ledger CF-43, SJ-15) counts the distinct
proper subspaces they cut out of the window; neither bound contains the other (Remark
2.2(d)). It is sharp on the example that makes that bound sharp.

(B) **What the criterion does not give (Proposition 2.4, Lemma 2.5, Section 5).** Let
the centre contain a finite field `F`. An `F`-window satisfying the criterion exists if and only if C holds at `(N, A)`: a
one-dimensional window spanned by a generator satisfies it. For `R` simple and right
Noetherian, `N` Goldie-torsion and `A != 0`, escape makes the rank of a growing window
unbounded at each single maximal submodule, but gives no bound for the sum over all
of them.

(C) **Sufficient growth condition (Corollary 2.6, Proposition 2.7).** If the maximal
submodules meeting `W` are sorted into classes, with at most `c q^{eta m}` in class `m`
and rank at least `rho m` in `W`, then `rho > eta` and `c < q^{rho - eta} - 1` give the
criterion. An affine variant restricts the sum to the maximal submodules of one
quotient of `N`, at the price of a common annihilator for the window.

(D) **Exact test at the anchor `w - 1` of `R_P`, for the windows `W_{n,B}` (Theorem 4.1).** For a nonzero tail `t` in
`C_0 = F_p[u_1^{±1}, u_2^{±1}]` and the windows `W_{n,B}` spanned by the `z^i u^b`
(`i < n`, `b` in a finite set `B` of `Delta` exponents), every maximal submodule
meeting the window, its rank and the whole sum are computed, and the elements `h` of
the window with `htR = N` are determined. The maximal submodules `pi T` (`pi`
irreducible of degree `m < n` in `F_p[z]`) number at most `p^m/m` and have rank
exactly `Delta m`; the others meet the window only in elements with a single power of
`z`. For `Delta = 1`, `n = 2` and a tail lying in exactly one maximal `alpha`-stable
ideal of `C_0` (Section 3), the window is covered exactly once by `p + 1` maximal
submodules of rank one. For `Delta >= 2` the criterion holds for all large `n`, and the
proportion of generators tends to `(1 - p^{1-Delta})/(1 - p^{-Delta})`. So at the anchor
`w - 1` of `R_P` (centre `F_p`), for these windows, the condition of (C) is met with rank rate `Delta >= 2` above
the entropy bound `1`, it fails when the two are equal, and the generators found
involve no scalar from the field `K`.

## 1. Conventions and notation

Rings are nonzero, associative and unital; modules are right modules; products keep
their displayed order. In Sections 2 and 5, `R` is a ring, `N` a nonzero finitely
generated right `R`-module and `A` a right ideal of `R`; further hypotheses are stated
where they are used. `F` denotes a finite subfield of the centre of `R`, with `q`
elements.

**Terms from the repository ([P], [W21-D] Section 1).** An element is *regular* if it
is regular on both sides. A module is *Goldie-torsion* if each of its elements is
annihilated by a regular element. A module is *1-critical* if it has Krull dimension
one and every proper quotient has finite length. *Claim C*: for `R` simple and right
Noetherian, every cyclic critical Goldie-torsion module `N` and every `t != 0` in `R`
there is `h` in `N` with `htR = N`; the element `t` is the *tail*. C is equivalent to
the goal G3 of [P], which implies G2 and G1. *Cell F* is the case of C with `N`
1-critical in which the centre of `R` and the endomorphism rings of the subquotients
of `N` may be finite. An *anchor* is a regular element `d`; the module studied at the
anchor is `R/dR`.

| Symbol | Meaning |
| --- | --- |
| place of `N` | a maximal submodule `N_j` of `N`; `S_j = N/N_j` |
| `S[A]` | `{s in S : sA = 0}`, for a module `S` |
| `X_j` | `{y in N : yA ⊆ N_j}`, the preimage of `S_j[A]` in `N`; a subgroup containing `N_j` |
| `nu(w)` | the number of places `j` with `w` in `X_j`, an element of `{0, 1, 2, ..., infinity}` |
| window | a finite subgroup `W` of `N`; an `F`-window is a finite-dimensional `F`-subspace |
| `r_j(W)` | the rank of an `F`-window at `j`: the `F`-dimension of the image of `W` in `N/X_j` |
| a place meets `W` | `W ∩ X_j != 0` |
| `E_S`, `H_S` | `End_R(S)` and `Hom_R(N,S)` for a simple module `S`; `H_S` is a left `E_S`-space |
| scalar place | a place `j` with `H_{S_j}` of dimension one over `E_{S_j}` |
| C at `(N, A)` | "some `h` in `N` has `hA = N`" |

`hA = {ha : a in A}` is a submodule of `N`, because `A` is a right ideal. Each `X_j` is
an `F`-subspace: for `lambda` in `F` and `y` in `X_j`, `(y lambda)a = (ya)lambda` lies
in `N_j`.

## 2. The first-moment criterion

**Lemma 2.0 (local-global form).** For `h` in `N`: `hA = N` if and only if `h` lies in
no `X_j`. If `R` is simple and `A != 0`, every `X_j` is a proper subgroup of `N`.

*Proof.* A proper submodule of the finitely generated module `N` lies in a maximal
submodule, and `hA ⊆ N_j` exactly when `h` is in `X_j`. If `X_j = N`, then `S_j A = 0`,
so `A` lies in the annihilator of `S_j`, a proper two-sided ideal; for simple `R` this
forces `A = 0`. `[]`

**Theorem 2.1 (first-moment criterion).** Let `W` be a window.

1. `sum_{0 != w in W} nu(w) = sum_j (|W ∩ X_j| - 1)`, the sum over all places.
2. The number of nonzero `w` in `W` with `wA != N` is at most `sum_j (|W ∩ X_j| - 1)`,
   with equality if and only if `nu <= 1` on `W \ {0}`, that is, if and only if the
   subgroups `W ∩ X_j` of distinct places meet in `0`.
3. If `sum_j (|W ∩ X_j| - 1) < |W| - 1`, then some `w` in `W` has `wA = N`.
4. If `W` is an `F`-window of dimension `d`, then `|W ∩ X_j| = q^{d - r_j(W)}`, and
   the hypothesis of (3) reads `sum_j (q^{d - r_j(W)} - 1) < q^d - 1`, the sum over the
   places meeting `W`.

The hypothesis of (3) is called *the criterion* for `W`, and its left side the *first
moment* of `W`.

*Proof.* (1) Both sides count the pairs `(w, j)` with `0 != w` in `W ∩ X_j`.
(2) By Lemma 2.0 the elements in question are those with `nu(w) >= 1`, and their
number is at most `sum nu(w)`, with equality exactly when `nu` takes only the values
`0` and `1`. (3) follows from (2). (4) `W ∩ X_j` is the kernel of the `F`-linear map
from `W` to `N/X_j`. `[]`

**Remark 2.2 (endomorphism fields, and the bound of [W12-B]).**
(a) The term of a place in the first moment is determined by `|W ∩ X_j|`, which for an
`F`-window is a power of `q = |F|`, whatever the endomorphism rings are: `X_j` is a
subspace over the centre of `R`, and `N` carries no action of `E_{S_j}`. A larger
endomorphism ring changes the number of places, not their terms. For nonzero
`phi, phi'` in `H_S`, `ker phi = ker phi'` if and only if `phi' = gamma phi` with
`gamma` in `E_S` invertible. So the places with quotient isomorphic to `S` are the
`E_S`-lines of `H_S`, and those containing `wA` are the lines of `Hom_R(N/wA, S)`. If
`E_S` is finite, hence a field with `q_S` elements, and this space has dimension
`delta_S(w)`, their number is `(q_S^{delta_S(w)} - 1)/(q_S - 1)`, and `nu(w)` is the
sum of these numbers over the isomorphism classes of simple modules.
(b) Let `w != 0`. Then `nu(w)` is finite if `N/wA` has finite length and `E_S` is
finite for every `S` with `delta_S(w) >= 2`. If some such `E_S` is infinite, `nu(w)`
is infinite and Theorem 2.1(3) is void on every window containing `w`.
(c) `H_S` can have infinite dimension over `E_S` although `N` is Noetherian (Lemma
3.2(e)); then the places with quotient isomorphic to `S` are infinite in number.
(d) If at most `q` places meet an `F`-window `W` and none of the `X_j` contains `W`,
every rank is at least one and the first moment is at most
`q(q^{d-1} - 1) < q^d - 1`. This is the special case of [W12-B] Proposition 3.1 (where `A = R` and `W`
generates `N`, so that no place contains `W`) in which the bound `q` is on the number
of places. That proposition bounds the number of distinct proper subspaces `W ∩ X_j`,
and several places can cut out the same subspace: in `R_P` at `w - 1` with `p = 2`,
`t = 1` and `W = F_2 + F_2 u_1^3`, three places meet `W`, all in the line
`F_2(1 + u_1^3)`, so the first moment is `3 = |W| - 1` and the criterion fails although
one proper subspace covers the bad set and `1` generates. Summing in Theorem 2.1 over
the distinct nonzero subgroups `W ∩ X_j` instead of the places (same proof) gives a
bound that contains both. Where the ranks exceed one, Theorem 2.1 can succeed with
more than `q` places (Theorem 4.1(g)).

**Example 2.3 (sharpness).** In [W12-B] Example 3.2 (ledger CF-43), `N = S^2` with
`E_S = F_q`; take `A = R` and `W = F(s,0) + F(0,s)` for a nonzero `s` in `S`. The
places are the kernels of the `q + 1` points `(lambda : mu)` of the projective line
over `F_q`; each meets `W` in a line, so each has rank one, and distinct lines meet in
`0`. The first moment is `(q+1)(q-1) = |W| - 1`, the criterion fails by equality, and
by Theorem 2.1(2) no element of `W` generates. Theorem 4.1(f) contains the same
configuration inside a 1-critical module.

**Proposition 2.4 (the existence form is C).** Let the centre of `R` contain the finite
field `F`. The following are equivalent:
(a) C at `(N, A)`; (b) some `F`-window satisfies the criterion.

*Proof.* (b) implies (a) by Theorem 2.1(3). If `hA = N`, put `W = hF`; `h != 0`
because `N != 0`. For nonzero `lambda` in `F`, `(h lambda)A = h(lambda A) = hA = N`,
because `lambda` is a central unit. So `nu = 0` on `W \ {0}` and the first moment is
`0 < q - 1`. `[]`

Hence the criterion carries information only together with a construction of the
window. The data it needs are the number of places meeting `W` and their ranks.

**Lemma 2.5 (one place at a time).** Let `R` be simple and right Noetherian, `N`
Goldie-torsion and `A != 0`. For every place `j`, `S_j/S_j[A]` is infinite-dimensional
over `E_{S_j}`. Consequently `X_j` has infinite index in `N`; ranks are monotone,
`r_j(W) <= r_j(W')` for `F`-windows `W ⊆ W'`; and for every finite set of places and
every `rho` there is an `F`-window of rank at least `rho` at each of them.

*Proof.* The strategy is to map `S_j/S_j[A]` onto `S_j a` for one `a` in `A` and to
apply the escape lemma to `S_j a`. Fix `0 != a` in `A` and `0 != g` in `S_j`. Right
multiplication by `a` is an `E_{S_j}`-linear map of `S_j` that kills `S_j[A]`, so
`S_j a` is a quotient of `S_j/S_j[A]`. `S_j` is Goldie-torsion, as a quotient of `N`.
By [core] Lemma 3.4, applied to `S_j` with the division ring `E_{S_j}`, `gRa` lies in
no finite-dimensional `E_{S_j}`-subspace, and `gRa ⊆ S_j a`. So `S_j/S_j[A]`, which is
`N/X_j`, is infinite-dimensional over `E_{S_j}` and in particular infinite. The image
of `W` in `N/X_j` grows with `W`; a finite sum of `F`-windows, one of rank at least
`rho` for each place of the finite set, has rank at least `rho` at all of them. `[]`

**Corollary 2.6 (class form).** Let `W` be a nonzero `F`-window. Suppose the places
meeting `W` are distributed into finitely many classes `J_1, J_2, ...` with
`|J_m| <= a_m` and `r_j(W) >= rho_m` for `j` in `J_m`. If
`sum_m a_m q^{-rho_m} < 1`, then `W` contains `h` with `hA = N`. In particular this
holds if `a_m <= c q^{eta m}` and `rho_m >= rho m` for real numbers `eta < rho` and
`c < q^{rho - eta} - 1`.

*Proof.* If no place meets `W`, every nonzero element works. Otherwise, with
`d = dim W`, `sum_j (q^{d - r_j(W)} - 1) <= q^d sum_m a_m q^{-rho_m} - 1 < q^d - 1`,
because at least one term `-1` occurs. Apply Theorem 2.1(3),(4). For the last
assertion, `sum_m c q^{(eta - rho)m} = c/(q^{rho - eta} - 1) < 1`. `[]`

With the bound `i_p(m) <= p^m/m` of Section 3 (`c = 1`, `eta = 1`) the last clause
needs `1 < p^{Delta - 1} - 1`, which fails for `p = 2`, `Delta = 2`; there the first
clause applies directly, or one takes `c = 1/2`.

We call `eta` an *entropy bound* for the places and `rho` a *rank rate* of `W`. The
bound `1` for `sum_m a_m q^{-rho_m}` cannot be replaced by a bound of the order of the
logarithm of the number of classes; see Section 5.

**Proposition 2.7 (affine windows with a common annihilator).** Let `A'` be a right
ideal contained in `A`, `V` a finite subgroup of `N[A'] = {y in N : yA' = 0}`, and
`w_0` in `N`. Let `Pl` be the set of places `j` with `w_0 A' ⊆ N_j`.

1. `(w_0 + v)A ⊇ w_0 A'` for every `v` in `V`. So a place `j` with `w_0 + v` in `X_j`
   for some `v` in `V` belongs to `Pl`.
2. For each `j` the set `{v in V : w_0 + v in X_j}` is empty or a coset of `V ∩ X_j`.
3. If `sum |V ∩ X_j| < |V|`, the sum over the `j` in `Pl` for which that set is not
   empty, then some `v` in `V` has `(w_0 + v)A = N`.

If `N` is 1-critical and `w_0 A' != 0`, then `N/w_0 A'` has finite length, and `Pl` is
the set of maximal submodules of this module; it is finite if the endomorphism rings
of the simple quotients of `N/w_0 A'` are finite.

*Proof.* (1) `(w_0 + v)a = w_0 a` for `a` in `A'`. (2) `X_j` is a subgroup. (3) By (1)
and (2) fewer than `|V|` elements `v` have `w_0 + v` in some `X_j`; apply Lemma 2.0. `[]`

In (3) the places are those of one quotient of `N`, but `V` must be annihilated by
`A'`. For `V = v_1 F + ... + v_r F` the largest choice is
`A' = A ∩ ann(v_1) ∩ ... ∩ ann(v_r)`, which shrinks when `V` grows, so `Pl` grows with
`V`. This is the universal inclusion `(f+g)R ⊇ f ann(g)` with a union bound; the
shrinking annihilator is the obstruction recorded for that inclusion in the ledger
(EQ-5, EQ-10, CF-22).

## 3. The places of `R_P/(w-1)R_P`

**Setting ([L4] Section 2, [L4b] Section 1, [W19-M] Section 3.1).** Fix a prime `p` and
the matrix `P = [[2,1],[1,1]]`, acting on column vectors of `Z^2`; `e_1 = (1,0)`,
`e_2 = (0,1)`. For `x` in `Z^2` write `u^x = u_1^{x_1} u_2^{x_2}` and
`mu^x = mu_1^{x_1} mu_2^{x_2}`. Put `K = F_p(mu_1, mu_2)`, `C = K[u_1^{±1}, u_2^{±1}]`,
`theta(u_i) = mu_i u_i` (identity on `K`), `T = C[z^{±1}; theta]` with
`z c = theta(c) z`, `alpha(mu^x) = mu^{Px}`, `alpha(u^x) = u^{Px}`, `alpha(z) = z`, and
`R = R_P = T[w^{±1}; alpha]` with `w x = alpha(x) w`. The automorphisms `alpha` and
`theta` commute on `C`. `R` is a simple Noetherian domain with centre `F_p`; in this
section and the next, `F = F_p` and `q = p`. Let `N = R/(w-1)R`. Then `N = T` as a
right `T`-module, with `x·w = alpha^{-1}(x)`; its submodules are the right ideals `J`
of `T` with `alpha(J) = J`; `N` is Goldie-torsion and 1-critical.

**Notation.** Every `x` in `T` is uniquely `sum_l z^l x_l` with `x_l` in `C`, almost
all zero; the `l` with `x_l != 0` form the *support* of `x`. One has
`c z^l = z^l theta^{-l}(c)`. Hence, for an ideal `I` of `C` and `k` in `Z`,

    z^k I T = theta^k(I) T = {x in T : x_l in theta^{k-l}(I) for all l}.        (3.1)

`C_0 = F_p[u_1^{±1}, u_2^{±1}]`; then `C = K ⊗ C_0` over `F_p`, `alpha(C_0) = C_0`, and
`theta` does not preserve `C_0`. `Q = Frac(C)[z^{±1}; theta]`. In this section `m`,
`m'` denote maximal ideals of `C` and `m_0` maximal ideals of `C_0`. A *maximal
`alpha`-stable ideal* of `C_0` is an ideal maximal among the proper ideals `o` with
`alpha(o) = o`. For `c` in `C_0`, `nu_0(c)` is the number of maximal `alpha`-stable
ideals of `C_0` containing `c`. `i_p(k)` is the number of monic irreducible
polynomials of degree `k` in `F_p[z]` other than `z`; `i_p(k) <= p^k/k`.

**Facts used (from the cited notes).**

* (R1) `T/mT` is a simple `T`-module for every `m`. For an ideal `I` of `C` of finite
  codimension over `K`, `T/IT` has finite `T`-length with composition factors of the
  form `T/mT`, `m ⊇ I` ([L4b] Lemma 3.2 and its proof).
* (R2) A nonzero `alpha`-stable ideal of `C` has finite codimension over `K`. Every
  maximal ideal of `C` has an infinite `theta`-orbit. `Frac(C)^alpha = F_p`
  ([L4b] Lemmas 2.1, 2.2 and Section 4).
* (R3) For a nonzero `alpha`-stable right ideal `J` of `T`, `JQ = pi Q` with a unique
  monic `pi` in `F_p[z]`, `pi(0) != 0`, and every `x` in `T` is uniquely `pi q + r`
  with `q` in `T` and `r` in `sum_{i < deg pi} z^i C` ([L4b] (B.1), (B.2) and the
  division after (B.2)).
* (R4) Let `J` be a maximal `alpha`-stable right ideal and `JQ = pi Q`. If `pi != 1`,
  then `J = pi T` and `pi` is irreducible; conversely `pi T` is a maximal submodule for
  every monic irreducible `pi != z` in `F_p[z]`. If `pi = 1`, then `J ∩ C != 0`
  ([W19-M] Proposition 3.2(ii),(iii) and the first line of the proof of (i)).
* (R5) `End_R(N) = F_p[z^{±1}]`, acting by left multiplication ([W19-M] (F4)).

We call the places `pi T` *polynomial places* and the others *point places*. By the
unique remainder in (R3), `pi T ∩ C = 0`, so by (R4) a place is a point place if and
only if it meets `C` nontrivially.

**Lemma 3.1 (polynomial places).** Let `pi` be monic irreducible in `F_p[z]`,
`pi != z`, and `0 != t` in `C`. Then `{h in T : ht in pi T} = pi T`.

*Proof.* Apply (R3) to `J = pi T` and write `h = pi q + r`. Then `ht = pi(qt) + rt`,
and `rt = sum z^i r_i t` is again a remainder. By uniqueness `ht` lies in `pi T` if and
only if `rt = 0`, that is `r = 0`, as `C` is a domain. `[]`

**Lemma 3.2 (point places).** For a finite `alpha`-orbit `O` of maximal ideals of `C`
let `I_O` be their intersection and `S_O = T/I_O T`.

(a) `S_O = sum_k z^k (C/theta^{-k}(I_O))`, a direct sum, and `S_O` is a simple
`R`-module. For `s = sum_k z^k s_k` in `S_O`, the `k` with `s_k != 0` form the
*support* of `s`.

(b) Let `J` be a point place. There are a finite `alpha`-orbit `O` and a nonzero
`s = sum_k z^k s_k` in `S_O`, each `s_k` fixed by the automorphism of
`C/theta^{-k}(I_O)` induced by `alpha`, with `J = {x in T : s·x = 0}`. For
`x = sum_l z^l x_l` one has `s·x = sum_{k,l} z^{k+l} theta^{-l}(s_k) x_l`, the term
`theta^{-l}(s_k) x_l` being taken in `C/theta^{-(k+l)}(I_O)`.

(c) A nonzero `alpha`-fixed element of `C/theta^{-k}(I_O)` is a unit.

(d) (Top and bottom.) In (b), let `k_0 <= k_1` be the ends of the support of `s` and
let `x != 0` in `J` have support with ends `l_0 <= l_1`. Then `x_{l_1}` lies in
`theta^{-(k_1+l_1)}(I_O)` and `x_{l_0}` lies in `theta^{-(k_0+l_0)}(I_O)`. If `s` has
the single term `z^k s_k`, then `J = z^{-k} I_O T`.

(e) For every finite `alpha`-orbit `O` and every `k` in `Z`, `z^k I_O T` is a point
place with quotient isomorphic to `S_O`. For fixed `O` these places are pairwise
distinct, and `Hom_R(N, S_O)` is infinite-dimensional over `End_R(S_O)`.

*Proof.* The strategy for (a) is to split `S_O` over `T` into pairwise non-isomorphic
simple modules that `w` permutes transitively. For (b) it is to show that `N/J` is a
semisimple `T`-module, to read off that `J ∩ C` is the ideal of a finite
`alpha`-stable set of maximal ideals, and to split `T/(J ∩ C)T` into the simple
`R`-modules `S_O`. For (e) it is to move `z^k I_O T` to `I_O T` by left multiplication
and to separate the resulting homomorphisms by their `z`-degrees.

(a) `I_O T = sum_k z^k theta^{-k}(I_O)` by (3.1), which gives the decomposition; its
summands are called the *degree summands*. The map `omega(v) = v·w` is an additive
bijection of any `R`-module with `omega(vx) = omega(v) alpha^{-1}(x)` for `x` in `T`
(from `xw = w alpha^{-1}(x)`); so it maps `T`-submodules to `T`-submodules and simple
ones to simple ones. As a `T`-module, `S_O` is the direct sum of the modules `T/mT`,
`m` in `O` (Chinese remainder theorem for `C/I_O`, tensored with the free left
`C`-module `T`); these are called the *components*. They are simple (R1). They are
pairwise non-isomorphic: the maximal ideals of `C` that annihilate a nonzero element
of `T/mT = sum_k z^k (C/theta^{-k}(m))` are the `theta^{-k}(m)`, so an isomorphism of
`T/mT` with `T/m'T` gives `m' = theta^b(m)`; also `m' = alpha^a(m)`; if `m' != m`,
then `b != 0` and, with `r = |O|`, `theta^{br}(m) = alpha^{ar}(m) = m` (as `alpha` and
`theta` commute), against (R2). Hence the `T`-submodules of `S_O` are the sums of
components, and `omega` permutes the components transitively (it maps the component of
`m` onto that of `alpha^{-1}(m)`). So the only `omega`-stable sums of components are
`0` and `S_O`.

(b) Put `J_C = J ∩ C`, a nonzero `alpha`-stable ideal (R4), of finite codimension
(R2). `N/J` is a quotient of `T/J_C T`, which has finite `T`-length with factors
`T/mT` (R1). The `T`-socle of `N/J` is nonzero and stable under `omega` and
`omega^{-1}`, hence an `R`-submodule, hence all of `N/J`. So `N/J` is a direct sum of
copies of modules `T/mT`. The annihilator in `C` of a nonzero element of `T/mT` is a
finite intersection of maximal ideals, so `J_C`, the annihilator of the class of `1`,
is the intersection of a finite set `Z` of maximal ideals, and `Z` is `alpha`-stable.
By the Chinese remainder theorem `T/J_C T` is the direct sum of the `S_O` over the
`alpha`-orbits `O` in `Z`, as `R`-modules. `N/J` is a simple quotient of this sum of
simple modules, hence isomorphic to one `S_O`. The resulting surjection `N -> S_O`
with kernel `J` is `x -> s·x` for the image `s` of the class of `1`, and `s·w = s`
because `N` is `R/(w-1)R`. Since `omega` preserves the degree summands and acts on the
`k`-th one by the map induced by `alpha^{-1}`, each `s_k` is `alpha`-fixed. The
formula follows from `(z^k s_k)(z^l x_l) = z^{k+l} theta^{-l}(s_k) x_l`.

(c) `C/theta^{-k}(I_O)` is the product of the fields `C/theta^{-k}(m)`, `m` in `O`,
and the induced `alpha` permutes the factors transitively. A fixed element with one
zero component is zero.

(d) The part of `s·x` in degree `k_1 + l_1` is `theta^{-l_1}(s_{k_1}) x_{l_1}`, and
the first factor is a unit by (c). The bottom degree is treated in the same way. If
`s = z^k s_k`, then `s·x = 0` says `x_l` in `theta^{-(k+l)}(I_O)` for all `l`, which
is `z^{-k} I_O T` by (3.1).

(e) Left multiplication by `z^{-k}` is an `R`-isomorphism of `T/z^k I_O T` onto `S_O`,
because `alpha(z) = z`; so `z^k I_O T` is a place by (a), and a point place since
`z^k I_O T ∩ C = theta^k(I_O)` is not zero. If `theta^k(I_O) = theta^{k'}(I_O)`, then
`theta^{k-k'}` permutes the finite set `O`, so `k = k'` by (R2). The place
`z^k I_O T` is the kernel of `phi_k : x -> z^{-k} x + I_O T`. For `k != l` the ideals
`theta^{-k}(I_O)` and `theta^{-l}(I_O)` are comaximal: a common maximal ideal would
give `theta^{l-k}(m)` in `O` for some `m` in `O`, which is excluded as in (a). So the
`k`-th degree summand is the set of elements of `S_O` annihilated by
`theta^{-k}(I_O)`. An endomorphism of `S_O` commutes with `C` and therefore preserves
the degree summands. The elements `phi_k(1)` are nonzero and lie in pairwise distinct
degree summands, so the `phi_k` are linearly independent over `End_R(S_O)`. (This is
the statement in [W19-M] Proposition 3.2(i) that `S_O` is wide, that is, that
`Hom_R(N, S_O)` is infinite-dimensional over `End(S_O)`.) `[]`

**Lemma 3.3 (orbits meeting `C_0`).**
(a) A nonzero `alpha`-stable ideal `a` of `C_0` has finite index in `C_0` and contains
`u_1^M - 1` and `u_2^M - 1` for some `M >= 1`.
(b) Let `I` be a proper `alpha`-stable ideal of `C` with `I ∩ C_0 != 0`. Then
`theta^d(I) ∩ C_0 = 0` for every `d != 0`.
(c) Let `O` be a finite `alpha`-orbit of maximal ideals of `C` with `I_O ∩ C_0 != 0`.
Then `o = I_O ∩ C_0` is a maximal `alpha`-stable ideal of `C_0` and `I_O = oC`.
Conversely, for every maximal `alpha`-stable ideal `o` of `C_0`, `oC` is `I_O` for a
finite `alpha`-orbit `O`, and `oC ∩ C_0 = o`.

An orbit as in (c) is called a *torsion orbit*: by (a) the coordinates `u_1, u_2` of
its points are roots of unity.

*Proof.* The strategy is to transport the finiteness (R2) from `C` to `C_0`, to
compare an element `u_1^L - 1` with its `theta`-translate, and to identify the
maximal ideals of `C` over a maximal ideal of `C_0`.

(a) `aC` is a nonzero `alpha`-stable ideal of `C` and `C/aC = K ⊗ (C_0/a)`, so
`dim_{F_p} C_0/a = dim_K C/aC` is finite (R2). The images of `u_1, u_2` are units of
the finite ring `C_0/a`, hence of finite multiplicative order.

(b) `theta^d(I)` is `alpha`-stable. If both contractions are nonzero, (a) gives
`L >= 1` with `u_1^L - 1` in `I` and in `theta^d(I)`. Then `theta^d(I)` contains
`theta^d(u_1^L - 1) - (u_1^L - 1) = (mu_1^{dL} - 1) u_1^L`, a unit for `d != 0`.

(c) For an ideal `a` of `C_0`, `aC ∩ C_0 = a`, because `C` is free over `C_0` with `1`
in a basis. By (a), `I_O ∩ C_0` has finite index. For `m` in `O`, `m ∩ C_0` is a prime
ideal of finite index, hence a maximal ideal `m_0`. The ring
`C/m_0 C = K ⊗ (C_0/m_0)` is a field, because the finite field `C_0/m_0` is generated
by one element whose minimal polynomial over `F_p` stays irreducible over `K` (`F_p`
is algebraically closed in the purely transcendental extension `K`). So `m = m_0 C`.
Intersections commute with `K ⊗ -`, so `I_O` is the extension of the intersection of
the `m_0`; contracting, that intersection is `o`, and `I_O = oC`. The `m_0` are
permuted transitively by `alpha`. An `alpha`-stable proper ideal containing `o` is
contained in one `m_0`, hence in all, hence equals `o`. Conversely, a maximal
`alpha`-stable ideal `o` is nonzero (the ideal `(u_1 - 1, u_2 - 1)` is proper, nonzero
and `alpha`-stable), so it has finite index by (a); its radical is proper and
`alpha`-stable, so `o` is an intersection of maximal ideals `m_0`, forming one
`alpha`-orbit by maximality. The `m_0 C` are maximal ideals of `C`, they form a finite
`alpha`-orbit `O`, and `I_O = oC`. `[]`

## 4. Exact place count on coefficient windows

Fix `0 != t` in `C_0` and `A = tR`. Since `t` lies in `T`, the element `h·t` of `N` is
the product `ht` in `T`, and `X_j = {h in T : ht in N_j}`. Fix a finite nonempty set
`B` of exponents in `Z^2`, `Delta = |B|`, `U_B = sum_{b in B} F_p u^b` (a subspace of
`C_0`), `n >= 1`, and the `F_p`-window

    W = W_{n,B} = sum_{i=0}^{n-1} z^i U_B,        dim W = n Delta.

For `h = sum_i z^i h_i` in `W` write `h_i = sum_b h_{i,b} u^b` and
`h^{(b)} = sum_i h_{i,b} z^i`, a polynomial of degree less than `n` in `F_p[z]`. In
this section `m` denotes the degree of a polynomial.

**Theorem 4.1.**

(a) (Polynomial places.) Let `pi` be monic irreducible of degree `m` in `F_p[z]`,
`pi != z`. Its subgroup `X_pi` equals `pi T`, and `W ∩ X_pi = pi W_{n-m,B}` for `m < n`
and `0` for `m >= n`. So `pi T` has rank `Delta m` for `m < n`, and `h` in `W` lies in
`X_pi` if and only if `pi` divides every `h^{(b)}`.

(b) (Point places.) For a maximal `alpha`-stable ideal `o` of `C_0` and `0 <= i < n`,
`z^i o T` is a point place, and its subgroup `X` meets `W` in
`z^i {c in U_B : ct in o}`. These places are pairwise distinct. Every other point
place meets `W` in `0`.

(c) (First moment.)

    sum_j (|W ∩ X_j| - 1)
        = sum_{m=1}^{n-1} i_p(m) (p^{(n-m) Delta} - 1) + n sum_{0 != c in U_B} nu_0(ct).

(d) (Generators.) For `0 != h` in `W`: `htR = N` if and only if no monic irreducible
`pi != z` divides all `h^{(b)}`, and `h` is not of the form `z^i c` with `c` in `U_B`
and `nu_0(ct) >= 1`.

(e) (Count.) The number of `h` in `W` with `htR = N` is `M_Delta(n) - n b_t`, where
`M_Delta(n) = sum_{k=1}^{n} (p^{k Delta} - p^{(k-1) Delta + 1} + p - 1)` and `b_t` is
the number of nonzero `c` in `U_B` with `nu_0(ct) >= 1`.

(f) (`Delta = 1`.) If `nu_0(t) >= 1`, no `h` in `W` has `htR = N`. If moreover
`nu_0(t) = 1` and `n = 2`, exactly `p + 1` places meet `W`, each of rank one, and the
first moment equals `|W| - 1`. If `nu_0(t) = 0`, the generators in `W` are the
`lambda z^i u^b` with `lambda` in `F_p` nonzero, and the first moment exceeds
`|W| - 1` for all sufficiently large `n`.

(g) (`Delta >= 2`.) As `n` tends to infinity, the first moment divided by `|W|` tends
to `sigma = sum_{m >= 1} i_p(m) p^{-m Delta} <= log(1 + 1/p) < 1`, and the proportion
of `h` in `W` with `htR = N` tends to `(1 - p^{1-Delta})/(1 - p^{-Delta})`. So the
criterion holds on `W_{n,B}` for all sufficiently large `n`. If `nu_0(t) >= 1` and
`n >= 2`, at least `p + 1` places meet `W_{n,B}`, so Remark 2.2(d) does not apply.

*Proof.* The strategy is to treat the two kinds of places of (R4) separately: the
polynomial places by division with remainder, the point places by the top and bottom
coefficients of Lemma 3.2(d), which Lemma 3.3(b) forces into a single degree.

(a) `X_pi = pi T` is Lemma 3.1. Let `h = pi q` be in `W`, `q = sum_l z^l q_l`,
`pi = sum_{j=0}^m pi_j z^j` with `pi_0 != 0` and `pi_m = 1`. The `pi_j` are central,
so `h_s = sum_j pi_j q_{s-j}`. If `l_0 <= l_1` are the ends of the support of `q`, then
`h_{l_0} = pi_0 q_{l_0}` and `h_{l_1+m} = q_{l_1}` are nonzero, so `0 <= l_0` and
`l_1 + m <= n - 1`. By induction on `s`, `q_s = pi_0^{-1}(h_s - sum_{j>=1} pi_j q_{s-j})`
lies in `U_B`. So `q` is in `W_{n-m,B}`, and conversely `pi W_{n-m,B} ⊆ W`.
Multiplication by `pi` is injective, which gives the rank. The formula for `h_s` says
`h^{(b)} = pi q^{(b)}` in `F_p[z]` for each `b`. Conversely, if `h^{(b)} = pi g_b` for
all `b`, with `g_b = sum_i g_{b,i} z^i`, then `h = pi q` for
`q = sum_i z^i sum_b g_{b,i} u^b`.

(b) `oC = I_O` for a finite `alpha`-orbit `O` (Lemma 3.3(c)), so `z^i o T` is a point
place by Lemma 3.2(e). By (3.1), `ht` lies in `z^i o T` if and only if `h_l t` lies in
`theta^{i-l}(oC)` for all `l`. For `l != i` this ideal meets `C_0` in `0` (Lemma
3.3(b) with `I = oC`), so `h_l = 0`; for `l = i` it meets `C_0` in `o`. This gives the
intersection with `W`. If `z^i o T = z^{i'} o' T`, contraction to `C` gives
`theta^i(oC) = theta^{i'}(o'C)`, so `i = i'` by Lemma 3.3(b) and then `o = o'`.

Now let `J` be a point place and `0 != h` in `W` with `x = ht` in `J`. Take `O` and
`s` as in Lemma 3.2(b), with ends `k_0 <= k_1`. The coefficients `x_l = h_l t` lie in
`C_0`, and `x` has the support of `h`, with ends `l_0 <= l_1`. Put
`O' = theta^{-(k_1+l_1)}(O)`, a finite `alpha`-orbit, and `I = I_{O'}`. By Lemma
3.2(d), `I` contains `x_{l_1} != 0` and `theta^d(I)` contains `x_{l_0} != 0`, where
`d = (k_1 - k_0) + (l_1 - l_0) >= 0`. Both ideals are proper, `alpha`-stable and meet
`C_0`, so `d = 0` by Lemma 3.3(b): `s = z^k s_k` and `h = z^i h_i`. By Lemma 3.2(d),
`J = z^{-k} I_O T`, and `I_O = theta^{k+i}(I)`. With `o = I ∩ C_0`, a maximal
`alpha`-stable ideal with `I = oC` (Lemma 3.3(c) for `O'`), (3.1) gives
`J = z^{-k} theta^{k+i}(oC) T = z^i o T`.

(c) By (R4) every place is a polynomial place or a point place. By (a) the polynomial
places contribute `p^{(n-m) Delta} - 1` each for `m < n` and nothing for `m >= n`. By
(b) the point places contribute
`sum_{i<n} sum_o (|{c in U_B : ct in o}| - 1) = n sum_{0 != c} nu_0(ct)`. Here
`nu_0(ct)` is finite, because the ideal of `C_0` generated by the `alpha^j(ct)` has
finite index (Lemma 3.3(a)).

(d) By Lemma 2.0, `htR != N` if and only if `h` lies in some `X_j`; apply (a) and (b).

(e) `h -> (h^{(b)})_b` is a bijection from `W` to the `Delta`-tuples of polynomials of
degree less than `n`. Let `c(k)` be the number of nonzero tuples of degree less than
`k` with greatest common divisor `1`. Sorting the nonzero tuples of degree less than
`n` by their monic greatest common divisor of degree `j` gives
`p^{n Delta} - 1 = sum_{j=0}^{n-1} p^j c(n-j)`; subtracting `p` times the identity for
`n - 1` gives `c(n) = p^{n Delta} - p^{(n-1) Delta + 1} + p - 1`. The tuples whose
greatest common divisor is a power of `z` are the `z^i` times a coprime tuple of
degree less than `n - i`; their number is `M_Delta(n) = sum_{k=1}^n c(k)`. By (d),
exactly the `n b_t` elements `z^i c` with `nu_0(ct) >= 1` are to be removed.

(f) Here `U_B = F_p u^b`, `h = f(z) u^b`, and `nu_0(lambda u^b t) = nu_0(t)`. If `f` is
not a monomial, an irreducible `pi != z` divides `f`; if `f` is a monomial, `h` fails
exactly when `nu_0(t) >= 1`. For `n = 2` and `nu_0(t) = 1` the places meeting `W` are
the `(z - lambda)T` with `lambda != 0`, of rank `Delta = 1`, and `oT`, `z o T` for the
one `o` containing `t`, which meet `W` in `F_p u^b` and `F_p z u^b`; the first moment
is `(p+1)(p-1)`. For `nu_0(t) = 0` the first moment is
`sum_{m<n} i_p(m)(p^{n-m} - 1)`. For `m >= 4`,
`i_p(m) >= (p^m - 2 p^{m/2})/m >= p^m/(2m)`, and `p^{n-m} - 1 >= p^{n-m}/2` for `m < n`.
So the first moment is at least `(p^n/4) sum_{m=4}^{n-1} 1/m`, which exceeds `p^n` for
large `n`.

(g) The first moment divided by `p^{n Delta}` differs from
`sum_{m<n} i_p(m) p^{-m Delta}` by at most
`p^{-n Delta}(sum_{m<n} i_p(m) + n sum_c nu_0(ct))`, which tends to `0` because
`sum_{m<n} i_p(m) <= p^n` and `Delta >= 2`. The monic polynomials with nonzero constant
term factor uniquely into irreducibles other than `z`, so for `0 < y < 1/p`

    prod_{pi != z} (1 - y^{deg pi})^{-1} = 1 + sum_{k>=1} (p-1) p^{k-1} y^k = (1-y)/(1-py).

Taking logarithms and using `-log(1 - y^m) >= y^m`, with `y = p^{-Delta}`:
`sigma <= log((1 - p^{-Delta})/(1 - p^{1-Delta})) <= log(1 + 1/p)`, the last value
being attained at `Delta = 2`. The proportion of generators is
`(M_Delta(n) - n b_t) p^{-n Delta}` by (e), and
`M_Delta(n) = (1 - p^{1-Delta}) p^{Delta}(p^{n Delta} - 1)/(p^{Delta} - 1) + n(p-1)`;
the terms `n(p-1)` and `n b_t`, divided by `p^{n Delta}`, tend to `0`. For `n >= 2` the
`p - 1` places `(z - lambda)T`, `lambda != 0`, meet `W` by (a), and for a maximal
`alpha`-stable ideal `o` containing `t` the two places `oT` and `z o T` meet `W` in
`U_B` and `z U_B` by (b). `[]`

**Points of `C_0`.** Let `Omega` be the group of pairs `a = (a_1, a_2)` of nonzero
elements of an algebraic closure of `F_p`, and `a^x = a_1^{x_1} a_2^{x_2}` for `x` in
`Z^2`. Every element of `Omega` has finite order. The maximal ideals of `C_0` are the
ideals of the Frobenius orbits in `Omega`, and `(alpha f)(a) = f(a^{Pe_1}, a^{Pe_2})`
for `f` in `C_0`. By the proof of Lemma 3.3(c), a maximal `alpha`-stable ideal `o` is
the ideal of one orbit `Z_o` of the group generated by the Frobenius map and
`a -> (a^{Pe_1}, a^{Pe_2})`. Since `f(a^p) = f(a)^p`, an element `f` of `C_0` lies in
`o` if and only if `(alpha^j f)(a) = 0` for one `a` in `Z_o` and all `j` in `Z`.

**Lemma 4.2 (orbits for a binomial).** Let `t = u_1 - 1`, `beta != 0` in `Z^2`, `eps`
nonzero in `F_p`, `b` in `Z^2`, and `c = u^b(u^beta - eps)`. Put
`d(beta) = beta_1^2 - beta_1 beta_2 - beta_2^2` and `L = lcm(3, (p-1)|d(beta)|)`.

1. `d(beta) != 0`, and if `ct` lies in a maximal `alpha`-stable ideal `o`, every `a` in
   `Z_o` satisfies `a_1^L = a_2^L = 1`.
2. `nu_0(u^b t) = 1`.

*Proof.* The strategy is to follow the two characters `a^{P^j e_1}` and `a^{P^j beta}`
along the orbit, which satisfy the recurrence of `P`, and to distinguish whether one
of them is constant on two consecutive steps. `d(beta)` is the determinant of
`(beta, P beta)`, a quadratic form of discriminant `5`, so it has no nonzero integer
zero. Put `chi_j = a^{P^j e_1}` and `psi_j = a^{P^j beta}`. Then `ct` in `o` says: for
every `j`, `chi_j = 1` or `psi_j = eps`. From `P^2 = 3P - 1`,
`chi_{j+2} = chi_{j+1}^3/chi_j`, and the same for `psi`.

Case A: `chi_j = chi_{j+1} = 1` for some `j`. Then all `chi_j = 1`, so
`a^{e_1} = a^{Pe_1} = 1` and `a = (1,1)`, since `e_1, Pe_1` is a basis of `Z^2`.

Case B: not A, and `psi_j = psi_{j+1} = eps` for some `j`. Then every `psi_j` is a
power of `eps`, so `a^{(p-1)beta} = a^{(p-1)P beta} = 1`; the lattice spanned by
`beta, P beta` has index `|d(beta)|`, so `a^{(p-1)d(beta)x} = 1` for all `x`.

Case C: neither. Some `chi_j != 1`, since A fails. If `chi_j != 1`, then
`psi_j = eps`, so `psi_{j±1} != eps`, so `chi_{j±1} = 1`, so `chi_{j±2} != 1`; by
induction `chi_i = 1` for all `i` of one parity. The lattice spanned by
`P^i e_1, P^{i+2} e_1` has index `|det(e_1, P^2 e_1)| = 3`, so `a^{3x} = 1` for all `x`.

For (2), `u^b t` in `o` says `chi_j = 1` for all `j`, which is case A; so
`(u_1 - 1, u_2 - 1)` is the only maximal `alpha`-stable ideal containing `u^b t`. `[]`

**Remark 4.3 (two terms, direct certificate).** Let `h = h_0 + z h_1` with `h_0, h_1`
in `C_0`, and `y_j = alpha^j(ht) = f_j + z g_j`, where `f_j = alpha^j(h_0 t)` and
`g_j = alpha^j(h_1 t)`. The submodule `htR` is the right ideal of `T` generated by the
`y_j`. It contains

    y_j g_k - y_k g_j = D_jk,      y_k z^{-1} theta(f_j) - y_j z^{-1} theta(f_k) = theta(D_jk),

with `D_jk = f_j g_k - f_k g_j` in `C_0`. If some `D_jk != 0`, the ideal of `C_0`
generated by all `D_jk` is nonzero and `alpha`-stable, so it contains some
`u_1^M - 1` (Lemma 3.3(a)), and `htR` contains
`theta(u_1^M - 1) - (u_1^M - 1) = (mu_1^M - 1) u_1^M`, a unit. Some `D_jk` is nonzero
if and only if `h_0` and `h_1` are linearly independent over `F_p`, because
`Frac(C_0)^alpha = F_p` (R2). So a two-term element with `F_p`-independent
coefficients generates, without any use of the classification of places; by Theorem
4.1(d) these are all the generators with two terms in `W_{2,B}`.

**Controls (not part of any proof).** For `Delta = 2`, `B = {b_1, b_2}`,
`beta = b_1 - b_2` and `t = u_1 - 1`, Lemma 4.2 reduces `nu_0(ct)` to a finite
enumeration. The checker evaluates Theorem 4.1(c) and (e) with it, and compares them
with an enumeration of the window that uses the description of the places in (a) and
(b); for example:

| `p` | `beta` | `n` | first moment | `|W| - 1` | generators in `W` |
| --- | --- | --- | --- | --- | --- |
| 2 | (1,0) | 2 | 9 | 15 | 6 |
| 2 | (1,2) | 2 | 13 | 15 | 6 |
| 2 | (1,0) | 4 | 96 | 255 | 162 |
| 3 | (1,0) | 2 | 36 | 80 | 48 |
| 3 | (1,2) | 3 | 220 | 728 | 528 |
| 5 | (1,0) | 2 | 152 | 624 | 480 |
| 5 | (1,2) | 4 | 69856 | 390624 | 325440 |

In all listed cases the criterion holds. For `Delta = 1` and `t = u_1 - 1` it fails:
the first moment is `|W| - 1` for `n = 2` and every `p`. Independently of the
classification, the checker verifies in `R_P` (with `w`, modulo `(w-1)R_P`) the
identities of Remark 4.3 for every two-term element with independent coefficients of
`W_{2,B}`, `B = {0, e_1}`, `t = u_1 - 1`, `p = 2, 3`, that is, the direction
"generates" of Theorem 4.1(d) on that window. For the other nonzero elements of the
window it only evaluates the factorization `h = (z - lambda) h_1` or the vanishing of
`ct` at the point `(1,1)`. It also verifies, for `h = 1 + z u_1 + z^2` (coefficients
linearly dependent, `y_j = (1+z^2) t_j + z v_j t_j` with `v_j = alpha^j(u_1)` and
`t_j = v_j - 1`), the identities `y_j t_k - y_k t_j = -z D'_jk` and
`y_j v_k t_k - y_k v_j t_j = (1+z^2) D'_jk` with `D'_jk = t_j t_k (v_k - v_j)`, and the
resulting unit `(1 - mu_1^{-M})(1 - mu_1^{-2M})` in `htR`.

## 5. Reading of the example, and the first gap

**Rank rate against entropy.** In Theorem 4.1 the polynomial places of degree `m < n`
number `i_p(m) <= p^m/m`, an entropy bound `eta = 1`, and their rank in `W_{n,B}` is
exactly `Delta m`, a rank rate `rho = Delta`. For `Delta >= 2` Corollary 2.6 applies
to them, and the point places add a term that tends to `0`. For `Delta = 1` and
`nu_0(t) >= 1`, sort the places meeting `W_{n,B}` by their rank `m`: the polynomial
places of degree `m`, and for `m = n - 1` also the `n nu_0(t)` point places. Then
`sum_m a_m p^{-rho_m} <= sum_{m<n} 1/m + n nu_0(t) p^{1-n} <= 2 + log n` for large `n`,
and `W_{n,B}` contains no generator. So in Corollary 2.6 the hypothesis
`sum_m a_m q^{-rho_m} < 1` cannot be weakened to the bound `2 + log n` for windows
with `n - 1` classes. Here `rho_m = m` and `a_m <= q^m/m`, apart from the
`n nu_0(t)` point places in the last class: a rank rate equal to the entropy bound
does not suffice. For `Delta = 1` and `nu_0(t) = 0` the criterion fails for large `n`
although `W` contains generators, so Theorem 2.1 is sufficient and not necessary.

**Two inputs carry the example.**

1. The polynomial places are parametrized by the closed points of
   `Spec F_p[z^{±1}]`, the spectrum of `End_R(N)` (R5), and the rank of `W_{n,B}` at
   `pi` is the dimension of `(F_p[z]/pi)^Delta` for `deg pi < n`. The window itself is
   built from the endomorphism `ell_z` of left multiplication by `z`:
   `W_{n,B} = sum_{i<n} ell_z^i(U_B)`. At the anchor
   `d = w^2 + w(u_1 - 3 - z) + 1 + z` of `R_P` every nonzero submodule of `R/dR` has
   endomorphism ring `F_p` ([W19-E] Corollary 2); there this construction supplies
   neither the family of places nor the windows.
2. The point places meet `W_{n,B}` only in elements with one power of `z`, because a
   `theta`-translate of a torsion orbit is not a torsion orbit (Lemma 3.3(b)). Their
   number on `W_{n,B}` is `n` times a constant, and their rank is at least
   `(n-1) Delta`.

**First gap.** For a module `N` and a right ideal `A` of Cell F, the implication that
is not proved is:

    for every place j, r_j(W) is unbounded as W grows        (Lemma 2.5)
    =>  some F-window W has  sum_j (q^{dim W - r_j(W)} - 1) < q^{dim W} - 1.

The conclusion is C at `(N, A)` (Proposition 2.4). The hypothesis alone does not
imply it outside simple Noetherian rings. In the covering model of [W21-D] Theorem
3.2 (for `p >= 3`: an Ore domain that is neither simple nor Noetherian, a 1-critical
module `N` over it, and the right ideal `A` generated by a tail), every place is
scalar, every `X_j` has infinite index in `N` (the simple quotients are infinite and
the tail acts on each with a kernel of `p` elements), and every element of `N` lies
in some `X_j`, so no window satisfies the criterion. What simplicity and the
Noetherian condition would have to supply is a bound that is uniform over the places
entering a growing window: an entropy bound for the places together with a rank rate
above it (Corollary 2.6), or, in the affine form of Proposition 2.7, a bound for the
number of maximal submodules of `N/w_0 A'` against the ranks of `N[A']` at them.

## 6. Non-claims

- C, G1, G2 and G3 are not proved in any case in which they were open; no
  counterexample is given.
- Theorem 2.1 is a union bound, and Proposition 2.7 is the universal inclusion with a
  union bound. No existence statement for windows is derived from simplicity or the
  Noetherian condition.
- Theorem 4.1 is proved only for tails `t` in `F_p[u_1^{±1}, u_2^{±1}]`, for the
  windows `W_{n,B}` (coefficients without scalars from `K`, written to the right of
  the powers of `z`), for the designated matrix `P`, and at the anchor `w - 1`. For
  tails or windows with coefficients in `K`, point places at orbits that are not
  torsion orbits enter, and their count needs a classification of the finite
  `alpha`-orbits of maximal ideals of `C`, which is not given here.
- The windows `W_{n,B}` are sums of translates of `U_B` under powers of an endomorphism
  of `N`. Nothing is shown for a module whose endomorphism ring is finite.
- C at this anchor was known for all tails (ledger PR-27, PR-49, CF-49). New in this
  repository are the explicit set of generators inside `W_{n,B}`, the first moment,
  and the density.
- The table is a computation in a declared range. The checker verifies identities and
  enumerations; it proves no quantified statement, and its enumeration of the first
  moment presupposes Theorem 4.1(a),(b).
- The cofactors used by the checker were found by Groebner lifting and are verified
  by multiplication only.

## 7. Cycle record

```text
TASK / MODE / RESULT: W21-E / DISCOVER / exact criterion, sufficient growth condition,
  exact test at R_P (anchor w-1). C not proved in an open case; no counterexample.
CLAIM AND SCOPE:
  T2.1 (any ring, N finitely generated): first-moment criterion and its equality case.
  P2.4 (N != 0): a window satisfying the criterion exists iff C holds at (N, A).
  L2.5 (R simple right Noetherian, N Goldie-torsion, A != 0): every X_j has infinite
    index in N.
  C2.6: classes of places with sum a_m q^{-rho_m} < 1 give C at (N, A).
  P2.7: affine windows inside N[A'] see only the places over w_0 A'.
  L3.2, L3.3 (R_P, w-1): point places are kernels of alpha-fixed vectors of T/I_O T;
    a theta-translate of an alpha-stable ideal meeting F_p[u^{±1}] does not meet it.
  T4.1 (R_P, w-1, t in F_p[u^{±1}], windows W_{n,B}): all places meeting the window,
    their ranks, the first moment, the generators, their number and density.
EVIDENCE: proofs in this note; research/lane_W21_E_check.py (explicit identities in
  R_P for the generators of W_{2,{0,e1}}, p = 2, 3; enumeration of the first moment).
FIRST GAP: "r_j(W) unbounded at each place" => "some window has first moment below
  |W| - 1": no bound uniform over the places entering a growing window is derived
  from simplicity and the Noetherian condition.
SURVIVING CONDITIONAL SUFFIX: C2.6 (entropy bound below a rank rate); P2.7 (places of
  N/w_0 A' against the ranks of N[A']).
NON-CLAIMS: Section 6.
LEDGER: nearest rows CF-11, CF-34, CF-43, SJ-15, SJ-16, DI-49, CF-49, PR-27, PR-49.
NEXT DISTINCT ACTION: compute the first moment on windows of a 1-critical subquotient
  at the anchor d = w^2 + w(u_1 - 3 - z) + 1 + z of R_P (ledger CF-42), where every
  endomorphism ring is F_p ([W19-E]) and neither polynomial places nor
  endomorphism-built windows are available.
```
