# W19-M: endomorphism pencils, a noncentral merge at a critical module over a finite centre

Task W19-M, mode DISCOVER, 9 November 2026, packet P-C1 (entry point E1 of the
[core theorem](core-theorem.md)). Independent proof-audit (task W19-M-R, at
commit 173a323) of Sections 1, 2 and 3.1-3.6 with both checkers: REPAIR,
wording only, no invalid implication; the two repairs are applied in Remark 1.3
and Theorem 3.3. Sections 4 and 5 are self-audited only. Checkers:
`python3 -I research/lane_W19_M_check.py` (369 exact checks, PASS) and
`Singular -q research/lane_W19_M_cross.sing` (PASS). Conventions are those of
the core theorem, Section 0: `R` is nonzero, simple and right Noetherian with
any centre, modules are right modules, and every product is read in the
displayed order.

**Scope.** The merge step with a noncentral multiplier is not a new statement.
It is Proposition 1(ii) of the
[finite-centre interface](finite-centre-interface-2026-11-01.md#1-the-exact-interface-of-e1)
(ledger CF-21, CF-23); when `R/dR` has Krull dimension 1 it is the step FS
there, which is equivalent to the affine identity at `d` and reduces to
1-critical cyclic modules with zero socle and infinite head (CF-26). With the
multiplier on the first source it is a subfamily of Lemma S (CF-22). This note
does not restate it. It takes one case in which `R/I` is 1-critical, the centre
is `F_2` and the central merge fails, isolates why a noncentral multiplier
succeeds there, and proves the resulting statement in the generality in which
that reason holds. The terms used in the list below are defined in Sections 0
and 2.

**Results.**

1. *Example A* (Section 3.5, exact). In the class-N ring `R_P` with `p = 2`
   and `I = (w-1)R`, where `R/I` is 1-critical and the centre is `F_2`, there are
   second-call data `(f, b, g)` such that none of `f`, `g`, `f+g` generates `R`
   modulo `I`, and `z^k f + g` fails for every unit `z^k` of
   `End_R(R/I) = F_2[z^{±1}]`, while `I + ((z+z^2)f + g)R = R`.
2. *The reason* (Section 1). A multiplier `c` with `cI ⊆ I`, placed on the
   first source, keeps the second-source ideal for free. What is left is a
   selection problem on a finite-length module. The additive rank lemma solves
   it on every simple quotient on which the endomorphisms `c` move the
   functionals `R/I -> S` through infinitely many independent positions.
   Central scalars move nothing; the endomorphisms need not preserve
   submodules.
3. *Theorem E* (Section 2). Let `M` be a 1-critical Goldie-torsion module and
   `Lambda` a commutative ring of endomorphisms of `M`. If every simple quotient
   of `M` is `Lambda`-wide or `Lambda`-scalar, and each maximal ideal `p` of
   `Lambda` carries fewer than `|Lambda/p|` scalar classes, then `M` has
   prescribed affine cyclicity `G(M)`. No centre and no field is used.
4. *Theorem 3.3.* The hypotheses of Theorem E hold at `R_P`, `I = (w-1)R`, for
   every prime `p`, with `Lambda = F_p[z^{±1}]`. This is another proof of the
   affine identity at `w-1`, which is already known (PR-49, PR-27). The category
   centre used by the natural pencil (CF-45) is only `F_p` at this anchor.
5. *Limits* (Section 5). The mechanism needs an endomorphism supply. For a
   finite `Lambda` it gives nothing beyond the finite-head case. No open anchor
   is reached.

E1 is not removed, no new cell of the affine identity is obtained, and nothing
here concerns E2.

## 0. Notation and inputs

For a right ideal `I` put `Id(I) = {c in R : cI ⊆ I}`. Each `c` in `Id(I)`
induces `phi_c` in `End_R(R/I)`, `phi_c(r+I) = cr+I`, and
`End_R(R/I) = Id(I)/I`. For a module `M`, `t` and `b` in `R`:
`Mt = {mt : m in M}` and `ann_M(b) = {m in M : mb = 0}`. For a simple module
`S`, `D_S = End_R(S)` is a division ring acting on the left of `S`. For a module
`X`, `Hom_R(X,S)` is a left `D_S`-space and a right `End_R(X)`-module,
`(eps h lambda)(x) = eps(h(lambda(x)))`. For an additive subgroup `Lambda` of
`End_R(X)`, `D_S h Lambda` denotes the `D_S`-span of
`{h lambda : lambda in Lambda}`. The *simple quotients* of `X` are the simple
modules `S` with `Hom_R(X,S) != 0`.

A module is *1-critical* if it has Krull dimension 1 and every proper quotient
has finite length. `G(X)` means: for every `x` in `X` and every `s != 0` in `R`
some `n` in `X` has `X = (x + ns)R`. `G_0(X,s)` means: some `n` in `X` has
`X = (ns)R`. The *affine identity at a regular `d`* is the statement that for
all `a != 0` and all `B` some `H` has `1` in `dR + (B+Ha)dR` (statement S of
the plan; the letter `S` below always denotes a simple module).

*Second-call data at level 0* for a right ideal `I` and a tail `t != 0` are
elements `f, g` of `Rt` and a regular `b` with `fb` in `I`, such that `R/(I+fR)`
and `R/Q` have finite length for `Q = I + gbR`, and `Q + fR = R`. These are the
outputs of the two calls of the core descent (core theorem, Section 4,
steps 1-4) at level `e = 0` with zero offset.

Inputs, each used exactly as stated.

* (A1) *Additive rank lemma*
  ([additive rank](additive-rank-source-selection-2026-10-31.md), Lemma 1 and
  its finite simultaneous version). Let `D_1, ..., D_k` be division rings,
  `X_i` a finite-dimensional left `D_i`-space, `W_i` a left `D_i`-space, and `L`
  an additive group of tuples `(T_i)` with `T_i` in `Hom_{D_i}(X_i, W_i)`. If for
  every `i` and every nonzero `x` in `X_i` the `D_i`-span of `{T_i(x) : T in L}`
  is infinite-dimensional, then for every tuple `(A_i)` of `D_i`-linear maps some
  `T` in `L` makes every `A_i + T_i` injective.
* (A2) For a Goldie-torsion module `X`: `G_0(X,s)` for all `s != 0` implies
  `G(X)`; finitely generated Goldie-torsion modules with a head of finite
  length, in particular those of finite length, satisfy `G`
  ([lane L1b](lane-L1b-fs-delta1.md), 1.1 to 1.3).
* (A3) The structure of `R_P` at `w-1`, recalled in Section 3.1.

## 1. The reason: retention on the first source, selection by additive rank

**Lemma 1.1 (retention; any ring).** Let `I` be a right ideal, `f, g, b` in `R`
with `fb` in `I`, and `c` in `Id(I)`. Then `(cf+g)b - gb` lies in `I`, hence
`I + gbR ⊆ I + (cf+g)R`.

*Proof.* `(cf+g)b = c(fb) + gb` and `c(fb)` is in `cI ⊆ I`. `[]`

This is step 6' of the natural pencil (CF-45) and a subfamily of Lemma S
(CF-22). Neither centrality nor invertibility of `c` is used. In module terms:
if `M = R/I`, `v = f+I`, `y = g+I`, `vb = 0` and `phi` is in `End_R(M)`, then
`(phi(v) + y)b = yb`.

**Lemma 1.2 (selection).** Let `M` be a module, `N` a submodule with `M/N` of
finite length, `y` in `M`, and `Gamma` an additive subgroup of `M`. Suppose that
for every simple module `S` and every nonzero `h` in `Hom_R(M,S)` with
`h(N) = 0` the `D_S`-span of `h(Gamma)` is infinite-dimensional. Then some
`gamma` in `Gamma` has `(gamma + y)R + N = M`.

*Proof.* The strategy is to make every evaluation map on the head of `M/N`
injective. Let `S_1, ..., S_k` be the simple quotients of `V = M/N` up to
isomorphism and `X_i = Hom_R(V, S_i)`, a finite-dimensional left
`D_{S_i}`-space because `V` has finite length. For `gamma` in `Gamma` put
`T_gamma = (h |-> h(gamma))_i`; these tuples form an additive group, and the
hypothesis is the span condition of (A1). With `A_i(h) = h(y)`, (A1) gives
`gamma` such that `h(gamma + y) != 0` for every `i` and every nonzero `h` in
`X_i`. If `(gamma+y)R + N` were proper, it would lie in a maximal submodule
containing `N`, whose quotient map is a nonzero `h` with `h(gamma+y) = 0`. `[]`

**The reason in a few lines.** Let `(f, b, g)` be second-call data at level 0
with `M = R/I` 1-critical and `Q = I + gbR`. For every `c` in `Id(I)` the source
`cf + g` keeps `Q` (Lemma 1.1), so it generates `R` modulo `I` as soon as its
class generates the finite-length module `R/Q`. Let `Lambda ⊆ Id(I)` be an
additive group and `h : R/I -> S` a functional killing `Q`. If the functionals
`h phi_c` (`c` in `Lambda`) span an infinite-dimensional `D_S`-space, their
values at the class of `f` still do, because `R/(I+fR)` has finite length, and
Lemma 1.2 selects `c`. A central scalar `lambda` gives
`h phi_lambda = lambda_S h`, where `lambda_S` in `D_S` is multiplication by
`lambda` on `S`: a one-dimensional span, which is why the scalar pencil needs
many scalars. A noncentral endomorphism may send `h` to an independent
functional, and it is not required to preserve any submodule.

**Remark 1.3 (one step at a general level).** The same argument gives one
descent step at every level `e >= 0`, in the notation of the core theorem,
Sections 3 and 4, under its hypotheses (S), (N) and (Reg_I) on `I`, which make
`R/Q` Goldie-torsion and `F_e(R/Q)` of finite length. Let `fb` be in `I` and `Q = I + gbR` with `Kdim R/Q <= e`.
Let `Lambda ⊆ Id(I)` be an additive subgroup such that, for every simple object
`Q_1` and every nonzero `h : F_e(R/Q) -> Q_1`, the span of
`{G_e(h)(q_Q(cf)) : c in Lambda}` over `End(Q_1)` is infinite-dimensional. Then
some `c` in `Lambda` has `Q ⊆ I + (cf+g)R` and `Kdim R/(I + (cf+g)R) < e`. The
proof is Lemma 1.1, (A1) and core Lemmas 3.1 and 3.2. In the core the data also
satisfy `F_e(R/(Q+fR)) = 0`; this makes the span hypothesis possible but is not
used in the argument. Two limits: the offset of `cf+g` is `cx`, so the step is
used with zero offset, and it says nothing about a prescribed list of further
tests.

## 2. Theorem E

Let `M` be a module and `Lambda ⊆ End_R(M)` a commutative unital subring. A
simple quotient `S` of `M` is called

* *`Lambda`-wide* if `D_S h Lambda` is infinite-dimensional over `D_S` for every
  nonzero `h` in `Hom_R(M,S)`;
* *`Lambda`-scalar* if `Hom_R(M,S) = D_S h_S` is one-dimensional and
  `Lambda/ker(chi_S)` is finite, where the ring map `chi_S : Lambda -> D_S` is
  defined by `h_S lambda = chi_S(lambda) h_S`. Then `ker(chi_S)` is a maximal
  ideal of `Lambda` with finite residue field.

**Theorem E.** Let `M` be a 1-critical Goldie-torsion module and `Lambda` a
commutative unital subring of `End_R(M)`. Assume that every simple quotient of
`M` is `Lambda`-wide or `Lambda`-scalar, and that for every maximal ideal `p` of
`Lambda` the number of isomorphism classes of `Lambda`-scalar `S` with
`ker(chi_S) = p` is smaller than `|Lambda/p|`. Then `G(M)` holds. If no simple
quotient is `Lambda`-scalar, `Lambda` may be any additive subgroup of
`End_R(M)`.

*Proof.* The strategy is the last step of the core descent with zero offset and
with the coefficient on the first source; the coefficient is chosen in two
stages, residue classes for the scalar quotients and additive rank for the wide
ones. By (A2) it suffices to prove `G_0(M,s)` for every `s != 0`.

*Sources.* `M` is faithful, so some `n_1` has `v := n_1 s != 0`. If `vR = M` we
are done. Otherwise `M/vR` has finite length. Choose a regular `b` with `vb = 0`
(Goldie torsion); then `sb != 0`. By (A2), `G_0(M/vR, sb)` holds, so some `n_2`
has `M = vR + (n_2 s b)R`. Put `y = n_2 s` and `N = (yb)R`. Then `N != 0`,
`V = M/N` has finite length and `vR + N = M`.

*Retention.* For `lambda` in `Lambda` put `v' = lambda(v) + y =
(lambda(n_1) + n_2)s`. Then `v'b = lambda(vb) + yb = yb`, so `N ⊆ v'R`. It
remains to choose `lambda` such that `v'` generates `V`.

*Scalar quotients.* Let `S` be a `Lambda`-scalar simple quotient of `V`. Since
`Hom_R(V,S)` is a nonzero subspace of the line `D_S h_S`, `h_S(N) = 0`; hence
`h_S(v) != 0` because `vR + N = M`. Now
`h_S(v') = chi_S(lambda) h_S(v) + h_S(y)`, and at most one element `eps` of
`D_S` has `eps h_S(v) = -h_S(y)`. So the bad `lambda` for `S` form at most one
coset of `ker(chi_S)`. Only finitely many `S` and finitely many maximal ideals
`p_1, ..., p_r` occur. By the counting hypothesis each `Lambda/p_i` contains a
class that is bad for no `S`; the Chinese remainder theorem gives `lambda_0`
in these classes. Put `a = p_1 ∩ ... ∩ p_r` (`a = Lambda` if `r = 0`); every
`lambda` in `lambda_0 + a` is good for all scalar quotients, and `Lambda/a` is
finite.

*Wide quotients.* Let `S` be a `Lambda`-wide simple quotient of `V` and `h`
nonzero in `Hom_R(V,S) ⊆ Hom_R(M,S)`. Since `Lambda/a` is finite,
`D_S h Lambda` is the sum of `D_S h a` and finitely many lines, so `D_S h a` is
infinite-dimensional. Evaluation at `v` maps it onto the span of
`{h(mu(v)) : mu in a}`; its kernel lies in `Hom_R(M/vR, S)`, which is
finite-dimensional. So that span is infinite-dimensional. Now apply (A1) as in
the proof of Lemma 1.2, to the wide simple quotients of `V` only, with the
additive group of maps `h |-> h(mu(v))`, `mu` in `a`, and the offset
`h |-> h(lambda_0(v) + y)`. It gives `mu` in `a` such that
`h((lambda_0 + mu)(v) + y) != 0` for every wide `S` and every nonzero `h` in
`Hom_R(V,S)`.

*Conclusion.* For `lambda = lambda_0 + mu` every evaluation map
`Hom_R(V,S) -> S` at `v' + N` is injective, so `v'` generates `V`; with
`N ⊆ v'R` this gives `v'R = M`. Without scalar quotients, take `lambda_0 = 0`
and `a = Lambda`; only addition in `Lambda` was used. `[]`

**Corollary 2.1.** Let `d` be regular with `Kdim R/dR = 1`. If every 1-critical
cyclic subquotient of `R/dR` with infinite head contains a nonzero submodule
satisfying the hypotheses of Theorem E, then the affine identity holds at `d`.

*Proof.* [Lane L1b](lane-L1b-fs-delta1.md#2-proposition-a-where-the-gap-really-is-field-free-any-centre),
Proposition A. `[]`

## 3. The test ring `R_P` at the anchor `w - 1`

### 3.1 Presentation and facts used

Fix a prime `p` and a matrix `P` in `GL_2(Z)` none of whose eigenvalues is a
root of unity; the examples use `p = 2`, `P = [[2,1],[1,1]]`. Put
`K = F_p(mu_1,mu_2)`, `C = K[u_1^{±1},u_2^{±1}]`, `T = C[z^{±1};theta]` with
`z c = theta(c) z`, `theta(u_i) = mu_i u_i`, `theta|_K = id`, and
`R = R_P = T[w^{±1};alpha]` with `w t = alpha(t) w`, `alpha(u^x) = u^{Px}`,
`alpha(mu^m) = mu^{Pm}`, `alpha(z) = z`. Write `sigma` for `alpha` on `K`. `R`
is a simple Noetherian domain with centre `F_p`
([lane L4](lane-L4-rp-candidate.md), Section 2). Put `I = (w-1)R` and
`M = R/I`; `M` is Goldie-torsion. Then `M = T` as a right `T`-module with
`t·w = alpha^{-1}(t)`; its submodules are the right ideals `J` of `T` with
`alpha(J) = J`; the class of `phi (w-1)` (`phi` in `T`) is
`alpha^{-1}(phi) - phi`. The following facts are audited in
[lane L4b](lane-L4b-rp-critical-anchor.md) and
[W13-E1](lane-W13-E1-natural-pencil.md), except the last sentence of (F2).

* (F1) `M` is 1-critical: `T/J` has finite length for every nonzero
  `alpha`-stable right ideal `J` (L4b, Theorem 1). A `T`-module that is
  finitely generated over `C` has only `C`-torsion-free `T`-subquotients (L4b,
  Lemma 3.1 and its proof). `T/nT` is a simple `T`-module for every maximal
  ideal `n` of `C` (L4b, Lemma 3.2).
* (F2) A nonzero `alpha`-stable ideal of `C` has finite codimension over `K`
  (L4b, Lemma 2.1). `C` has no nonzero proper `theta`-stable ideal and every
  maximal ideal of `C` has an infinite `theta`-orbit (L4b, Lemma 2.2). The proof
  of the first clause uses only that distinct monomials `u^x` have distinct
  eigenvalues, so it applies to `theta^m` for `m != 0` (argued here, not
  audited).
* (F3) Let `A = Frac(C)[z^{±1};theta]`. For a nonzero `alpha`-stable right
  ideal `J`, `JA = pi A` with a unique monic `pi` in `F_p[z]`, `pi(0) != 0`,
  and `pi A ∩ T = pi T`; every `t` in `T` is uniquely `pi q + r` with `r` in
  `sum_{i < deg pi} z^i C` (L4b, (B.1), (B.2)). The field `Frac(C)^alpha` is
  `F_p` (L4b, Section 4).
* (F4) `End_R(M) = F_p[z^{±1}]`, acting by left multiplication (W13-E1,
  Proposition 3(a)). Put `Lambda = F_p[z^{±1}]`.

### 3.2 The two kinds of simple quotients

**Proposition 3.2.** Let `S = T/J` be a simple quotient of `M`, so `J` is a
maximal `alpha`-stable right ideal, and let `JA = pi A` as in (F3).

(i) If `pi = 1`, then `S` is `C`-torsion and `Lambda`-wide.

(ii) If `pi != 1`, then `J = pi T`, `pi` is irreducible, and `S` is
`Lambda`-scalar: `Hom_R(M,S)` is the image of `F_p[z]/(pi)`, `chi_S(lambda)` is
left multiplication by `lambda`, `ker(chi_S) = pi Lambda`, and
`Lambda/pi Lambda` is the field with `p^{deg pi}` elements. `S` is the only
`Lambda`-scalar simple quotient with this kernel.

(iii) For every irreducible monic `pi` in `F_p[z]` with `pi(0) != 0`, `T/pi T`
is a simple quotient of `M`.

*Proof.* The strategy for (i) is to decompose `S` over the maximal ideals of
`C` and to use an infinite `theta`-orbit to isolate one component of a linear
relation; for (ii), to read the `w`-fixed classes off the unique remainder.

(i) `JA = A` gives a nonzero element of `J ∩ C`. The ideal `J ∩ C` is
`alpha`-stable, so it has finite codimension (F2). The class `e` of `1` is
killed by it, and `e z^k` is killed by `theta^{-k}(J ∩ C)`. Hence every `s` in
`S` is killed by an ideal of `C` of finite codimension, and `s` is the sum of
its components `s_n` at the finitely many maximal ideals `n` containing that
ideal. Elements of `D_S` commute with `C`, so they preserve components, and
`(s z^k)_{n'} = s_{theta^k n'} z^k`.

Let `s != 0` satisfy `s·w = s` and suppose `sum_{k in F} eps_k s z^k = 0` with
`F` finite and all `eps_k` nonzero in `D_S`. Choose `n_0` with `s_{n_0} != 0`.
Its `theta`-orbit is infinite (F2), so there is a largest `j` with
`s_{theta^j n_0} != 0`; put `n_1 = theta^j n_0`, `k_0 = min F` and
`n' = theta^{-k_0} n_1`. For `k` in `F`, `theta^k n' = theta^{k-k_0} n_1`
carries a nonzero component of `s` only for `k = k_0`. The component of the
relation at `n'` is `eps_{k_0} s_{n_1} z^{k_0} = 0`, which forces
`eps_{k_0} = 0`. So the functionals `h z^k`, `h(1) = s`, are
`D_S`-independent, and `D_S h Lambda` is infinite-dimensional.

(ii) `J ⊆ pi A ∩ T = pi T`, and `pi T` is `alpha`-stable and proper, so
`J = pi T`; a proper factor `pi_1` of `pi` would give `pi T ⊊ pi_1 T ⊊ T`.
`Hom_R(M,S)` is the set of `s` in `S` with `s·w = s`. By the unique remainder
in (F3), which `alpha` respects, these are the classes of `r = sum z^i c_i`
with `alpha(c_i) = c_i`, that is `c_i` in `C^alpha = F_p`. So `Hom_R(M,S)` is
`h_1 Lambda` for the projection `h_1`. Left multiplication by `lambda` in
`Lambda` preserves `pi T` and commutes with the right actions of `T` and `w`,
so it lies in `D_S` and `h_1 lambda = chi_S(lambda) h_1`; hence
`Hom_R(M,S) = D_S h_1`. The kernel is `pi T ∩ Lambda = pi Lambda`. By (i) a
scalar quotient is of the form `T/pi'T`, and the same kernel forces `pi' = pi`.

(iii) Let `pi T ⊊ J' ⊆ T` be `alpha`-stable and `J'A = pi'A`. Then `pi'`
divides `pi`, and `pi' = pi` would give `J' ⊆ pi T`; so `pi' = 1` and `T/J'` is
`C`-torsion as in (i). It is also a `T`-quotient of `T/pi T`, which is finitely
generated over `C`, hence `C`-torsion-free (F1). So `T/J' = 0`. `[]`

**Theorem 3.3.** For every prime `p`, `G(M)` holds for `M = R_P/(w-1)R_P` by
Theorem E with `Lambda = F_p[z^{±1}]`. Hence the affine identity holds at
`w-1`.

*Proof.* `M` is 1-critical and Goldie-torsion (F1), `Lambda ⊆ End_R(M)` (F4),
and by Proposition 3.2 every simple quotient is wide or scalar; each maximal
ideal `pi Lambda` carries one scalar class and `p^{deg pi} >= 2`. For the
affine identity at `d = w-1`, let `a != 0` and `B` be given and apply `G(M)`
with `x = Bd + dR` and `s = ad`, which is nonzero because `d` is regular: some
`H` gives `M = ((B+Ha)d + dR)R`, so `1` lies in `dR + (B+Ha)dR`. `[]`

The conclusion is known: PR-49 and PR-27 prove it by a generic-point descent and
by a chart argument. The proof here is different: it is the core descent with
the central scalar replaced by a non-natural endomorphism. By W13-E1,
Proposition 3(c), the endomorphisms preserving every submodule are only `F_p`,
so the natural pencil (CF-45) does not apply at this anchor.

### 3.3 Binomials generate

**Lemma 3.4.** Let `J` be a right ideal of `T` containing `z^m + c` with
`m != 0` and `c` in `C`. If `J ∩ C != 0`, then `J = T`.

*Proof.* Let `r` be in `J ∩ C`. Since `z^{-m} theta^m(r) = r z^{-m}`,

    (z^m + c) z^{-m} theta^m(r) = theta^m(r) + r (c z^{-m}),

so `theta^m(r)` is in `J`. Thus `theta^m(J ∩ C) ⊆ J ∩ C`; the ascending chain
`theta^{-km}(J ∩ C)` stops, so `J ∩ C` is `theta^m`-stable, and it is `C` by
(F2). `[]`

**Corollary 3.5.** If `x = (z^m + c) kappa` with `m != 0`, `kappa` in `K^×`
and `c` in `C` not in `F_p`, then `xR = M`.

*Proof.* `xR` is an `alpha`-stable right ideal containing `z^m + c` and
`alpha(c) - c`, which is a nonzero element of `C` by (F3). `[]`

### 3.4 Common data of the examples

From here `p = 2`. The tail is `t = w-1` and the offset is `0`. Put

    v_1 = u_1 u_2^{-1} + u_1,       f = u_1 (w-1),       b = w v_1 - alpha^{-1}(v_1).

Then `v_1` is the class of `f`, and `b != 0` is regular. The class of `fb` is
`alpha^{-1}(v_1) v_1 - v_1 alpha^{-1}(v_1) = 0`, so `fb` is in `I`. Let
`m_0 = (u_1 - 1, u_2 - 1)C`. Then `v_1 R = m_0 T`: `v_1 = (1+u_2) u_1 u_2^{-1}`,
and conversely `1 + u_2 = v_1 u_1^{-1} u_2`, `1 + u_1u_2 = alpha(v_1) u_1^{-1}`,
`1 + u_1 = (1 + u_1u_2) + (1+u_2)u_1`. `T/m_0T` is simple (F1), so
`R/(I + fR)` is simple. For `g` in `R(w-1)` with class `y`, the triple
`(f, b, g)` is second-call data at level 0 exactly when `yb` is not in `m_0T`:
then `Q = I + gbR` has `R/Q` of finite length by (F1) and `Q + fR = R`.

The shift group of Lemma S is here exactly the endomorphism pencil:
`ann_M(b) = Lambda v_1`. Indeed `m = sum z^l m_l` (`m_l` in `C`) is killed by
`b` iff `alpha^{-1}(m_l) v_1 = m_l alpha^{-1}(v_1)` for every `l`, that is iff
`m_l / v_1` is `alpha`-fixed in `Frac(C)`, hence in `F_2` (F3).

### 3.5 Example A: the whole `F_2`-span and every unit `z^k` fail, `z + z^2` works

Let `kappa = sigma^{-1}(mu_2) + mu_2 = mu_1^{-1}mu_2^2 + mu_2` and

    g = [ (1+z+z^2) u_1 + (1+z^3) mu_2 ] (w-1),       y = (1+z+z^2) v_1 + (1+z^3) kappa.

(a) `yb` is not in `m_0T`, so `(f, b, g)` is second-call data at level 0.

(b) For `lambda` in `F_2[z^{±1}]` the class of `lambda f + g` is
`(lambda + 1 + z + z^2) v_1 + (1+z)(1+z+z^2) kappa`. The right ideals `(1+z)T`
and `(1+z+z^2)T` are proper and `alpha`-stable. The polynomial
`lambda + 1 + z + z^2` is divisible by `1+z` when `lambda(1) = 1` and by
`1+z+z^2` when `lambda` is. Hence

    lambda(1) = 1            =>   I + (lambda f + g)R  ⊆  preimage of (1+z)T      != R,
    (1+z+z^2) | lambda       =>   I + (lambda f + g)R  ⊆  preimage of (1+z+z^2)T  != R.

The first line covers `lambda = 1` and every unit `lambda = z^k` of `Lambda`;
the second covers `lambda = 0`. Together with `I + fR != R`: no nonzero
`F_2`-combination of `f` and `g` generates `R` modulo `I`, and no unit of
`End_R(M)` on the first source does. Since `z^k I = I`, also
`I + (f + z^k g)R = z^k (I + (z^{-k} f + g)R) != R` for every `k`: the merge
with a multiplier `z^k` on the second source fails as well.

(c) `I + ((z+z^2) f + g)R = R`. The class is
`v_1 + kappa + z^3 kappa = (z^3 + 1 + kappa^{-1} v_1) kappa`, and Corollary 3.5
applies with `m = 3`. The checker contains an explicit certificate: an element
of `K^×` written as a right `T`-combination of this class and its
`alpha`-translate.

In the terms of Theorem E: by Proposition 3.2(iii), `T/(1+z)T` and
`T/(1+z+z^2)T` are `Lambda`-scalar quotients, with residue fields `F_2` and
`F_4`. The first excludes the class `lambda(1) = 1`, the second the class `0`
modulo `1+z+z^2`. All units of `Lambda` lie in the first excluded class. Since
`ann_M(b) = Lambda v_1` and `yb = (1+z^3)(kappa·b)` lies in `(1+z)T`, the whole
shift group has a one-dimensional image in the quotient `T/(1+z)T` of
`M/(yb)R`. So Lemma 1.2 alone does not apply to these data; the scalar branch of
Theorem E is needed.

### 3.6 Example B: the central unit fails through a wide quotient, the unit `z` works

Let `rho = sigma^{-1}(mu_1^2) + mu_1^2` and

    g' = [ u_1^2 + z (u_1 + mu_1^2) ] (w-1),       y' = v_1^2 + z (v_1 + rho).

(a) `y'b` is not in `m_0T`, so `(f, b, g')` is second-call data at level 0.

(b) `I + (f + g')R != R`. The map `xi : M -> T/m_0T`,
`xi(m) = (1+z)m + m_0T`, is `R`-linear (left multiplication by `1+z` is in
`End_R(M)`), nonzero, and kills `v_1 + y'`. The quotient `T/m_0T` is
`C`-torsion, hence `Lambda`-wide.

(c) `I + (z f + g')R = R`, equivalently `I + (f + z^{-1} g')R = R`. The class is
`v_1^2 + z rho = (z + rho^{-1} v_1^2) rho`, and Corollary 3.5 applies.

Only the central unit is examined in this example; whether `g'` alone generates
is not claimed either way.

## 4. Other cases with known answer

In this section `Q` denotes the rational numbers.

**4.1 The second Weyl algebra at `x_1` (the mechanism works; SA).** Let
`R = A_2(Q)` with `[d_i, x_i] = 1` and `M = R/x_1R`. By
[colon transversality](colon-transversality-2026-11-01.md#4-mechanism-4-total-failure-of-a-good-merge-at-e--0),
Section 4, `M` is `Q[d_1] ⊗ A_1(x_2,d_2)` and its submodules are
`Q[d_1] ⊗ L` for right ideals `L` of `A_1 = A_1(x_2,d_2)`. So the submodule
lattice of `M` is that of `A_1`, and `M` is 1-critical. Left multiplication by
`A_1` gives endomorphisms of `M`. A simple quotient is `S = Q[d_1] ⊗ S_2` with
`S_2` a simple `A_1`-module; `Hom_R(M,S)` is the `x_1`-kernel `1 ⊗ S_2`,
`D_S = End(S_2)`, and `h A_1` corresponds to `s A_1 = S_2`, which is
infinite-dimensional over `D_S` by the escape lemma (core Lemma 3.4) for `A_1`.
So every simple quotient is wide for the additive group `A_1`, and Theorem E
gives `G(M)` with no scalar. This agrees with Theorem A, which covers `A_2(Q)`.

A related exact observation, outside Theorem E because the module is not
critical: in the example of the cited section, with
`I = x_1(x_1-1)R + x_1x_2R`, `f = 1 - x_1` and `g = x_2 + x_1 - x_1x_2`, every
central scalar fails, while the noncentral element `c = 1 - x_2` of `Id(I)` on
the first source gives `cf + g = 1`.

**4.2 Finite endomorphism rings (nothing beyond a finite head).** If `Lambda`
is finite, no simple quotient is `Lambda`-wide. If all simple quotients are
`Lambda`-scalar with the residue count, there are finitely many of them up to
isomorphism, each with a one-dimensional `Hom_R(M,S)`, so `M` has a head of
finite length and `G(M)` is already (A2). In `K[t^{±1};Frob]` over the algebraic
closure of `F_2` every proper cyclic module has finite length, so `G` holds
there by (A2); the frozen-pair obstructions in that ring (CF-3, Theorem O1 of
the finite-centre interface) concern central matrices or multipliers on the
second source, which Theorem E does not use. This note gives no 1-critical
module with finite endomorphism rings for which `G` is undecided.

**4.3 The multiplier `d_1` of [W19-M0](lane-W19-M0-supplement-merge.md).** In
the table of that note, with `R = A_2(Q)` and the data `I, f, g` of the last
paragraph of 4.1, `c = d_1` succeeds outside the supplement mechanism. It is
not an endomorphism. The reason is a direct-sum decomposition together with the
coefficient criterion of
[bilateral merge](bilateral-merge-2026-11-01.md#5-consequences-for-the-gamma-critical-first-gap),
Section 5(d). `R/I = R/x_1R ⊕ R/J_0` with `J_0 = (x_1-1)R + x_2R`, and the two
summands have no common nonzero subquotient (`x_1` is locally nilpotent on the
first, `x_1 - 1` on the second), so an element generates iff both components
do. Modulo `x_1R`, `f + d_1 g` is `(2 - x_2) + d_1 x_2`, that is
`1 ⊗ (2 - x_2) + d_1 ⊗ x_2`, whose coefficients generate `A_1(x_2,d_2)` as a
right ideal; modulo `J_0` it is `d_1 + 1`, which is nonzero in the simple
module `R/J_0`.

## 5. Limits and first gap

* Theorem E is a class theorem. Its hypothesis is an endomorphism supply whose
  simple quotients are wide or scalar. Lemma 1.2 shows that any additive
  subgroup of the shift group `Mt ∩ ann_M(b)` of Lemma S with infinite spans
  would do as well; endomorphisms are the only general source of elements of
  that group used in this note, and in Section 3.4 they are all of it.
* *First gap.* For second-call data `(f, b, g)` at level 0 with `M = R/I`
  1-critical and `y` the class of `g`: a subgroup `Gamma` of `Mt ∩ ann_M(b)`
  such that `y + Gamma` contains a generator of `M/(yb)R`. Two sufficient
  forms are proved: infinite spans (Lemma 1.2; this holds at the second Weyl
  algebra, Section 4.1) and wide-or-scalar endomorphisms with the residue count
  (Theorem E; this holds at `R_P`, `w-1`). Neither is supplied in general.
* *Where the mechanism adds nothing.* A 1-critical cyclic Goldie-torsion module
  with infinite head, over a simple right Noetherian ring with finite centre,
  all of whose nonzero submodules have finite endomorphism rings (Section 4.2).
  Such a module refutes nothing about the affine identity; it only lies outside
  Theorem E.
* In `R_P`, left multiplication by `z` is an endomorphism of `R/dR` whenever
  `zd` lies in `dR`, in particular for `d` in the centralizer of `z`, which is
  `K[z^{±1}][w^{±1};sigma]`. Such anchors whose lowest and highest
  `w`-coefficients are monomials give modules finite over `T` (PR-49). The named
  open instance `w^2 + w(u_1 - 3 - z) + 1 + z` (CF-42) contains `u_1` and is not
  centralized by `z`. Whether an anchor of `w`-length at least 2 in this
  centralizer with a non-monomial end lies outside the audited producers is not
  decided here, and no endomorphism ring at an open anchor is computed.
* E2 is untouched. With `A_f = {r : fr in I}`, a coefficient on the first
  source retains `I + gA_f`, the same right ideal as a central scalar, so it
  does not lower `Kdim R/Q` when that exceeds the level.

## 6. Checks

`python3 -I research/lane_W19_M_check.py` works in `T` with coefficients in
`F_2[mu_1^{±1}, mu_2^{±1}]` and exact exponent arithmetic. About 260 of its 369
checks are convention and sample controls. It verifies:

* convention controls (the relations of `T`, `alpha` multiplicative and
  commuting with `theta`, the quotient map `M -> T/m_0T` being `T`-linear and
  `w`-equivariant, on seeded random samples);
* Section 3.4: `v_1 b = 0` in `M` and the three identities for `v_1R = m_0T`;
* Example A: the formula for `y`; `yb` not in `m_0T`; membership of `g`, `f+g`,
  `z^k f + g` (`|k| <= 6`) and sample `lambda f + g` in `(1+z)T` or
  `(1+z+z^2)T`; these right ideals are proper, `alpha`-stable on samples and do
  not contain `v_1`; retention `((z+z^2)f+g)b = gb` modulo `I`; the certificate
  `sum G_k c_k = kappa^2 sigma(kappa)(1+mu_2^3)(1+mu_1^3 mu_2^6)`, where
  `G_0 = x sigma(kappa) + alpha(x) kappa` and
  `G_{k+1} = x z^{-3} theta^3(G_k) + G_k (v_1 + kappa) z^{-3}` for the class `x`
  of `(z+z^2)f + g`;
* Example B: the formula for `y'`; `y'b` not in `m_0T`; `xi` is `T`-linear,
  `w`-equivariant, nonzero and kills the right ideal generated by the
  `alpha`-translates of `v_1 + y'` on samples; the analogous certificate for
  `z v_1 + y'`.

`Singular -q research/lane_W19_M_cross.sing` is an independent cross-check of
the two positive cases, Example A(c) and Example B(c). It realises `T` as a
quotient of a G-algebra over `F_2(mu_1,mu_2)`, turns right ideals into left
ideals by the anti-automorphism `u_i -> u_i`, `z -> z^{-1}` (with convention
controls on products), and finds the unit ideal for the right ideal generated by
the class and its `alpha`-translate. PASS.

All statements of Sections 1, 2, 3.2, 3.3 and 4 are written proofs and are not
machine-checked; the two certificates prove Example A(c) and Example B(c)
without Corollary 3.5.

## 7. Cycle record

```text
TASK / MODE / RESULT: W19-M / DISCOVER / conditional producer (Theorem E), verified at
  one finite-centre 1-critical cell that was already covered; two exact examples;
  E1 not removed.
CLAIM AND SCOPE: (S),(N), any centre. Theorem E: a 1-critical Goldie-torsion M with a
  commutative Lambda in End_R(M) whose simple quotients are Lambda-wide or
  Lambda-scalar, with fewer than |Lambda/p| scalar classes at each maximal ideal p,
  satisfies G(M). Theorem 3.3: this holds at R_P, I = (w-1)R, every p,
  Lambda = F_p[z^±]. Example A (p = 2): second-call data where f, g, f+g and all
  z^k f + g fail and (z+z^2)f + g succeeds. Example B: the central unit fails
  through a C-torsion quotient and z f + g succeeds.
EVIDENCE: written proofs in Sections 1-3 (SA, one context-free reader pass); inputs
  CF-2 Lemma 1 with its simultaneous version, L1b 1.1-1.3 and Proposition A, core
  Lemmas 3.1, 3.2, 3.4, L4 Section 2, L4b Theorem 1, Lemmas 2.1, 2.2, 3.1, 3.2,
  (B.1), (B.2), W13-E1 Proposition 3, colon transversality Section 4;
  research/lane_W19_M_check.py, 369 exact checks, PASS; research/lane_W19_M_cross.sing
  (Singular Plural, independent cross-check of the two positive cases), PASS.
FIRST GAP: second-call data at level 0 with R/I 1-critical  =>  a subgroup Gamma of
  Mt ∩ ann_M(b) with a generator of M/(yb)R in y + Gamma. Proved sufficient forms:
  infinite spans (Lemma 1.2) and wide-or-scalar endomorphisms (Theorem E). No
  general producer.
SURVIVING CONDITIONAL SUFFIX: Lemma 1.1 with Lemma 1.2 (level 0); Remark 1.3 (any
  level, zero offset, no test lists); Theorem E; Corollary 2.1.
NON-CLAIMS: no new cell of the affine identity; no statement at open R_P anchors;
  nothing on E2; the merge statement itself is the finite-centre interface, not new;
  Example B does not decide whether its second source alone generates; no novelty
  claim.
LEDGER: proposed rows below (new: endomorphism pencil; the F_2-span and the units
  z^k are insufficient at (R_P, w-1); notes on CF-22, CF-45, CF-48).
NEXT DISTINCT ACTION: decide whether an R_P anchor of w-length >= 2 in the
  centralizer K[z^±][w^±;sigma] of z with a non-monomial end is outside the audited
  producers; if so, test wide/scalar there with Lambda = F_p[z^±]. Otherwise compute
  End_R of a 1-critical subquotient at the CF-42 instance: an endomorphism
  transcendental over F_p gives a wide/scalar test, finite rings close this route
  there.
```

## 8. Ledger rows (integrated after audit as CF-49 and CF-50; notes appended to CF-22, CF-45, CF-48)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| CF-49 (proposed) | Endomorphism pencil: `f' = cf + g` with `c` in a commutative `Lambda ⊆ Id(I)` (an additive group if no scalar quotient occurs), not natural and not invertible; inclusion automatic (CF-45 step 6'); selection by additive rank (CF-2) on `Lambda`-wide simple quotients and by residue classes on `Lambda`-scalar ones | CONDITIONAL | Theorem E: a 1-critical `M` whose simple quotients are wide or scalar, with fewer scalar classes at each maximal ideal `p` than elements of `Lambda/p`, satisfies `G(M)`, any centre. Verified at `R_P`, `w-1` (`Lambda = F_p[z^±]`; another proof of the PR-49 cell, where (Ch) of CF-45 fails) and at `A_2(Q)`, `x_1` (additive group `A_1`). For finite `Lambda` nothing beyond the finite-head case. Reopen with an open anchor whose 1-critical subquotients have an endomorphism transcendental over the prime field; SA | W19-M §§1-3 |
| CF-50 (proposed) | The central pencil and the units `z^k` of `End_R(M)` in the merge at a 1-critical module over `F_2` | PROVED-OBSTRUCTION | `R_P`, `p = 2`, `I = (w-1)R`: second-call data with `f`, `g`, `f+g` and every `z^k f + g` (equivalently `f + z^k g`) failing, while `(z+z^2)f + g` succeeds (Example A, exact); method level only, the affine identity holds there; no reopen; SA | W19-M §3.5 |
| CF-22 (note) | Annihilator shift | unchanged | The additive rank lemma selects a good shift on the wide simple quotients when the shift group contains `Lambda v` (CF-49); at `R_P`, `w-1` the shift group is exactly `Lambda v` | W19-M §§1, 3.4 |
| CF-45 (note) | Natural pencil | unchanged | Non-natural endomorphisms are treated for 1-critical `M` under the wide/scalar hypothesis in CF-49 | W19-M §3 |
| CF-48 (note) | Supplement merge | unchanged | The multiplier `d_1` in the `A_2(Q)` table is explained by a direct-sum decomposition and the coefficient criterion of bilateral merge §5(d) | W19-M §4.3 |
