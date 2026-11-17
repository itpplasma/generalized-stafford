# Lane W23-D: a closed-point sieve for source selection, after Poonen

Lane W23-D (wave 23, Cell F), mode DISCOVER, 11 November 2026. Independent proof audit W23-D-R passed Theorems 2.2 and 5.1. The fibre, counting and high-range qualifications are incorporated here. Mechanism: Poonen's closed-point
sieve over finite fields, transferred from hypersurface sections to the events
"`ht` lies in the maximal submodule `N_j`". Exact checker (identities and finite counts
only): `python3 -I research/lane_W23_D_check.py`.

Cited repository results: [P] = [PLAN](../PLAN.md) Sections 1 and 4; [W21-E] =
[lane W21-E](lane-W21-E-window-sieve.md) (Lemma 2.0, Theorem 2.1, Remark 2.2,
Lemma 2.5, Proposition 2.7, Section 3 facts (R1)-(R5), Lemmas 3.2, 3.3, Theorem 4.1 and
the paragraph "Points of `C_0`"); [W22-F] = [lane W22-F](lane-W22-F-lang-descent.md)
Proposition 5.2; [W23-A] = [lane W23-A](lane-W23-A-inverse-theorem.md) Theorem 2.1;
[W23-B] = [lane W23-B](lane-W23-B-endomorphism-free-windows.md) Proposition 2.2; ledger
rows by id from the [idea ledger](idea-ledger.md).

Imported source: B. Poonen, *Bertini theorems over finite fields*, Ann. of Math. (2)
160 (2004), no. 3, 1099-1127, doi:10.4007/annals.2004.160.1099, arXiv:math/0204002.
Item numbers below were checked against the arXiv version v1 (submitted 29 March 2002),
not against the journal version: Theorem 1.1 (density `zeta_X(m+1)^{-1}`), Section 2
"the closed point sieve": Lemma 2.1 (surjectivity onto `H^0` of a finite subscheme),
Lemma 2.2 (low degree), Lemmas 2.3, 2.4 (medium degree), Lemmas 2.5, 2.6 (high degree;
the decoupling `f = f_0 + g_1^p t_1 + ... + g_m^p t_m + h^p` is in the proof of
Lemma 2.6), Section 2.4 (assembly), Remark 4 after Theorem 1.1 (the case `X = A^1`).

## 0. Results

Claim C is not proved in any case in which it was open, and no counterexample is given.
Terms are defined in Section 1.

(A) **Three-range sieve theorem (Theorem 2.2).** For a window tower `W_1 ⊆ W_2 ⊆ ...` in
`N` and a tail `t`, three named hypotheses give that the elements `h` of `W_n` with
`htR = N` have a density, equal to an explicit product `D = prod_beta mu_beta` of local
factors; if `D > 0`, claim C holds at `(N, t)`. (H-low) is exact independence of
finitely many blocks of places of finite saturated rank, (H-med) is convergence of
`sum_beta (1 - mu_beta)`, and (H-high) says that the places of unbounded or not yet
saturated rank cover a vanishing proportion of `W_n`. (H-low) alone already gives the
upper bound `D` (Proposition 2.1). Where Theorem A chooses a generic pencil value,
the sieve counts: the infinite centre is not used.

