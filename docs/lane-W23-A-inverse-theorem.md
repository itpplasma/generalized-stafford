# Lane W23-A: window covers over the idealizer, pencils of places and private places

Lane W23-A (wave 23, Cell F), mode DISCOVER, 11 November 2026. Written proofs. Two
independent proof-audits at dacc3c5 (W23-A-R1: Sections 0-2; W23-A-R2: Sections 3-7): both
REPAIR with every mathematical statement correct; all repairs applied. Not formalized, no
novelty or priority claim. Mechanism:
an inverse theorem for the covers of finite windows by the subgroups `X_j` (structure
versus randomness). Exact checker of the finite statements:
`python3 -I research/lane_W23_A_check.py`.

Cited repository results: [P] = [PLAN](../PLAN.md) Sections 1 and 4 (claim C);
[L1b] = [lane L1b](lane-L1b-fs-delta1.md) Section 1.3 (finite-length modules satisfy the
affine form G); [W21-D] = [lane W21-D](lane-W21-D-independence.md) Section 3 (the
covering model: Lemma 3.1, Theorem 3.2, Corollary 3.3, Proposition 3.4, Remark 3.5);
[W21-E] = [lane W21-E](lane-W21-E-window-sieve.md) (Lemma 2.0, Theorem 2.1, Remark
2.2(a), Lemma 2.5, Section 3 with (R2) and Lemmas 3.2, 3.3, Lemma 4.2(2), Theorem
4.1(f),(g)); [W22-A] = [lane W22-A](lane-W22-A-bottom-rung.md) Lemma 4.0;
[W22-C] = [lane W22-C](lane-W22-C-covering-subrings.md) Proposition 2.2(1) and
Lemma 6.1; ledger rows by id from the [idea ledger](idea-ledger.md).

## 0. Results

Claim C is not proved in any case in which it was open, and no counterexample is given.
Terms are defined in Section 1. The note proves:

(A) **The failure over the idealizer (Theorems 2.1, 2.2, Corollary 2.3).** Let `P_t` be
the idealizer of `tR`. The subgroups `X_j` are exactly the maximal right
`P_t`-submodules of `N`; their simple quotients `S_j/S_j[t]` have endomorphism ring
`End_R(S_j)` and determine the isomorphism type of `S_j`. C at `(N, t)` holds if and only
if `N` is cyclic over `P_t`, and `N` restricted to `P_t` is the quotient `R/I` of the
finitely generated projective `P_t`-module `R`; `R` itself is cyclic over `P_t` only when
`t` is a unit. In the standing class `N` is always generated over `P_t` by two elements;
for every finite set of places and every `d` there is a window of dimension `d` meeting
none of their subgroups; and, with finite endomorphism rings, each `h` with `ht != 0`
lies in finitely many `X_j` (an `h` with `ht = 0`, for example `h = 0`, lies in all of
them). So a failure of C is a non-cyclic, two-generated module over `P_t` that is cyclic
at every finite set of maximal submodules and of finite type: a global obstruction,
never a local one.

(B) **Covering combinatorics (Lemmas 3.1, 3.2, Remark 3.3).** A cover of a finite
`F_q`-space by `q + 1` proper subspaces is a pencil (hyperplanes through one subspace of
codimension two). Rigidity holds for the number of members and fails for the weight
`sum (|U_i| - 1)`: every partition into subspaces, for example into lines, has the
minimal weight `|V| - 1`.

(C) **Pencils of places (Proposition 4.1, Corollary 4.2, Lemmas 4.3, 4.4).** If
`N/Y` is isomorphic to `S^2` with `End(S) = F_q`, the `q + 1` places containing `Y`
cover a two-dimensional window, none containing it, if and only if the window map
`y -> (phi_1(y) t, phi_2(y) t)` is injective with image `{(lambda s, mu s)}` for one
`s != 0`. Such windows exist in every dimension as soon as `N` has a quotient `S^2` with
`End(S) = F_q`, whether or not C holds. For `S` with `End(S) = F_q`, some window is
covered by a pencil of places of type `S` if and only if `N` has a quotient `S^2`: a
property of `N` alone. When every simple quotient of `N` has endomorphism ring `F_q`,
every other cover of a two-dimensional window by one place per line (a *mixed* cover)
has a top of length at least three.

(D) **Three regimes (Section 5).** In the commutative toy one place contains every
window. In the covering model of ledger BD-20, where C fails, every window of constants
is partitioned into its lines by pairwise non-isomorphic places, one place per line
(Proposition 5.1); the model has no quotient `S^2`, and all conclusions of (A) hold in it
(Proposition 5.2). In `R_P` at `w - 1`, where C holds, the exact cover of the window
`W_{2,B}` (`Delta = 1`) is mixed, and for `t = u_1 - 1` the module has a quotient
`S_O^2` with `End(S_O) = F_p`, so pencil windows exist although C holds. Hence the
implication "C fails ⇒ `N` has a quotient
`S^2`", equivalently "⇒ some window is covered by a pencil of places", is not a
consequence of the data (A), (B), (C) of the fixed pair `(N, t)`, nor of the
dimension-one lemma list for the subquotients of `N`, read with full tails and full
annihilators; a derivation must use simplicity or right Noetherianity of `R`
(Corollary 5.3).

(E) **The route (Section 6).** Steps (1) and (2) of the suggested route give only (B)
and (C), which carry no information about C. In step (3), no finite family of places or
pencils covers `N`; the one linear action of the tail that a failure supplies, the zero
action of `t` on `X_j/N_j`, is present at every place of every module and is
`P_t`-linear only; and by [W22-C] Lemma 6.1 the target of step (3) at a finite centre is
"`t` is algebraic over the centre", which the data of (A) do not see (they hold in the
covering model, where `t` is not algebraic). The first gap is stated in Section 6.

## 1. Conventions and notation

Rings are nonzero, associative and unital; modules are right modules; products keep
their displayed order. **Standing class:** `R` simple and right Noetherian, `N = m_0 R =
R/I` cyclic, 1-critical and Goldie-torsion, `0 != t` in `R`, `A = tR`. Since `N != 0` is
Goldie-torsion, `R` is not Artinian. `F_q` is a finite subfield of the centre of `R`; in
Cell F it is the centre itself. Statements that need fewer hypotheses say so.

