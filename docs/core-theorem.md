# Theorem A: affine generation over simple Noetherian rings with infinite centre

Canonical core write-up (INTEGRATE, task L0-core-consolidation, 1 November 2026).
Base inspected: `generalized-stafford` at `898aa2900f94a8d725a624d57c9f172813f54ad6`; audited at `acf37eeaa96dd2338e959badd57211c7a48000b4`.
This note adds no mathematical claim beyond the cited repository notes; the
dependency list (Section 10) maps every numbered item to its source. It is a
written proof with scoped model reviews of its sources. It is not human-reviewed,
not formally verified in this form, and makes no novelty or priority claim.

Independent proof-audits at acf37eea: Sections 0-5 PASS, Sections 6-8 PASS (Sections 9-10 are scope and dependency lists, not audited); presentation fixes from both audits applied, no statement changed. Section 7 Nagata row corrected and split on 1 November 2026 after the audited W4-C result (applications table only; no theorem statement changed). Citation numbers marked "to be verified" are unchecked.

Paper scope (2 November 2026): the paper in `generalized-stafford-paper` states
Theorem A', Theorem A, Corollary B (its conclusion for every regular `d`),
C.1, C.2 and the applications. The dimension part of Corollary B
(`delta(d)` finite under (H_omega)) appears there as the known result
McConnell-Robson 6.3.9, and (C.3) is outside the paper's scope; both remain
proved here.

---

## 0. Conventions

C1. Rings are associative, unital and nonzero. Modules are **right** modules.
"Finite" means finitely generated. Products are always read in the displayed
order; `xR` is a right ideal, `RxR` a two-sided ideal.

C2. An element `d` is **regular** if it is two-sided regular: `dx = 0 => x = 0`
and `xd = 0 => x = 0`. `S` denotes the set of regular elements.

C3. `Kdim` is right Gabriel--Rentschler (deviation) dimension: for `alpha >= 0`, `Kdim M <= alpha`
iff for every descending chain `M_0 >= M_1 >= ...` all but finitely many
factors `M_i/M_{i+1}` have `Kdim < alpha`. `Kdim M = -1` iff `M = 0`. Every Noetherian module has `Kdim` ([MR] 6.2.3), so (N) makes `Kdim` defined. For a regular
`d`, put `delta(d) = Kdim(R/dR)`.

C4. A module `M` is **Goldie-torsion** if every `m` in `M` has `ms = 0` for some
`s` in `S`. `T` denotes the full subcategory of Goldie-torsion modules.

C5. Named hypotheses on `R`:

| Name | Statement |
| --- | --- |
| (S) | `R` is simple |
| (N) | `R` is right Noetherian |
| (Z) | the centre `k = Z(R)` is infinite |
| (Fin_I) | `Kdim(R/I)` is a finite integer (`>= -1`) |
| (Reg_I) | the right ideal `I` contains a regular element |
| (H_all) | `delta(d)` is a finite integer for every regular `d` |
| (H_omega) | `Kdim R <= omega` |

Under (S), `Z(R)` is a field: a nonzero central `z` generates the two-sided ideal
`zR = R`, so `z` is a unit and `z^{-1}` is central. Thus (Z) is the same as
"`R` contains an infinite central field", and we use `k = Z(R)` throughout.

---

## 1. Statements