(B) **Supply of the hypotheses (Sections 3, 4).** (H-low) follows from the Chinese
remainder theorem whenever a commutative algebra `Lambda` acts on the tower, preserves
the traces of the places and gives them pairwise comaximal annihilators (Lemma 3.1).
Through a commutative algebra of endomorphisms of `N` the annihilators are maximal
ideals, and the blocks are the fibres over closed points of `Spec Lambda`
(Proposition 3.2); finite-dimensional scalar fibres force finitely many places above the point (Proposition 3.3). Places with
isomorphic simple quotients form pencils; the exact local factor of a pencil of
dimension `l` and rank `c` is `prod_{i<l} (1 - Q^{i-c})`, zero for `c < l`, strictly
below the independent prediction for `l >= 2` and `c >= 1`, with the same first moment
(Lemma 3.4, Corollary 3.5). For (H-high), a two-stage selection with a large good set
(the abstract form of Poonen's Lemma 2.6) suffices (Lemma 4.1); averaged, it is the
first moment again (Remark 4.2). Over a one-dimensional `Lambda` with full places in
blocks of their own there is no high range (Lemma 4.4). Right multiplication by the
idealizer `P_t = {r : rt in tR}` of `tR` ([W23-A] Theorem 2.1, ledger EQ-13), which
contains the centralizer of the tail, preserves every bad set, but towers built from any
`Lambda ⊆ P_t` only reach `sum_i c_i tR` (Lemma 4.5).

(C) **Check at the anchor `w - 1` of `R_P` (Theorem 5.1).** For the coefficient windows
`W_{n,B}` of [W21-E], all three hypotheses hold for `Delta = |B| >= 2`, with
`Lambda = F_p[z]` acting by endomorphisms and one place `pi T` over each closed point
`pi != z` of `Spec F_p[z]`. The density is `1/zeta_{G_m}(Delta) =
(1 - p^{1-Delta})/(1 - p^{-Delta})`, which reproduces [W21-E] Theorem 4.1(g) without
its exact count; this is Poonen's `zeta_X(m+1)^{-1}` with `X = Spec End_R(N) = G_m`
and `m + 1` replaced by `Delta`. For `Delta = 1`, (H-low) and (H-high) hold, (H-med)
fails, and the density is `0`. At the same anchor, right towers inside
`C_0 = F_p[u_1^{±1}, u_2^{±1}]` satisfy (H-low) when `Lambda = C_0` (separation by
maximal `alpha`-stable ideals) and violate it when `Lambda = F_p[t]` (infinite fibres)
(Example 5.3). The tower separated by `C_0` is `1·C_0`, a right tower with the single
base point `1`; it contains an `h` with `htR = N` only if `1` is one (Lemma 4.5(2)), so it
calibrates the sieve and contains a source exactly when 1 is already a source.

(D) **First gap in the endomorphism-free regime (Section 6): (H-low)**, for towers with
infinitely many places of finite rank. If `End_R(N) = F_p`, the endomorphism route puts
every place of finite rank with `c_j >= 1` over one point; the right route through
`P_t`, with `F_p[t]`, already has infinite fibres at `R_P`. The regime is defined with
`End_R`; algebras along the quotient-category endomorphism ring `End_Q` ([W23-B],
ledger SJ-24) are not covered. With finitely many places of finite rank, (H-low) and
(H-med) are automatic and the theorem is equivalent to (H-high), which is then the first
gap of [W21-E] again.

## 1. Conventions, notation and the source

Rings are nonzero, associative and unital; modules are right modules; products keep
their displayed order. `R` is a ring whose centre contains a finite field `F` with `q`
elements, `N` is a nonzero finitely generated right `R`-module and `t` is an element
of `R`; `A = tR`. Further hypotheses are stated where used.

**Terms from the repository ([P], [W21-E] Section 1).** *Regular*: regular on both
sides. *Goldie-torsion*: every element is annihilated by a regular element.
*1-critical*: Krull dimension one, every proper quotient of finite length. *Claim C*:
for `R` simple and right Noetherian, every cyclic critical Goldie-torsion `N` and every
`t != 0` there is `h` in `N` with `htR = N`; `t` is the *tail*. C is equivalent to the
goal G3 of [P]. *Cell F*: C with `N` 1-critical, centre and endomorphism rings of
subquotients possibly finite. The *endomorphism-free regime* is the part of Cell F in
which `F = F_p` and `End_R(N') = F_p` for every nonzero subquotient `N'` of `N`, simple
subquotients included. This notion uses `End_R` only. By [W23-B] Proposition 2.2, at the
anchor `w - 1` of `R_P` (notation of Section 5) the submodule `J = 𝔪T`,
`𝔪 = (u_1 - 1, u_2 - 1)C`, has `End_R(J) = F_p`, while `F_p[z^{±1}]` embeds in
`End_Q(J)`, the endomorphism ring of `J` in the quotient category modulo finite-length
modules, and the places `J ∩ πT` of `J` are indexed by the monic irreducible `π != z` of
`F_p[z]`; ledger SJ-24 records that the regime should therefore be stated with `End_Q`.
(`J` itself is outside the regime defined here: its simple quotients `T/πT` have
endomorphism rings containing `F_p[z]/π`, which is larger than `F_p` when
`deg π >= 2`; [W23-B] Proposition 2.2(2).)

| Symbol | Meaning |
| --- | --- |
| place | a maximal submodule `N_j` of `N`; `S_j = N/N_j`, `E_j = End_R(S_j)` |
| `X_j` | `{y in N : yt in N_j}` `= {y : yA ⊆ N_j}`, an `F`-subspace containing `N_j` |
| `S[t]` | `{s in S : st = 0}`; `y -> yt + N_j` identifies `N/X_j` with `S_j t ≅ S_j/S_j[t]` |
| window | a finite-dimensional `F`-subspace of `N` |
| window tower | an increasing sequence `W_1 ⊆ W_2 ⊆ ...` of windows; `W_inf` is its union |
| `r_j(W)` | rank of a window at `j`: `dim_F` of the image of `W` in `N/X_j` |
| `Lambda_j` | `W_inf/(W_inf ∩ X_j)`; `c_j = dim_F Lambda_j` in `{0, 1, ..., inf}`, the saturated rank |
| `P_fin` | the places with `c_j < inf` (*finite-rank places*) |
| `Good_n` | `{h in W_n : htR = N}`; by [W21-E] Lemma 2.0 it is `W_n` minus the union of the `X_j` |
| density | `delta^-(G) = liminf_n |G ∩ W_n|/|W_n|`, `delta^+` with limsup; `delta` if equal |

`r_j(W_n)` increases with `n` to `c_j`. A finite-rank place is *saturated at `n`* if
`r_j(W_n) = c_j`, which holds for all large `n` because `Lambda_j` is finite-dimensional.

**Poonen's sieve in brief.** For a smooth quasi-projective `X ⊆ P^n` of dimension `m`
over `F_q`, Poonen counts homogeneous `f` of degree `d` for which the hypersurface
section `H_f ∩ X` is smooth. At a closed point `P` of degree `e` the condition "singular
at `P`" is the vanishing of `f` in `H^0` of the first-order neighbourhood of `P`, which
has dimension `(m+1)e`. Low degree (Lemma 2.2): finitely many points, the restriction map
onto the product of the neighbourhoods is surjective for `d >> 1` (Lemma 2.1), and the
density is the exact product `prod (1 - q^{-(m+1) deg P})`. Medium degree (Lemma 2.4):
the map at a single point is surjective while `e <= d/(m+1)` (Lemma 2.3), and the union
bound with at most `c q^{em}` points of degree `e` gives a tail tending to `0`. High
degree (Lemma 2.6): `f = f_0 + g_1^p t_1 + ... + g_m^p t_m + h^p`; since derivations
kill `p`-th powers, `D_i f = D_i f_0 + g_i^p s`, so the choice of `f_0, g_1, ..., g_m`
first cuts the candidate singular points down to a finite set of `O(d^m)` points
(Claim 1), and `h^p`, invisible to the derivatives, then misses each candidate with
probability `1 - O(q^{-nu})`, `nu` growing like a power of `d` (Claim 2, with
Lemma 2.5). Section 2.4 assembles: the density is `zeta_X(m+1)^{-1}` (Theorem 1.1).

**Dictionary.**

| Poonen | here |
| --- | --- |
| closed point `P` of `X` | place `j`; under Proposition 3.2, a closed point of `Spec Lambda` carrying the places of a block |
| `S_d` | window `W_n` |
| `H_f ∩ X` singular at `P` | `h` in `X_j`, that is `ht` in `N_j` |
| codimension `(m+1) deg P` (Lemma 2.3) | saturated rank `c_j`; under Proposition 3.2, `c_j = kappa_j e_j` with `e_j` the degree of the closed point and `kappa_j` the number of conditions over it |
| surjectivity, Lemma 2.1 | (H-low), via the Chinese remainder theorem (Lemma 3.1) |
| `#U(F_{q^e}) <= c q^{em}` | an entropy bound for the blocks, inside (H-med) |
| Lemma 2.6 | (H-high), via Lemma 4.1 |
| `zeta_X(m+1)^{-1}` | `D = prod_beta mu_beta`; at `R_P`, `w - 1`: `zeta_{G_m}(Delta)^{-1}` |

## 2. The sieve theorem

Fix a window tower. A *block partition* is a partition of `P_fin` into finite sets
`beta`, the *blocks*. For a block put `X_beta = ∩_{j in beta} X_j` and
`Lambda_beta = W_inf/(W_inf ∩ X_beta)`, the image of `W_inf` in the direct sum of the
`Lambda_j`, `j` in `beta`; it is finite-dimensional. Its *local factor* is

    mu_beta = |{v in Lambda_beta : every component v_j, j in beta, is nonzero}| / |Lambda_beta|.

`1 - mu_beta >= 1/|Lambda_beta| > 0`, since `v = 0` has zero components. For a block
`{j}`, `mu = 1 - q^{-c_j}`. A block is *saturated at `n`* if `W_n` maps onto
`Lambda_beta`. Let `High_n` be the set of places `j` with `W_n ∩ X_j != 0` such that
`c_j = inf` or the block of `j` is not saturated at `n`.

**Hypotheses.**

- **(H-low)** For every finite set `Xi` of blocks, `W_inf` maps onto `⊕_{beta in Xi} Lambda_beta`.
- **(H-med)** `sum_beta (1 - mu_beta) < inf`, the sum over all blocks.
- **(H-high)** `|W_n ∩ ∪_{j in High_n} X_j| / |W_n| -> 0` as `n -> inf`.

Put `D = inf_Xi prod_{beta in Xi} mu_beta`, the infimum over finite sets of blocks
(the value of the infinite product when the blocks are countable).

**Proposition 2.1 (low range; upper bound).** Assume (H-low). For every finite set
`Xi` of blocks there is `n_0` such that for `n >= n_0` the proportion of `h` in `W_n`
lying in no `X_j`, `j` in a block of `Xi`, is exactly `prod_{beta in Xi} mu_beta`.
Consequently `delta^+(Good) <= D`.

*Proof.* The images of `W_n` in the finite-dimensional space `⊕_Xi Lambda_beta`
increase with `n`, and their union is the image of `W_inf`, which is everything by
(H-low); so `W_n` maps onto it for `n >= n_0`. A surjective `F`-linear map sends the
uniform distribution on `W_n` to the uniform distribution on
`⊕_Xi Lambda_beta = prod_Xi Lambda_beta`, and `h` avoids `X_j` exactly when its
`j`-component is nonzero. The events for different blocks concern different factors of
the product. `Good_n` is contained in the set counted, which gives the bound. `[]`

**Theorem 2.2 (three ranges).** Assume (H-low), (H-med) and (H-high). Then
`delta(Good)` exists and equals `D`, and `D > 0` if and only if every `mu_beta > 0`.
If `D > 0`, then `htR = N` for some `h` in `W_n` for all large `n`; in particular C
holds at `(N, t)`, and the elements `ht`, `h` in `Good_n`, are generators of `N`
inside `Nt`.

*Proof.* The strategy is Poonen's assembly (Section 2.4 of the source): exact count on
a finite set of blocks, union bound on the other saturated blocks, (H-high) for the
rest. By (H-med) and `1 - mu_beta > 0`, there are countably many blocks; enumerate them
and let `Xi_k` be the first `k`. Fix `k` and `n >= n_0(Xi_k)`. A nonzero `h` in `W_n`
outside `Good_n` lies in some `X_j` ([W21-E] Lemma 2.0), and then `W_n ∩ X_j != 0`.
Every place `j` with `W_n ∩ X_j != 0` lies in a block of `Xi_k`, or in a block outside
`Xi_k` saturated at `n`, or in `High_n`. For a saturated block `beta`, `W_n` maps onto
`Lambda_beta`, so the proportion of `W_n` lying in some `X_j`, `j` in `beta`, is
`1 - mu_beta`. Hence

    |Good_n|/|W_n| >= prod_{Xi_k} mu_beta - sum_{beta not in Xi_k} (1 - mu_beta)
                       - |W_n ∩ ∪_{High_n} X_j|/|W_n| - epsilon_{k,n}.

Here `epsilon_{k,n}` accounts for `h = 0`, which lies in every `X_j` and not in `Good_n`
(`N != 0`): if `Xi_k` is nonempty, the first term already excludes `h = 0` and
`epsilon_{k,n} = 0`; if `Xi_k` is empty, `epsilon_{k,n} = 1/|W_n|`. For `k >= 1`, `Xi_k`
is empty only if `P_fin` is empty, and then `W_inf` is infinite-dimensional (a
finite-dimensional `W_inf` gives every place finite rank, and `N`, nonzero and finitely
generated, has a place), so `epsilon_{k,n} -> 0` as `n -> inf`.
Taking `liminf_n` and then `k -> inf`, (H-high) and (H-med) give `delta^-(Good) >= D`,
and Proposition 2.1 gives `delta^+(Good) <= D`. If every `mu_beta > 0`: by (H-med)
`mu_beta >= 1/2` for all but finitely many blocks, and `log mu >= -2(1 - mu)` on
`[1/2, 1]`, so the product converges to a positive number. If some `mu_beta = 0`, then
`D = 0`. The last sentences follow from [W21-E] Lemma 2.0. `[]`

**Remark 2.3 (what the low range adds to the first moment).** On a finite set of blocks
of single places, the first-moment criterion ([W21-E] Theorem 2.1, ledger SJ-18) bounds
the bad proportion by `sum q^{-c_j}`, while (H-low) gives the exact value
`1 - prod (1 - q^{-c_j})`. The second is smaller as soon as two terms are nonzero, and
the low-range product is positive whenever every `c_j >= 1` and `sum q^{-c_j} < inf`,
whereas the first moment needs `sum q^{-c_j} < 1`. For example, if exactly ten places
meet the tower, all independent of saturated rank one over `F_2`, the first moment is `5`
and the generator density `2^{-10}`. On the
low range the sieve thus replaces the union bound of [W21-E] by an exact product; on the
high range it adds only the two-stage criterion of Lemma 4.1.

## 3. Supplying (H-low)

**Lemma 3.1 (Chinese remainder form).** Let `Lambda` be a commutative `F`-algebra acting
`F`-linearly on `W_inf` such that `W_inf ∩ X_j` is a `Lambda`-submodule for every `j` in
`P_fin`. Let a block partition be given such that the annihilators
`a_beta = Ann_Lambda(Lambda_beta)` of distinct blocks are pairwise comaximal. Then
(H-low) holds.

*Proof.* `W_inf ∩ X_beta` is a submodule, killed modulo itself by `a_beta`. For a
finite set `Xi` and `beta` in `Xi`, comaximality gives
`a_beta + prod_{gamma != beta} a_gamma = Lambda`, so there is `e_beta` in the product
with `e_beta - 1` in `a_beta`. Given classes `x_beta + (W_inf ∩ X_beta)`, the element
`x = sum_beta e_beta x_beta` satisfies
`x - x_beta = (e_beta - 1)x_beta + sum_{gamma != beta} e_gamma x_gamma`, which lies in
`W_inf ∩ X_beta` because `a_beta` kills `Lambda_beta`. `[]`

**Proposition 3.2 (endomorphism algebras: fibres over closed points).** Let `Lambda` be
a commutative subalgebra of `End_R(N)` with `Lambda W_inf ⊆ W_inf` and
`lambda(N_j) ⊆ N_j` for all `lambda` in `Lambda` and `j` in `P_fin`. For `j` in `P_fin`
with `c_j >= 1`:

1. `W_inf ∩ X_j` is a `Lambda`-submodule, and `Lambda_j` is isomorphic, as a
   `Lambda`-module, to a submodule of `S_j t` on which `Lambda` acts through the induced
   endomorphisms of `S_j`.
2. `p_j = Ann_Lambda(Lambda_j)` is a maximal ideal with finite residue field, and it is
   the kernel of `Lambda -> E_j`.
3. Group the places of `P_fin` with `c_j >= 1` by `p_j`, and put each place with
   `c_j = 0` in a block of its own (annihilator `Lambda`). If every fibre is finite,
   these blocks form a block partition satisfying (H-low), and
   `Ann_Lambda(Lambda_beta) = p` for the fibre `beta` over `p`.

*Proof.* (1) For `y` in `X_j`, `(lambda y)t = lambda(yt)` lies in `lambda(N_j) ⊆ N_j`.
The map `y -> yt + N_j` is injective on `N/X_j` and satisfies
`lambda(y)t + N_j = bar-lambda(yt + N_j)`, with `bar-lambda` the endomorphism of `S_j`
induced by `lambda`. (2) The image of `Lambda` in the division ring `E_j` is a
commutative domain; each nonzero element of it acts injectively on `S_j`, hence on the
nonzero finite-dimensional `Lambda_j`. So the image embeds in `End_F(Lambda_j)`, is a
finite-dimensional domain, hence a finite field; its kernel is the annihilator of
`Lambda_j`. (3) Distinct maximal ideals are comaximal, and `Lambda` is comaximal with
every ideal; `Lambda_beta` is a nonzero module killed by `p`; apply Lemma 3.1. `[]`

Under Proposition 3.2 the saturated rank factors as `c_j = kappa_j e_j`, with
`e_j = dim_F Lambda/p_j` the degree of the closed point and
`kappa_j = dim_{Lambda/p_j} Lambda_j`: Poonen's `(m+1) deg P`.

**Proposition 3.3 (finite-dimensional scalar fibres).** Let `Lambda` act as in Lemma 3.1 and
let `p` be a maximal ideal of `Lambda` with `d_p = dim_F(W_inf/pW_inf)` finite. If
(H-low) holds for some block partition, then at most `d_p/dim_F(Lambda/p)` blocks
contain a place `j` with `Lambda_j != p Lambda_j`. In particular only finitely many
places of `P_fin` have `Lambda_j != p Lambda_j`.

*Proof.* Let `beta_1, ..., beta_k` be distinct blocks with places `j_i` in `beta_i`,
`Lambda_{j_i} != p Lambda_{j_i}`. By (H-low) the `Lambda`-linear composite
`W_inf -> ⊕_i Lambda_{beta_i} -> ⊕_i Lambda_{j_i}/p Lambda_{j_i}` is onto. It kills
`p W_inf`, so it factors through `W_inf/pW_inf`. Each summand is a nonzero
`Lambda/p`-vector space. Hence `k dim_F(Lambda/p) <= d_p`. `[]`

When `Lambda` is a principal ideal domain and `M` a finite-dimensional `Lambda`-module,
`M != pM` exactly when `p` lies in the support of `M`. So the proposition says: under
(H-low), each closed point `p` with `dim_F(W_inf/pW_inf)` finite lies in the support of
only finitely many finite-rank places.

**Lemma 3.4 (pencil blocks).** Let `S` be a simple module with `E = End_R(S)` finite,
`|E| = Q` (a field), `H_S = Hom_R(N, S)` and `L ⊆ H_S` an `E`-subspace of dimension
`l`. The places `ker phi`, `phi` in `L` nonzero, number `N_l = (Q^l - 1)/(Q - 1)`
([W21-E] Remark 2.2(a)). For `h` in `N` let `eps_h : L -> St` be `phi -> phi(h)t`.

1. `eps_h` is `E`-linear, `h -> eps_h` is `F`-linear, and `h` lies in no `X_j` with
   `N_j = ker phi`, `phi` in `L` nonzero, if and only if `eps_h` is injective.
2. Suppose the image of `W_inf` under `h -> eps_h` is `Hom_E(L, Lambda_S)` for an
   `E`-subspace `Lambda_S` of `St` of dimension `c` (*pencil saturation*). Then the
   places of `L` lie in `P_fin`, and as a block they have local factor

        mu_L = prod_{i=0}^{l-1} (1 - Q^{i-c}),

   each of them has bad proportion `Q^{-c}`, and the expected number of bad places of
   `L` is `N_l Q^{-c}`, the value for `N_l` independent places of the same rank.
3. `mu_L = 0` if and only if `c < l`. Always `mu_L <= (1 - Q^{-c})^{N_l}`; for
   `c >= 1` and `l >= 1` equality holds if and only if `l = 1`, and for `c = 0` both sides are `0`, provided `l >= 1`. For `l = 0` both products are 1.
   For `c >= l`,

        log[(1 - Q^{-c})^{N_l} / mu_L] = sum_{k>=2} (1/k) Q^{-kc} sum_{i<l} (Q^{ki} - Q^i).

*Proof.* (1) For `gamma` in `E`, `(gamma phi)(h)t = gamma(phi(h))t = gamma(phi(h)t)`,
because `gamma` is `R`-linear; `S[t]` is the kernel of `s -> st`; `h` lies in
`X_{ker phi}` iff `phi(ht) = 0` iff `eps_h(phi) = 0`. (2) Under saturation `eps_h` is
uniform on `Hom_E(L, Lambda_S)` (as in Proposition 2.1, `n` large); there are
`prod_{i<l} (Q^c - Q^i)` injective maps among `Q^{cl}`; evaluation at a fixed nonzero
`phi` is a surjection onto `Lambda_S`, so each place is bad with probability `Q^{-c}`.
(3) For `c < l` there is no injective map. For `c >= l` every `Q^{i-c} < 1`; expand
`log(1 - x) = -sum_k x^k/k` in both products; the `k = 1` terms are `-N_l Q^{-c}` on
both sides, and for `k >= 2`, `sum_{i<l} Q^{ki} >= sum_{i<l} Q^i` with equality iff
`l = 1`. For `1 <= c < l`, `mu_L = 0 < (1 - Q^{-c})^{N_l}`; for `c = 0` both sides
contain the factor `1 - Q^0 = 0`. `[]`

The first moment of a pencil equals that of independent places, so no first-moment
argument detects the loss; the loss is second order in `Q^{-c}` and total when `c < l`.
The checker confirms the formulas by enumeration for `Q in {2, 3, 5}`, `1 <= l <= 3`
and `0 <= c <= 3` (where `Q^{lc} <= 2·10^5`); for `Q = 2`, `l = c = 2` the local factor
is `3/8` against the independent prediction `27/64`.

**Corollary 3.5 (repeated types force pencil blocks).** Let three places `j_1, j_2, j_3`
of `P_fin` have isomorphic simple quotients `S` and kernels of `phi_1, phi_2, phi_3`,
with the three lines `E phi_i` distinct and `phi_3` in `E phi_1 + E phi_2`. If (H-low)
holds and the `Lambda_{j_i}` are nonzero, the three places lie in one block. Hence,
among the places of type `S` with `Lambda_j != 0`, a block that contains the places of
`phi` and `phi'` contains the place of every nonzero element of `E phi + E phi'` with
`Lambda_j != 0`.

*Proof.* Write `phi_3 = a phi_1 + b phi_2` with `a, b` nonzero in `E`; so each of the
three homomorphisms is an `E`-combination of the other two, and
`eps_h(phi_3) = a eps_h(phi_1) + b eps_h(phi_2)` for all `h`. Suppose `j_3` lies in a
block different from those of `j_1` and `j_2`. By (H-low), `W_inf` maps onto the sum of
the `Lambda_beta` of these (two or three) blocks, hence onto `V ⊕ Lambda_{j_3}`, where
`V` is the image of `W_inf` in `Lambda_{j_1} ⊕ Lambda_{j_2}`. But the `j_3`-component of
the image of `h` is determined by its image in `V`, so the image of `W_inf` is a graph
over `V`, which is not all of `V ⊕ Lambda_{j_3}` because `Lambda_{j_3} != 0`. So `j_3`
shares a block with `j_1` or `j_2`; by the symmetry just noted, each of the three shares
a block with one of the others, which puts all three in one block. For the last
sentence, the place of `gamma phi + gamma' phi'` has `Lambda_j` inside the image of
`Lambda_{j(phi)} + Lambda_{j(phi')}` under `eps`, so it lies in `P_fin`. `[]`

## 4. Supplying (H-high)

**Lemma 4.1 (two-stage criterion).** Suppose that for each `n` there are subspaces with
`W_n = W'_n ⊕ W''_n` and a subset `G_n ⊆ W'_n` with `|G_n|/|W'_n| -> 1` such that

    tau_n = max_{h' in G_n} sum_{j in High_n, (h' + W''_n) ∩ X_j != ∅} q^{-r_j(W''_n)}  ->  0.

