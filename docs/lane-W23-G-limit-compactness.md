# Lane W23-G: diagonal scalars, ultrapowers and the zero-radical normal form at limit levels

Lane W23-G (mode DISCOVER, packet P-Dω, Cell T), 11 November 2026. Proposition 2.6, Theorem 3.2 and Corollary 3.5 passed independent audit W23-G-R. The finite-forcing and scalar qualifications appear below.

**Question.** In Cell T (infinite centre, `N = R/I` `omega`-critical), can one of
three mechanisms bound the residual dimensions that the two-call descent meets
at a limit level: (a) one central scalar chosen outside countably many finite
exceptional sets (possible when the centre is uncountable); (b) an ultrapower
or another elementary extension in which a single source has bounded residual,
transferred back through first-order statements; (c) either of these combined
with the zero-radical normal form of ledger row DI-52?

**Answer.** Not unconditionally. Each mechanism stops at an exactly identified
point, and the point is the same in all three: the bound that the descent needs
is a minimum over a whole class of sources and involves no scalar choice, and a
finite part of the avoidance type of the cocritical kernels forces it exactly
when only finitely many cocritical kernels meet the source family (Theorem 3.2);
at the bottom level this is exactly when compactness proves the bound from the
avoidance type of the maximal submodules (Corollary 3.3). That
condition is a hypothesis under which the conclusion already follows by a short
direct argument (Corollaries 3.4, 3.5), and in the normal form of a failure it
fails at the bottom level on every subfamily (Corollary 3.4). Section 5 gives the
first gap.

## 0. Results

1. **Decisive steps are scalar-free (Prop. 2.2, `k` infinite).** At a source of
   minimal residual `e >= 0`, every merge `f + lambda g` with `g in Rt` has
   residual `>= e` (or violates a test of the datum) for every `lambda in k`. The
   finite exceptional sets of the descent occur only at steps whose second source
   already has residual `<= e`; at the steps that block
   the descent the set of useful scalars is empty, not finite.
2. **What a diagonal value buys (Cor. 2.3, Lemma 2.4, Cor. 2.5).** Over an
   uncountable centre: one scalar for countably many steps that each succeed
   anyway; the Neumann criterion of DI-49 with countably many traces; and,
   when `R` has countable dimension over `k`, nothing beyond the generic point
   over a countable field of definition (DI-33). The Neumann use bounds the
   residual minima only under the counting hypothesis of DI-49 and gives no case
   of claim C beyond it, and no scalar gives a step at a source of minimal
   residual.
3. **Cell T reflects to a countable centre (Prop. 2.6).** A failure of claim C at
   an `omega`-critical module over an infinite centre gives a failure at an
   `omega`-critical module over a countable simple right Noetherian ring with
   countable infinite centre, with the same tail. So Cell T over countable
   centres implies Cell T over all infinite centres, and a diagonal argument,
   which needs an uncountable centre, can settle at most a special case.
4. **Ultrapowers (Lemma 3.1).** For a nonprincipal ultrafilter `U` on the
   natural numbers, `Z(R^U) = Z(R)^U` has at least `2^aleph_0` elements, `R` and
   `R^U` satisfy the same existential and universal statements with parameters
   from `R` (in particular claim C at fixed data, the identity of G3 at fixed
   data, and their failures), and `R^U` is not right Noetherian. The strata on
   which the merge runs are built from right Noetherianity and are not available
   in `R^U`.
5. **Finite forcing (Theorem 3.2, Cor. 3.3).** Let `k` be infinite. For every
   ordinal `e >= -1` and every source family `F = x + Nt`: finitely many conditions
   "`f` is not in `L`" (`L` an `(e+1)`-cocritical kernel) force residual `<= e` on
   `F` if and only if only finitely many `(e+1)`-cocritical kernels meet `F`. At
   `e = -1` this is exactly the condition under which compactness proves
   `G(N; x, t)` from the avoidance type of the maximal submodules, and it is the
   hypothesis of ledger row CF-34.
6. **Normal form (Cor. 3.4, Prop. 4.1).** If claim C fails at `(N, t)`, every
   subfamily `f_0 + Nt'` of `Nt` meets infinitely many maximal submodules, so
   compactness at level `-1` (Cor. 3.3) fails on every subfamily; every nonzero
   submodule `N'` fails `G` at some datum, and over an uncountable centre has at
   least `|k|` maximal submodules.
