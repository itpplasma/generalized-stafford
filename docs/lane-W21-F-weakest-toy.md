# Lane W21-F: the statements W0, W and T0 below G2 and claim C

Lane W21-F (wave 21), mode DISCOVER with a falsifier duty, 11 November 2026. Written
proofs. Independent proof-audit at a230dd7 (task W21-F-R): the ladder and the automatic
cases PASS with no invalid implication; the examples and the reader pass REPAIR (one
statement scope in Remark 3.6, the checker-coverage sentence, wording); all applied.
Not formalized, no novelty or priority claim. Checker for polynomial identities of
Section 6 and Remark 3.6: `python3 -I research/lane_W21_F_check.py` (82 checks).

Cited repository results: [P] = [PLAN](../PLAN.md) Sections 1 and 4 (G2, G3, claim C);
[L1b] = [lane L1b](lane-L1b-fs-delta1.md) 1.3, 1.4;
[core] = [core theorem](core-theorem.md) Theorem A' and I1;
[L4] = [lane L4](lane-L4-rp-candidate.md) Section 2 and Lemma 3.1;
[L4b] = [lane L4b](lane-L4b-rp-critical-anchor.md) Theorem 1;
[W21-D] = [lane W21-D](lane-W21-D-independence.md) Lemma 3.1, Theorem 3.2, Remark 3.5.

## 0. Results

The statements are defined in Section 1; the standing class is a simple right
Noetherian ring `R` with a cyclic 1-critical Goldie-torsion module `N = R/I`. Results
(A) to (E) are stated for this class; each proposition names the hypotheses it uses.
None of `W0`, `W`, `T0` is proved for the whole class, and no counterexample is given.

(A) **Implications (Proposition 2.1).** `C'(I) => W(I) => W0(N)`, `W(I) => T0(I)`,
`G2 => W0(N)` and `G2 => T0(I)`; claim C gives `C'(I)`, and `G(N)` gives `W` at every
generator of `N`. `T0(I)` fails exactly when `I` is the only right ideal `I'` with
`R/I'` isomorphic to `N`.

(B) **Exact forms of W0 (Propositions 3.1, 3.2).** `W0(N)` holds iff some `a` has both
`a` and `1 - a` non-injective on `N`, iff some `a` is a non-trivial idempotent modulo
the annihilator of one element, iff some zero-divisor `c` on `N` and some `n != 0` have
`n` in `ncR`. `W0` passes from a submodule to the module, so the statement for the
whole class concerns arbitrarily small submodules.

(C) **Two further statements.** `V(I)`: some `q` outside `I` has `q^2` in `I`. Then
`W(I) => V(I) => T0(I)` (Proposition 4.3). `Winf(N)`: finitely many nonzero elements of
`N` have annihilators with sum `R`. Then `W0(N) => Winf(N)`; over a simple domain the
analogue of `Winf` holds in the injective hull of `N`; and in a ring that is neither simple nor right
Noetherian `Winf` can hold while `W0` and `T0` fail (Propositions 3.4, 3.5, Remark 3.6).

(D) **Where the statements are automatic (Propositions 3.3, 3.4, Corollary 4.2).** `W0`
holds for every nonzero module if `R` has an idempotent other than 0 and 1. `T0(I)`
holds if some unit of `R` does not idealize `I`, in particular if `R` is generated as a
ring by its units, and if `Rad(N) != 0`. `Winf(N)` holds if `R` is additively spanned
by its units. The two unit criteria (`T0` when units generate `R` as a ring, `Winf` when units
span `R` additively) cover every crossed product of a division ring by a group,
such as the test ring `R_P` of [L4].

(E) **Consequences of a failure (Propositions 4.1, 5.1).** They are the data a
counterexample must have.

(F) **Three worked examples (Section 6).** `A_2` at `x_1` and the model of [W21-D],
whose submodule lattices are known, and `R_P` at `w - 1`. In the model, two nonzero
elements `f, g` have comaximal annihilators iff every zero of every `f - lambda g`,
`lambda` in `F_p^x`, is a common zero of `f` and `g`; `W0` holds on every nonzero
submodule although the analogue of claim C fails there.

The first unproved implications are stated in Section 7.

## 1. Conventions and notation

Rings are nonzero, associative, unital; modules are right modules; products keep their
displayed order; regular means regular on both sides. A module is Goldie-torsion if
each element is killed by a regular element. A module is 1-critical if its
Gabriel--Rentschler dimension is 1 and every proper quotient has finite length.
**Standing class:** `R` simple and right Noetherian, `N = m_0 R` cyclic, 1-critical and
Goldie-torsion, `I = ann(m_0)`.

