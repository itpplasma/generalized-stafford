# Lane W22-E: right ideals avoiding the monoid C_m

Lane W22-E (wave 22), mode DISCOVER with a falsifier duty, 11 November 2026. Written
proofs. Independent proof-audit at 6a49cb2 (task W22-E-R): Sections 2-5 PASS, reader pass
REPAIR (wording); repairs applied; the cited items of Reyes (2010) were checked against
the author text. Not formalized, no novelty or priority claim. `Winf` is neither
proved nor refuted for the standing class.

Cited repository results: [W22-A] = [lane W22-A](lane-W22-A-bottom-rung.md), Corollary
3.2, Proposition 5.1, Section 6.1, Lemma 7.0, Corollary 7.2, Proposition 7.3 and Section
7.5; [W21-F] = [lane W21-F](lane-W21-F-weakest-toy.md), facts (N1), (N4), the statement
`W0` and Proposition 3.3. Checker: `python3 -I research/lane_W22_E_check.py` (Section 5).
Literature: [Re] M. L. Reyes, *A one-sided Prime Ideal Principle for noncommutative
rings*, J. Algebra Appl. 9 (2010) 877-919; item numbers and pages refer to the author
text https://www.math.uci.edu/~mreyes/cpip.pdf .

## 0. Results

(A) **The Completely Prime Ideal Principle gives nothing beyond 1-criticality
(Proposition 2.3).** Every
`(I : u)`, `u` outside `I`, is comonoform and hence completely prime in the sense of [Re]
whether or not `Winf` fails, because `N` is 1-critical. The family `F_m` of right ideals
`J` such that every element of `R/J` is killed by an element of `C_m` is a right Gabriel
filter, hence a divisible right Oka family ([Re] Proposition 6.20), and in a failure
every `(I : u)` is maximal outside `F_m` and outside the larger family of right ideals
meeting `C_m`. The conclusion of the Completely Prime Ideal Principle is therefore
already known, and it says nothing about two-sidedness.

(B) **Torsion-class form (Proposition 3.2).** Let `T_m` be the class of modules in which
every element is killed by an element of `C_m`. It is closed under submodules, quotients,
extensions and direct sums and contains every module of finite length. For the whole
standing class over one ring `R` and one maximal right ideal `m`, `Worb` at `m` for every
`N` is equivalent to: every finitely generated Goldie-torsion module of Krull dimension
at most 1 lies in `T_m`; that `Winf` fails at `m` for no `N` is equivalent to: every
nonzero such module has a nonzero element killed by an element of `C_m`.

(C) **Subring transfer (Propositions 4.1, 4.2).** For a subring `A` of `R`, an element of
`A` is a zero-divisor on `N` over `A` iff it is one over `R`. Hence `W0(N)` holds as soon
as `N` contains a simple `A`-submodule for some subring `A` that is simple and not a
division ring; and if `A` is simple and not Artinian, every right ideal of `A` of finite
colength meets `C_m` for every maximal right ideal `m` of `R`. A failure of `W0` (in
particular of `Winf`) therefore needs a module `N` that has no simple `A`-submodule for
any such subring, and on which every simple non-Artinian subring `A` whose nonzero right
ideals all have finite colength acts freely: `nA` is isomorphic to `A` for every
`n != 0`. Since `W0` already holds when the centre of `R` is infinite ([W21-F]
Proposition 3.3(2)), which includes every simple ring containing a copy of `A_1` over a
field of characteristic 0, these conditions matter only for subrings of prime characteristic.

(D) **The example `A_2` at `x_1` to the end (Section 5).** Every element of
`N = A_2/x_1A_2` is killed by an element of `C_m`, for every maximal right ideal `m`;
for an element involving `d_1^i` with `i <= t` and `m` containing `x_1`, the product
`d_1 (x_1 d_1 - 1) ... (x_1 d_1 - t - 1) = x_1^(t+1) d_1^(t+2)` of elements outside `m`
kills it. The mechanism is Corollary 7.2 of [W22-A] inside the subring `<x_1, d_1>`.

## 1. Conventions and notation

Rings are associative and unital, subrings share the identity, modules are right modules
and products keep their displayed order. A module is 1-critical if its
Gabriel--Rentschler dimension is 1 and every proper quotient has finite length; it is
Goldie-torsion if each element is killed by a regular element (regular on both sides). **Standing class:** `R`
simple and right Noetherian, `N = m_0 R` cyclic, 1-critical and Goldie-torsion,
`I = ann(m_0)`. By [W21-F] (N1) every nonzero submodule of `N` is 1-critical of finite
colength, and by (N4) `R` is not Artinian.