7. **A sufficient condition (Cor. 3.5).** If one integer `e` makes finitely
   many `(e+1)`-cocritical kernels meet some subfamily of every class of the
   tail-local data set `D_{x,t}`, then `G(N; x, t)` holds. This localizes the
   finite case of W21-B Prop. 5.1(b), and it is the form in which finite forcing,
   the output of mechanism (b) for the avoidance type, can feed the descent.

## 1. Conventions

`R` is a nonzero simple right Noetherian ring, `k = Z(R)` its centre (a field),
assumed infinite where stated. Modules are right modules, regular means two-sided
regular, `dim` is the right Gabriel--Rentschler dimension (`-1` for the zero
module). `I` is a right ideal containing a regular element, `N = R/I`,
`q : R -> N` the quotient map. Products keep their displayed order.

| Term | Meaning |
| --- | --- |
| datum `D = (x, t, L)` | `x in R`, `0 != t in R`, `L` a finite list of tests in the sense of [core] §3 |
| source at `D` | an element `f in x + Rt` that satisfies every test in `L` |
| residual of `f` | `dim R/(I + fR) = dim N/q(f)R` |
| `m(D)` | the least residual of a source at `D` (for `k` infinite, sources exist by [core] Lemma 3.6; the least residual is attained because ordinals are well ordered) |
| child of `f` | for a source `f` with residual `e`, `J = I + fR` and a regular `b` with `fb in I`: the datum `(0, tb, {tau_J})` with the level-`e` test `tau_J` of [TD] Thm 3.1 |
| `D_{x,t}` | the data `(x, t, L)` and `(0, ts, L)`, `s` regular, `L` with at most one test ([W13] §3) |
| `N_{n}(N)` | the `n`-cocritical kernels: submodules `L` with `dim N/L = n` and `dim N/L' < n` for every `L'` with `L ⊊ L' ⊆ N` ([W13] §1); `N_0(N)` is the set of maximal submodules |
| family | a subset `x + Nt = {x + ht : h in N}` of `N` (`x in N`, `t != 0`); a subfamily of it is `f_0 + Nt'` with `f_0` in the family and `0 != t' in Rt` |
| trace | for a family `F` and a submodule `L`, the set `F ∩ L`; `L` meets `F` if the trace is nonempty |
| `G(M; x, t)` | some `h in M` has `(x + ht)R = M` ([W21-B] §1); claim C at `(N, t)` is `G(N; 0, t)` |

Cell T: `k` infinite and `N` `omega`-critical (`dim N = omega`, every proper
quotient of finite dimension). Cited results: [core] = [core theorem](core-theorem.md)
(Lemma 3.6, Lemma 6.2); [TD] = [transfinite descent](transfinite-descent-2026-11-01.md)
(§2, Thm 3.1, Prop. 4.2); [CT] = [colon transversality](colon-transversality-2026-11-01.md)
(Cor. 2.3, Thm 2.2, §6); [W3-C] = [uncountable obstruction](lane-W3-C-uncountable-obstruction.md)
(Prop. 1.4); [W12-B] = [subspace avoidance](lane-W12-B-generic-Mt.md) (Lemma 2.0,
Thm 2.1); [W13] = [limit levels](lane-W13-E2-limit-compactness.md) (Lemma 1.1,
Prop. 1.2, Prop. 3.1, Thm 4.1); [W21-B] = [offset freedom](lane-W21-B-offset-freedom.md)
(Prop. 4.1, Cor. 4.2, Prop. 5.1); [L1b] = [lane L1b](lane-L1b-fs-delta1.md) (1.1);
[CR] = [countable reflection](countable-counterexample-reflection-2026-10-31.md) (Theorem 1);
[W4-C] = [transfinite testbed](lane-W4-C-transfinite-testbed.md) (fact F1).

Two elementary facts are used repeatedly.

(F) *Faithfulness.* A nonzero module `M` with `Mt = 0` forces `t = 0`, since the
annihilator of `M` is a proper two-sided ideal of the simple ring `R`.

(A) *Affine covers.* Over an infinite field, an affine space is not a union of
finitely many proper affine subspaces. *Proof.* Take a cover `A = A_1 ∪ ... ∪ A_r`
with `r >= 1` minimal; `r = 1` is impossible. Choose `p in A_1` outside
`A_2 ∪ ... ∪ A_r` and `q in A` outside `A_1`. The line through `p` and `q` meets
`A_1` only in `p` and meets every other `A_i` in at most one point, because an
affine subspace meets a line in the empty set, one point or the whole line. So
the line has at most `r` points, which contradicts the infiniteness of the field. `[]`