Then (H-high) holds.

*Proof.* `(h', h'') -> h' + h''` is a bijection `W'_n × W''_n -> W_n`, so a uniform `h`
is a uniform independent pair. For fixed `h'` and `j`, `{h'' : h' + h'' in X_j}` is
empty or a coset of `W''_n ∩ X_j`, of proportion `q^{-r_j(W''_n)}`. So the proportion of
`W_n` in `∪_{High_n} X_j` is at most `1 - |G_n|/|W'_n| + tau_n`. `[]`

This is the frame of Poonen's Lemma 2.6: `W'_n` plays `(f_0, g_1, ..., g_m)`, `G_n` the
event of Claim 1 (finitely many candidate points), `W''_n` plays `h^p`, and `tau_n` the
bound of Claim 2.

**Remark 4.2 (averaging returns the first moment).** For every `j`,

    |{h' in W'_n : (h' + W''_n) ∩ X_j != ∅}| / |W'_n| · q^{-r_j(W''_n)} = q^{-r_j(W_n)},

because the first factor is `q^{-(r_j(W_n) - r_j(W''_n))}` (the image of `W_n` in
`N/X_j` is the image of `W''_n` plus that of `W'_n`, and the reachable `h'` are those in
`X_j + W''_n`). A two-stage selection therefore gains only by discarding the exceptional set
`W'_n \ G_n`, on which the reachable places cluster. The checker verifies the identity
on random configurations over `F_2`. Summed over `High_n`, the average is the first
moment of the high places, `sum_{j in High_n} q^{-r_j(W_n)}`.