| Symbol | Meaning |
| --- | --- |
| `(J : u)` | `{x in R : ux in J}`; `ann(nu) = (ann(n) : u)`; [Re] writes `u^(-1)J` |
| `Z_A(M)` | for a subring `A`: the elements of `A` that kill some nonzero element of `M`; `Z(M) = Z_R(M)` |
| `m`, `S`, `s_0`, `C_m` | a maximal right ideal, `S = R/m`, `s_0 = 1 + m`, the monoid of finite products of elements outside `m` (it contains 1) |
| `T_m` | the class of modules `M` such that every element of `M` is killed by some element of `C_m` |
| `F_m`, `G_m` | `F_m = {J : R/J in T_m}`; `G_m = {J : J meets C_m}` (right ideals `J`) |
| `Winf(N)` | `Z(N)` lies in no maximal right ideal; it *fails at* `m` if `Z(N)` lies in `m` |
| `Worb` at `m` | `I` meets `C_m` |
| `W0(N)` | two nonzero elements of `N` have annihilators with sum `R` ([W21-F]) |

By [W22-A] Lemma 7.0(2), `Winf` fails at `m` iff `C_m` meets no `ann(n)`, `n != 0`; so
`Worb` at `m` implies that `Winf` does not fail at `m`, and `W0(N)` implies `Winf(N)`.
Terms from [Re]: a proper right ideal `P` is *completely prime* if `aP ⊆ P` and `ab` in
`P` imply `a` in `P` or `b` in `P` (Definition 2.1, p. 3); a family `F` of right ideals
with `R` in `F` is a *right Oka family* if `I + aR` and `(I : a)` in `F` imply `I` in
`F` (Definition 3.1, p. 9); a nonzero module is *monoform* if every nonzero homomorphism
from a submodule of it into it is injective (Proposition 6.1(5) and Definition 6.2,
pp. 26-27), and `P` is *comonoform* if `R/P` is monoform; a *right Gabriel filter* is a
nonempty family of right ideals closed under enlargement, finite intersection and
`J -> (J : x)`, and satisfying axiom (4) of Definition 6.19 (p. 32).

## 2. The Oka route

**Lemma 2.1.** Let `R` be simple and not Artinian and `m` a maximal right ideal. The class
`T_m` is closed under submodules, quotients, extensions and direct sums, and it contains
every module of finite length.

*Proof.* Submodules and quotients are clear. Let `K` be a submodule of `M` with `K` and
`M/K` in `T_m`, and `x` in `M`. Some `c` in `C_m` has `xc` in `K`, and some `c'` in `C_m`
has `xcc' = 0`; `cc'` lies in `C_m`. A finite direct sum is an iterated extension, and
each element of an arbitrary direct sum lies in a finite subsum. If `M` has finite
length and `x` is in `M`, then `R/ann(x)` is isomorphic to `xR` and has finite length, so
`ann(x)` meets `C_m` by [W22-A] Corollary 7.2. `[]`

**Lemma 2.2.** A 1-critical module `M` is monoform.

*Proof.* Let `C` be a submodule of `M` and `f: C -> M` a nonzero homomorphism. If
`ker f != 0`, then `C/ker f` has finite length because `C` is 1-critical (a nonzero
submodule of a 1-critical module is 1-critical), and it is isomorphic to the nonzero
submodule `f(C)` of `M`, which is 1-critical and hence not of finite length. So `f` is
injective. `[]`

**Proposition 2.3.** Let `R`, `N` be in the standing class and `m` a maximal right ideal.

1. For every `u` outside `I`, the right ideal `(I : u)` is comonoform and completely prime.
2. `F_m` is a right Gabriel filter, hence a divisible right Oka family. It is contained
   in `G_m` and contains every right ideal of finite colength.
3. If `Winf` fails at `m`, then for every `u` outside `I` the right ideal `(I : u)` is a
   maximal element of the complement of `F_m` and of the complement of `G_m`.