| Symbol | Meaning |
| --- | --- |
| place `j` | a maximal submodule `N_j` of `N`; `S_j = N/N_j`, `E_j = End_R(S_j)`; its *type* is the isomorphism class of `S_j` |
| `S[t]` | `{s in S : st = 0} = {s : sA = 0}` for a module `S` |
| `X_j` | `{y in N : yt in N_j}`; `htR = N` iff `h` lies in no `X_j` ([W21-E] Lemma 2.0) |
| `P_t` | the idealizer `{r in R : r tR ⊆ tR}` of `tR`, a subring of `R` |
| `Ŝ` | `S/S[t]` for a simple `R`-module `S`, a right `P_t`-module; `Ŝ_j = S_j/S_j[t]` |
| window | a finite `F_q`-subspace `W` of `N` |
| meets, contains | a place `j` *meets* `W` if `W ∩ X_j != 0`, and *contains* `W` if `W ⊆ X_j` |
| rank `r_j(W)` | the `F_q`-dimension of the image of `W` in `N/X_j`; it equals the dimension of the image of `W` in `S_j t` under `y -> (y + N_j)t`, because `s -> st` maps `S_j/S_j[t]` bijectively onto `S_j t` |
| first moment | `sum_j (|W ∩ X_j| - 1)`, the sum over all places ([W21-E] Theorem 2.1) |
| locally cyclic | a module `M` in which every finite set of maximal submodules is avoided by some element |
| finite type | every `h` with `ht != 0` lies in only finitely many `X_j` |
| pencil of places | for `Y` with `N/Y` isomorphic to `S^2` and `End(S) = F_q`: the `q + 1` places containing `Y` (Section 4) |
| private place of `W` | a place that meets `W` in exactly one line |

Facts used:

* (F1) [W21-E] Lemma 2.5: for `R` simple right Noetherian, `N` Goldie-torsion and every
  place `j`, `S_j/S_j[t]` is infinite-dimensional over `E_j`.
* (F2) [W22-A] Lemma 4.0(1), valid over any ring `Q`: for a simple `Q`-module `T` with
  `D = End_Q(T)`, the element `(x_1, ..., x_n)` generates `T^n` iff `x_1, ..., x_n` are
  `D`-linearly independent.
* (F3) [L1b] Section 1.3 (also [P], established item 1): for every Goldie-torsion module
  `L` of finite length over `R` and every `s != 0` there is `l` in `L` with `L = lsR`.
* (F4) `N` is 1-critical: every nonzero submodule has finite colength, and `N` has
  infinite length.
* (F5) A right Noetherian ring is Dedekind-finite: if `ab = 1`, then `x -> ax` is a
  surjective endomorphism of the Noetherian module `R_R`, hence injective, and
  `a(ba - 1) = 0` gives `ba = 1`.

## 2. The failure as a module over the idealizer

**Lemma 2.0.** Let `R` be a ring and `t` an element with `RtR = R`; put `A = tR` and
`P = P_t`.

1. `A` is a two-sided ideal of `P`, and there are `y_k` in `R`, `a_k` in `A`
   (`k = 1, ..., n`) with `1 = sum_k y_k a_k`.
2. `MA = M` for every right `R`-module `M`; for every simple `S`, `S[t] != S`.
3. `R = sum_k y_k P`, and `R` is a direct summand of `P^n` as a right `P`-module.

*Proof.* (1) For `a = tr` in `A`, `a tR = t(rtR) ⊆ tR`, so `A ⊆ P`; `PA ⊆ A` by
definition and `AP ⊆ AR = A`. `RA = RtR = R` contains `1`. (2) `m = sum_k (m y_k) a_k`.
If `St = 0`, then `SA = StR = 0`, against `S = SA`. (3) `mu(p_1, ..., p_n) = sum y_k p_k`
and `sigma(r) = (a_1 r, ..., a_n r)` are right `P`-linear (`a_k r` lies in `A ⊆ P`), and
`mu sigma = id`. `[]`

**Theorem 2.1 (maximal submodules over the idealizer).** Let `R` be a ring, `t` with
`RtR = R`, `P = P_t`, and `N` a finitely generated right `R`-module.

1. Each `X_j` is a `P`-submodule of `N` containing `N_j`; `N/X_j` is isomorphic to `Ŝ_j`,
   a simple `P`-module; distinct places have distinct `X_j`; and every maximal
   `P`-submodule of `N` is some `X_j`.
2. For simple `R`-modules `S, S'`, the map `Hom_R(S, S') -> Hom_P(Ŝ, Ŝ')` induced on the
   quotients is bijective. In particular `End_P(Ŝ_j)` is isomorphic to `E_j`, and `Ŝ_j`
   is isomorphic to `Ŝ_k` iff `S_j` is isomorphic to `S_k`.
3. For `h` in `N`: `htR = N` iff `hP = N`. So C at `(N, t)` holds iff `N` is cyclic over
   `P`.
4. If `N = m_0 R = R/I`, then `N` is isomorphic over `P` to `R/I`, a quotient of the
   finitely generated projective `P`-module `R`. If `R` is right Noetherian, the
   `P`-module `R` is cyclic iff `t` is a unit of `R`.

*Proof.* The strategy is to read `X_j` as the kernel of the `P`-linear map
`N -> S_j -> Ŝ_j`, and to lift `P`-maps between the `Ŝ` back to `R`-maps through the
relation `1 = sum_k y_k a_k` of Lemma 2.0.

(1) For `y` in `X_j` and `p` in `P`, `(yp)A = y(pA) ⊆ yA ⊆ N_j`. The composite
`N -> S_j -> Ŝ_j` is `P`-linear and onto, with kernel `{y : yA ⊆ N_j} = X_j`. `Ŝ_j` is
nonzero by Lemma 2.0(2), and simple: for `s` outside `S_j[t]`, `sP ⊇ sA = stR = S_j`.
If `X_j = X_k` for `j != k`, then `X_j ⊇ N_j + N_k = N`, which is excluded. Let `M` be a
maximal `P`-submodule. `MA` is an `R`-submodule (`AR = A`); if `MA = N`, then
`N = MA ⊆ M`, as `A ⊆ P`. So `MA` lies in a maximal submodule `N_j` (`N` is finitely
generated), `M ⊆ X_j`, and `M = X_j` by maximality.