**Corollary 4.3 (annihilator decoupling).** In Lemma 4.1 let `W''_n ⊆ N[A'_n] =
{y : yA'_n = 0}` for right ideals `A'_n ⊆ A`, and `G_n ⊆ {h' : h'A'_n != 0}`. Every place
reachable from `h'` contains `h'A'_n`. If `N` is 1-critical, these places are among the
maximal submodules of the finite-length module `N/h'A'_n`, and if every `E_S` is finite
the number of reachable places is at most the total number of maximal submodules, `sum_S (|E_S|^{delta_S} - 1)/(|E_S| - 1)` with
`delta_S = dim_{E_S} Hom_R(N/h'A'_n, S)`.

*Proof.* If `h' + h''` is in `X_j`, then for `a` in `A'_n`, `h'a = (h' + h'')a` lies in
`N_j`. The count is [W21-E] Remark 2.2(a). `[]`

This is [W21-E] Proposition 2.7 inside the two-stage frame. In Poonen's language,
1-criticality is the finiteness of the candidate set (his Bézout bound), `N[A'_n]` is the
space invisible to the first stage (his `h^p`, killed by derivations), and a lower bound
for `r_j(W''_n)` at the candidates is his Lemma 2.5. The obstruction is the shrinking
annihilator: a large `W''_n` inside `N[A'_n]` forces `A'_n` small and `N/h'A'_n` long.
This reading is that of [W21-E], the paragraph after Proposition 2.7, which relates it to
the inclusion `(f + g)R ⊇ f·ann(g)`; ledger rows EQ-5, EQ-10 and CF-22 record
annihilator mechanisms of this kind, not the shrinking-annihilator obstruction itself.