**Statements of [P].** G2: every finitely generated Goldie-torsion `R`-module is cyclic.
G3: for every regular `d`, every `a != 0` and every `B` there are `H, U, V` with
`1 = dU + (B + Ha)dV`. Claim C (equivalent to G3): for every right ideal `I` containing
a regular element with `R/I` critical and every `t != 0` there is `H` with
`I + HtR = R`; `C(I,t)` denotes this for one pair. G3 implies G2.

| Symbol | Meaning |
| --- | --- |
| `ann(x)` | right annihilator of a module element, a right ideal |
| `N[a]` | `{n in N : na = 0}`, the kernel of right multiplication by `a` on `N` |
| `Z(N)` | `{a in R : N[a] != 0}`, the zero-divisors on `N`; `Z(N)R` lies in `Z(N)` |
| generator | an element `g` with `gR = N`; `Gen(N)` is the set of generators |
| `U_I` | `{u in R : uR + I = R}`; `m_0 u` is a generator iff `u` is in `U_I` |
| `II(I)` | idealizer `{u : uI lies in I}`; `u -> phi_u`, `phi_u(m_0 r) = m_0 u r`, induces `II(I)/I = End_R(N)`; `u` idealizes `I` if it lies in `II(I)` |
| `Rad(N)` | intersection of the maximal submodules |
| `G(N)` | for every `x` in `N` and `s != 0` there is `h` in `N` with `N = (x + hs)R` |
| `C'(I)` | some `H` in `R` has `HI + I = R` |
| `W(I)` | some `n != 0` in `N` has `ann(n) + I = R` |
| `W0(N)` | some nonzero `m, n` in `N` have `ann(m) + ann(n) = R` |
| `T0(I)` | some `u` in `U_I` has `uI` not contained in `I` |
| `V(I)` | some `q` outside `I` has `q^2` in `I` |
| `Winf(N)` | some nonzero `n_1, ..., n_s` in `N` have `ann(n_1) + ... + ann(n_s) = R` |

**Facts used for the standing class.** (N1) Every nonzero submodule of `N` is 1-critical
and has finite colength. (N2) `N` has no nonzero submodule of finite length ([L1b] 1.4).
Hence a nonzero homomorphism from a submodule `X` of `N` to `N` is injective (its image
would otherwise be a nonzero submodule of finite length), and `End_R(X)` has no nonzero
nilpotent element. (N3) `N` is Noetherian, so surjective endomorphisms of `N` are
automorphisms. (N4) `R` is not Artinian (a simple Artinian ring has no nonzero
Goldie-torsion module), every nonzero module is faithful, and every simple module `S`
has infinite dimension over `D = End_R(S)`: if the dimension were `n`, the density
theorem would give `R = End_D(S)`, a simple Artinian ring.

## 2. The implications

**Proposition 2.1.** Let `R` be a ring, `N = m_0 R != 0`, `I = ann(m_0)`.

1. `W0(N)` holds iff some `a` in `R` has `N[a] != 0` and `N[1-a] != 0`, iff for some
   nonzero `m, n` the cyclic submodule `(m,n)R` of the direct sum of two copies of `N`
   is the direct sum of `mR` and `nR`.
2. `W(I)` holds iff some `n != 0` lies in `nI`, iff some `i` in `I` has `N[1-i] != 0`.
3. `T0(I)` holds iff some generator `g` has `gI != 0`. If `N` is Noetherian, this holds
   iff some generator has `ann(g) != I`, iff `I` is not the only right ideal `I'` with
   `R/I'` isomorphic to `N`.
4. `C'(I) => W(I)`, `W(I) => W0(N)` and `W(I) => T0(I)`. If `t != 0` lies in `I`, then
   `C(I,t) => C'(I)`.
5. Let `R` be simple right Noetherian and `N` Goldie-torsion and Noetherian. Then G2
   implies `W0(N)` and `T0(I)`. For any ring, if a generator `g` is killed by a regular
   element and `G(N)` holds, then `W(ann(g))` holds.
6. If `R` is commutative, `T0(I)` fails, and `W0(N)` fails when `N` is uniform.