(2) An `R`-map `e : S -> S'` maps `S[t]` into `S'[t]` and induces a `P`-map `ê`. If
`ê = 0`, then `e(S) ⊆ S'[t]` and `e(S) = e(SA) = e(S)A = 0`. For surjectivity let
`delta : Ŝ -> Ŝ'` be `P`-linear. For `x` in `Ŝ'` and `a` in `A` the product `xa` in `S'`
is well defined (lift `x`; `S'[t] a = 0`). Put
`delta~(s) = sum_k delta(s y_k + S[t]) a_k`, an additive map `S -> S'`. For `s` in `S` and
`a` in `A`, each `a y_k` lies in `A ⊆ P`, so `delta(s a y_k + S[t]) = delta(s + S[t])·a y_k`
and `delta~(sa) = delta(s + S[t]) a (sum_k y_k a_k) = delta(s + S[t]) a`. Hence, writing
`s r = sum_k (s y_k)(a_k r)` with `a_k r` in `A`, `delta~(sr) = sum_k delta(s y_k + S[t])
a_k r = delta~(s) r`: `delta~` is `R`-linear. It induces `delta`: modulo `S'[t]`,
`delta(s y_k + S[t]) a_k = delta(s y_k a_k + S[t])` because `a_k` lies in `P`, and the sum
over `k` is `delta(s + S[t])`. An isomorphism `Ŝ_j -> Ŝ_k` lifts to a nonzero `R`-map
between simple modules.

(3) If `htR = N`, then `hP ⊇ hA = N`. If `hP = N`, then `N = NA = hPA ⊆ hA` by
Lemma 2.0(2).

(4) `r -> m_0 r` is `R`-linear, hence `P`-linear, onto, with kernel `I`; `R` is finitely
generated projective over `P` by Lemma 2.0(3). By (3) for the `R`-module `R`, `yP = R`
iff `ytR = R`, iff `ytr = 1` for some `r`. Then `r(yt) = 1` by (F5), so `ry` is a left
inverse of `t`, and a two-sided one by (F5). Conversely `t^{-1}tR = R`. `[]`

Lemma 2.0 and Theorem 2.1(1)-(3) belong to standard idealizer theory (J. C. Robson,
Idealizers and hereditary Noetherian prime rings, J. Algebra 22 (1972); J. C. McConnell
and J. C. Robson, Noncommutative Noetherian Rings, the section on idealizers); no item
numbers are cited, and the proofs are included to keep the note self-contained.

**Theorem 2.2 (two generators, local cyclicity, finite type).** Let `R`, `N`, `t` be in
the standing class and `P = P_t`. Since `RtR` is a nonzero two-sided ideal of the simple
ring `R`, `RtR = R`, and Lemma 2.0 and Theorem 2.1 apply.

1. For every `h_1` with `h_1 t != 0` there is `h_2` with `N = h_1 tR + h_2 tR`; so `N` is
   generated over `P` by two elements. Such `h_1` exist.
2. For every finite set `Pi` of places and every `d >= 1` there is a window `W` of
   dimension `d` with `W ∩ X_j = 0` for every `j` in `Pi`. In particular `N` is not the
   union of finitely many `X_j`.
3. If `ht = 0`, then `h` lies in every `X_j`. If `ht != 0`, then `N/htR` has finite
   length, and `h` lies in only finitely many `X_j` provided the endomorphism rings of
   the composition factors of `N/htR` are finite.

*Proof.* (1) `Nt != 0`, since `N = NtR` (Lemma 2.0(2)). If `h_1 t != 0`, then
`L = N/h_1 tR` has finite length (F4) and is Goldie-torsion as a quotient of `N`; (F3)
with `s = t` gives `l` with `L = ltR`; a preimage `h_2` of `l` works, and `htR ⊆ hP`.

(2) Let `M = N/∩_{j in Pi} X_j`. We may assume `Pi != ∅`, since enlarging `Pi` only
strengthens the claim and `N != 0` is finitely generated, so it has a place. Then
`M != 0`, because `M` maps onto `Ŝ_j != 0` for `j` in `Pi`. `M` embeds into the direct
sum of the simple `P`-modules `Ŝ_j`, `j` in `Pi`, so it is semisimple:
`M = M_1 ⊕ ... ⊕ M_r` with `M_tau`
isomorphic to `Ŝ_tau^{n_tau}` and the `Ŝ_tau` pairwise non-isomorphic. An element `x`
generates `M` iff each component `x_tau` generates `M_tau`: if `xP != M`, a nonzero map
`psi : M -> T` to a simple module vanishes on `xP` (semisimplicity); its restriction to
`M_tau` is zero unless `T` has the type of `M_tau`, so `psi = psi_tau ∘ pr_tau` for one
`tau` with `psi_tau != 0`, and `psi(xP) = psi_tau(x_tau P)` is `0` only if `x_tau` does
not generate `M_tau`. By (F2) with Theorem 2.1(2), `x_tau = (x_1, ..., x_n)` generates
`M_tau` iff the `x_i` are independent over `E_tau = End_P(Ŝ_tau)`. By (F1) choose, for each
`tau`, elements `x^tau_{k,i}` (`k <= d`, `i <= n_tau`) of `Ŝ_tau` independent over
`E_tau`, and let `v_k` be the element of `M` with `tau`-components `(x^tau_{k,i})_i`. For
`lambda` in `F_q^d` nonzero, the components `y_i = sum_k lambda_k x^tau_{k,i}` are
`E_tau`-independent: `sum_i e_i y_i = sum_{i,k} (e_i lambda_k) x^tau_{k,i}`, where the
central scalar `lambda_k` acts as an element of `E_tau`, so `e_i lambda_k = 0` for all
`i, k`, and `e_i = 0` because some `lambda_k` is a nonzero central unit. So every nonzero
element of `V = sum_k F_q v_k` generates `M`, and `dim V = d`. Lift `v_1, ..., v_d` to
`w_1, ..., w_d` in `N` and put `W = sum F_q w_k`. A nonzero `w` in `W` maps to a
generator of `M`, so it lies in no `X_j`, `j` in `Pi`, whose image in `M` is a proper
submodule.

(3) If `ht = 0`, then `htR = 0 ⊆ N_j` for all `j`. Otherwise `N/htR` has finite length
(F4), `h` lies in `X_j` iff `N_j ⊇ htR`, and the maximal submodules of a module `L` of
finite length are, for each type `S` of its simple quotients, the
`(|E_S|^delta - 1)/(|E_S| - 1)` kernels of the nonzero maps `L -> S` up to `E_S^x`, where
`delta = dim_{E_S} Hom(L, S)` is at most the length of `L` ([W21-E] Remark 2.2(a)). `[]`