Every family `x + Nt` is a `k`-affine subspace of `N` (`k` is central), every
submodule is a `k`-subspace, so traces are affine subspaces. No family lies in a
proper submodule `L`: otherwise `Nt ⊆ L`, while `Nt` generates `N` because
`NtR = N(RtR) = N`.

## 2. Mechanism (a): diagonal scalars

**Lemma 2.1 (diagonal scalars).** (i) If `k` is uncountable, every countable
family of countable subsets of `k` misses some element of `k^x`. (ii) If `k` is
countable, the one-point sets `{c}`, `c in k`, form a countable family of finite
sets that covers `k`.

*Proof.* (i) A countable union of countable sets is countable. (ii) is clear. `[]`

**Proposition 2.2 (the decisive steps are scalar-free).** Let `k` be infinite, let
`D = (x, t, L)` be a datum with `m(D) = e >= 0` and let `f` be a source at `D` with
residual `e`. For every `g in Rt` and every `lambda in k`, the element `f + lambda g`
either fails a test of `L` or has residual `>= e`. In particular, for every regular
`b` with `fb in I`, the child `(0, tb, {tau_J})` has `m > e`.

*Proof.* `f + lambda g` lies in `x + Rt`; if it satisfies `L` it is a source at `D`,
so its residual is at least `m(D)`. If the child had a source of residual `<= e`,
the merge of [TD] Thm 3.1 would give a source at `D` of residual `< e`; the merge
takes a nonzero `lambda` outside finitely many values (pencil stability, [core]
Lemma 3.6), which exists because `k` is infinite. `[]`

This is [TD] Prop. 4.2(b) in a scalar-free form. Every source of `D` has residual at least `m(D)`. An eligible second source gives a strict drop outside a finite exceptional set. The finite exceptional sets
of [TD] Thm 3.1 (one from the epic germ at level `e`, finitely many from the
tests, by [core] Lemma 3.6) arise only after a second source of residual `<= e`
has been found; at the steps where that is impossible the set of scalars that
lower the residual is empty. In Cell T, a failure of claim C at `(N, t)` forces
`m` to be unbounded on `D_{0,t}` ([W13] Prop. 3.1(b)), and `m` is defined as a
minimum over the whole class of the datum, with no scalar chosen.

**Corollary 2.3 (what a diagonal value buys).** Let `k` be uncountable.
(i) For countably many merge configurations of [TD] Thm 3.1, each with a second
source of residual `<= e_i`, one `lambda in k^x` performs all merges. (ii) The
Neumann argument of [W13] Thm 4.1 works with countably many traces of
`(e+1)`-cocritical kernels on each class in place of fewer than `|k|` (DI-49;
[W21-B] Prop. 5.1(b)). (iii) Each merge in (i) already succeeds for all but
finitely many `lambda`. The hypothesis of (ii) is a special case of (GN_e) of
[W13] Thm 4.1, so (ii) bounds the residual minima only under that counting
hypothesis and gives no case of claim C beyond [W13] Thm 4.1 (DI-49). At a
source of minimal residual no scalar lowers the residual.

*Proof.* (i) Each merge fails for finitely many `lambda` ([TD] Thm 3.1); apply
Lemma 2.1(i). (ii) Countable is fewer than `|k|`. (iii) The first sentence is
[TD] Thm 3.1, the second follows from (ii), and the third is Prop. 2.2. `[]`

Over a countable centre a common scalar for countably many finite exceptional
sets need not exist (Lemma 2.1(ii)), which costs nothing since each merge has its
own cofinitely many good scalars, and (ii) needs finitely many traces ([W12-B]
Lemma 2.0).

When `R` is defined over a countable field, a diagonal value is a generic point.

**Lemma 2.4 (a transcendental value is the generic point).** Let `k_0 ⊆ k` be a
subfield and `R_0 ⊆ R` a `k_0`-subalgebra such that multiplication
`R_0 ⊗_{k_0} k -> R` is bijective. Let `s` be a central indeterminate,
`R_0(s) = R_0 ⊗_{k_0} k_0(s)`, `K` a right ideal of `R_0[s]`, and for `lambda in k`
let `K_lambda` be the right ideal of `R` generated by the evaluations of `K` at
`s = lambda`. If `lambda` is transcendental over `k_0`, then `K_lambda = R` iff
`K R_0(s) = R_0(s)`.