*Proof.* (1) `R/(I : u)` is isomorphic to `m_0 u R`, which is 1-critical by (N1) and
hence monoform by Lemma 2.2; comonoform right ideals are completely prime by [Re]
Proposition 6.3 (p. 27). (2) We check the four axioms of [Re] Definition 6.19 with
Lemma 2.1. If `J ⊆ J'`, then `R/J'` is a quotient of `R/J`. `R/(J ∩ J')` embeds in
`R/J ⊕ R/J'`. `R/(J : x)` is isomorphic to the submodule `(xR + J)/J` of `R/J`. For
axiom (4) let `J'` be in `F_m` and `(J : x)` in `F_m` for every `x` in `J'`; then every
element `x + J` of the submodule `(J' + J)/J` of `R/J` generates a module isomorphic to
`R/(J : x)`, which lies in `T_m`, and `R/(J' + J)` is a quotient of `R/J'`; so `R/J` is an
extension of two modules in `T_m`. By [Re] Proposition 6.20 (p. 33) a right Gabriel
filter is a divisible right Oka family. If `R/J` lies in `T_m`, the element `1 + J` is
killed by some `c` in `C_m`, and `c` lies in `J`; so `F_m ⊆ G_m`. Right ideals of finite
colength lie in `F_m` by Lemma 2.1. (3) By [W22-A] Lemma 7.0(2) the monoid `C_m` does not
meet `(I : u) = ann(m_0 u)`, so `(I : u)` is outside `G_m`, hence outside `F_m`. A right
ideal strictly containing `(I : u)` has a quotient that is a proper quotient of
`m_0 u R`, of finite length by (N1), so it lies in `F_m` and in `G_m`. `[]`

So the Completely Prime Ideal Principle ([Re] Theorem 3.4, p. 9), applied to the right
Oka family `F_m`, returns statement (1), which holds without any failure. Whether `G_m`
is a right Oka family is not decided here; by [Re] Example 5.19 (p. 24), `G_m = F_m` when
`C_m` is a right Ore set. A completely prime right ideal need not be two-sided:
`x_1 A_2` in Section 5 is comonoform and not two-sided. So statement (1) cannot conflict
with the simplicity of `R`, and the inference that would make it conflict, from
completely prime to two-sided, is invalid.

## 3. The torsion-class form

**Lemma 3.1.** Let `R` be right Noetherian and `M` a nonzero finitely generated
Goldie-torsion module of Krull dimension at most 1. Then `M` has a nonzero cyclic
submodule that is Goldie-torsion and either simple or 1-critical.

*Proof.* Submodules of Goldie-torsion modules are Goldie-torsion, element by element. If
`M` has a simple submodule we are done. Otherwise no nonzero submodule `K` has finite
length, so each has Krull dimension 1. If no nonzero submodule were 1-critical, each
nonzero `K` would have a nonzero submodule `K'` with `K/K'` not of finite length; starting
from `M` this gives a strictly descending chain with infinitely many factors of Krull
dimension 1, which the definition of Krull dimension excludes for a module of dimension 1.
So some nonzero `K` is 1-critical, and so is every nonzero cyclic submodule of `K`. `[]`

**Proposition 3.2.** Let `R` be simple and right Noetherian and `m` a maximal right ideal.

1. A module `N` of the standing class either lies in `T_m` or has no nonzero submodule in
   `T_m`; in a failure of `Winf` at `m`, no nonzero element of `N` is killed by an element
   of `C_m`.
2. The following are equivalent: (a) `Worb` holds at `m` for every `N` of the standing
   class over `R`; (b) every `N` of the standing class over `R` lies in `T_m`; (c) every
   finitely generated Goldie-torsion module of Krull dimension at most 1 lies in `T_m`.
3. The following are equivalent: (a) `Winf` fails at `m` for no `N` of the standing class
   over `R`; (b) every nonzero finitely generated Goldie-torsion module of Krull dimension
   at most 1 has a nonzero element killed by an element of `C_m`.