**Corollary 2.3 (shape of a failure).** Let `R`, `N`, `t` be in the standing class with
all endomorphism rings of simple subquotients of `N` finite (so `RtR = R`, as in
Theorem 2.2). Then C fails at `(N, t)` iff
`N`, as a `P_t`-module, is not cyclic. In that case `N` is generated over `P_t` by two
elements, is the union of its infinitely many maximal `P_t`-submodules `X_j`, each `h`
with `ht != 0` lying in finitely many of them (an `h` with `ht = 0`, for example
`h = 0`, lies in all of them), and for every finite set `Pi` of places it
contains windows of every dimension all of whose nonzero elements avoid the `X_j`,
`j` in `Pi`, and are therefore covered by places outside `Pi`.

*Proof.* Theorem 2.1(3), Theorem 2.2 and [W21-E] Lemma 2.0. `[]`

**Remark 2.4 (the toy mechanism in idealizer form).** For every place of every module,
`X_j t ⊆ N_j`: the tail acts by zero on the `P_t`-module `X_j/N_j = S_j[t]`. In the toy
`R = F_p[x]`, `N = R`, `t = x^p - x`, one has `RtR != R`, `P_t = R` and
`X_{(x-a)} = N` for `a` in `F_p`. In the standing class `X_j` is an `R`-submodule only if
`X_j = N_j` (if `X_j != N_j`, then `X_j R` is a submodule strictly containing `N_j`, so
`X_j R = N != X_j`), and in a failure `P_t` is not simple: `A` is a nonzero two-sided
ideal of `P_t`, and `A = P_t` would give `1 = tr` and `m_0 tR = N`. So the zero action of
`t` on `X_j/N_j` is a `P_t`-linear structure present in every module, and [W22-C]
Lemma 6.1, which needs an `R`-module, does not apply to it.

**Remark 2.5 (orientation: models of the abstract shape).** Corollary 2.3 lists four
properties of a failure: two generators, local cyclicity, finite type, non-cyclicity.
The Dedekind example and `R^2` below are read with `t = 1`, so that `P_1 = R` and
`X_j = N_j`.

* The ideal `a = (2, 1 + sqrt(-5))` of the Dedekind domain `Z[sqrt(-5)]` has all four:
  it has index 2 and `2` is not a norm `x^2 + 5y^2`, so `a` is not principal; its maximal
  submodules are the `a m`, `m` maximal, and by the Chinese remainder theorem one element
  avoids any finite set of them; `a/x Z[sqrt(-5)]` is finite for `x != 0` in `a`, so
  each nonzero element lies in finitely many maximal submodules. Here each
  `N/X_j` is finite, of length one.
* The covering model over the idealizer of its full tail has all four (Proposition 5.2).
  Here each `N/X_a`, isomorphic to `Ŝ_a`, is infinite-dimensional over its endomorphism
  ring, because `Ŝ_a` is infinite over `F_p` (`S_a[t]` has `p` elements and the field
  `S_a` is infinite).

So the first three properties do not force cyclicity of a module over an arbitrary ring:
neither over a commutative Dedekind domain with `t = 1`, nor over the idealizer of a full
element (`BtB = B`) of the non-simple ring `B`. In the standing class with finite
endomorphism rings the first three properties hold for every `(N, t)` (Theorem 2.2), so
asking whether they force cyclicity over `P_t` there is asking for C itself.

* Over every simple right Noetherian non-Artinian ring `R`, the module `R^2` (with
  `t = 1`) is generated by two elements, locally cyclic (finitely generated semisimple
  modules are cyclic by (F2), [W22-A] Lemma 4.0(2) with `r = 1`, and the componentwise
  argument of Theorem 2.2(2)), each `R^2/M_j` is infinite-dimensional over its
  endomorphism ring ([W22-A] Lemma 4.0(2) with `r = 1`), and it is not cyclic (a
  surjection `R -> R^2` splits, against uniform dimension). It is not of finite type,
  since `(1, 0)` lies in `R ⊕ m` for every maximal right ideal `m`, and there are
  infinitely many: otherwise their intersection `J(R)`, a proper two-sided ideal, is `0`
  by simplicity, `R_R` embeds in a finite direct sum of simple modules, and `R` is
  Artinian. So over a simple right Noetherian ring finite type cannot be dropped.

As a heuristic analogy, not a result: a failure of C would behave like a non-trivial
ideal class of `P_t`, not like a local obstruction.

## 3. Covering lemmas

**Lemma 3.1 (covers by `q + 1` subspaces).** Let `V` be a finite-dimensional vector
space over `F_q`.

1. `V` is not the union of `q` proper subspaces.
2. If `V = U_1 ∪ ... ∪ U_{q+1}` with proper subspaces `U_i`, then `dim V >= 2`, the `U_i`
   are pairwise distinct hyperplanes, `U_i ∩ U_k = L` for all `i != k` with `L` of
   codimension two, and the `U_i/L` are the `q + 1` lines of `V/L`. Conversely the
   preimages of the lines of `V/L` cover `V` for every `L` of codimension two.

Part 1 is well known; a proof is included.

*Proof.* The strategy is to count the points of an affine line `v + F_q x` that the
subspaces can contain. If `x` lies in `U_1` and in no other `U_k`, and `v` is outside
`U_1`, then the `q` points `v + lambda x` lie outside `U_1`, and each `U_k`, `k != 1`,
contains at most one of them (two would put `x` in `U_k`).

(1) Suppose `V` is the union of `m <= q` proper subspaces, with `m` minimal; `m >= 2`,
and by minimality some `x` lies in `U_1` and in no other member. Take `v` outside `U_1`:
`m - 1 < q` subspaces must cover the `q` points above.