*Proof.* Since `lambda` is transcendental, `s |-> lambda` is an isomorphism of
`k_0(s)` onto the subfield `k_0(lambda)` of `k`. It induces an isomorphism of
`R_0(s)` onto `R_1 = R_0 ⊗_{k_0} k_0(lambda)`, a subring of `R` because tensor
products over a field are exact, and it carries `K R_0(s)` onto the right ideal
`K_1` of `R_1` generated by the evaluations. By associativity,
`R = R_1 ⊗_{k_0(lambda)} k`, and since `k` is central, `K_lambda = K_1 R` is the image
of `K_1 ⊗_{k_0(lambda)} k`. Exactness of `- ⊗_{k_0(lambda)} k` gives
`R/K_lambda ≅ (R_1/K_1) ⊗_{k_0(lambda)} k`, which is zero iff `R_1 = K_1`. `[]`

**Corollary 2.5.** Let `k` be infinite and `dim_k R` countable. For finitely many
elements of `R` (generators of `I`, `f`, `g`) there are a countable infinite
subfield `k_0` and `R_0` as in Lemma 2.4 containing them, and for every
`lambda in k` transcendental over `k_0` (all but countably many `lambda`):

    I + (f + lambda g)R = R   iff   I_0 R_0(s) + (f + s g)R_0(s) = R_0(s),

where `I_0` is the right ideal of `R_0` generated by the given generators of `I`.

*Proof.* Choose a `k`-basis `(e_i)` of `R` with `e_0 = 1`. Let `k_0` be generated by
the structure constants of the basis and the coordinates of the given elements,
enlarged by a countable infinite subfield of `k` if it is finite (such a subfield
exists: `Q`, `F_p(u)` for `u` transcendental over `F_p`, or `k` itself when `k` is
algebraic over `F_p`). Put `R_0 = sum k_0 e_i`. The relative algebraic closure of
`k_0` in `k` is countable. Apply Lemma 2.4 to `K = I_0[s] + (f + sg)R_0[s]`, whose
evaluation at `lambda` generates `I + (f + lambda g)R`. `[]`

So the diagonal choice, made precise, is the generic merge of DI-33, analysed in
[W3-C] Prop. 1.4 and the paragraph after it: for a second source that is good
over `R_0`, the generic merge succeeds iff the one-merge endomorphism is algebraic
over `k_0`, and then the Bezout argument of [CT] Cor. 2.3, applied to the whole
one-merge module as in the proof of [CT] Thm 2.4, already makes all but finitely
many `lambda in k_0` succeed in `R_0`, hence in `R`. No uncountability is used in
that case. (The criteria apply to `R_0` with its infinite central field `k_0`:
`R` is free as a left `R_0`-module on a basis containing `1`, so `KR ∩ R_0 = K` for
every right ideal `K` of `R_0`, which makes `R_0` right Noetherian, and `AR` is a
proper two-sided ideal of `R` for every proper two-sided ideal `A` of `R_0`, which
makes `R_0` simple.)

**Proposition 2.6 (Cell T reflects to a countable centre).** Let `k` be infinite,
`N = R/I` `omega`-critical, `X in R`, `t != 0`, and suppose `I + (X + Ht)R != R` for
every `H in R`. Then there is a countable simple right Noetherian subring `S` of `R`
with countable infinite centre `Z(S) = S ∩ k`, containing `X` and `t`, such that
`N_S = S/J`, `J = I ∩ S`, is `omega`-critical, `J` contains a regular element of `S`,
and `J + (X + Ht)S != S` for every `H in S`.

*Proof.* Choose generators `c_1, ..., c_m` of `I`, a regular `d in I` and countably
many distinct elements of `k`. Apply [CR] Theorem 1 to the countable set formed by
these, `X` and `t`; it gives a countable simple right Noetherian `S` with
`Z(S) = S ∩ Z(R)` (infinite by the seed), regularity of its elements as in `R`, and
`K R ∩ S = K` for every right ideal `K` of `S`. With `J_0 = c_1 S + ... + c_m S` we get
`J_0 R = I`, hence `J = I ∩ S = J_0 R ∩ S = J_0`, and `d in J`. The map
`K |-> KR` from right ideals of `S` containing `J` to right ideals of `R` containing
`I` is strictly increasing (by contraction), so `dim N_S <= dim N = omega` by
[W4-C] F1. If `K ⊋ J`, then `KR ⊋ I`, and the interval above `K` maps strictly into
the interval above `KR`, so `dim S/K <= dim R/KR < omega`. For `H in S`,
`J + (X + Ht)S ⊆ (I + (X + Ht)R) ∩ S`, which does not contain `1`. Finally `S/J` is
Goldie-torsion (`J` contains the regular `d`), so if `dim N_S` were finite, the
finite-dimensional theorem over the infinite centre `Z(S)` ([core] Lemma 6.2)
would give `H in S` with `J + (X + Ht)S = S`. Hence `dim N_S = omega`, and `N_S`
is `omega`-critical. `[]`