**Lemma 4.4 (one-dimensional algebra: no high range at full places).** Let
`Lambda = F[x]` act on `W_inf`, with `W_inf` free with basis `c_1, ..., c_k` and
`W_n = ⊕_i c_i F[x]_{<n}` (polynomials of degree `< n`). Call `j` *full* over a monic
irreducible `P_j` of degree `e_j` if `W_inf ∩ X_j = P_j W_inf`. Then
`W_n ∩ X_j = P_j W_{n - e_j}` (zero if `e_j >= n`), `c_j = k e_j`, and `j` is saturated
at every `n >= e_j`. So a full place whose block consists of full places over the same
`P_j` (in particular, a full place forming a block by itself) is never in `High_n`. If
every place of `P_fin` is full and the `P_j` of distinct places are distinct, (H-low)
holds with single-place blocks, `mu_j = 1 - q^{-k e_j}`.

*Proof.* Degrees add in `F[x]`: `P_j g` has coordinates of degree `< n` iff `g` has
coordinates of degree `< n - e_j`. For `n >= e_j` every class of
`W_inf/P_j W_inf ≅ (F[x]/P_j)^k` has a representative with coordinates of degree
`< e_j`. A block of full places over the same `P_j` has `W_inf ∩ X_beta = P_j W_inf`, so
it is saturated exactly when its places are. Independence: each
`W_inf ∩ X_j = P_j W_inf` is a submodule with
`Ann(Lambda_j) = (P_j)`, and distinct `(P_j)` are comaximal; apply Lemma 3.1. `[]`

In ambient affine one-space a closed point of degree greater than a nonzero polynomial's degree cannot be a zero of that polynomial. Poonen's Lemma 2.5 uses the ambient dimension in its degree estimate.

**Lemma 4.5 (right action of the idealizer of `tR`).** Let
`Sigma_t = {r in R : rt in tR}`, a subring containing `t` and the centralizer `C_R(t)`.
Since `rt` lies in `tR` iff `rtR ⊆ tR`, `Sigma_t` is the idealizer `P_t` of `tR` of
[W23-A] Theorem 2.1 (ledger EQ-13).

1. `X_j r ⊆ X_j` for every place `j` and `r` in `Sigma_t`; for `r` in `C_R(t)` the
   identification `N/X_j ≅ S_j t` is `C_R(t)`-linear for right multiplication.
2. If `Lambda ⊆ Sigma_t` and `h = sum_i c_i lambda_i` with `c_i` in `N`, `lambda_i` in
   `Lambda`, then `htR ⊆ sum_i c_i tR`. Moreover, for `R` simple, `N = m_0R` and
   `1 = sum_i r_i t s_i`, the elements `c_i = m_0 r_i` satisfy `sum_i c_i tR = N`.
3. Let `Lambda = F[x] ⊆ C_R(t)` be a polynomial ring, `c_1, ..., c_k` in `N` with
   `Lambda^k -> N`, `g -> sum c_i g_i`, injective, `W_n = sum_i c_i F[x]_{<n}` (the
   *right tower*), and `K_j = {g in Lambda^k : sum c_i g_i in X_j}`, a submodule. Then
   `j` has finite rank iff `Lambda^k/K_j` is torsion; `j` never meets `W_inf` iff
   `K_j = 0`; otherwise (`0 < rank K_j < k`, *mixed* places) `c_j = inf` and `j` meets
   `W_n` for all large `n`. For `k = 1` there are no mixed places.

*Proof.* (1) If `yt` is in `N_j` and `rt = tr'`, then `yrt = ytr'` is in `N_j`. For
`r` in `C_R(t)`, `(yr)t = (yt)r`. The first statement is also the first statement of
[W23-A] Theorem 2.1(1), whose proof of it does not use `RtR = R`. (2) Write
`lambda_i t = t r'_i`; then `c_i lambda_i t R = c_i t r'_i R ⊆ c_i tR`. For the second
sentence, `RtR = R` by simplicity gives `r_i, s_i`, and
`N = m_0 R = m_0 sum_i r_i t s_i R ⊆ sum_i m_0 r_i tR`. (3) `K_j` is a submodule by
(1), and `Lambda_j ≅ Lambda^k/K_j` because the map onto `W_inf` is injective; a finitely
generated `F[x]`-module is finite-dimensional iff torsion, that is, iff `K_j` has rank
`k`. A nonzero submodule of a free module over a
domain has positive rank, and any of its nonzero elements lies in `W_n` for large `n`. `[]`

So the bad sets of a right tower are `Lambda`-modules in every ring, without
endomorphisms; the price is (2): such a tower contains a generator only if the `c_i t`
generate `N`. For `k = 1`, where (3) excludes mixed places and the argument of Lemma 4.4
excludes a high range for single-place blocks, this means that `c_1 t` is already a
generator.