(2) Trivially `dim V >= 2`: a space of dimension at most one is not a union of proper
subspaces. By (1) no `U_i` lies in the union of the others. Fix `x` in `U_1`
and in no other member. For every `v` outside `U_1`, the `q` subspaces
`U_2, ..., U_{q+1}` cover the `q` points `v + lambda x`, so each `U_k`, `k >= 2`,
contains exactly one of them; hence `v` lies in `U_k + F_q x`. The complement of `U_1`
spans `V`, so `U_k + F_q x = V` and `U_k` is a hyperplane (`x` is not in `U_k`). Let
`z` lie in `U_k ∩ U_l`, `k != l`, both `>= 2`, and suppose `z` is outside `U_1`. On the
line `z + F_q x` the point `z` is the point of both `U_k` and `U_l`, and the other
`q - 1` points must be covered by the `q - 2` remaining subspaces, each containing one;
impossible. So `U_k ∩ U_l ⊆ U_1`. Every index can play the role of `1`, so every `U_i`
is a hyperplane and `U_k ∩ U_l ⊆ U_i` for all `i`, that is `U_k ∩ U_l = L`, the
intersection of all members. The `U_i` are distinct (otherwise `q` of them cover `V`),
so `L` has codimension two, and `V/L` has exactly `q + 1` lines. The converse is clear. `[]`

**Lemma 3.2 (spaces of rank-one pairs).** Let `F` be a field, `U` an `F`-vector space,
and `T` a subspace of `U^2` such that every `(a, b)` in `T` has `a, b` linearly
dependent. Then `T ⊆ {(lambda u, mu u) : lambda, mu in F}` for some `u` in `U`, or
`T ⊆ {(gamma x, delta x) : x in U}` for some `(gamma, delta) != 0`.

*Proof.* Each nonzero element of `T` is `(gamma x, delta x)` with `(gamma, delta) != 0`
and `x != 0`; its *row* `[gamma : delta]` and its *column* `F x` are determined. If
`(gamma x, delta x)` and `(gamma' y, delta' y)` have different rows and different columns,
their sum `(gamma x + gamma' y, delta x + delta' y)` has independent components, since
the matrix of rows is invertible and `x, y` are independent. So any two nonzero
elements of `T` share the row or the column. If all rows agree, the second alternative
holds. Otherwise take `A, B` in `T` with different rows; they share a column `F x`. A
nonzero `C` in `T` with column different from `F x` would share the row with both `A`
and `B`. So every column is `F x`, the first alternative. `[]`

**Remark 3.3 (the weight is not rigid).** The weight `sum_i (|U_i| - 1)` of a cover of
`V` by subspaces is at least `|V| - 1`, with equality iff the `U_i \ {0}` are pairwise
disjoint. A pencil has weight `|V| - 1 + q^{d-1} - q`, `d = dim V`; the partition of
`V` into its `(q^d - 1)/(q - 1)` lines has weight exactly `|V| - 1`. So among covers the
minimal number of members forces a pencil, the minimal weight does not (for `d >= 3`).
In the language of [W21-E] Theorem 2.1, every partition of a window by the subgroups of
the places meeting it is an equality case of the first-moment criterion, and the
covering model realizes the partition into lines inside a failure (Proposition 5.1).

## 4. Pencils of places

In this section `S` is a simple module with `End_R(S) = F_q`, that is, the central
subfield `F_q` maps onto `End_R(S)` (equivalently `|End_R(S)| = q`), and
`pi = (phi_1, phi_2) : N -> S^2` is onto with kernel `Y`. The maximal submodules
containing `Y` are the kernels `N_{(alpha:beta)}` of `alpha phi_1 + beta phi_2`,
`(alpha : beta)` in
`P^1(F_q)` ([W21-E] Remark 2.2(a)): the *pencil of places over `Y`*. Write
`X_{(alpha:beta)}` for their subgroups, `X_Y = pi^{-1}(S[t]^2)` for the intersection of
these subgroups, and `c_Y(y) = (phi_1(y) t, phi_2(y) t)` in `(St)^2`, an `F_q`-linear
map. Since `alpha` and `beta` commute with the action of `R`, `y` lies in
`X_{(alpha:beta)}` iff `alpha phi_1(y) t + beta phi_2(y) t = 0`.

**Proposition 4.1 (two-dimensional windows).** For a window `W` of dimension two the
following are equivalent.

(i) `W` lies in the union of the `q + 1` subgroups `X_{(alpha:beta)}`, and no place over
`Y` contains `W`.

(ii) `c_Y` is injective on `W` and `c_Y(W) = {(lambda s, mu s) : lambda, mu in F_q}` for
some `s != 0` in `St`.

Then the lines of `W` and the places over `Y` correspond bijectively, each place meeting
`W` in exactly one line.

*Proof.* (ii) ⇒ (i): take `h_1, h_2` in `W` with `c_Y(h_1) = (s, 0)` and
`c_Y(h_2) = (0, s)`. Then `lambda h_1 + mu h_2` lies in `X_{(alpha:beta)}` iff
`(alpha lambda + beta mu) s = 0`, iff `alpha lambda + beta mu = 0`: one place per line
and one line per place. (i) ⇒ (ii): every `c_Y(y)` has `F_q`-dependent components, so
Lemma 3.2 applies to `c_Y(W)`. In its second alternative every `c_Y(y)` is
`(gamma x, delta x)`, and the place `(delta : -gamma)` contains `W`. So
`c_Y(W) ⊆ {(lambda s, mu s)}` with `s != 0` (if `c_Y(W) = 0`, every place over `Y`
contains `W`). If `c_Y(W)` were the line through `(lambda s, mu s)`, the place
`(mu : -lambda)` would contain `W`. So `c_Y(W)` has dimension two and `c_Y` is injective
on `W`. `[]`

**Corollary 4.2 (pencil windows exist whether or not C holds).** If `N` has a quotient
isomorphic to `S^2` with `End(S) = F_q`, then for every `d >= 2` there is a window of
dimension `d` covered by the pencil of places over the kernel, none of which contains
it. No element `h` of such a window has `htR = N`.

*Proof.* `St != 0` (Lemma 2.0(2)); take `a` in `S` with `at = s != 0`, and `h_1, h_2`
with `pi(h_1) = (a, 0)`, `pi(h_2) = (0, a)`. `Y` is a nonzero submodule (`N` has infinite
length), hence infinite, and `X_Y ⊇ Y`. Take any `(d - 2)`-dimensional subspace `V` of
`X_Y`; as `c_Y(V) = 0` and `c_Y` is injective on `F_q h_1 + F_q h_2`, the window
`W = V + F_q h_1 + F_q h_2` has dimension `d`. `c_Y(v + lambda h_1 + mu h_2) =
(lambda s, mu s)`, so every element of `W` lies in some place over `Y`, and the place
`(alpha : beta)` contains `h_1` only if `alpha = 0` and `h_2` only if `beta = 0`. The
last sentence is [W21-E] Lemma 2.0. `[]`