This sharpens DI-5 in Cell T: the reflected witness is itself `omega`-critical,
without a second critical reduction. Consequently Cell T over countable centres
implies Cell T over every infinite centre, and restriction gives the converse.

Prop. 2.6 rests on [CR] Theorem 1 (items 2-5, and the remark after its proof that
seeding countably many distinct central elements keeps `Z(S)` infinite). The audit
status recorded in [CR] is its §6: the countable construction and the right-ideal
contraction were independently reread in a model-audit pass, and the formal
baseline checked there does not formalize the countable-reflection reduction. No
other audit of [CR] Theorem 1 is recorded in [CR].

## 3. Mechanism (b): ultrapowers and compactness

Let `U` be a nonprincipal ultrafilter on the natural numbers and `R^U` the ultrapower
(sequences modulo agreement on a set in `U`); `R` embeds diagonally.

**Lemma 3.1.** (i) `Z(R^U) = Z(R)^U`, a field with at least `2^aleph_0` elements when
`Z(R)` is infinite. (ii) For an existential or universal formula `phi` with parameters
from `R` and elements `a^(1), ..., a^(p)` of `R^U`, `phi(a^(1), ..., a^(p))` holds in
`R^U` iff `phi(a^(1)_n, ..., a^(p)_n)` holds in `R` for all `n` in a set in `U` (the
two cases of Łoś's theorem used here). In particular claim C at fixed `I` (finitely
generated) and `t`, the identity `1 = dU + (B + Ha)dV` at fixed `d, a, B`, and their
failures hold in `R^U` iff they hold in `R`. (iii) If `R` is not Artinian, `R^U` is
not right Noetherian.

*Proof.* (i) If `[z_n]` is central, the set of `n` with `z_n` central lies in `U`:
otherwise choose `r_n` with `z_n r_n != r_n z_n` on a set in `U`, and `[r_n]` does not
commute with `[z_n]`. The converse inclusion is clear, and an ultrapower of a field
is a field. Choose distinct `a_0, a_1, ...` in `k` and a bijection `c` from finite
binary words to the natural numbers. For an infinite binary sequence `sigma` put
`x_sigma = [a_{c(sigma|n)}]_n`. For `sigma != tau` the words `sigma|n` and `tau|n`
differ for all large `n`, so `x_sigma` and `x_tau` differ on a cofinite set, which lies
in `U`. (ii) An existential witness in `R^U` is a sequence of witnesses on a set in
`U`, and conversely witnesses on a set in `U` (arbitrary elsewhere) form a witness in
`R^U`; the universal case is the negation. Claim C at `(I, t)` is the existential
statement `exists H, r_i, s : 1 = sum c_i r_i + Hts`; the identity is existential in
`H, U, V`. (iii) By Goldie's theorem `R` has a semisimple Artinian classical right
quotient ring; if every regular element were a unit, `R` would equal it. So there is a
regular nonunit `c`. Put `a_j = [c^{max(n-j, 0)}]_n`. For `n >= j+1`,
`c^{n-j} = c^{n-j-1} c`, so `a_j in a_{j+1} R^U`. If `a_{j+1} = a_j r` with
`r = [r_n]`, then for some `n >= j+1`, `c^{n-j-1}(1 - c r_n) = 0`, so `c r_n = 1`;
then `c(r_n c - 1) = 0` gives `r_n c = 1`, and `c` is a unit, a contradiction. So
`a_0 R^U ⊊ a_1 R^U ⊊ ...`. `[]`

Thus the ultrapower does supply an uncountable centre, but it is elementarily
equivalent to `R` for the statements that matter (a failure of claim C persists),
and it is not right Noetherian, so the localizing classes, the finite-length
strata `F_e` and the epic-germ pencil of [TD] §2, items 1-3, on which every merge
runs, and whose construction uses right Noetherianity, are not available in
`R^U`. A bound obtained in an extension therefore reaches `R` only through a
first-order statement; the next theorem identifies when a finite part of the
avoidance type of the cocritical kernels forces a residual bound.

**Theorem 3.2 (finite forcing).** Let `k` be infinite, `e >= -1` an ordinal, and
`F = x + Nt` a family (or a subfamily). The following are equivalent.