*Proof.* (1) `ann(m) + ann(n) = R` iff some `a` has `ma = 0` and `n(1-a) = 0`; and iff
`(m,0)` lies in `(m,n)R`, that is, `(m,n)R` contains `(m,0)` and `(0,n)`. (2) `1 = k + i`
with `nk = 0` gives `n = ni`, and conversely. (3) The generators are the `m_0 u`, `u` in
`U_I`, and `m_0 u I = 0` iff `uI` lies in `I`. If `gI = 0` for a generator `g`, then
`m_0 -> g` is a surjective endomorphism, hence injective when `N` is Noetherian, so
`ann(g) = I`. The right ideals `I'` with `R/I'` isomorphic to `N` are the `ann(g)`, `g`
a generator. (4) Write `h = m_0 H`; if `hI = N` then `h != 0` and `h` lies in `hI`. `W(I)` is `W0` with
`m = m_0`. If `n != 0` and `ann(n) + I = R`, then `(m_0 + n)R` contains `m_0` and `n`
(take `a` in `ann(n)` with `1 - a` in `I`), so `g = m_0 + n` is a generator, and
`gI = nI` contains `n`. If `I + HtR = R` with `t` in `I`, then `HtR` lies in `HI`.
(5) The direct sum of two copies of `N` is finitely generated, and it is Goldie-torsion
because the regular elements form a right Ore set ([core] I1). So G2 gives a generator
`(g_1, g_2)`. Both `g_i` generate `N`, and `(g_1, 0)` in `(g_1,g_2)R` gives
`ann(g_1) + ann(g_2) = R`. This is `W0(N)`; and `ann(g_1) != ann(g_2)`, so by (3) not
all generators have annihilator `I`. For the last claim let `gb = 0` with `b` regular
and choose `h` with `(hb)R = N`; then `h != 0` lies in `hbR`, which lies in `h ann(g)`.
(6) In a commutative ring `ann(g) = ann(N)` for every generator. If
`ann(m) + ann(n) = R` and `x = mr = ns`, then `x` is killed by `ann(m) + ann(n)`, so
`mR` and `nR` meet in zero. `[]`

`W(I)` is stated in terms of the generator `m_0`. `W0` depends only on `N`, and so does
`T0` when `N` is Noetherian.

## 3. Forms of W0, and the statement Winf

**Proposition 3.1 (forms of W0).** Let `R` be a ring and `N` a module. The following
are equivalent.

1. `W0(N)`.
2. Some `a` has `N[a] != 0` and `N[1-a] != 0`.
3. Some `x` in `N` and `a` in `R` have `xa != 0`, `x(1-a) != 0` and `xa(1-a) = 0`.
4. Some `c` in `Z(N)` and `n != 0` have `n` in `ncR`.
5. Some `c` in `Z(N)`, `n != 0` and `r` in `R` have `n = nrc`.
6. Some `c, c'` in `Z(N)` have `cR + c'R = R`.

*Proof.* (1) and (2) are equivalent by Proposition 2.1(1). (2) to (3): if `ma = 0` and
`n(1-a) = 0`, put `x = m + n`; then `xa = n`, `x(1-a) = m`, `xa(1-a) = 0`. (3) to (2):
`xa` is killed by `1-a` and `x(1-a)` by `a`. (2) to (4), (5), (6): take `c = a`,
`c' = 1 - a` and `n` in `N[1-a]`, so `n = na`. (4) to (2): if `n = ncr`, then `a = cr`
kills `N[c]` and `1 - a` kills `n`. (5) to (2): put `y = nr`; then `yc = n != 0`, so
`y != 0`, and `ycr = y`; so `a = cr` kills `N[c]` and `1 - a` kills `y`. (6) to (1):
nonzero `m` in `N[c]` and `n` in `N[c']` have `ann(m) + ann(n) = R`. `[]`

Form (3) says that `a` is an idempotent modulo the right ideal `ann(x)` which is neither
0 nor 1 there; then `xR = xaR + x(1-a)R` is a sum of two cyclic submodules with comaximal
annihilators. Form (4) reads: `W0(N)` fails iff `ncR != nR` for every zero-divisor `c` on
`N` and every `n != 0`.

**Proposition 3.2 (monotonicity).** If `X` is a submodule of `N` and `W0(X)` holds, then
`W0(N)` holds. For the standing class, every nonzero cyclic submodule of `N` is again in
the class (N1), so "`W0(N)` for all `N` of the class" is equivalent to "every nonzero
submodule of every such `N` contains nonzero `m, n` with `ann(m) + ann(n) = R`". `[]`

**Proposition 3.3 (automatic cases).** Let `R` be simple right Noetherian.

1. If `R` has an idempotent `e` other than 0 and 1, then `W0(N)` holds for every nonzero
   module `N`.
2. For `N` in the standing class: if some nonzero submodule `X` has `Rad(X) != 0`, or if
   the centre of `R` is infinite, then `W0(N)` holds.