**Lemma 4.3 (pencils are a property of `N`).** Fix a simple module `S`. The following
are equivalent: (i) `N` has a quotient isomorphic to `S^2`; (ii) for some `h` with
`ht != 0`, `N/htR` has a quotient isomorphic to `S^2`. If `End(S) = F_q` they are
equivalent to (iii) some two-dimensional window is covered by a pencil of places of type
`S`, none of which contains it.

*Proof.* (ii) ⇒ (i) by composition. (i) ⇒ (ii): if `N_j != N_k` have quotients
isomorphic to `S` and `N/(N_j ∩ N_k)` is isomorphic to `S^2`, take `h` in the nonzero
submodule `M = N_j ∩ N_k` with `ht != 0`, which exists because `M = MtR` (Lemma
2.0(2)); then `htR ⊆ N_j ∩ N_k`. (iii) ⇒ (i) by definition, (i) ⇒ (iii) by Corollary
4.2. `[]`

**Lemma 4.4 (mixed covers of a plane).** Assume `End(S) = F_q` for every simple
quotient of `N`. Let `W` be a window of dimension two contained in no `X_j`, and choose
for each of its `q + 1` lines `l` a place `j(l)` with `l ⊆ X_{j(l)}`. These places are
pairwise distinct. Let `Y` be the intersection of the `N_{j(l)}` and `delta` the length
of `N/Y`. Then `delta >= 2`, and `delta = 2` iff the `j(l)` are the pencil of places over
`Y`; in that case Proposition 4.1(ii) holds.

*Proof.* A place meets `W` in a proper subspace, so in at most one line; hence the
`j(l)` are distinct. For each type `S` let `Phi_S` be the span in `Hom(N, S)` of the
maps with kernel `N_{j(l)}` of type `S`. Then `N/Y` is isomorphic to the sum of the
`S^{dim Phi_S}`: for a basis `phi_1, ..., phi_n` of `Phi_S` the values `phi_i(m_0)` are
independent (a relation among them is a relation among the `phi_i`, as `N = m_0 R`), so
`N -> S^n` is onto by (F2), and the types are combined by the componentwise argument in
the proof of Theorem 2.2(2). So `delta = sum_S dim Phi_S`. `delta = 1` would give a
single place. If `delta = 2` with two types, there are two places, fewer than
`q + 1 >= 3`. If `delta = 2` with one type, the
`q + 1` distinct places are points of `P(Phi_S)`, which has `q + 1` points: all of them.
Conversely a pencil has `delta = 2`. `[]`

## 5. Three regimes in the examples

**5.1 The commutative toy.** `R = F_p[x]`, `N = R`, `t = x^p - x`: `X_{(x - a)} = N` for
`a` in `F_p`, so one place contains every window. The toy violates `RtR = R`, and
[W21-E] Lemma 2.0 (every `X_j` proper) needs simplicity.

**5.2 The covering model.** Let `p >= 3`, `K` algebraically closed of characteristic `p`,
and `B`, `O`, `N = O`, `t = u - z`, `m_a`, `S_a = K` as in [W21-D] Section 3, with
`f·t = f^p - fz`. The places of `N` are the `m_a`, `a` in `K^x`, the `S_a` are pairwise
non-isomorphic with `End_B(S_a) = F_p`, `Hom_B(N, S_a) = F_p ev_a`, and `f·t` lies in
`m_a` iff `ev_a(f)^p = a ev_a(f)` ([W21-D] Theorem 3.2(4),(5), Corollary 3.3). C fails:
`ftB != N` for every `f` ([W21-D] Theorem 3.2(6)).

**Proposition 5.1 (private places).** Let `W` be a finite `F_p`-subspace of the
constants `K ⊆ O`, of dimension `d >= 1`. For nonzero `f` in `W` put `a(f) = f^{p-1}`.

1. A place `m_a` meets `W` nontrivially iff `a = a(f)` for some nonzero `f` in `W`, and
   `W ∩ X_{a(f)} = F_p f`.
2. `a(f) = a(g)` iff `F_p f = F_p g`. So the places meeting `W` correspond bijectively
   to the lines of `W`, are pairwise non-isomorphic, each has rank `d - 1` on `W`, and
   the first moment of `W` is `|W| - 1`: the cover is the partition of `W` into lines.
3. `N` has no quotient isomorphic to `S^2` for any simple `S`; so no window of `N` is
   covered by a pencil of places.

*Proof.* For a constant `g`, `ev_a(g·t) = g^p - ag`, which vanishes iff `g = 0` or
`a = g^{p-1}`. For `a = f^{p-1}` and `g != 0`: `g^{p-1} = f^{p-1}` iff `(g/f)^{p-1} = 1`
iff `g/f` lies in `F_p^x`, the roots of `X^{p-1} - 1` in the field `K`. This gives (1)
and (2); the rank is `d - 1` because `|W ∩ X_a| = p`, and the first moment is
`(p - 1)(p^d - 1)/(p - 1)`. (3) Every simple quotient of `N` is some `S_a` and
`Hom_B(N, S_a)` has dimension one over `End(S_a)`. `[]`

**Proposition 5.2 (the data of Section 2 in the model).** In the model, with
`P_B = {b in B : b tB ⊆ tB}`: `BtB = B`, so Theorem 2.1(1)-(3) hold verbatim, and so does
Theorem 2.1(4); for every `h_1 != 0` there is `h_2` with `N = h_1 tB + h_2 tB`, so `N`
is generated over `P_B` by two elements (for instance by `1` and any `lambda` in
`K \ F_p`); for every finite set `Pi` of places and every `d` there is a window of
dimension `d` meeting no `X_a`, `a` in `Pi`; and every nonzero `f` lies in finitely many
`X_a`. So the shape of Corollary 2.3 occurs in a failure without any quotient `S^2`.