(i) There are `L_1, ..., L_r in N_{e+1}(N)` (`r >= 0`) such that every `f in F`
outside `L_1 ∪ ... ∪ L_r` has `dim N/fR <= e`.

(ii) Only finitely many members of `N_{e+1}(N)` meet `F`.

If they hold, `F` contains an element with `dim N/fR <= e`.

*Proof.* Distinct members of `N_{e+1}(N)` are incomparable: if `L ⊊ L'`, then
`dim N/L' <= e` by the definition of `L`, while `dim N/L' = e+1`.

(ii) implies (i): let `L_1, ..., L_r` be the members that meet `F`. An `f in F`
outside them lies in no member of `N_{e+1}(N)`, so `dim N/fR <= e` by [W13]
Prop. 1.2(a) (which uses that `R` is right Noetherian, through [W13] Lemma 1.1).

(i) implies (ii): let `L in N_{e+1}(N)` meet `F` and put `T = F ∩ L`. Every `f in T`
has `dim N/fR >= e+1`, since `N/fR` maps onto `N/L`; so `T` is covered by the
affine subspaces `T ∩ L_i`. By (A), `r >= 1` and `T ⊆ L_i` for some `i`. Write
`F = x + Nt` (for a subfamily replace `t` by `t'`) and fix `y in T`; then
`T = y + (Nt ∩ L)`, because `y + w` with `w in Nt` lies in `L` iff `w` does. Hence
`Nt ∩ L ⊆ L_i`, and in particular `Lt ⊆ L_i`. If `L != L_i`, then `L` is not
contained in `L_i`, so `M = (L + L_i)/L_i` is nonzero with `Mt = 0`, contradicting
(F). So `L = L_i`.

Last sentence: each trace `F ∩ L_i` is a proper affine subspace of `F` (no family
lies in a proper submodule), so (A) gives a point of `F` outside all of them. `[]`

At `e = -1` the members of `N_0(N)` are the maximal submodules, and (ii) is the
hypothesis of CF-34. For `F = Nt` (zero offset) every submodule meets `F`, so (ii)
says that `N_{e+1}(N)` is finite. Compare [W13] Lemma 2.2 (DI-48), which shows for
arbitrary finite test lists that a deep pencil prevents forcing; Theorem 3.2
characterizes forcing by avoidance conditions exactly.

**Corollary 3.3 (what compactness transfers back).** Let `k` be infinite, `X in R`
lift `x`, `I = c_1 R + ... + c_m R`, and consider formulas in the variable `H` with
parameters from `R`:

    Gen(H):     exists r_1..r_m, s : 1 = c_1 r_1 + ... + c_m r_m + (X + Ht)s,
    phi_V(H):   not exists s_1..s_p : X + Ht = v_1 s_1 + ... + v_p s_p,

one `phi_V` for each maximal right ideal `V = v_1 R + ... + v_p R` containing `I`; let
`Sigma` be the set of all `phi_V`. Then:

(a) `Sigma ∪ {not Gen}` is finitely satisfiable in `R` iff infinitely many maximal
submodules of `N` meet `x + Nt`. In that case, by the compactness theorem, some
elementary extension of `R` contains an `H*` that satisfies every `phi_V` and not
`Gen`; when `Sigma` is countable, `R^U` contains one.

(b) `Sigma ∪ {Gen}` is finitely satisfiable in `R` iff claim C holds at `(x, t)`
(`G(N; x, t)`).

So compactness proves `G(N; x, t)` from `Sigma` alone (every realization of `Sigma`
in every elementary extension generates) exactly when only finitely many maximal
submodules meet `x + Nt`, which is the hypothesis of CF-34. Otherwise some
realization does not generate, and a generating realization exists iff
`G(N; x, t)` already holds in `R`.

*Proof.* (a) A finite subset of `Sigma ∪ {not Gen}` is satisfied by `H in R` iff
`X + Ht` lies outside finitely many prescribed maximal right ideals and does not
generate modulo `I`. All finite subsets are satisfiable iff (i) of Theorem 3.2 fails
at `e = -1`, iff (ii) fails. For countable `Sigma = {sigma_1, sigma_2, ...}`,
choose `H_n` satisfying `not Gen` and `sigma_1, ..., sigma_n`; all these formulas are
universal, each holds at `H_n` for all `n` in a cofinite set, so by Lemma 3.1(ii)
the class `[H_n]` satisfies all of them. (b) A generator
satisfies every `phi_V`; conversely `Gen` alone must be satisfiable. `[]`