*Proof.* (1) `N` is faithful, so `Ne != 0` and `N(1-e) != 0`; the first is killed by
`1 - e`, the second by `e`. (2) `X` is finitely generated and `X/Rad(X)` has finite
length, so `G(X)` holds ([L1b] 1.3); with an infinite centre `G(N)` holds ([core]
Theorem A'). `G(X)` makes `X` cyclic, and Propositions 2.1(5) and 3.2 apply. `[]`

So `W0` is not preserved by Morita equivalence: for a division ring `D` it fails for the
module `D` and holds for every nonzero module over the ring of 2 by 2 matrices. For the
standing class it has content only when `R` has no idempotent other than 0 and 1 and
finite centre, at modules all of whose nonzero submodules have zero radical.

**Proposition 3.4 (the statement Winf).** Let `R` be a ring and `N` a module.

1. `W0(N)` implies `Winf(N)`.
2. `Winf(N)` holds iff `Z(N)` lies in no maximal right ideal, iff there is no maximal
   right ideal `M` such that every element of `R` outside `M` acts injectively on `N`,
   iff there are no simple module `S` and `s != 0` in `S` such that for every `n != 0`
   in `N` there is a homomorphism `nR -> S` with `n -> s`.
3. If `R` is simple and additively spanned by its units, and some nonzero element of
   `N` has nonzero annihilator, then `Winf(N)` holds.

*Proof.* (1), (2) `Z(N)` is the union of the `ann(n)`, `n != 0`, and `1` lies in their
sum iff it lies in a finite subsum. A proper right ideal lies in a maximal one.
`ann(n)` lies in `M = ann(s)` iff `n -> s` defines a homomorphism `nR -> sR = S`. (3)
Let `A` be the sum of the `ann(n)`, `n != 0`. For a unit `v`, `v ann(n) = ann(nv^{-1})`,
so `vA` lies in `A`; hence `A` is a nonzero two-sided ideal. `[]`

**Proposition 3.5 (Winf in the injective hull).** Let `R` be a simple domain and `E` an
injective module containing a nonzero element with nonzero annihilator (for instance the
injective hull of a module of the standing class, if `R` is a domain). Then there are
nonzero `x_1, ..., x_s` in `E` with `ann(x_1) + ... + ann(x_s) = R`.

*Proof.* The sum `A` of all `ann(x)`, `x != 0` in `E`, is shown to be a two-sided ideal.
It is a nonzero right ideal. Let `r != 0`, `x != 0` in `E` and `b` in `ann(x)`. The map
`rR -> E`, `ry -> xy`, is well defined because `R` is a domain, and it extends to `R`
because `E` is injective; so `x = x'r` for some `x'` in `E`, and `x' != 0`. Then
`x'rb = xb = 0`, so `rb` lies in `ann(x')`. Hence `RA` lies in `A`, and `A = R`. `[]`

The proof divides `x` by `r`, which is possible in `E` and not in `N`. No proof of
`Winf(N)` for the standing class is given here.

**Remark 3.6 (an example in a ring that is neither simple nor right Noetherian).** Let `p >= 3`, `O = F_p[x]`, and let `B'`
be the ring of the sums of the `u^n c_n` (`n >= 0`, `c_n` in `O`) with `cu = u c^p`. Let
`N = O` with `f·c = fc` and `f·u = f^p`. `B'` is a domain and is not simple (`x -> 0`
defines a ring homomorphism onto `F_p[u]`). It is not right Noetherian either: the right
ideals `J_k`, generated by the `u^n x` with `n <= k`, ascend strictly, because the
`u^{k+1}`-coefficient of every element of `J_k` lies in `x^p O`. `N = 1·B'` is cyclic, its submodules are the
ideals of `O`, so `N` is uniform and Noetherian with finite proper quotients. For
`g != 0`, `ann(g) = (u - g^{p-1})B'`: modulo this right ideal `u^n` is congruent to
`g^{p^n - 1}`, so the sum of the `u^n c_n` is congruent to the sum of the
`g^{p^n - 1} c_n`, which is zero for elements of `ann(g)`. Hence
`f·ann(g) = f(f^{p-1} - g^{p-1})O`, and `ann(f) + ann(g) = B'` iff `f^{p-1} - g^{p-1}`,
which is the product of the `f - lambda g`, `lambda` in `F_p^x`, is a unit of `O`. Then
`f - g` and `f - 2g` are constants, so `f, g` are nonzero constants and
`f^{p-1} - g^{p-1} = 0`. So `W0(N)` fails. Every generator of `N` is a nonzero constant
and has annihilator `(u-1)B'`, so `T0` fails. But `Winf(N)` holds: the sum of `ann(1)`
and the `ann(x - b)`, `b` in `F_p`, contains the elements `1 - (x-b)^{p-1}` of `O`, and
these have no common zero in an algebraic closure, since the zeros of the `b`-th one
are the elements of `F_p` other than `b`; so `1` is an `O`-combination of them. So
in a ring that is neither simple nor right Noetherian `Winf` does not imply `W0`. No
commutative Noetherian example of this kind exists, since there all annihilators of
nonzero elements of a uniform cyclic module lie in one prime ideal.

## 4. T0 and the statement V

**Lemma 4.0.** Let `R` be simple and not Artinian, and `L` a cyclic module of finite
length. Every element of `L` is a difference of two generators of `L`.

*Proof.* Write `L/Rad(L)` as the direct sum of powers `S_i^{k_i}` of pairwise
non-isomorphic simple modules, and `D_i = End_R(S_i)`. An element generates
`L/Rad(L)` iff for each `i` its `k_i` components in `S_i` are left `D_i`-independent
(density), and an element of `L` generates `L` iff its image does. Given `x` in `L`,
choose for each `i` components `g_{i,1}, ..., g_{i,k_i}` that are independent modulo the
`D_i`-span of the components of `x`; this is possible because `S_i` has infinite
dimension over `D_i` (the argument of (N4)). A lift `g` of this element and `g - x` are
generators. `[]`

**Proposition 4.1 (failure of T0).** Let `R` be simple, `I` a nonzero proper right ideal
and `N = R/I` Noetherian. Suppose `T0(I)` fails. Then:

1. `Gen(N) = Aut(N) m_0`, every generator has annihilator `I`, and
   `U_I = {u in II(I) : phi_u is an automorphism}`. `U_I` is closed under products,
   every unit `u` of `R` has `uI = I`, and the complement of `U_I` is stable under left
   and right multiplication by `R`.
2. `Rad(N) = 0`.
3. If `X` is a proper submodule with `N/X` of finite length and `R` is not Artinian,
   then some generator of `N/X` is not the image of a generator of `N`. For every simple
   quotient `pi : N -> S` the set `pi(Gen(N))` lies in `{s : sI = 0}`, a proper subgroup.

*Proof.* (1) By Proposition 2.1(3). A unit `u` and its inverse lie in `U_I`, so `uI` and
`u^{-1}I` lie in `I`. If `j` is not in `U_I`, then `jy` is not, since `jyR` lies in
`jR`. If `xj` is in `U_I`, then `x` is in `U_I`, `phi_x` is an automorphism, and
`m_0 j = phi_x^{-1}(m_0 xj)` is a generator. (2) Let `x` be in `Rad(N)`. Then `m_0 + x`
is a generator, so `(m_0 + x)I = 0` and `xI = 0`. The same holds for every `xr`, so
`x·RIR = 0`, and `RIR = R`. (3) Otherwise every generator `l` of `L = N/X` has `lI = 0`.
By Lemma 4.0 the generators span `L` additively, so `LI = 0` and `I` lies in the
two-sided ideal `ann_R(L)`, which is zero because `L != 0`. The last sentence follows
from (1); the subgroup `{s : sI = 0}` is proper because `S` is faithful. `[]`

**Corollary 4.2.** For `R`, `I`, `N` as in Proposition 4.1, `T0(I)` holds if some unit of
`R` lies outside `II(I)`; in particular if `R` is generated as a ring by its units. It
holds if `Rad(N) != 0`, and if generators lift along one quotient `N -> N/X` of nonzero
finite length (`R` not Artinian). `[]`

**Proposition 4.3 (the statement V).** Let `R` be a ring and `N = R/I != 0` a cyclic
module.

1. `V(I)` holds iff some `n != 0` lies in `m_0 ann(n)`, iff some `a` outside `I` has
   `a^2` in `aI + I`. `W(I)` implies `V(I)`.
2. Suppose `End_R(N)` has no nonzero nilpotent element (for instance `N` in the standing
   class, by (N2)). Then `V(I)` implies `T0(I)`: if `q` is outside `I` and `q^2` is in
   `I`, then `m_0(1-q)` is a generator with `m_0(1-q)I != 0`.
3. Under the hypothesis of (2), if `T0(I)` fails and `q^j` lies in `I` for some
   `j >= 1`, then `q` lies in `I`.

*Proof.* (1) If `q` is outside `I` and `q^2` in `I`, then `n = m_0 q != 0` and `q` is in
`ann(n)`. If `n = m_0 b` with `b` in `ann(n)`, then `b` is outside `I` and
`m_0 b^2 = 0`. If `a^2 - ai` is in `I` with `i` in `I`, then `q = a - i` is outside `I`
and `q^2 = a^2 - ai - ia + i^2` is in `I`; conversely take `i = 0`. If
`ann(n) + I = R`, then `m_0 ann(n) = N` contains `n`. (2) `(1-q)(1+q)` is in `1 + I`,
so `1 - q` is in `U_I`. If `(1-q)I` lay in `I`, then `qI` would lie in `I` and `phi_q`
would be an endomorphism with `phi_q != 0` and `phi_q^2 = 0`. (3) If `q` were outside
`I`, let `l` be the largest exponent with `q^l` outside `I`; then `q^{2l}` is in `I`,
so `V(I)` and `T0(I)` hold. `[]`

In a commutative ring with `R/I` a domain, `V(I)` fails. `V(I)` says that `I` is not
closed under square roots; no proof of it for the standing class is given here.

## 5. Consequences of a failure of W0

For a central subfield `L` of `R` and `a` in `R`, a monic irreducible `f` in `L[t]` is an
**eigen-polynomial of `a` on `N`** if `N[f(a)] != 0`.

**Proposition 5.1.** Let `R` be a ring and `N = m_0 R != 0` with `I = ann(m_0)`.
Suppose `W0(N)` fails.

1. Let `L` be a central subfield, `a` in `R`, and `f, g` coprime in `L[t]`. Then
   `N[f(a)] = 0` or `N[g(a)] = 0`. So each `a` has at most one eigen-polynomial on `N`.
2. For `c` in `Z(N)` and `n != 0`: `n` is not in `ncR` and not in `(nR)c`.
3. For `z` in `Z(N)` and `x, y` in `R`: `1 - xzy` acts injectively on `N`.
4. No element `c` of `Z(N)` has `cR + I = R`, and none has `1` in `Rc + I`: every
   element that is unimodular modulo `I` on either side acts injectively on `N`.
5. For nonzero `m, n` there are a simple module `S` and homomorphisms `beta : mR -> S`,
   `beta' : nR -> S` with `beta(m) = beta'(n) != 0`. In the standing class, if
   `ann(m) != ann(n)`, the module `R/(ann(m) + ann(n))` has finite length.
6. No unit `v` of `R` and `x != 0` in `N` have `v ann(x) + ann(x) = R`.

*Proof.* (1) Write `1 = f_1 f + g_1 g`; `b = f_1(a)f(a)` kills `N[f(a)]` and
`1 - b = g_1(a)g(a)` kills `N[g(a)]`. (2) Proposition 3.1(4), (5). (3) If `n != 0` and
`n = nxzy`, put `n' = nx`; then `n' != 0`, and `n'(zyx) = n'` with `zyx` in `Z(N)`,
against (2). (4) If `cR + I = R` then `m_0` is in `m_0 cR`; if `rc` is in `1 + I` then
`m_0 = (m_0 r)c`; apply (2). (5) Take a simple quotient of the nonzero module
`R/(ann(m) + ann(n))`, which is a quotient of `mR` and of `nR`; if the annihilators
differ it is a proper quotient of one of them, so (N1) applies. (6)
`v ann(x) = ann(xv^{-1})` and `xv^{-1} != 0`. `[]`

For `R` simple and `z != 0` in `Z(N)`, `1` is a finite sum of elements `x_j z y_j`. By
(3), a failure of `W0` makes `1 - x_j z y_j` injective on `N` for each summand. This
gives no contradiction: the set of `b` with `1 - b` injective on `N` contains every
`x z y` but not their sum `1`.

## 6. Three worked examples

The checker verifies polynomial identities only: in `A_1`, in the unlocalized group
ring of 6.2 and in `F_p[z]`. It does not contain the identity
`c(u-1) - (u-1)c^p = c^p - c` (which needs `c` outside `F_p`), the pair `(g, cg)`,
fractional exponents, the congruence `u^n ≡ g^{p^n - 1}` with the equality
`ann(g) = (u - g^{p-1})B'`, the first pair of 6.2 beyond `c = mu_1`, or any element of
`A'`; and it establishes no proposition, no submodule classification and no
membership in the standing class.

**6.1 `A_2(k)`, `char k = 0`, `I = x_1 A_2`.** Put `A' = k[x_2][d_2]` and
`e_l = d_1^l + I`. Then `N` is the direct sum of the `e_l A'`, with
`e_l b·x_1 = l e_{l-1} b`, `e_l b·d_1 = e_{l+1} b` and `e_l b·b' = e_l bb'` for `b, b'`
in `A'`. Every submodule `Y` is the sum of the `e_l J` for one right ideal `J` of `A'`:
if `y` is the sum of the `e_l a_l`, `l <= L`, then `y x_1^L = L! e_0 a_L` and
`e_0 a_L d_1^j = e_j a_L`, so induction on `L` puts every `e_j a_l` in `Y`. Since proper
cyclic quotients of `A'` have finite length and the same argument makes `k[d_1] (x) S'`
simple for simple `S'`, `N` is in the standing class. The element `a = x_1 d_1` of `I`
acts on `e_l A'` as the scalar `l`. So `e_l b` and `e_{l'} b'` have comaximal annihilators
whenever `l != l'`: `W0` holds on every nonzero submodule, `W(I)` with `n = e_1`, and
`C'(I)` with `H = d_1` (`d_1 x_1` is in `1 + I`). `V(I)` holds with
`q = d_1(d_1 x_1 - 3) = x_1 d_1^2 - d_1`, and `m_0(1-q) = e_0 + e_1` is a generator with
`(e_0 + e_1)x_1 = e_0`. The identities hold over every field; simplicity needs
characteristic zero.

**6.2 `R_P` at `w - 1`.** Notation of [L4] Section 2: `K = F_p(mu_1, mu_2)`; `T` is the
`K`-algebra with basis the `u^x z^l` (`x` an integer vector, `l` an integer), `u_1, u_2`
commuting and `z u^x = mu^x u^x z`; `R_P` is the skew Laurent ring over `T` in `w` with
`wt = alpha(t)w`, where `alpha(u^x) = u^{Px}`, `alpha(z) = z` and `alpha` restricts to
`sigma` on `K`, `sigma(mu^m) = mu^{Pm}`, `P = [[2,1],[1,1]]`. `N = R_P/(w-1)R_P` is `T`
with `t·w = alpha^{-1}(t)` ([L4] Lemma 3.1), its submodules are the `alpha`-stable right
ideals of `T`, and it is in the standing class ([L4b] Theorem 1). For a unit `n` of `T`,
`ann(n) = n^{-1}(w-1)R_P = (w nu_n - 1)R_P` with `nu_n = alpha^{-1}(n)^{-1} n`. If
`nu_{n'}^{-1} nu_n = kappa` lies in `K` and `kappa != 1`, then

    (w nu_n - 1) - (w nu_{n'} - 1) kappa = kappa - 1

is a unit, so `ann(n) + ann(n') = R_P`. Two such pairs: `n = 1` and `n' = c` in `K` with
`sigma(c) != c` (`nu_1 = 1`, `nu_c = sigma^{-1}(c)^{-1} c`; the pair `(1, c)` gives `C'(I)` with
`H = c^{-1}`, since `ann(c) = c^{-1}I`; `H = c` also works, by
`c(w-1) - (w-1)sigma^{-1}(c) = sigma^{-1}(c) - c`); and `n = u_1`, `n' = u_1 z` (`nu_n = u^y`, `nu_{n'} = mu^{-y} u^y`,
`y = (1 - P^{-1})e_1 = (0,1)`, `kappa = mu^y = mu_2`). `T0` holds by Corollary 4.2. The
example exhibits pairs in `N`; it does not treat every submodule.

**6.3 The model of [W21-D].** `K` is algebraically closed of characteristic `p >= 3`,
`Gamma` is the additive group of rationals with `p`-power denominators, `O = K[Gamma]`
with basis the `z^gamma`, and `B` is the skew Laurent ring over `O` in `u` with
`cu = u c^p`. `N = O` with `f·c = fc`, `f·u = f^p`, and `I = (u-1)B`. For `b` in `K^x`,
`ev_b : O -> K` is the `K`-algebra homomorphism `z^gamma -> b^gamma`, `m_b` its kernel
and `S_b = O/m_b`; for a finite subset `Y` of `K^x`, `J_Y` is the ideal of the `f` with
`ev_b(f) = 0` for all `b` in `Y` (written `J_Z` in [W21-D]). `B` is an Ore domain,
neither simple nor Noetherian; the `m_b` are the maximal ideals of `O`; the nonzero
submodules of `N` are the `J_Y`, with `J_Y` inside `J_{Y'}` iff `Y` contains `Y'`; and
`C(I, u - z)` fails ([W21-D] Lemma 3.1, Theorem 3.2). Write `Zer(f)` for the set of `b`
with `ev_b(f) = 0`; it is finite for `f != 0`.

**Proposition 6.1.** For nonzero `f, g` in `N`: `ann(f) + ann(g) = B` iff
`Zer(f - lambda g)` lies in the intersection of `Zer(f)` and `Zer(g)` for every
`lambda` in `F_p^x`.

*Proof.* Necessity uses the simple quotients `S_b`, sufficiency the element
`u - g^{p-1}` of `ann(g)`. Let `r` in `B` have `f·r = f` and `g·r = 0`, and let
`ev_b(f) = lambda ev_b(g)`. Multiplication by `lambda` is `B`-linear on `S_b` because
`lambda^p = lambda`. So `ev_b(f) = ev_b(f)·r = lambda (ev_b(g)·r) = 0`, and then
`ev_b(g) = 0`. Conversely assume the condition; then `f != lambda g` for all `lambda`
(otherwise `Zer(g)` would be all of `K^x`).
The submodule `fB` is `J_{Zer(f)}`: it is some `J_Y` containing `f`, so `Y` lies in
`Zer(f)`, and it lies in `J_{Zer(f)}`, so `Y` contains `Zer(f)`. The submodule
`f·ann(g)` contains `f·(u - g^{p-1}) = f(f^{p-1} - g^{p-1})`, the product of `f` and the
`f - lambda g`, which is nonzero and vanishes exactly on `Zer(f)`. So `f·ann(g)` is a
`J_{Y'}` with `Y'` inside `Zer(f)`, and it lies in `fB`; hence `f·ann(g) = fB` contains
`f`. `[]`

**Corollary 6.2.** Let `h != 0` lie in a nonzero submodule `X` of `N` and `gamma != 0`
in `Gamma`. Then `g = h(z^{(p-1)gamma} - 1)` and `f = g z^gamma` lie in `X` and have
comaximal annihilators. So `W0` holds on every nonzero submodule; the pair lies in
`F_p[Gamma]` when `h` does. Also `(g, cg)` is such a pair for every `g != 0` and every
`c` in `K` outside `F_p`.

*Proof.* `f - lambda g = g(z^gamma - lambda)`, and `b^gamma = lambda` gives
`b^{(p-1)gamma} = 1`, so `ev_b(g) = 0`; `z^gamma` is a unit. For the second pair,
`cg - lambda g = (c - lambda)g`. `[]`

With `g = 1 = m_0` the second pair gives `W(I)`, and `C'(I)` holds with `H = c` by the identity
`c(u-1) - (u-1)c^p = c^p - c`, whose right side is a unit ([W21-D] Remark 3.5). So `W0`, `W(I)` and
`C'(I)` hold in the model while `C(I, u - z)` fails; the model does not separate `W0`
from the lemmas (L1) to (L6) of [W21-D] Section 1. For a subring `R` of `B`, the
condition of Proposition 6.1 is necessary for two elements of `N` to have comaximal
annihilators in `R`.

**6.4 What the pairs share.** In each example the pair comes from one element `a` with
two eigenvalues on `N` (Proposition 3.1(2), (3)): the Euler element `x_1 d_1` with
eigenvalues `l`; in `R_P` the element `a = -(w nu_{n'} - 1) kappa (kappa - 1)^{-1}`,
which kills `n'` and fixes `n`; in the model an `r` with `f·r = f`, `g·r = 0`. The first
is produced by the relation `d_1 x_1 - x_1 d_1 = 1`, the others by a unit `v` with
`v ann(x) + ann(x) = R`. No construction of such an `a` from simplicity and the Ore
condition alone is given here.

## 7. First unproved implications, and non-claims

**W0.** Let `N` be in the standing class and `c != 0` in `Z(N)` (such `c` exist: `m_0` is
killed by a regular element). Simplicity gives, for every `n != 0`, finitely many `x_j`
with `nR` equal to the sum of the `n x_j cR`, and each summand is zero or of finite
colength. The unproved implication is: some `c` in `Z(N)` and some `n' != 0` have
`n' cR = n'R` (Proposition 3.1(4)). Equivalently, `R/(ann(m) + ann(n))`, which has
finite length when the annihilators differ, vanishes for some pair.

**T0.** The unproved implication is: `RI = R` yields one `u` with `uR + I = R` and `uI`
not in `I`.

**Winf.** The unproved statement is: `Z(N)` lies in no maximal right ideal.

**Data of a counterexample to W0** (Propositions 3.3, 5.1): `R` has finite centre and no
idempotent other than 0 and 1; every nonzero submodule of `N` has zero radical; every
element of `R` has at most one eigen-polynomial on `N`; every element unimodular modulo
`I` on either side is injective on `N`; no unit `v` and `x != 0` have
`v ann(x) + ann(x) = R`. No ring with these properties is exhibited or excluded here.

**Non-claims.** No proof of `W0`, `W`, `T0`, `V` or `Winf` for the standing class; no
counterexample to any of them, hence none to G2 or G3. Section 6 and Remark 3.6 are
examples; 6.3 and Remark 3.6 are in rings that are neither simple nor right Noetherian. Proposition 3.5 concerns
the injective hull only. Proposition 3.3(2) rests on [L1b] 1.3 and [core] Theorem A'.
The checker verifies identities, not the propositions.