*Proof.* `t` is full ([W21-D] Theorem 3.2(2)), that is `BtB = B`, and Theorem 2.1(1)-(3)
use nothing else. In Theorem 2.1(4) the first sentence holds by Lemma 2.0(3), and the
proof of the second uses only that `B` is Dedekind-finite, which holds in a domain
(`ab = 1` gives `a(ba - 1) = 0`). Generation: by [W21-D] Theorem 3.2(4) the submodules
are `0` and the radical ideals `J_Z`, `Z` finite, and the submodule generated by `g != 0`
is `J_Z` for `Z` the finite zero set of `g` in `K^x`. Every `h_1 != 0` has
`h_1·t != 0` (see the finite-type step below), so `h_1·tB = J_Z` with `Z` the finite zero
set of `h_1·t`. Choose `c` in `K^x` with `c^{p-1}` not in `Z` (`K` is infinite). Then
`c·t = c(c^{p-1} - z)` vanishes only at `a = c^{p-1}`, so `c·tB = m_{c^{p-1}}`; `J_Z` is
not contained in it ([W21-D] Lemma 3.1(3)), so `J_Z + m_{c^{p-1}} = O` and `h_2 = c`
works. For `h_1 = 1`: `1·t = 1 - z` vanishes only at `a = 1`, and `lambda·t =
lambda(lambda^{p-1} - z)` only at `a = lambda^{p-1} != 1`, so `1·tB + lambda·tB = m_1 +
m_{lambda^{p-1}} = O`; and `htB ⊆ hP_B`. Avoidance: the proof of Theorem 2.2(2) uses
Theorem 2.1(1) and (2), the action of the central field `F_p`, and that each `Ŝ_a` is
infinite-dimensional over `End(S_a) = F_p`; here `S_a[t]` has `p` elements and `K` is
infinite. Finite type: `f·t != 0` for `f != 0` (otherwise `f^{p-1} = z` is a unit, so
`f = c z^gamma` by [W21-D] Lemma 3.1(1) and `(p - 1) gamma = 1`, impossible in
`Z[1/p]`), and [W21-D] Corollary 3.3 applied to the nonzero element `f·t` puts it in
only finitely many `m_a`; `f` lies in `X_a` iff `f·t` lies in `m_a`. `[]`

**5.3 `R_P` at the anchor `w - 1`, `Delta = 1`.** With the notation of [W21-E] Sections
3 and 4, let `t` lie in `C_0` with `nu_0(t) = 1` (for instance `t = u_1 - 1`, [W21-E]
Lemma 4.2(2)) and `W = W_{2,B} = F_p u^b + F_p z u^b`. By [W21-E] Theorem 4.1(f) and its
proof, exactly `p + 1` places meet `W`, each in one line, and the first moment is
`|W| - 1`: the polynomial places `(z - lambda)T`, `lambda` in `F_p^x`, and the point
places `oT`, `z oT`, which have the common type `S_O` ([W21-E] Lemma 3.2(e)). No
polynomial place has type `S_O`: an isomorphism of `R`-modules is `C`-linear, every
element of `S_O` has a nonzero annihilator in `C` (a finite sum of degree summands is
killed by a product of the ideals `theta^{-k}(I_O)`), while the class of `1` in
`N/(z - lambda)T` has annihilator `(z - lambda)T ∩ C = 0` in `C` ([W21-E] Section 3, the
remark after (R5)). So the exact cover of `W` uses at least two types and is not a
pencil of places. Here C holds ([W21-E] Theorem 4.1(g); ledger PR-27, PR-49).

*A quotient `S_O^2` where C holds.* Take `t = u_1 - 1` and `o = (u_1 - 1, u_2 - 1)`,
the only maximal `alpha`-stable ideal of `C_0` containing `t` ([W21-E] Lemma 4.2(2)).
Since `C_0/o = F_p`, the ideal `oC = I_O` is maximal in `C` ([W21-E] Lemma 3.3(c)), and
`C/I_O` is the field `K_P = F_p(mu_1, mu_2)` (called `K` in [W21-E]). The places
`oT != z oT` have type `S_O` ([W21-E] Lemma 3.2(e)), so `N/(oT ∩ z oT)` is isomorphic
to `S_O^2`. Moreover `End_R(S_O) = F_p`. Indeed `S_O` is generated by the class `s_*` of
`1`, which is killed by `w - 1` (as `N = R/(w - 1)R`) and by `I_O`; an endomorphism is
determined by the image `s = sum_k z^k s_k` of `s_*`, and `s(w - 1) = 0`, `s I_O = 0`.
For `k != 0`, `I_O + theta^{-k}(I_O) = C` (proof of [W21-E] Lemma 3.2(e)), so
`s_k I_O ⊆ theta^{-k}(I_O)` forces `s_k = 0`; thus `s = s_0` lies in `C/I_O = K_P`, and
`sw = s` says that `s_0` is fixed by the automorphism induced by `alpha` (proof of
[W21-E] Lemma 3.2(b)). So `End(S_O)` maps injectively into `K_P^alpha ⊆ Frac(C)^alpha =
F_p` ([W21-E] (R2)) and contains the centre `F_p`. By Corollary 4.2, `N` contains pencil
windows of every dimension, while C holds at `(N, t)` ([W21-E] Theorem 4.1(g)).

**Corollary 5.3 (what the window data cannot give).** In the covering model, for the
fixed pair `(N, t)`: C fails, the conclusions of Theorems 2.1 and 2.2 hold over `P_B`
(Proposition 5.2), the dimension-one lemma list holds for the subquotients of `N`, read
with full tails and full annihilators ([W21-D] Proposition 3.4), `B` is an Ore domain
with centre `F_p` whose relevant endomorphism rings are `F_p` ([W21-D] Remark 3.5(iv)),
and `N` has no quotient `S^2` (Proposition 5.1). Hence the implication

    C fails at (N, t)  ⇒  N has a quotient isomorphic to S^2

(equivalently, by Lemma 4.3, "some window is covered by a pencil of places") cannot be
derived from those properties together with Sections 3 and 4. A derivation must use a
hypothesis the model violates: simplicity of `R` (the simple quotients `S_a` are not
faithful: `m_a B` kills `S_a`) or ACC on right ideals of `R`.

*Proof.* A derivation from properties that hold in the model would yield a quotient
`S^2` of the model's `N`. `[]`

## 6. The suggested route, and the first gap

*Step (1).* Lemma 3.1 is the available rigidity: it concerns the number of members of a
cover. Rigidity for the weight, which is what the first moment measures, is false
(Remark 3.3), and the partition into lines occurs inside a failure (Proposition 5.1).
On a two-dimensional window that is contained in no `X_j` and has no generator, step (1)
is automatic: each line lies in some place and each place meets the window in at most one
line, so one place per line gives `q + 1` subgroups covering the window, which by Lemma
3.1 are its `q + 1` lines.