*Proof.* The plan for (2) is to take the largest submodule in `T_m` and enlarge it by a
critical cyclic submodule of the quotient. (1) If `K != 0` is a submodule in `T_m`, then
`N/K` has finite length by (N1), so it lies in `T_m` by Lemma 2.1, and so does `N`. The
second sentence is [W22-A] Lemma 7.0(2). (2) (c) implies (b) and (b) implies (a)
directly. Assume (a) and let `M` be as in (c). As `M` is Noetherian, the sum `K` of its
submodules in `T_m` is a finite sum and lies in `T_m` (Lemma 2.1). If `K != M`, Lemma 3.1
gives a nonzero cyclic submodule `C/K` of `M/K` that is simple or 1-critical and
Goldie-torsion. A simple one lies in `T_m` by Lemma 2.1. A 1-critical one is in the
standing class, and so is each of its nonzero cyclic submodules `zR` by (N1); by (a)
`ann(z)` meets `C_m`, so `C/K` lies in `T_m`. Then `C` lies in `T_m` and strictly
contains `K`, a contradiction. (3) (b) implies (a) since `N` is such a module, and (a)
implies (b) by Lemma 3.1, Lemma 2.1 for a simple submodule, and (a) for a 1-critical
one. `[]`

So, for one ring and one maximal right ideal, `Worb` for the whole class is the
statement that the Goldie-torsion modules of Krull dimension at most 1 are torsion for
the hereditary torsion class `T_m`, and the gap between `Winf` and `Worb` for the class
consists of modules with an element killed by `C_m` but without a nonzero submodule in
`T_m`. Since `C_m` need not be a right Ore set, the elements killed by `C_m` need not form
a submodule.

## 4. Subring transfer

**Proposition 4.1.** Let `R` be a ring, `M` a module and `A` a subring of `R`.

1. `Z_A(M) = Z_R(M) ∩ A`. If the right ideal of `A` generated by `Z_A(M)` is `A`, then
   `Winf(M)` holds over `R`.
2. Suppose `M` contains an `A`-submodule `V` that is simple as an `A`-module, and two
   nonzero elements `v`, `v'` of `V` have different annihilators in `A`. Then
   `ann_R(v) + ann_R(v') = R`; for `M = N` in the standing class this is `W0(N)`. Two
   such elements exist whenever `A` is simple and not a division ring.

*Proof.* (1) The first statement is the definition. If `1 = z_1 a_1 + ... + z_k a_k` with
`z_j` in `Z_A(M)` and `a_j` in `A`, the same relation holds in `R`, and `Z_A(M)` lies in
`Z_R(M)`. (2) `ann_A(v)` and `ann_A(v')` are maximal right ideals of `A`, since
`A/ann_A(v)` is isomorphic to `vA = V`; being different, they have sum `A`. So
`1 = alpha + alpha'` with `v alpha = 0` and `v' alpha' = 0`, and `alpha`, `alpha'` lie in
`ann_R(v)` and `ann_R(v')`. Suppose now that all nonzero elements of `V` have the same
annihilator `Q` in `A`. For `a` in `A` with `va != 0`, `Q = ann_A(va) = (Q : a)`, so
`aQ ⊆ Q`; for `a` in `Q` also `aQ ⊆ Q`. So `Q` is a proper two-sided ideal of `A`. If `A`
is simple, `Q = 0` and `A_A` is isomorphic to the simple module `V`; then `aA = A` for
every `a != 0`, every nonzero element has a right inverse, and `A` is a division ring
(if `ab = 1` and `bc = 1`, then `a = abc = c`). `[]`

**Proposition 4.2.** Let `R` be a ring, `A` a subring that is simple and not Artinian,
`m` a maximal right ideal of `R` and `K` a right ideal of `A` with `A/K` of finite
length. Then `K` meets `C_m`. In particular, if an element `n` of an `R`-module has `nA`
of finite length as an `A`-module, then `ann_R(n)` meets `C_m` for every maximal right
ideal `m` of `R`.

*Proof.* The right ideal `m ∩ A` of `A` does not contain 1; let `m''` be a maximal right
ideal of `A` containing it. An element of `A` outside `m''` lies outside `m`, so the
monoid of products of elements of `A` outside `m''` lies in `C_m`. By [W22-A] Corollary
7.2, applied to the simple non-Artinian ring `A`, its maximal right ideal `m''` and `K`,
the right ideal `K` contains such a product. For the second statement take
`K = ann_R(n) ∩ A`, with `A/K` isomorphic to `nA`. `[]`

**Corollary 4.3 (necessary conditions for a failure).** Let `R`, `N` be in the standing
class and suppose `W0(N)` fails, for example because `Winf` fails at some `m`.

1. For every subring `A` that is simple and not a division ring, `N` has no simple
   `A`-submodule.