**Remark 4.6 (`p`-th powers and Frobenius).** The `q`-power map is the identity on `F`,
so it fixes the scalar coefficients of a window; `x -> x^p` is additive on commutative subrings of `R`,
not in general. Poonen's decoupling separates the `m` first-order conditions
`D_i f(P) = 0` from the value `f(P) = 0`: it uses that the local condition lives in the
non-reduced ring `O_P/m_P^2`, that derivations kill `p`-th powers (so
`D_i f = D_i f_0 + g_i^p s`), and that `f_0 + sum_i g_i^p t_i + h^p` is uniformly
distributed when its pieces are. Under Proposition 3.2 the annihilator of each
finite-rank place is a maximal ideal, so each local condition is linear over a residue
field and has no
first-order part to separate, and over a one-dimensional `Lambda` with full places there
is no high range (Lemma 4.4). Settings in which a Frobenius decoupling could act are
places with non-reduced annihilator in a right algebra `Lambda ⊆ C_R(t)` (where
Proposition 3.2 is unavailable), and algebras `Lambda` of dimension at least two, where
unsaturated places can meet the window; neither is analysed here. Powers of `t` act by
Lemma 4.5(1); sources `h = h_0 + sum_i c_i g_i` with `g_i` in `Lambda ⊆ C_R(t)` are the
affine right towers. Mixed places of Lemma 4.5(3) and unsaturated finite-rank places can both meet their high range.

## 5. The anchor `w - 1` of `R_P`

Setting and notation of [W21-E] Sections 3 and 4: `R = R_P`, centre `F = F_p`,
`N = R/(w-1)R = T`, `C_0 = F_p[u_1^{±1}, u_2^{±1}]`, a tail `0 != t` in `C_0`, a finite
nonempty set `B ⊆ Z^2` with `Delta = |B|`, `U_B = sum_{b in B} F_p u^b`, and the tower
`W_n = W_{n,B} = sum_{0<=i<n} z^i U_B`, so `W_inf = F_p[z] U_B`. For `h` in `W_inf`,
`h^{(b)}` in `F_p[z]` is its `b`-th coefficient polynomial. `zeta_{G_m}` denotes the
product `prod_{pi != z} (1 - y^{deg pi})^{-1}` over monic irreducible `pi` in `F_p[z]`
other than `z`, evaluated at `y = p^{-s}` (the closed points of `G_m = Spec F_p[z^{±1}]`).

**Theorem 5.1.** Let `b_t` be as in [W21-E] Theorem 4.1(e).

1. `P_fin` is the set of polynomial places `pi T` (`pi != z` monic irreducible), each
   full in the sense of Lemma 4.4 over `pi`, with `c_pi = Delta deg pi`. Taking single
   places as blocks, (H-low) holds for every `Delta >= 1`, through Proposition 3.2 with
   `Lambda = F_p[z]` acting by left multiplication; the fibre over `pi` is `{pi T}`, and
   no place lies over `(z)`.
2. (H-high) holds for every `Delta >= 1`: `High_n` consists of point places, and
   `W_n ∩ ∪_{High_n} X_j` has at most `n b_t + 1 <= n p^Delta` elements.
3. (H-med) holds if and only if `Delta >= 2`.
4. For `Delta >= 2` the generators `h` (`htR = N`) have density
   `D = prod_{pi != z} (1 - p^{-Delta deg pi}) = 1/zeta_{G_m}(Delta) =
   (1 - p^{1-Delta})/(1 - p^{-Delta})`, which is [W21-E] Theorem 4.1(g).
5. For `Delta = 1`, `D = 0` and the generators have density `0` (Proposition 2.1).

*Proof.* The strategy is to read the three hypotheses off the classification of the
places meeting `W_{n,B}` ([W21-E] Theorem 4.1(a),(b)) and to evaluate the Euler
product. By [W21-E] (R4) every place is a polynomial place `pi T` or a point place.

(1) By [W21-E] Theorem 4.1(a), `W_n ∩ X_pi = pi W_{n-m,B}` for `m = deg pi < n`; taking
the union, `W_inf ∩ X_pi = pi W_inf`, and `W_inf` is free over `F_p[z]` with basis the
`u^b`. So `pi T` is full over `pi` and `c_pi = Delta m` (Lemma 4.4). By [W21-E]
Theorem 4.1(b) a point place meets `W_inf` only in elements `z^i c`, `c` in `U_B`, so its
trace on `W_inf` has infinite codimension: point places are not in `P_fin`. Left
multiplication by `z` is an `R`-endomorphism of `N` ([W21-E] (R5)), maps `W_inf` into
itself and maps `pi T` into `pi T`. In Proposition 3.2 the kernel of
`F_p[z] -> End(T/pi T)` contains `pi`, hence is `(pi)`; so each fibre is a single place,
and `(z)` carries none, because `z` acts invertibly on every `S_j`. Proposition 3.2(3)
gives (H-low).

(2) A polynomial place of degree `m < n` is saturated at `n` (Lemma 4.4); one of degree
`m >= n` meets `W_n` in `0`. So `High_n` consists of point places, whose traces on `W_n`
lie in `{z^i c : i < n, 0 != c in U_B, nu_0(ct) >= 1} ∪ {0}` ([W21-E] Theorem 4.1(b),
(d)), a set with at most `n b_t + 1` elements. Divided by `p^{n Delta}` this tends to `0`.

(3), (4) `sum_pi p^{-Delta deg pi} = sum_m i_p(m) p^{-Delta m}`, with `i_p(m)` the number
of monic irreducibles of degree `m` other than `z`. Unique factorization of the monic
polynomials with nonzero constant term gives, for `0 < y < 1/p`,
`prod_{pi != z} (1 - y^{deg pi})^{-1} = (1 - y)/(1 - py)` ([W21-E] proof of
Theorem 4.1(g)). For `Delta >= 2` the sum converges because `i_p(m) <= p^m`, so (H-med)
holds, and `y = p^{-Delta} < 1/p` gives `D = (1 - p^{1-Delta})/(1 - p^{-Delta})`;
Theorem 2.2 gives the density. For `Delta = 1`:
if `sum_pi p^{-deg pi}` were finite, the left side would stay bounded as `y -> 1/p`
(each factor is at most `(1 - p^{-deg pi})^{-1}`), while the right side tends to
infinity. So (H-med) fails.

(5) The divergence gives `prod_pi (1 - p^{-deg pi}) = 0`; Proposition 2.1 applies since
(H-low) holds. `[]`

The checker recounts, for `(p, Delta, n)` in a declared range, the generators of
`W_{n,B}` from the criterion of [W21-E] Theorem 4.1(d) (with `t = u_1 - 1`, so that
`b_t = p^Delta - 1`), confirms the exact low-range product of Proposition 2.1 for every
`r` with `sum_{deg pi < r} deg pi <= n`, the trace counts of Lemma 4.4, and the inequality
of the proof of Theorem 2.2 at finite `n`; it checks the Euler identity as a power series
to degree 12 and the truncated products against the closed density with an explicit tail
bound.

| `p` | `Delta = 2` | `Delta = 3` |
| --- | --- | --- |
| 2 | 0.666667 | 0.857143 |
| 3 | 0.750000 | 0.923077 |
| 5 | 0.833333 | 0.967742 |