*Step (2).* A cover of a two-dimensional window by a pencil of places is equivalent to
the rank-two window map of Proposition 4.1, and such windows exist in every dimension as
soon as `N` has a quotient `S^2`, whether or not C holds (Corollary 4.2). Their existence
is a property of `N` alone, independent of `t` (Lemma 4.3). When every simple quotient of
`N` has endomorphism ring `F_q`, every other cover of a plane by one place per line has a
top of length at least three (Lemma 4.4), and such mixed
exact covers occur where C holds (Section 5.3). Whether a failure forces a quotient `S^2`
at all is not decided by the window data (Corollary 5.3).

*Step (3).* (a) No finite set of places, hence no finite set of pencils, covers `N`, and
for every finite set of places there are windows of every dimension that it does not
meet (Theorem 2.2(2)); so "compatibility across windows" cannot be realized by finitely
many quotients `S^2`. (b) The only action of the tail that a place carries is the zero
action on the `P_t`-module `X_j/N_j`, present at every place of every module (Remark
2.4). (c) At a finite centre `F_q`, [W22-C] Lemma 6.1 turns an `R`-linear action of `h(t)`,
`h` in `F_p[x]` nonconstant, on a nonzero module into `h(t)` central, that is `h(t)` in
`F_q`, so
the target of step (3) is the statement that a failure forces `t` to be algebraic over
the centre (in a domain: a unit). The data of Corollary 2.3 hold in the covering model
(Proposition 5.2), where `B` is a domain and `t` is not a unit ([W22-C] Proposition
2.2(1)), hence not algebraic over `F_p`; so this target is not a consequence of them
either.

**First gap.** The first unsupported implication on the route is step (2):

> Let `R` be simple and right Noetherian with finite centre `F_q`, `N` cyclic,
> 1-critical and Goldie-torsion with all endomorphism rings of simple subquotients
> equal to `F_q`, and `t != 0`. If C fails at `(N, t)`, then `N` has a quotient
> isomorphic to `S^2` for some simple `S`.

Its analogue without simplicity and right Noetherianity fails in the covering model, so
a proof needs simplicity or right Noetherianity of `R` (Corollary 5.3). It would not
suffice: its conclusion also holds where C holds (Section 5.3: at `R_P`, `w - 1`,
`t = u_1 - 1`, the module `N` has the quotient `S_O^2` with `End(S_O) = F_p`, so pencil
windows exist there by Corollary 4.2), and step (3) then needs a mechanism producing an
`R`-linear structure from infinitely many pencils, for which the data of this note supply
none. Inside the standing class with finite endomorphism rings, the exact form of C that
survives is Corollary 2.3: a two-generated, locally cyclic `P_t`-module of finite type of
the form `R/I` must be cyclic.

## 7. Non-claims

- C, G1, G2 and G3 are not proved in any case in which they were open; no counterexample
  is given; no simple ring with a failure is known.
- Theorems 2.1 and 2.2 reformulate C; they do not reduce it. Lemma 3.1(1) is well known;
  no novelty is claimed for Lemma 3.1(2) either (covers by `q + 1` subspaces may be
  classical; no attribution search was done); Lemma 3.2 is elementary linear algebra.
- It is not shown that a failure of C has no quotient `S^2`, nor that every 1-critical
  module in the standing class has one; Corollary 5.3 only says that window data cannot
  derive this.
- Remark 2.5 is orientation; no statement of the note depends on it, and no class group
  of `P_t` is defined.
- Right Noetherianity of `P_t` is not used and not claimed.
- The checker verifies finite instances (Lemma 3.1 for covers by distinct nonzero
  subspaces, prime `q` only, `(q, d)` in
  `{(2,2), (2,3), (2,4), (3,2), (3,3), (5,2)}`, Lemma 3.2 and the linear core of
  Proposition 4.1 for small `q` and `dim U`, Proposition 5.1 for windows of constants in
  fields of order `p^k`, `p = 3, 5, 7`, `k <= 3`, and the arithmetic of Remark 2.5); it
  proves no quantified statement.

## 8. Cycle record

```text
TASK / MODE / RESULT: W23-A / DISCOVER / reformulation over the idealizer and
  route-changing obstruction; C not proved in an open case, no counterexample.
CLAIM AND SCOPE:
  T2.1 (any ring, RtR = R, N finitely generated): the X_j are exactly the maximal
    P_t-submodules of N, End_P(S/S[t]) = End_R(S), types correspond; C iff N cyclic over
    P_t; N = R/I over P_t, R projective over P_t and cyclic iff t is a unit (R right
    Noetherian).
  T2.2 (standing class): N two-generated over P_t; windows of every dimension avoiding
    any finite set of places; finite type with finite endomorphism rings.
  L3.1: q+1 covers are pencils; R3.3: weight rigidity fails (line partitions).
  P4.1, C4.2, L4.3, L4.4: pencil of places iff window map with image F_q^2 (x) s; such
    windows exist in every dimension whenever N has a quotient S^2, independently of C;
    mixed plane covers have a top of length >= 3.
  P5.1, P5.2, C5.3: covering model: private places partition windows of constants, no
    quotient S^2, all data of Section 2 hold; R_P at w-1, Delta = 1: mixed exact cover,
    and for t = u_1 - 1 a quotient S_O^2 with End(S_O) = F_p while C holds.
EVIDENCE: proofs in this note; research/lane_W23_A_check.py (finite instances).
FIRST GAP: C fails at (N, t) in the standing class with all End = F_q => N has a quotient
  S^2 (its analogue without simplicity and right Noetherianity fails in the covering
  model; needs simplicity or ACC on right ideals of R), and even then no mechanism from
  pencils to an R-linear h(t) (= t algebraic over F_q).
SURVIVING CONDITIONAL SUFFIX: Corollary 2.3, inside the standing class with finite
  endomorphism rings (C iff the two-generated, locally cyclic, finite-type P_t-module
  R/I is cyclic); Proposition 4.1 for any module with a quotient S^2.
NON-CLAIMS: Section 7.
LEDGER: nearest rows SJ-15, SJ-16, SJ-18, SJ-19, CF-43, CF-53, BD-20, EQ-12, DI-52.
NEXT DISTINCT ACTION: decide whether simplicity forces a quotient S^2 on a 1-critical
  cyclic Goldie-torsion module with all endomorphism rings F_p (testbed of CF-16), or
  find a scalar-place module there; separately, look for an invariant of P_t-modules
  whose vanishing is the cyclicity of R/I.
```