The same holds at every level `e` with `N_{e+1}(N)` in place of the maximal
submodules, except that "residual `<= e`" is not given as a formula; the type of
conditions `f not in L`, `L in N_{e+1}(N)`, is equivalent to it in `R` (by [W13]
Prop. 1.2(a)), and a finite part of the type suffices iff Theorem 3.2(ii) holds.

**Corollary 3.4 (Cell T).** Let `k` be infinite and `N` `omega`-critical.
(i) If an integer `e` and a subfamily `F'` of `x + Nt` are such that only finitely many
members of `N_{e+1}(N)` meet `F'`, then for every single test `L` some source in
`F'` (lifted to `R`) satisfies `L` and has residual `<= e`.
(ii) If claim C fails at `(N, t)`, then every subfamily `f_0 + Nt'` of `Nt` meets
infinitely many maximal submodules. So finite forcing at level `-1`, and with it
Corollary 3.3, fails on every subfamily, and the subfamilies on which it holds
lie in the region `Rad_{f_0,t'}(N) != 0` of [W21-B] Cor. 4.2(1).

*Proof.* (i) `F'` is the image of a class `F_0 + Rt''`, so [core] Lemma 3.6 gives
`f_1 in F'` satisfying `L`, and Theorem 3.2 gives `f_2 in F'` of residual `<= e`
outside the finitely many traces. On the line `f_1 + lambda(f_2 - f_1)` the test
holds for all but finitely many `lambda` (pencil stability, [core] Lemma 3.6;
`f_2 - f_1` lifts to `Rt''`), and each trace meets the line in at most one point,
since `lambda = 1` lies outside it. Choose `lambda` avoiding both finite sets.
(ii) By [W21-B] Cor. 4.2, at a failure the maximal submodules meeting `f_0 + Nt'`
intersect in zero. `N` is uniform (being critical) and not simple, so every maximal
submodule is nonzero and finitely many of them have nonzero intersection. Hence
infinitely many meet the subfamily. If only finitely many maximal submodules meet a
subfamily, their intersection `Rad_{f_0,t'}(N)` is nonzero. `[]`

**Corollary 3.5 (uniform finite forcing gives G).** Let `k` be infinite. Suppose a finite integer `e` is such that for each
datum class `x + Rt` and `Rts` (`s` regular) of `D_{x,t}`, some subfamily of its image
in `N` meets only finitely many members of `N_{e+1}(N)`. Then `G(N; x, t)` holds.

*Proof.* By Cor. 3.4(i) (whose proof uses only `k` infinite and Theorem 3.2), every
single-test minimum on `D_{x,t}` is at most `e`. By [W13] Prop. 3.1(a) their supremum is either `-1` or a nonzero limit ordinal. The finite bound forces `-1`. The empty test gives a source in `x + Rt` with `I + fR = R`. `[]`

If `N_{e+1}(N)` is finite, the hypothesis holds for every datum; that case follows
from [W13] Thm 4.1 (finitely many traces are fewer than `|k|`), and for
`omega`-critical `N` it is contained in [W21-B] Prop. 5.1(b). Cor. 3.5 needs
finiteness only for the kernels meeting one subfamily of each class of `D_{x,t}`.
It is not compared here with (GN_e) of [W13] Thm 4.1, which asks, for every
`x in R` and `t != 0`, for fewer than `|k|` traces of members of `N_{e+1}(N)` on the
whole class `q(x) + Nt`; the form with one finite-dimensional generating family is
[W12-B] Thm 2.1, at level `-1`.

## 4. Mechanism (c): the zero-radical normal form

**Proposition 4.1.** Let `k` be infinite, `N` `omega`-critical, and suppose claim C
fails at `(N, t)`. Then:

(i) every nonzero submodule of `N` has zero radical ([W21-B] Cor. 4.2);

(ii) every nonzero submodule `N'` has a datum `(x', t')` with `G(N'; x', t')` false;

(iii) for such a datum, every finite-dimensional `k`-subspace `W ⊆ N't'` with
`W R = N'` meets at least `|k|` distinct traces of maximal submodules of `N'` on
`x' + W`, and such `W` exist; so `N'` has at least `|k|` maximal submodules;

(iv) every subfamily of `Nt` meets infinitely many maximal submodules (Cor. 3.4(ii)).