**Theorem A' (fixed ideal).** Assume (S), (N), (Z). Let `I` be a right ideal with
(Reg_I) and (Fin_I). Then for every `x` in `R` and every nonzero `t` in `R`
there is `H` in `R` with

    I + (x + H t) R = R.                                             (A')

**Theorem A (fixed anchor).** Assume (S), (N), (Z). Let `d` be regular with
`delta(d)` a finite integer. For every `a != 0` (possibly singular) and every
`B` there are `H, U, V` with

    1 = d U + (B + H a) d V.                                         (A)

*Proof of A from A'.* Put `I = dR`; it satisfies (Reg_I) and (Fin_I). Put
`x = Bd`, `t = ad`; `t != 0` because `a != 0` and `d` is regular (C2). Then

    I + (x + H t) R = dR + (Bd + H a d) R = dR + (B + H a) d R,

so (A') gives `1 = dU + (B + Ha) dV`. `[]`

Thus there is **one** induction, the one proving A' (Section 4).

**Corollary B.** Under (H_omega): `delta(d)` is a finite integer for
every regular `d`, and (Fin_I) holds for every right ideal `I` with (Reg_I).
Hence, with (S), (N), (Z), (A) holds for every regular `d` and (A') for every `I` with (Reg_I).

**Corollary C (modules).** Assume (S), (N), (Z).

* (C.1) Let `M` be a finite Goldie-torsion module with `Kdim M` a finite integer.
  For every `x` in `M` and every `t != 0` in `R` there is `h` in `M` with
  `M = (x + h t) R`. Under (H_all) (in particular under (H_omega)) the dimension
  hypothesis holds for every finite Goldie-torsion `M`.
* (C.2) Assume (H_all). Every right ideal `I` is two-generated. More precisely,
  if `a` in `I` satisfies `aQ = IQ` (`Q` the classical right quotient ring), then
  for every `y` in `I` and `t != 0` there is `h` in `I` with `I = aR + (y + h t)R`.
* (C.3) Assume (H_all). Write `Q = M_s(D)` and, for finite `M`,
  `rho(M) = length_Q(M (x)_R Q) / s` (normalized Goldie rank). Then

        ceil(rho(M)) <= mu_R(M) <= floor(rho(M)) + 1,

  where `mu_R` is the minimal number of generators. The lower bound uses only
  (S),(N) via Goldie's theorem (R prime, so `Q = M_s(D)`).

Opposite-side statements (left ideals, left modules) require the same
hypotheses for `R^op`; they are remarks, not consequences of the right-handed
hypotheses (Section 6, Remark 6.5).

---

## 2. Imported inputs

Each input is classical; we state exactly what is used.

**I1 (Goldie).** Under (S),(N), `R` is prime right Noetherian, hence right Goldie.
Used: (a) `S` is a right Ore set: for `r` in `R`, `s` in `S` there are `r_1` in `R`,
`s_1` in `S` with `r s_1 = s r_1`; (b) the classical right quotient ring
`Q = R S^{-1}` exists, every element is `r s^{-1}`, and `Q = M_s(D)` is simple
Artinian. Consequences used: finitely many Goldie-torsion elements have a common
regular right annihilator; `T` is closed under submodules, quotients, extensions
and direct sums; if `I` has (Reg_I) then `R/I` is in `T`, hence for every `f`
there is `b` in `S` with `fb` in `I`; `m (x) 1 = 0` in `M (x)_R Q` iff `ms = 0` for
some `s` in `S`, and `Q` is flat as a left `R`-module.
Reference: Goldie, Proc. LMS (3) 8 (1958) (prime case); Goldie, Proc. LMS (3) 10 (1960); McConnell--Robson [MR], Ch. 2 (§2.1, §2.3).

**I2 (Gabriel quotients inside T).** `T` is a Grothendieck category. For each
integer `e >= 0`, let `T_{<e}` be the class of modules in `T` all of whose finite
submodules have `Kdim < e` (so `T_{<0} = 0`). It is localizing in `T` (closed
under subobjects, quotients, extensions, direct sums; extension closure uses (N)).
Let `F_e : T -> C_e = T / T_{<e}` be the exact quotient and `G_e : C_e -> T` its
fully faithful right adjoint. Used: `ker F_e = T_{<e}`; every subobject of `F_e(X)` is `F_e(X')` for a submodule `X'` of `X`; `F_e` exact; counit `F_e G_e -> id` an
isomorphism; triangle identity `eps_{F X} o F_e(eta_X) = id`; the unit
`eta_X : X -> G_e F_e X` has kernel in `T_{<e}`; `Hom_T(Y, G_e V) = 0` for `Y` in
`T_{<e}`. No functor `F_e` is applied to `R`.
Reference: Gabriel, *Des catégories abéliennes*, Bull. SMF 90 (1962), Ch. III
§1 Prop. 1, §2 Props. 2--3, §4 Props. 8--9; Robson, LNM 545 (1976), p. 162
(class `C_alpha`, after Gordon--Robson).

**I3 (finite top strata).** For a finite `X` in `T` with `Kdim X <= e`:

    F_e(X) has finite length;      F_e(X) = 0  iff  Kdim X < e.        (2.1)

The second clause is the definition of `T_{<e}` for finite `X`. The first follows
from a finite filtration of `X` with critical factors (finite by (N)): factors of
dimension `< e` die, and `F_e` of an `e`-critical factor is simple (every nonzero
submodule has quotient of dimension `< e`, and subobjects of `F_e(C)` lift).
Reference: Gordon--Robson, Mem. AMS 133 (1973); Robson (1976), Thm 4.3, p. 166;
[MR] Lemma 6.2.10 (critical submodules) and §6.1 (exactness:
`Kdim B = max(Kdim A, Kdim C)` for `0 -> A -> B -> C -> 0`).

**I4 (linear algebra over a division ring).** For a division ring `E`: injective
`E`-linear maps from finite-dimensional spaces have `E`-linear retractions;
surjections onto finite-dimensional spaces have sections; eigenvectors of one
`E`-linear endomorphism for pairwise distinct **central** eigenvalues are
linearly independent.

**I5 (Wedderburn--Artin, Morita).** Right ideals of `M_s(D)` are `eQ` with `e`
idempotent; a semisimple `Q`-module of length `l` needs exactly `ceil(l/s)`
generators. Morita equivalence `Mod-R ~ Mod-M_q(R)` preserves submodule
lattices, hence `Kdim`.

---

## 3. Germs and source selection

Fix `e >= 0`. For `V` in `C_e`, a **germ** of `V` is an element `w` of the
`R`-module `G_e(V)`. It is **epic** if the composite
`F_e(wR) -> F_e G_e V ~= V` is an epimorphism.

**Lemma 3.1 (unit germs).** Let `X = R/K` be in `T` and `q_K = eta_X(1 + K)`.
For `r` in `R`, the germ `q_K r` of `F_e X` is epic iff `F_e(R/(K + rR)) = 0`.
In particular `q_K` is epic.

*Proof.* `q_K r R = eta_X(Y)` with `Y = (rR + K)/K`. Since `ker eta_X` is in `T_{<e}`,
`F_e(Y) ~= F_e(eta_X Y)`, and by the triangle identity the composite
`F_e(Y) -> F_e(X)` is `F_e` of the inclusion. It is epic iff its cokernel
`F_e(X/Y) = F_e(R/(K + rR))` vanishes (exactness). `[]`

Let `V` have finite length, `Q_1` a simple object of `C_e`, `E = End(Q_1)`
(a division ring). `E` acts on `G_e(Q_1)` from the left by `G_e`, commuting with
the right `R`-action. For a germ `w` of `V` define the left `E`-linear map

    P_w : Hom(V, Q_1) -> G_e(Q_1),     P_w(h) = G_e(h)(w).

`Hom(V, Q_1)` is finite-dimensional over `E`, and `P_{w+w'} = P_w + P_{w'}`,
`P_{wr}(h) = P_w(h) r`.

**Central scalars.** For `lambda` in `k`, right multiplication by `lambda` on
`G_e(Q_1)` is `R`-linear, hence equals `G_e(phi_lambda)` for a unique
`phi_lambda` in `E`; `phi_lambda` commutes with `E`, and `lambda -> phi_lambda`
is an injective ring map `k -> Z(E)`. Hence `P_w(h) lambda = phi_lambda P_w(h)`
and `w lambda` is again a germ. **[E1: centrality of lambda.]**

**Lemma 3.2 (epic criterion).** A germ `w` of finite-length `V` is epic iff
`P_w` is injective for every simple `Q_1` (it suffices to take one
representative of each of the finitely many composition types of `V`).

*Proof.* If `w` is not epic, the proper image has a simple quotient `h : V -> Q_1`,
`h != 0`, killing it. The image of `wR` in `G_e(Q_1)` under `G_e(h)` has zero
`F_e`-image, so lies in `T_{<e}`, so is zero (I2): `P_w(h) = 0`. Conversely if `w`
is epic and `P_w(h) = 0`, then `h o (F_e(wR) -> V) = 0` with the second map epic,
so `h = 0`. If `Q_1` is not a composition type of `V`, then `Hom(V, Q_1) = 0`, so `P_w` is trivially injective; this justifies restricting to the finitely many composition types. `[]`

**Lemma 3.3 (pencils).** Let `X, Y` be left `E`-spaces, `dim_E X < infinity`,
`P, P' : X -> Y` `E`-linear, `P` injective. Then `P + phi_lambda P'` is injective for
all but at most `dim_E X` values of `lambda` in `k`, and `P' + phi_lambda P` is
injective for all but at most `dim_E X + 1` values of `lambda` in `k`.

*Proof.* Let `rho` be a retraction of `P` (I4). If `lambda != 0` and
`(P + phi_lambda P')(x) = 0` with `x != 0`, then `rho P'(x) = -phi_lambda^{-1} x`:
`x` is an eigenvector of `rho P'` for the central eigenvalue `-phi_lambda^{-1}`.
Distinct bad `lambda` give distinct central eigenvalues, hence independent
eigenvectors (I4): at most `dim X` bad values (`lambda = 0` is good). For the
reversed pencil, `P' + phi_lambda P = phi_lambda (P + phi_{lambda^{-1}} P')` for `lambda != 0`, so at most `dim X` nonzero `lambda` are bad; allowing `lambda = 0` gives at most `dim X + 1` bad values. `[]`

**Lemma 3.4 (escape).** Assume (S),(N). Let `W` be in `T` with a left action of a
division ring `E` commuting with `R`. If `0 != g` in `W` and `0 != t'` in `R`, then
`gRt'` is not contained in any finite-dimensional `E`-subspace of `W`.

*Proof.* Suppose `gRt'` lies in the span of `w_1, ..., w_n`. By I1 there is `s`
in `S` with all `w_i s = 0`, hence `(sum e_i w_i) s = 0`, so `g R t' s = 0`. The
two-sided ideal `{y : gRy = 0}` is proper (`g != 0`), hence zero by (S). So
`t's = 0`, contradicting regularity of `s`. `[]`

**Lemma 3.5 (maximal rank).** Assume (S),(N),(Z). Let `P : X -> G_e(Q_1)` be injective
`E`-linear, `dim_E X < infinity`, `t' != 0`. Put `P_H(h) = P(h) H t'`. Then some `H`
makes `P_H` injective.

*Proof.* Each `P_H` is `E`-linear with rank `<= dim X`. Choose `H_0` of maximal
rank, `Y_0 = im P_{H_0}`, and suppose `0 != h_0` in `ker P_{H_0}`. By Lemma 3.4
(with `g = P(h_0) != 0`) choose `H_1` with `w = P(h_0) H_1 t'` not in `Y_0`. Let
`j : Y_0 -> X` be a section of `P_{H_0}` (I4); then `j(Y_0) cap E h_0 = 0`. For
`lambda != 0` reparametrize `X'' = j(Y_0) + E h_0` by
`(y, c) -> j(y) + c phi_lambda^{-1} h_0`; in these coordinates

    P_{H_0 + lambda H_1}(y, c) = y + c w + phi_lambda P(j(y)) H_1 t'.

The map `(y, c) -> y + cw` is injective since `w` is not in `Y_0`, so by Lemma 3.3
the displayed map is injective for some `lambda != 0` **[E1: infinite k]**,
giving rank `> rank P_{H_0}`, a contradiction. `[]`

A **test** is a tuple `tau = (e, V, q, z, c)`: `V` in `C_e` of finite length, `q`
an epic germ of `V`, `z` any germ of `V`, `c` in `S`. An element `f` **satisfies**
`tau` if `z + q f c` is epic.

**Lemma 3.6 (source selection).** Assume (S),(N),(Z). For every `x` in `R`,
`t != 0` and finite list of tests, some `f = x + H t` satisfies all of them.
Moreover (pencil stability): if `v` is epic in finite-length `V` and `u` is any
germ of `V`, then `v + u lambda` is epic for all but finitely many `lambda` in
`k`; in particular, if `f` satisfies a test `(e,V,q,z,c)` and `g` is in `R`, then
`f + lambda g` satisfies it for all but finitely many `lambda`.

*Proof.* Stability: by Lemma 3.2 apply Lemma 3.3 to `P_v + phi_lambda P_u` for
each of finitely many composition types; for tests note
`z + q(f + lambda g)c = (z + qfc) + (qgc) lambda` (`lambda` central) **[E1]**.
Selection: list all pairs (test `i`, composition type `Q_1` of `V_i`); for each,
`P_i = P_{q_i}` is injective (Lemma 3.2), and the requirement is injectivity of
`h -> P_{z_i'}(h) + P_i(h) H t c_i`, where `z_i' = z_i + q_i x c_i` and
`t c_i != 0` (C2). *Step 1.* Find `H_0` with all maps `h -> P_i(h) H_0 t c_i`
injective, by induction on the number of pairs: if `H'` works for the first `r`,
Lemma 3.5 gives `H''` for pair `r+1`; for `H' + lambda H''` the first `r` maps are
ordinary pencils and map `r+1` a reversed pencil (Lemma 3.3), so all but finitely
many `lambda` work **[E1]**. *Step 2.* The maps `h -> P_{z_i'}(h) + phi_lambda P_i(h) H_0 t c_i`
are reversed pencils; choose a good `lambda` **[E1]** and `H = lambda H_0`. `[]`

---

## 4. The two-call descent (proof of Theorem A')

If `I = R` take `H = 0`. Otherwise `N = Kdim(R/I)` is an integer `>= 0` by
(Fin_I), and `R/I` is in `T` by (Reg_I) and I1. For `h = 0, 1, ..., N+1` let
`P(h)` be the assertion:

> For all `x` in `R`, all `t != 0` and every finite test list `L`, there is
> `f = x + H t` satisfying `L` with `Kdim R/(I + fR) <= N - h`.

**Base `P(0)`.** Lemma 3.6 gives the tests; the bound holds since
`R/(I + fR)` is a quotient of `R/I`.

**Step `P(h) => P(h+1)`, `0 <= h <= N`.** Put `e = N - h >= 0`; fix `x, t, L`.

1. *(First call.)* By `P(h)` choose `f = x + Ht` satisfying `L`; put
   `J = I + fR`, so `Kdim R/J <= e`. If `Kdim R/J < e`, `f` proves `P(h+1)`.
   Otherwise `V_J = F_e(R/J)` has finite length (I3) and `q_J` is epic (Lemma 3.1).
2. *(Torsion equation.)* By I1 choose `b` in `S` with `fb` in `I`. Then `tb != 0`.
3. *(Second call, same `I`.)* Apply `P(h)` with offset `0`, tail `tb`, and the
   single test `(e, V_J, q_J, 0, 1)`. It returns `f_2 = H_2 t b = g b` with
   `g = H_2 t`, such that, with `Q = I + gbR`:

        Kdim R/Q <= e,        q_J g b is epic.                       (4.1)

4. *(Vanishing of the joint top.)* By Lemma 3.1, (4.1) says
   `F_e(R/(J + gbR)) = 0`. Since `I` is in `J`, `J + gbR = J + Q = Q + fR`.
   So, by Lemma 3.1 in `X = R/Q` (finite length top by I3, since `Kdim R/Q <= e` by (4.1)), the germ
   `v = q_Q f` of `F_e(R/Q)` is epic. Put `u = q_Q g`.
5. *(Good central scalar.)* By Lemma 3.6 (stability), choose `lambda` in `k`,
   `lambda != 0`, outside the finitely many exceptions for `v + u lambda` and for
   every test of `L` at `f + lambda g`. **[E1: a nonzero good central scalar exists.]**
6. *(Inclusion.)* Put `f' = f + lambda g` and `J' = I + f'R`. Then

        g b lambda = lambda g b = (f + lambda g) b - f b  in  J',          (4.2)

   because `f'b` is in `f'R` and `fb` is in `I`. Hence `gb = (g b lambda) lambda^{-1}`
   is in `J'`, so `Q` is contained in `J'`. **[E1: centrality and invertibility of lambda
   are used here; for noncentral `c` one only gets `c g b` in `J'`.]**
7. *(Drop.)* `R/J'` is a quotient of `R/Q`, so `Kdim R/J' <= e`. Since
   `q_Q f' = v + u lambda` (centrality) **[E1]** is epic, Lemma 3.1 gives
   `F_e(R/(Q + f'R)) = F_e(R/J') = 0`, so `Kdim R/J' < e`, i.e. `<= e-1 = N-(h+1)`, by (2.1).
8. *(Affine form.)* `f' = x + (H + lambda H_2) t`, and `f'` satisfies `L`.

This proves `P(h+1)`. **[E2: the count `h = 0, ..., N+1` is finite because `N` is
a finite integer.]** At `h = N+1`, `Kdim R/(I + fR) <= -1`, i.e. `I + fR = R`,
which is (A'). `[]`

*Remarks.* (i) The second call uses neither the old tests nor a new Ore
equation for an anchor; only `fb` in `I`. (ii) No primality separator and no
colon ideal is needed; Theorem A is a specialization (Section 1).

---

## 5. Where the two hypotheses enter

**E1 (infinite centre).** Used only through scalars `lambda` in `k = Z(R)`:
(a) *existence*: a NONZERO `lambda` outside a finite bad set (Lemma 3.5, Lemma 3.6
Steps 1--2, step 5 of Section 4) requires `k` infinite; (b) *centrality*: `lambda`
acts through `Z(E)` (pencils are `E`-linear; `q (lambda g) = (q g) lambda`), and
in the inclusion (4.2) `lambda` must be a central unit to conclude `Q` is in `J'`.
A noncentral `c` gives only `c g b` in `J'`; the kernel of `R/J' -> R/(Q + J')`
is then not killed.

**E2 (finite dimension).** Used only for termination of the induction
`h = 0, ..., N+1` with `N = Kdim(R/I)` (and, in the corollaries, to guarantee
(Fin_I)). At a limit ordinal the second call's residual dimension is finite
but not uniformly bounded over recursive inputs; this proof says nothing there.

Every other step uses only (S), (N) and I1--I4.

---

## 6. Proofs of the corollaries

**Lemma 6.1 (dimension of principal quotients; Corollary B).** Assume (N) and
(H_omega), and let `d` be regular. If `d` is a unit, `delta(d) = -1`. Otherwise
the chain `R > dR > d^2R > ...` is strictly descending with every factor
`d^jR/d^{j+1}R ~= R/dR` (via `r -> d^j r`, injective modulo `d^{j+1}R` by left
cancellation of `d`). Strictness: `d^jR = d^{j+1}R` would give `R = dR`, so
`du = 1`, then `d(ud - 1) = 0` and `ud = 1`, making `d` a unit. By C3 applied to
this chain, `Kdim(R/dR) < omega` directly from the definition of C3 (every factor is `R/dR`), a finite integer. If `I` has (Reg_I)
with regular `s` in `I`, `R/I` is a quotient of `R/sR`, so `Kdim R/I <= delta(s)`
is finite. Hence (A) and (A') hold for all regular `d` and all `I` with (Reg_I)
under (S),(N),(Z),(H_omega). `[]`

**Lemma 6.2 (C.1).** Induct on the number `m` of generators of `M`; `m = 0` is
trivial. Let `u_1, ..., u_m` generate `M` and `K = u_1 R`, so `M/K` is generated
by `m - 1` elements. Every subquotient of `M` is in `T` and has `Kdim <= Kdim M`
(exactness, [MR] §6.1). By induction applied to `M/K` and `x + K`, there is `y`
in `M` with `M/K = (c + K)R` for `c = x + yt`, i.e. `M = cR + K`. Choose `b` in `S` with `cb = 0` (I1).
Write `K = R/I_1` via `u_1`; `I_1` has (Reg_I) (a regular annihilator of `u_1` lies
in `I_1`) and (Fin_I). Theorem A' with offset `0` and tail `tb != 0` gives `H` with
`I_1 + H t b R = R`, i.e. `K = (k t b) R` for `k = u_1 H`. Put
`z = c + k t = x + (y + k) t`. Then `z b = k t b`, so `K` is in `zR`, and
`c = z - kt` is in `zR + K = zR`; hence `M = zR`. Under (H_all), a finite
`M` in `T` with generators killed by regular `d_i` is a quotient of
`direct sum R/d_iR`, so `Kdim M <= max delta(d_i)` is finite. `[]`

(No critical filtration is needed here: any cyclic filtration works, because
Theorem A' only needs (Reg_I) and (Fin_I) for each cyclic factor.)

**Lemma 6.3 (C.2).** By I1 every element of `IQ` is `a's^{-1}` with `a'` in `I`
(common right denominator), and by I5 `IQ = eQ`; writing `e = a s^{-1}` gives
`a` in `I` with `aQ = IQ`. For such `a` and `y` in `I`: `y = a r s^{-1}` in `Q`,
so `ys = ar` in `aR`; thus `I/aR` is finite (by (N)) and Goldie-torsion. By
Lemma 6.2 (with (H_all)), `I/aR = (y + ht + aR)R` for some `h` in `I`, i.e.
`I = aR + (y + h t)R`. `[]`

**Lemma 6.4 (C.3).** *Lower bound.* If `m` elements generate `M`, then
`M_Q = M (x)_R Q` is a quotient of `Q^m`, of length `ms`, so `m >= rho(M)`.
*Upper bound, case `l = length_Q(M_Q) < s`: `M` is cyclic.* Choose orthogonal
primitive idempotents `E_1, ..., E_s` of `Q` with sum `1`, a regular `c` with all
`E_i c` in `R`, and regular `t_i` with `r_i = c^{-1} E_i t_i` in `R` (I1). Put
`f_i = E_i c` and `e_i = f_i r_i = E_i t_i`; then `f_i r_j = 0` for `i != j`,
`e_i != 0`, and `r_i Q = c^{-1}E_iQ` is simple. Choose `m_1, ..., m_l` in `M`
successively so that the `Q`-spans of `g_i = (x + m_i f_i) r_i = x r_i + m_i e_i`
are independent simple submodules of `M_Q`: if the span `U` of earlier choices is
proper and all candidates lie in `U`, then `M e_i` is in `U`, hence
`M (R e_i R) = M` is in `U` by (S), so `U = M_Q`, a contradiction; a candidate
outside `U` spans a simple module (image of `r_i Q`). After `l` choices the spans
fill `M_Q`. Put `p = x + sum_{i<=l} m_i f_i`; then `p r_i = g_i`, and
`L = sum_{i<=l} p r_i R` has `L_Q = M_Q`, so `M/L` is finite Goldie-torsion. Since
`l < s`, the index `l+1` is unused. Lemma 6.2 in `M/L` with element `p r_{l+1}`
and the nonzero, possibly singular tail `e_{l+1}` gives `h` with
`M/L = (p r_{l+1} + h e_{l+1} + L)R`. For `y = p + h f_{l+1}`:
`y r_i = p r_i` (`i <= l`) and `y r_{l+1} = p r_{l+1} + h e_{l+1}`, so `L` is in
`yR` and `yR` maps onto `M/L`: `M = yR`. (The case `l = 0` is Lemma 6.2.)
*General case (alternative, audited 2 November 2026, used by the Lean formalization).* Induction on `q`: when `l >= s`, an element `p` with `pR ~= R_R` and `l(M/pR) = l - s` exists; see [lane-C3-rank-without-morita.md](lane-C3-rank-without-morita.md). The original matrix-ring argument follows. *General case.* Let `q = floor(rho(M)) + 1` and `E = M_q(R)`. `E` satisfies
(S), (N), (Z) (`Z(E) = k I_q`) and (H_all): a regular `A` in `E` is invertible in
`M_q(Q)` (proof: if `AX = 0` with `X` in `M_q(Q)`, write `X = B(cI_q)^{-1}` with `B` in `E` and `c` in `S`; then `AB = 0`, so `B = 0` and `X = 0`; thus left multiplication by `A` is injective on the finite-length right `M_q(Q)`-module `M_q(Q)`, hence bijective, so `A` has a right inverse in `M_q(Q)` and is a unit; every element of `M_q(Q)` has the form `B(cI_q)^{-1}`, so `M_q(Q)` is the classical right quotient ring of `E`), so `R^q/AR^q` (columns) is finite Goldie-torsion over `R`, of finite
dimension, and `E/AE` corresponds to it under Morita (I5). The row module `N = M^q`
has `rho_E(N) = l/(qs) = rho(M)/q < 1`, since `M_q(Q) = M_{qs}(D)` and Morita
preserves the length of `M_Q`. By the previous case, `N = (y_1, ..., y_q) E`,
hence `M = sum y_i R`. `[]`

**Remark 6.5 (opposite side; not claimed here).** Left-ideal two-generation and
left-module cyclicity follow from the results above applied to `R^op` when `R^op`
satisfies (N),(H_all) (left Noetherian, finite left dimensions); these are not derived here from the
right hypotheses alone. Splitting `M ~= R^{r-1} (+) M_1`, stable freeness and
cancellation of rank `>= 2` are written in the repository **only for domains**
(right Ore + S1 for stable freeness; bilateral Ore and opposite S1 for splitting
and cancellation; `docs/rank-consequences.md`). For non-domain simple rings they
are not claimed in this note.

---

## 7. Applications

Each entry is a hypothesis check of (S),(N),(Z) and (H_omega) or (H_all); no new proof.

| Ring class | Why (S),(N),(Z) and finite delta hold | Reference |
| --- | --- | --- |
| Weyl algebra `A_n(k)`, char `k = 0` | Simple Noetherian domain, centre `k` (infinite), `Kdim = n` | [MR] 6.6.15; Bellamy, JLMS 113 (2026) e70373, §3 |
| `D(X)`, `X = Spec A` smooth affine irreducible, char 0 | Simple Noetherian (Bavula); centre contains `k`; order filtration with `gr = Sym_A Der_k A` commutative Noetherian of dimension `2 dim X`, so `Kdim <= 2 dim X` | `docs/applications.md` §1; Bavula arXiv:math/0504475 Thm 3.7; core-audit §2 |
| Simple algebras over an infinite field `k` with exhaustive, unital, multiplicative, nonnegative filtration and commutative Noetherian `gr` of finite Krull dimension | Filtered comparison gives (N) on both sides and `Kdim R <= Kdim gr`; `k` central; simplicity must be checked separately | `docs/core-audit-2026-10-31.md` §2 Lemma; `docs/intrinsic-finite-krull.md` §5; Ardakov thesis Thm 2.2.8(i); [MR] 1.6.9, 6.5.6, 6.4.8 (numbering to be verified) |
| Simple quotients `U(g)/J`, `g` finite-dimensional, `k` infinite | PBW: `gr = Sym(g)/gr J` commutative Noetherian, finite dimension (zero divisors in `gr` allowed); previous row | core-audit §4; idea ledger PR-15 |
| Simple filtered quantizations `U` with `gr U ~= C[X]`, `X` irreducible affine | Filtered row (row 3) with `k = C`, using a nonnegative exhaustive filtration; simplicity of `U` is a hypothesis | `docs/bellamy-consequences.md` |
| Nagata-type simple ring `S_lambda = C[theta;delta]` | Simple Noetherian, infinite central field, `Kdim S_lambda = omega` (W4-C, T2), so Corollary B applies: **inside Theorem A** | `docs/lane-W4-C-transfinite-testbed.md`; `docs/finite-data-compression-2026-10-31.md` |
| `A_1(S_lambda)` | Simple Noetherian, infinite central field, `Kdim >= omega+1`; Theorem A covers every anchor with finite `delta`; anchors with `delta = omega` such as `x` are covered only by finite-stage transfer (PR-6) | `docs/lane-W4-C-transfinite-testbed.md` |
| `A_infinity(k)` | Not Noetherian; covered only by finite-stage transfer (PR-6), outside Theorem A | `docs/finite-data-compression-2026-10-31.md` |

Division rings and simple Artinian rings with infinite centre are trivial cases
(every regular element is a unit).

---

## 8. Sharp boundaries (pointers)

* **Prime, not simple:** a nonzero proper ideal contains a regular `d` (Goldie),
  and `dU + HdV` stays in it; e.g. `k[x]`, `d = x`, `a = 1`, `B = 0`.
  `docs/sharp-affine-structural-boundary-2026-10-31.md` §1.
* **Singular anchor `d`:** in `M_3(k)`, `d = diag(1,0,0)` makes `dU + FdV` of rank
  `<= 2`. core-audit §3; `docs/applications.md` §6.
* **`a = 0`:** (A) becomes `1 = dU + BdV`; with `B = 0` it forces `d` to be a unit,
  so it fails for every regular nonunit `d`.
* **Infinite generation:** an infinite direct sum of copies of `A_1/xA_1` is
  torsion and not cyclic; `A_infinity(k)` has a non-finitely-generated right
  ideal. structural boundary §5.3.
* **Rank-one cancellation / one generator:** `I = x^2 A_1 + (xp - 1) A_1` (convention `px - xp = 1`, `p` the derivative generator) is
  nonprincipal with `I (+) A_1 ~= A_1^2`. `docs/sharp-rank-one-boundary-2026-10-31.md`.

---

## 9. Scope and non-claims

* Finite centre (removal of E1) and transfinite `delta` (removal of E2) are open;
  the unrestricted statement G3 and the universal G1, G2 are open (PLAN §1).
* No Lean verification of this consolidated text, no human review, and no
  novelty or priority claim. The categorical inputs are classical (Gabriel,
  Gordon--Robson, Robson 1976); prescribed-tail finite-length generation is in
  Stafford (1982), Prop. 1.3; Weyl two-generation is Stafford (1978), Thm 3.1.

---

## 10. Dependency list

| Item | Source note and section |
| --- | --- |
| C1--C5, centre is a field | PLAN §1 conventions; direct-quotient-descent preamble |
| Theorem A' and proof (Section 4) | `fixed-ideal-finite-dimension-2026-11-01.md` §1 (Theorem 1) |
| A from A' | new two-line specialization `I = dR, x = Bd, t = ad`; consistent with `cyclic-critical-reduction` §4 ("apply condition 2 to C = R/dR, offset Bd, tail ad") |
| I1 | `direct-quotient-descent` §1 para 1; `cyclic-critical-reduction` §4; `prime-affine-generation` §3 |
| I2 | `intrinsic-finite-krull.md` §2 (restricted to T as in direct-quotient §1) |
| I3, (2.1) | `intrinsic-finite-krull.md` §3; `cyclic-critical-reduction` §2 |
| Lemma 3.1 | `fixed-ideal-finite-dimension` §1 (unit germ epic; "F_e(R/(J+Q))=0 hence q_Q f epic") |
| Lemma 3.2 | `direct-quotient-descent` §1, criterion (3) |
| Central scalars `phi_lambda` | `direct-quotient-descent` §1 ("distinct central eigenvalues"); made explicit here |
| Lemma 3.3 | `direct-quotient-descent` §1 (pencil fact) |
| Lemma 3.4 | `direct-quotient-descent` §1 (escape); `prime-affine-generation` §1 |
| Lemma 3.5 | `direct-quotient-descent` §1 (maximal-rank argument) |
| Lemma 3.6 | `direct-quotient-descent` §1 (ordinary/reversed pencils, final offset pencil); `fixed-ideal` §1 inputs |
| Section 5 (E1, E2) | PLAN §2 |
| Lemma 6.1 (Cor. B) | `core-audit-2026-10-31.md` §3, final paragraph of proof of Theorem A |
| Lemma 6.2 (C.1) | `fixed-ideal-finite-dimension` §2 (Theorem 2), with cyclic instead of critical filtration |
| Lemma 6.3 (C.2) | `core-audit` §3 proof, part 4 (`aQ = IQ`) |
| Lemma 6.4 (C.3) | lower bound: `core-audit` §3 "Goldie-rank normalization"; upper bound: `prime-affine-generation` §3 (with `J = R`, `j = 1`) and §4 (matrix transfer) |
| Remark 6.5 | `rank-consequences.md` inventory; `generator-boundary-status-2026-11-01.md` §4 |
| Section 7 | `applications.md` §§1--2; `bellamy-consequences.md`; core-audit §§2, 4; idea ledger PR-5, PR-6, PR-15 |
| Section 8 | `sharp-affine-structural-boundary-2026-10-31.md` §§1, 5; `sharp-rank-one-boundary-2026-10-31.md`; core-audit §3 |
| Idea-ledger rows | PR-1 (Sections 3--5), PR-2 (Lemma 6.1), PR-3 (Section 4, Lemma 6.2), PR-13 (superseded on the core path by PR-3), PR-15 (Section 7); PR-4, PR-5 not used in the core path |