**Remark 5.2 (Poonen's case).** For `Delta = 2`, `D = p/(p+1) = 1/zeta_{G_m}(2)` is the
density in Poonen's Theorem 1.1 for the curve `X = G_m` (`m = 1`): polynomials whose
zero set on `G_m` is reduced. In the module, the two coordinates `h^{(b)}` play the two
conditions (value and derivative) at a point: both are value conditions on independent
coordinates, which is why no decoupling is needed. The checker illustrates the equality
of densities by enumeration (polynomials of degree `< 10` over `F_2`, `< 6` over `F_3`).

**Example 5.3 (right towers at the same anchor).** Keep `R_P`, `N = T`, `t` in `C_0`. As
`C = K[u_1^{±1}, u_2^{±1}]` is commutative, `C_0 ⊆ C_R(t)`, and by Lemma 4.5(1) every
`X_j` is a right `C_0`-module. For a window inside `C_0` (`z`-degree `0`), [W21-E]
Theorem 4.1(b) with `n = 1` shows that the only places meeting it are the `oT`, `o` a
maximal `alpha`-stable ideal of `C_0`, and `X_{oT} ∩ C_0 = (o : t) = {c : ct in o}`
(by (3.1) of [W21-E] and `oC ∩ C_0 = o`, [W21-E] Lemma 3.3(c)). Each `C_0/o` is finite
([W21-E] Lemma 3.3(a)), and `o` is the ideal of functions vanishing on a finite orbit
`Z_o` of torsion points of the torus ([W21-E], "Points of `C_0`").

(a) *`Lambda = C_0` separates.* For a tower exhausting `C_0`, every place meeting it has
finite rank `c_o = dim C_0/(o : t)`. Distinct `o, o'` are comaximal: `o + o'` is
`alpha`-stable and strictly contains `o`. Hence the `(o : t) ⊇ o` are pairwise
comaximal, and Lemma 3.1 gives (H-low) with single places as blocks and
`mu_o = 1 - p^{-c_o}`. The separation comes from the maximality of `alpha`-stable
ideals, that is, from the action of `w` at the anchor `w - 1`, not from endomorphisms of
`N`. Whether (H-med) and (H-high) hold for this tower (a two-dimensional `Lambda`) is not
decided here; when `nu_0(t) >= 1` some `c_o = 0` and `D = 0` ([W22-F] Remark (2) after
Proposition 5.2 for the same fact). The tower has the single base point `1`: every `h`
in `C_0` is `1·h` with `h` in `Lambda = C_0 ⊆ Sigma_t`, so by Lemma 4.5(2) it contains an
`h` with `htR = N` only if `1·tR = N`, that is ([W21-E] Theorem 4.1(d)), only if
`nu_0(t) = 0`. So (a) is a calibration of (H-low): it supplies (H-low) only for a tower
that contains a source exactly when its base point is a source.

(b) *`Lambda = F_p[t]` has infinite fibres.* Let `p` be odd, `t = u_1 + 1` and
`W_inf = sum_{i<=k} c_i F_p[t]` with `c_i` in `C_0` and `c_1 = 1`. Then (H-low) fails for
every block partition of `P_fin`. Proof: let `P = (t - 2)`. For a root of unity `a_2` the
point `a = (1, a_2)` lies in a finite orbit `Z_o` (its coordinates and those of its images
lie in one finite field); as `a_2` varies, infinitely many distinct orbits, hence
infinitely many places `oT`, arise. For such `o` the submodule of `Lambda_{oT}` generated
by the class of `1` is `F_p[t]/{f : f(t(a')) t(a') = 0 for all a' in Z_o}`; at `a` the
value `t(a) = 2` is nonzero with minimal polynomial `t - 2`, so `P` lies in its support,
hence in the support of `Lambda_{oT}`, and `Lambda_{oT}` is finite-dimensional because
`C_0/o` is finite. Since `dim W_inf/PW_inf <= k`, Proposition 3.3 allows at most `k`
blocks with such places, while finite blocks would need infinitely many. `[]` Here
`nu_0(t) = 0` (if `a^x = -1` for `x = e_1, Pe_1, P^2 e_1` then
`a^{P^2 e_1} = (a^{Pe_1})^3/a^{e_1} = 1 != -1`), so `1` is itself a generator
([W21-E] Theorem 4.1(d)); the example concerns the method only. The checker counts the
orbits through a point with `a_1 = 1` for `p = 3` only, over `F_{3^r}`, `r = 1, ..., 6`:
`2, 4, 6, 16, 50, 79`. The argument above, for every odd `p`, does not use these counts.

## 6. The endomorphism-free regime and the first gap

**Proposition 6.1 (the endomorphism route collapses).** If `End_R(N) = F`, every
commutative `F`-subalgebra `Lambda ⊆ End_R(N)` equals `F`, `Spec Lambda` is one point,
and Proposition 3.2 puts all finite-rank places with `c_j >= 1` in one fibre;
Proposition 3.3 gives no constraint (`W_inf/pW_inf = W_inf`). So the endomorphism route
supplies (H-low) only if only finitely many places of `P_fin` have `c_j >= 1`.

*Proof.* Immediate from the definitions; the places with `c_j = 0` form blocks of their
own (Proposition 3.2(3)). `[]`

Proposition 6.1 concerns algebras inside `End_R(N)` only. It does not cover towers
built along `End_Q(N)`, such as the translates under `F_p[z^{±1}] ⊆ End_Q(J)` at the
module `J` of [W23-B] Proposition 2.2, where `End_R(J) = F_p` and yet the places
`J ∩ πT` are indexed by the monic irreducible `π != z` (Section 1). Whether
Proposition 3.2 has a form for `End_Q` is not addressed here.

**Proposition 6.2 (towers with finitely many finite-rank places).** If `P_fin` is
finite, the single block `P_fin` satisfies (H-low) and (H-med), and Theorem 2.2 applies
if and only if (H-high) holds. If `R` is simple and right Noetherian, `N`
Goldie-torsion, `t != 0` and `W_inf = N`, then `P_fin` is empty, `D = 1`, and (H-high)
is equivalent to `delta(Good) = 1`.

*Proof.* A single block satisfies (H-low) by the definition of `Lambda_beta`, and
(H-med) is a finite sum. For `W_inf = N`, `N/X_j` is infinite-dimensional ([W21-E]
Lemma 2.5), so every `c_j` is infinite and every place meeting `W_n` is in `High_n`;
then `W_n \ Good_n = (W_n ∩ ∪_{High_n} X_j) ∪ {0}`, and `|W_n| -> inf` because `N` is
infinite-dimensional, so the element `0` does not affect the density. `[]`

**Where each hypothesis stands.**

| | `R_P`, `w - 1`, `W_{n,B}` | endomorphism-free regime |
| --- | --- | --- |
| (H-low) | Proposition 3.2 with `Lambda = F_p[z] ⊆ End_R(N)`; one place per closed point | trivial if `P_fin` is finite (6.2); otherwise: endomorphism route inside `End_R(N)` gives one point (6.1), `End_Q` not covered; right route through `P_t`: `F[t]` always acts (4.5), but already at `R_P` it has infinite fibres (5.3(b)); the separating `C_0` at `R_P` (5.3(a)) acts on a tower with the single base point `1`, which contains an `h` with `htR = N` only if `1` is one (4.5(2)), so it is a calibration only |
| (H-med) | entropy `1` against rank rate `Delta`; holds iff `Delta >= 2` | trivial if `P_fin` is finite; otherwise not reached, as it needs blocks first |
| (H-high) | point places meet `W_{n,B}` only in `z`-monomials ([W21-E] Lemma 3.3(b)) | carries everything when `P_fin` is finite (6.2), in particular the density-one statement for exhaustive towers; the two-stage criterion meets the shrinking-annihilator problem (4.3) |

**First gap.** In the endomorphism-free regime the first hypothesis without supply is
(H-low) for a tower with infinitely many finite-rank places, the only case in which the
low range carries content (Proposition 6.2). The unproved implication is

    End_R(N') = F_p for every nonzero subquotient N' of N
    =>  some window tower in N with infinitely many finite-rank places carries a
        commutative algebra Lambda (acting through End_R(N), or on the right through
        the idealizer P_t ⊇ C_R(t)) under which these places fall into finite blocks
        with pairwise comaximal annihilators, so that Lemma 3.1 gives (H-low).

The left route through `End_R(N)` gives `Lambda = F_p` (Proposition 6.1); algebras
along `End_Q(N)` are not covered by it. The right route always offers `F_p[t]`, which
already at `R_P` violates (H-low) by Proposition 3.3 (Example 5.3(b)). The algebra `C_0`
of Example 5.3(a) separates through maximal `alpha`-stable ideals, a feature of the
anchor `w - 1` for which no counterpart is established elsewhere, and its tower `1·C_0`
has the single base point `1`, so it calibrates (H-low) without producing a new source
(Lemma 4.5(2)). For a tower with finitely many finite-rank places, (H-low) and (H-med)
are automatic and Theorem 2.2 is equivalent to (H-high) (Proposition 6.2): uniform
control of infinitely many places of unbounded rank, the first gap of [W21-E], for which
only the first moment ([W21-E] Theorem 2.1) and the two-stage criterion with its
shrinking-annihilator obstruction (Corollary 4.3) are available.

## 7. Non-claims

- C, G1, G2 and G3 are not proved in any case in which they were open; no
  counterexample is given.
- Theorem 2.2 is the bookkeeping of Poonen's Section 2.4 in module language; the
  attribution is to Poonen, and no novelty is claimed. Lemmas 3.1, 3.4 and 4.1 are
  elementary.
- Theorem 5.1 reproves only the density of [W21-E] Theorem 4.1(g); it uses [W21-E]
  Theorem 4.1(a),(b),(d), not the count 4.1(e). C at `w - 1` was known (ledger PR-27,
  PR-49, CF-49).
- Example 5.3 lives in `R_P`, which is not endomorphism-free; (H-med) and (H-high) for the
  tower of Example 5.3(a) are not decided, and its positive density when `nu_0(t) = 0`
  is not claimed. Nothing is computed at a module whose endomorphism rings are all `F_p`,
  and no module is shown to lie in the endomorphism-free regime.
- The endomorphism-free regime is defined with `End_R`; towers along `End_Q`
  ([W23-B] Proposition 2.2, ledger SJ-24) are outside Proposition 6.1.
- Remark 4.6 compares mechanisms; it proves no impossibility of a Frobenius decoupling.
- The item numbers of Poonen's paper were checked against arXiv v1 only.
- The checker verifies identities and enumerations in a declared range; its counts at
  `R_P` presuppose [W21-E] Theorem 4.1(a),(b),(d).

## 8. Cycle record

```text
TASK / MODE / RESULT: W23-D / DISCOVER / conditional theorem, calibration, first gap.
  Poonen's closed-point sieve transferred to source selection: three named hypotheses
  give a density for generators and C; at R_P, w - 1 they hold for Delta >= 2 and
  reproduce 1/zeta_{G_m}(Delta); (H-med) fails at Delta = 1. C not proved in an open
  case; no counterexample.
CLAIM AND SCOPE:
  P2.1, T2.2 (any ring with a finite central field, N finitely generated): (H-low) gives
    the upper bound D; (H-low)+(H-med)+(H-high) give density D, and C if D > 0.
  L3.1 (CRT), P3.2 (commutative endomorphism algebra: maximal annihilators, fibres over
    closed points), P3.3 (finite-dimensional scalar fibres), L3.4 + C3.5 (pencil blocks: local
    factor prod_{i<l}(1 - Q^{i-c}), loss formula, strict loss for l >= 2 and c >= 1,
    first moment unchanged).
  L4.1 (two-stage criterion), R4.2 (averaging = first moment), C4.3 (annihilator
    decoupling = W21-E P2.7 + 1-criticality), L4.4 (one-dimensional Lambda, full places
    in blocks of full places over one point: no high range), L4.5 (right action of
    Sigma_t = P_t, the idealizer of W23-A Theorem 2.1 / EQ-13; right towers over any
    Lambda ⊆ P_t reach only sum c_i tR).
  T5.1 (R_P, w - 1, W_{n,B}, t in C_0): hypotheses checked; density for Delta >= 2;
    density 0 for Delta = 1. E5.3 (R_P, z-degree 0): C_0 separates a tower with the
    single base point 1 (a calibration), F_p[t] does not separate.
  P6.1 (End_R(N) = F: one fibre for the places with c_j >= 1; End_R only, End_Q not
    covered), P6.2 (finitely many finite-rank places: (H-low) and (H-med) automatic;
    exhaustive towers: (H-high) = density one).
EVIDENCE: written proofs in this note; Poonen (2004), arXiv v1 Sections 1-2;
  W21-E Theorem 4.1, Lemmas 2.0, 2.5, 3.3; W23-A Theorem 2.1; W23-B Proposition 2.2;
  research/lane_W23_D_check.py.
FIRST GAP: (H-low) in the endomorphism-free regime: End_R(N') = F_p for all subquotients
  => a window tower with infinitely many finite-rank places and a commutative algebra
  (via End_R(N), or the right action of the idealizer P_t ⊇ C_R(t)) separating them
  into finite blocks with pairwise comaximal annihilators. The endomorphism route
  inside End_R(N) gives one point; F_p[t] has infinite fibres already at R_P; the
  separating C_0 at R_P acts on a tower with one base point. With finitely many
  finite-rank places the gap is (H-high), which is the W21-E first gap (uniform control
  of the high places).
SURVIVING CONDITIONAL SUFFIX: T2.2 for any tower satisfying the three hypotheses;
  L3.1/P3.2 + L4.4 for a one-dimensional separating algebra with full places
  (density prod (1 - q^{-k deg P_j})); L4.1 for any two-stage decoupling.
NON-CLAIMS: Section 7.
LEDGER: nearest rows SJ-18, CF-43, SJ-15, CF-34, CF-11, CF-32, CF-45, CF-49, CF-51, CF-16,
  PR-26, EQ-5, EQ-10, CF-22, DI-49, EQ-13, SJ-24. Proposed: a row for the closed-point
  sieve (CONDITIONAL: T2.2 with (H-low)/(H-med)/(H-high); exact at R_P, w - 1; reopen
  with a separating commutative algebra at an endomorphism-free 1-critical module).
NEXT DISTINCT ACTION: at a 1-critical module with all endomorphism rings F_p (a
  subquotient at the CF-42 instance, CF-51, or the CF-16 testbed), compute the contractions
  {lambda : lambda t in m_j} for a maximal commutative subalgebra Lambda of C_R(t) and test
  whether distinct places give comaximal ideals (separation), i.e. (H-low).
```