*Proof.* (ii) `G(N/N')` holds by [core] Lemma 6.2 since `dim N/N'` is finite; if
`G(N')` held, [L1b] 1.1 would give `G(N)`, which contains claim C at `(N, t)`.
(iii) If `x' + W` lay in a maximal submodule `V`, then `x' in V` and `W ⊆ V`, so
`N' = WR ⊆ V`. So the traces on `x' + W` are proper affine subspaces; if there were
fewer than `|k|` of them, some point of `x' + W` would lie in no maximal submodule
and generate `N'`. (Affine form of [W12-B] Lemma 2.0: identify `x' + W` with the
hyperplane `{w_0 = 1}` of `k ⊕ W`; the linear spans of the traces and the
hyperplane `{w_0 = 0}` are fewer than `|k|` proper subspaces, so a vector outside
all of them exists, and its rescaling to `w_0 = 1` avoids every trace.) For
existence, let `y_1, ..., y_p` generate `N'` and write `1 = sum_j u_j t' v_j`
(simplicity); `W = span{y_i u_j t'}` satisfies `y_i = sum_j (y_i u_j t') v_j`. `[]`

So at level `-1`, that is, for maximal submodules, the normal form is a
configuration in which neither mechanism applies: (a) in the form of [W12-B]
Thm 2.1 needs fewer than `|k|` traces on a finite-dimensional generating family,
and (b) needs finitely many maximal submodules meeting a subfamily; at a failure
the first count is at least `|k|` at a failing datum of every nonzero submodule,
and the second is infinite on every subfamily of `Nt`. At that level the normal
form adds no inequality between the two counts that could be played against each
other. Prop. 4.1 and Cor. 3.4(ii) count only maximal submodules: they give no
count of `(e+1)`-cocritical kernels for `e >= 0`, and so say nothing about the
hypotheses of Cor. 2.3(ii), Theorem 3.2(ii) or Cor. 3.5 at those levels.

## 5. First gap and non-claims

**First gap (unchanged, DI-27).** For `omega`-critical `N = R/I` with infinite centre
and every source `f` of residual `e >= 0`: a second source `g in Rt` that is good
(`I + fR + g(I:f) = R`) and whose induced endomorphism on the part of dimension
`> e` has cokernel of dimension `< e` for infinitely many central `lambda`. Such a
`g` cannot exist at a source of minimal residual `e >= 0` ([CT] Thm 2.2 and §6), so this
"for every `f`" form gives `m(D) = -1` for every datum `D`, in particular a bound
on `m` over every `D_{x,t}`. A finite bound on `m` over one `D_{x,t}` already gives
`G(N; x, t)` ([W13] Prop. 3.1(b)).

**First unsupported inference of each mechanism.**
(a) "A scalar outside the countably many finite exceptional sets of the descent yields
a second source of residual `<= e` at a source of minimal residual": the exceptional
sets presuppose such a second source, and there is none (Prop. 2.2).
(b) "A source realized in an ultrapower, or in any elementary extension, with the
residual bounded by avoidance of old kernels, descends to `R`": at level `-1` finite forcing says precisely when every realization of that avoidance type generates. Existence of a generating realization descends by elementarity. At higher levels the avoidance type gives no first-order formula for the residual bound (Theorem 3.2, Cor. 3.3).
(c) "The zero-radical normal form makes (a) or (b) applicable": at a failure, at
level `-1`, (a) is inapplicable at a failing datum of every nonzero submodule and
(b) on every subfamily of `Nt` (Prop. 4.1); at levels `e >= 0` Prop. 4.1 gives no
count of cocritical kernels, so there the inference is unsupported but not refuted.

**Surviving conditional statements.** Cor. 3.5 (one integer `e` with finite forcing
on a subfamily of every class of `D_{x,t}` gives `G(N; x, t)`); Prop. 2.6 (Cell T over
countable centres implies Cell T over all infinite centres).

**Non-claims.** No case of claim C, S or E2 removal is proved in Cell T, over any
centre. No counterexample is given. Prop. 2.2 and Cor. 2.3(iii) are reformulations of
[TD] Thm 3.1 and Prop. 4.2(b) and of [W13] Prop. 3.1 and Thm 4.1. Lemma 3.1 and
Lemma 2.4 are standard facts (Łoś's theorem in its existential and universal
cases; flat base change) written out for the use made here. Cor. 3.5 is not shown
to apply to any module outside the known cells. It is not claimed that
"residual `<= e`" is undefinable by every first-order formula; only that no finite
part of the defining type suffices unless Theorem 3.2(ii) holds. It is not claimed
that every proper elementary extension of `R` fails to be right Noetherian;
Lemma 3.1(iii) concerns ultrapowers.