2. For every subring `A` that is simple, not Artinian, and in which every nonzero right
   ideal has finite colength, `ann_R(n) ∩ A = 0` for every `n != 0`: each `nA` is a
   free `A`-module of rank one.
3. If `Winf` fails at `m`, then for every subring `A` the set `Z_A(N)` lies in the
   proper right ideal `m ∩ A` of `A`.

*Proof.* (1) is Proposition 4.1(2). (2) If `ann_R(n) ∩ A != 0`, then `nA` is a nonzero
`A`-module of finite length; it has a simple `A`-submodule, contrary to (1). (3) is
Proposition 4.1(1) with [W22-A] Lemma 7.0(2). `[]`

The criterion of Proposition 4.1(2) is of a different kind from the unit criterion
([W22-A] Corollary 3.2) and the idempotent criterion ([W21-F] Proposition 3.3): it
uses a simple subring rather than units or idempotents of `R`. It does not settle `Winf`:
nothing here produces, in a general simple right Noetherian ring, a simple subring over
which `N` has a simple submodule. Its reach in the open part of the problem is limited:
a simple ring containing a copy of the Weyl algebra `A_1` over a field of characteristic 0
has characteristic 0, so its centre, a field because the ring is simple, contains the rationals and is infinite, and
there `W0` holds already by [W21-F] Proposition 3.3(2). With finite centre the subrings
`A` of Corollary 4.3 have prime characteristic.

## 5. The example `A_2` at `x_1`, to the end

Let `k` be a field of characteristic 0 and keep the notation of [W22-A] Section 6.1:
`R = A_2 = A ⊗ B` with `A = <x_1, d_1>`, `B = <x_2, d_2>`, `d_i x_i - x_i d_i = 1`,
`L = A/x_1A` with basis `[d_1^i]`, `i >= 0`, `[d_1^i] d_1 = [d_1^(i+1)]`,
`[d_1^i] x_1 = i [d_1^(i-1)]`, and `N = R/x_1R = L ⊗ B`, `m_0 = [1] ⊗ 1`. This ring has
infinite centre, so `W0(N)` is known by [W21-F] Proposition 3.3(2); the point here is
which products of elements outside `m` kill which elements, and why.

**Proposition 5.1.**

1. `L ⊗ 1` is an `A`-submodule of `N` that is simple as an `A`-module, and
   `1 = x_1 d_1 + (1 - x_1 d_1)` with `m_0 x_1 d_1 = 0` and `([d_1] ⊗ 1)(1 - x_1 d_1) = 0`.
2. Let `m` be a maximal right ideal of `R` and `n = sum_(i <= t) [d_1^i] ⊗ b_i` in `N`.
   Then `n` is killed by an element of `C_m`. If `m` contains `I = x_1R`, then `d_1` and
   `x_1 d_1 - j` (`j >= 1`) lie outside `m`, and the product
   `d_1 (x_1 d_1 - 1)(x_1 d_1 - 2) ... (x_1 d_1 - t - 1) = x_1^(t+1) d_1^(t+2)` kills `n`.
   So `N` lies in `T_m` for every `m`.

*Proof.* (1) If `u = sum_(i <= s) c_i [d_1^i]` with `c_s != 0`, then
`u x_1^s = s! c_s [1]`, so every nonzero `A`-submodule of `L` contains `[1]` and equals
`L`; and `L ⊗ 1` is isomorphic to `L` as an `A`-module. The relation holds since
`[1] x_1 = 0` and `[d_1](1 - x_1 d_1) = [d_1] - [1] d_1 = 0`. By Proposition 4.1(2) this is
`W0(N)`, the relation found in [W22-A] Section 6.1. (2) Since `x_1` commutes with `B`,
`n x_1^(t+1) = sum [d_1^i] x_1^(t+1) ⊗ b_i = 0`, so `ann_R(n) ∩ A` contains `x_1^(t+1)A`,
which has finite colength in `A` (the factors `x_1^j A / x_1^(j+1) A` are isomorphic to
`L`, as `x_1` is regular). Proposition 4.2 with the simple non-Artinian ring `A` gives an
element of `C_m` in `ann_R(n)`. If `m` contains `x_1R`, then `m ∩ A` is a proper right ideal
of `A` containing the maximal right ideal `x_1A`, so `m ∩ A = x_1A`. The images of `d_1`
and of `x_1 d_1 - j` in `A/x_1A = L` are `[d_1]` and `-j [1]`, both nonzero, so these
elements lie outside `x_1A`, hence outside `m`. The product identity is the case `t + 1`
of the identity of [W22-A] Section 7 (checked in `research/lane_W22_A_check.py` and
`research/lane_W22_E_check.py`), and `x_1^(t+1)` kills `n`. `[]`

So the products that kill elements of `N` come from the subring `A` alone: each cyclic
`A`-submodule `nA` of `N` has finite length, and Corollary 7.2 of [W22-A] inside `A`
supplies the product. In the language of [W22-A] Proposition 7.3, a failure at `m`
containing `I` would make `(I : d_1) = ann([d_1] ⊗ 1)` maximal among the right ideals
avoiding `C_m`, but it contains `1 - x_1 d_1`, which lies outside `m`. Corollary 4.3(2)
states the general form of this obstruction: in a failure, no element of `N` has a
nonzero annihilator in a simple non-Artinian subring whose nonzero right ideals have
finite colength.

## 6. The remaining questions, the falsifier side and the first gap

*Sums of two annihilators.* For nonzero `n`, `n'` with `ann(n) != ann(n')`, the right ideal
`ann(n) + ann(n')` strictly contains `ann(n)` (if `ann(n') ⊊ ann(n)`, then `nR`, isomorphic to `R/ann(n)`, would be a proper
quotient of `n'R`, of finite length by (N1), although it is 1-critical), so in a
failure at `m` it contains some `c` in
`C_m`, and `c` lies in `m`; then `nc` and `n'c` are nonzero. This is the case
`J = ann(n) + ann(n')` of [W22-A] Proposition 7.3(1) and of Proposition 2.3(3), and no
further constraint was obtained from it.

*The left form.* Over a domain a failure at `m` says `(I : u) ∩ Rc = (I : u)c` for every
`u` outside `I` and every `c` in `C_m` ([W22-A] Proposition 5.1 applied to each
`m_0 u R`), which is the statement that `I` is closed: `uc` in `I` with `c` in `C_m`
forces `u` in `I`. Ascending chains of right ideals do not control the left ideals `Rc`,
and `R` is not assumed left Noetherian; no use of ACC with this form was found. In
Section 5 the element `c = d_1 (1 - x_1 d_1) = -x_1 d_1^2` of `C_m` (for `m` containing
`I`) lies in `I ∩ Rc` and not in `Ic`, since `c = x_1 r c` would give `x_1 r = 1`.

*Falsifier side.* A ring with a failure of `Winf` for `N` must have all of the following:
finite centre and hence prime characteristic, no idempotent other than 0 and 1, and no
nonzero submodule of `N` with nonzero radical ([W21-F] Proposition 3.3); units that do
not span `R`, and more precisely vectors `s_0 v`, `v` a unit, spanning a subspace of
finite dimension of `R/m` over its endomorphism ring ([W22-A] Corollary 3.2); a nonzero
closed right ideal `I` in the sense above, so that `N` has no nonzero submodule in the
hereditary torsion class `T_m` (Proposition 3.2(1)); and the subring conditions of
Corollary 4.3. No ring with all these properties was constructed, and no class of rings
satisfying the other hypotheses was excluded beyond the ones listed.

*First gap.* For one simple right Noetherian ring `R` with finite centre and one maximal
right ideal `m`, the open statement is unchanged from [W22-A] Section 7.5. By
Proposition 3.2(3) it can be stated as:

> Every nonzero finitely generated Goldie-torsion module of Krull dimension at most 1
> has a nonzero element killed by a product of elements outside `m`.

The stronger statement `Worb` for the whole class is, by Proposition 3.2(2), that every
such module lies in `T_m`. The tools of this note produce the required element only
from finite-length submodules over simple non-Artinian subrings (Proposition 4.2), from
idempotents, or from units, and none of these is available in a general simple right
Noetherian ring.

**Non-claims.** `Winf`, `Worb` and `W0` are neither proved nor refuted for the standing
class. No ring with a failure is claimed. It is not claimed that `G_m` is a right Oka
family, that `C_m` is a right Ore set, or that `F_m = G_m`. The results of Sections 2
to 4 are elementary and are not claimed to be new; Proposition 2.3(1) is an immediate
consequence of [Re] Proposition 6.3. Section 5 lies in a ring with infinite centre,
where `W0` is already known, and is an illustration, not evidence for the open case.
