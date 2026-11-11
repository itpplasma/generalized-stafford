# Lane W22-A: the statement Winf and the universal eigen-place

Lane W22-A (wave 22), mode DISCOVER with a falsifier duty, 11 November 2026.
Independent proof-audit at 724c064 (task W22-A-R): all four scopes PASS, no invalid
implication; wording and three statement-scope repairs applied. Not formalized, no
novelty or priority claim. Proved here (written proofs):
the forms and idealizer structure of a failure of `Winf` (Sections 2, 3), unbounded
tops in a failure over any simple non-Artinian ring (Theorem 4.1) and its orbit form
with the finite-colength corollary (Theorem 7.1, Corollary 7.2), the dense orbit in a
failure (Proposition 7.3), the left form over a domain (Proposition 5.1), and two
worked examples (Section 6). `Winf` is neither proved nor refuted for the standing
class; the first unproved implication is stated in Section 7.5.

Cited repository results: [W21-F] = [lane W21-F](lane-W21-F-weakest-toy.md) facts (N1),
(N4), Propositions 3.4 and 3.5, and Remark 3.6. The statements W(I) and W0(N) used in
Section 6.1 are defined there: W(I) asks for a nonzero `n` with `ann(n) + I = R`, W0(N)
for two nonzero elements of `N` with comaximal annihilators.

## 0. Results

The standing class is a simple right Noetherian ring `R` with a cyclic 1-critical
Goldie-torsion module `N = m_0 R`. `Winf(N)` says that the zero-divisors on `N` lie in
no maximal right ideal. A failure is described by a simple module `S = R/m` and the
vector `s_0 = 1 + m`: every nonzero `n` in `N` has a homomorphism `nR -> S` with
`n -> s_0` (a *universal eigen-place*).

(A) **Structure of a failure (Proposition 2.1, Proposition 3.1).** Let `a` be the right
ideal spanned by the zero-divisors. If `a != R`, then `R/a` has finite length, `a` is
idempotent and is not the annihilator of an element, and in the idealizer `P` of `a`
the failure has the commutative form: `a` is a two-sided ideal of `P` containing every
zero-divisor of `P` on `N`; `P` contains every unit and every element acting
surjectively on `N`. Apart from `Ra = R` and its consequences, these properties also
hold in the non-simple example of Section 6.2.

(B) **Unbounded tops (Theorem 4.1).** In a failure at `m`, every nonzero cyclic
submodule of `N` contains, for every `k`, a cyclic submodule with a quotient isomorphic
to `S^k`. Hence `Winf(N)` holds whenever the multiplicities of the simple quotients of
the cyclic submodules of one nonzero `nR` are bounded (Corollary 4.2); bound one is
the case of scalar places. The theorem uses only that `R` is simple and not Artinian.

(C) **A unit criterion (Corollary 3.2).** `Winf(N)` holds if, for every maximal right
ideal `m`, the vectors `s_0 v`, `v` a unit, span a subspace of infinite dimension of
`R/m` over its endomorphism ring. For the standing class this contains [W21-F]
Proposition 3.4(3).

(D) **Left form (Proposition 5.1).** Over a domain, a failure at `m` says that the right
ideal `I = ann(m_0)` and every principal left ideal `Rr`, `r` outside `m`, satisfy
`I ∩ Rr = Ir`.

(E) **Two worked examples (Section 6).** In `A_2` at `x_1` the Weyl relation itself is
the obstruction to an eigen-place, and the module-level conclusion of Theorem 4.1
(Section 0(B)) holds for many simple modules although `Winf` holds. In the ring of [W21-F] Remark 3.6, which is
neither simple nor right Noetherian, `Winf` holds for `N` and fails for every proper
nonzero submodule `Y = fO`; there `a_Y = uB' + f^(p-1)B'` is a two-sided ideal of
finite colength that is not the annihilator of an element and not idempotent, and the
conclusion of Theorem 4.1 fails.

(F) **The orbit of the generator (Section 7).** Let `C_m` be the monoid of products of
elements outside `m`. Theorem 4.1 needs only that `C_m` avoids `ann(n)` (Theorem 7.1);
hence in a simple non-Artinian ring every right ideal of finite colength contains a
product of elements outside any given maximal right ideal (Corollary 7.2). In the
standing class the orbit `m_0 C_m` meets every nonzero submodule of `N`, and a failure
at `m` says exactly that no orbit `n C_m`, `n != 0`, reaches `0` (Proposition 7.3).
For bounded generation, the finite length of `R/a` and the projectivity of `R` over
`P`, the direct arguments give no contradiction (Section 7.4).

## 1. Conventions and notation

Rings are nonzero, associative, unital; modules are right modules; products keep their
displayed order. A module is 1-critical if its Gabriel--Rentschler dimension is 1 and
every proper quotient has finite length; it is Goldie-torsion if each element is killed
by a regular element. **Standing class:** `R` simple and right Noetherian, `N = m_0 R`
cyclic, 1-critical and Goldie-torsion, `I = ann(m_0)`.

| Symbol | Meaning |
| --- | --- |
| `ann(x)` | right annihilator of a module element |
| `(J : r)` | `{x in R : rx in J}` for a right ideal `J`; `ann(nr) = (ann(n) : r)` |
| `N[c]` | `{n in N : nc = 0}` |
| `Z(N)` | `{c in R : N[c] != 0}`, the union of the `ann(n)`, `n != 0` |
| `a_Y` | the sum of the `ann(y)`, `y != 0` in a subset `Y` of `N`; `a = a_N` |
| `Winf(N)` | `a = R`; equivalently `Z(N)` lies in no maximal right ideal |
| `m`, `S`, `s_0`, `E` | a maximal right ideal, `S = R/m`, `s_0 = 1 + m`, `E = End_R(S)` acting on the left |
| `T` | idealizer `{r : rm in m}` of `m`; `s_0 r` lies in `E s_0` iff `r` is in `T` |
| `X`, `x_0` | `X = R/a`, `x_0 = 1 + a` |
| `P` | idealizer `{r : ra in a}` of `a`; `P/a = End_R(X)` |
| `beta_n` | for `ann(n)` inside `a`: the homomorphism `nR -> X`, `nr -> x_0 r` |

Facts used ([W21-F] Section 1): (N1) every nonzero submodule of `N` is 1-critical of
finite colength; (N4) `R` is not Artinian and every simple module has infinite
dimension over its endomorphism ring.

## 2. Forms of a failure

**Proposition 2.1.** Let `R` be a ring, `N` a nonzero module and `m` a maximal right
ideal.

1. For `lambda` in `R` and `n` in `N` with `n lambda != 0`:
   `lambda·ann(n lambda)` lies in `ann(n)`.
2. The following are equivalent: (i) `Z(N)` lies in `m`; (ii) every element outside `m`
   acts injectively on `N`; (iii) `n` is not in `nm` for every `n != 0`; (iv)
   `n != n x mu` for all `n != 0`, `x` in `R`, `mu` in `m`; (v) every `n != 0` has a
   homomorphism `nR -> S` with `n -> s_0`.
3. If `Z(N)` lies in `m`, it lies in `m` for every nonzero submodule in place of `N`,
   and `a_Y` lies in `a_{Y'}` for subsets `Y` inside `Y'`.
4. Suppose `a != R`. For `x` in `R`, `x·a_{Nx}` lies in `a`. So `P` contains `a`, every
   unit and every `x` with `Nx = N`.
5. Let `R`, `N` be in the standing class and `a != R`. Then `a != ann(n)` for every
   `n`; `X = R/a` is nonzero of finite length; for every `n != 0` the map `beta_n` is
   a surjection `nR -> X` with kernel `na`; and `Ra = R`, `a^2 = a`, `P != R`.

*Proof.* (1) If `n lambda s = 0` then `lambda s` kills `n`. (2) (i) and (ii) say the
same; (i) and (v) are equivalent because a homomorphism `nR -> S` with `n -> s_0`
exists iff `ann(n)` lies in `m = ann(s_0)`. (i) to (iv): if
`n = n x mu`, put `n' = nx`; then `n' != 0` and `n'(1 - mu x) = 0`, so `1 - mu x` is in
`Z(N)`, hence in `m`, and `1` is in `m`. (iv) to (iii): take `x = 1`. (iii) to (i): if
`nc = 0` with `n != 0` and `c` outside `m`, write `1 = cr + mu`; then `n = n mu`.
(3) `Z(Y)` lies in `Z(N)`. (4) By (1), `x·ann(nx)` lies in `ann(n)`, which lies in `a`,
for every `n` with `nx != 0`. A unit `v` has `Nv = N`.
(5) The plan is to show that `a = ann(n)` would make `a` a two-sided ideal. Suppose
`a = ann(n)`. For `r` with `nr != 0` we have `ann(nr)` inside `a`, so `nr -> n` defines
a surjection from the submodule `nrR` of `nR` onto `nR`. Its kernel is zero: `nrR` is
1-critical by (N1) and `nR` does not have finite length. So `ann(nr) = a`, that is,
`ra` lies in `a`, for every `r` outside `a`; the same holds for `r` in `a`. Thus `a` is
a two-sided ideal. It is nonzero, because `n` is killed by a regular element, and
proper; this contradicts simplicity. So `a` properly contains each `ann(n)`, and `X` is
a proper quotient of `nR`, hence of finite length by (N1). The kernel of `beta_n` is
`n·a`. `Ra` is a nonzero two-sided ideal, so `Ra = R` and `a = aR = aRa = a^2`. If
`P = R`, then `a` is a two-sided ideal. `[]`

Form (iv) says more than (iii) because `x mu` need not lie in `m`: it excludes
`n(1 - x mu) = 0` also when `1 - x mu` lies in `m`. It gives the exact shape of a
witness: **`Winf(N)` holds if and only if `n = n x alpha`
for some `n != 0`, `x` in `R` and `alpha` in `a`** (if `a = R` take `x = alpha = 1`; if
`a != R` use (iv) for a maximal right ideal containing `a`).

## 3. The idealizer of the span of the zero-divisors

**Proposition 3.1.** Let `R`, `N` be in the standing class, suppose `a != R`, and let `m`
be a maximal right ideal containing `a`.

1. Every element of `R` outside `a` acts injectively on `N`. In the subring `P`, `a` is
   an idempotent two-sided ideal containing every zero-divisor of `P` on `N`.
2. There are `x_1, ..., x_k` in `R` and `alpha_1, ..., alpha_k` in `a` with
   `1 = x_1 alpha_1 + ... + x_k alpha_k`. Then `r = sum x_j (alpha_j r)` with
   `alpha_j r` in `a` for every `r`, so `R = x_1 P + ... + x_k P` is a finitely generated
   projective right `P`-module, and `k >= 2`. For `n != 0`, `nP/na` is isomorphic to
   `P/a` as a right `P`-module.
3. An element `x` lies in `P` if and only if every `y != 0` in `N` has a homomorphism
   `yR -> X` with `y -> x_0 x`. If `x` is outside `P`, some `y != 0` has `x·ann(y)` not
   in `a`, and such a `y` is not in `Nx`.
4. `Omega = {s in S : sa = 0}` is an `E`-subspace of `S` containing `s_0`, of dimension
   at most the length of `X`, and `Omega P` lies in `Omega`.

*Proof.* (1) `Z(N)` lies in `a`; `Pa` lies in `a` by definition and `a^2 = a` by
Proposition 2.1(5). (2) `Ra = R` gives the relation, and the maps `r -> alpha_j r` are
right `P`-linear with values in `a`. If `k = 1`, then `x_1 alpha_1 = 1`; in the right
Noetherian ring `R` this makes `alpha_1` a unit, so `a = R`. If `np = n alpha` with `p`
in `P` and `alpha` in `a`, then `p - alpha` is in `ann(n)`, hence in `a`; so
`p -> np + na` induces `P/a -> nP/na`, an isomorphism. (3) `xa` lies in `a` iff
`x·ann(y)` lies in `a` for all `y != 0`, iff `ann(y)` lies in `(a : x) = ann(x_0 x)`.
The last sentence is Proposition 2.1(1). (4) `g -> g(x_0)` identifies `Hom_R(X, S)`
with `Omega`. Let `K` be the intersection of the kernels of the homomorphisms
`X -> S`. Since `X` has finite length, `X/K` embeds in a finite power of `S`, so
`X/K` is isomorphic to `S^d` with `d` at most the length of `X`; every homomorphism
`X -> S` factors through `X/K`, and `Hom_R(S^d, S)` has dimension `d` over `E`. For `p`
in `P`, `spa` lies in `sa`. `[]`

So a failure of `Winf` is a failure of the commutative kind inside `P` (all zero-divisors
in one two-sided ideal), together with a ring `R` that is finitely generated projective
over `P` and in which `a` is a right ideal but not a left ideal. Apart from `Ra = R` and
its consequences (`a^2 = a`, the relation in (2), `P != R`), the statements of
Propositions 2.1 and 3.1 also hold in the non-simple example of Section 6.2, with a
proper nonzero submodule in place of `N`; there `P` is the whole ring. So a proof of
`Winf` has to use `Ra = R` (and with it elements outside `P`, which by (3) are elements
`x` with `x·ann(y)` outside `a` for some `y != 0` outside `Nx`) or a property of `R`,
such as right Noetherianity, that this example lacks.

**Corollary 3.2 (unit criterion).** Let `R`, `N` be in the standing class. If for every
maximal right ideal `m` the vectors `s_0 v`, `v` a unit of `R`, span an `E`-subspace of
infinite dimension of `S = R/m`, then `Winf(N)` holds. In particular `Winf(N)` holds if
`R` is additively spanned by its units ([W21-F] Proposition 3.4(3)).

*Proof.* In a failure at `m`, units lie in `P`, so `s_0 v` lies in `Omega`, which has
finite dimension. If the units span `R`, the vectors `s_0 v` span `S`, which has
infinite dimension by (N4). `[]`

## 4. Unbounded tops

The theorem of this section uses only that `R` is simple and not Artinian; neither
Noetherianity nor criticality of `N` enters.

**Lemma 4.0.** Let `R` be a ring, `S` a simple module and `E = End_R(S)`.

1. For `s_1, ..., s_t` in `S`, the cyclic submodule `(s_1, ..., s_t)R` of `S^t` is all
   of `S^t` if and only if `s_1, ..., s_t` are linearly independent over `E`.
2. If `R` is simple and not Artinian, then for every `r != 0` the `E`-subspace `Sr` of
   `S` has infinite dimension over `E`.

*Proof.* (1) The module `S^t` is semisimple, so a proper submodule `L` has a nonzero
complement, and some nonzero homomorphism `S^t -> S` vanishes on `L`. The homomorphisms
`S^t -> S` are the maps `(v_1, ..., v_t) -> e_1 v_1 + ... + e_t v_t` with `e_i` in `E`,
and such a map vanishes on `(s_1, ..., s_t)R` iff `(e_1 s_1 + ... + e_t s_t)r = 0` for
all `r`, that is, iff `e_1 s_1 + ... + e_t s_t = 0`. (2) `Sr` is an `E`-subspace because
`e(sr) = (es)r`. Let `F` be the set of `r` with `Sr` of finite dimension. It is closed
under sums since `S(r + r')` lies in `Sr + Sr'`, under left multiplication since
`S(xr) = (Sx)r` lies in `Sr`, and under right multiplication since `s -> sx` maps `Sr`
`E`-linearly onto `Srx`. So `F` is a two-sided ideal. It does not contain `1`, because
`S` has infinite dimension over `E` (N4; the argument of [W21-F] (N4) uses only that
`R` is simple and not Artinian). As `R` is simple, `F = 0`. `[]`

**Theorem 4.1 (unbounded tops).** Let `R` be simple and not Artinian, `N` a module and
`m` a maximal right ideal with `Z(N)` inside `m`; let `S`, `s_0`, `E` be as in Section 1.
Let `n != 0` in `N` and `k >= 0`. There are `c_1, ..., c_k` outside `m` with the
following property. Put `lambda_j = c_j c_{j+1} ... c_k` for `j <= k` and
`lambda_{k+1} = 1`, and `y = n lambda_1`. Then `y != 0`, the vectors
`s_0 lambda_1, ..., s_0 lambda_{k+1}` are linearly independent over `E`, and
`yr -> (s_0 lambda_1 r, ..., s_0 lambda_{k+1} r)` is a well-defined surjection
`yR -> S^(k+1)`.

*Proof.* Each factorization of `y` through a nonzero element of `N` gives a homomorphism
`yR -> S`, and the `c_j` are chosen from the right so that the values at `y` are
independent.

*Homomorphisms.* By Proposition 2.1(2) every element outside `m` acts injectively on
`N`. So for any choice of the `c_j` outside `m`, the elements
`n_j = n c_1 ... c_(j-1)` (`n_1 = n`) are nonzero, `y = n_j lambda_j` is nonzero, and
every `lambda_j` is nonzero, since it acts injectively on `N != 0`. By Proposition
2.1(1), `lambda_j ann(y) = lambda_j ann(n_j lambda_j)` lies in `ann(n_j)`, which lies in
`Z(N)`, hence in `m`. So `ann(y)` lies in `(m : lambda_j) = ann(s_0 lambda_j)`, and
`yr -> s_0 lambda_j r` is well defined for `j = 1, ..., k+1`.

*Choice.* We choose `c_k, c_(k-1), ..., c_1` in this order. For `j = k+1` the single
vector `s_0` is independent. Suppose `c_(j+1), ..., c_k` are chosen and the vectors
`s_0 lambda_(j+1), ..., s_0 lambda_(k+1)` are independent; let `V` be their span, of
finite dimension. Since `lambda_(j+1) != 0`, Lemma 4.0(2) gives `s` in `S` with
`s lambda_(j+1)` outside `V`. Then `s != 0`. Write `s = s_0 c_j` with `c_j` in `R`,
possible because `S = s_0 R`; `c_j` lies outside `m` because `s != 0`. Now
`s_0 lambda_j = s_0 c_j lambda_(j+1) = s lambda_(j+1)` lies outside `V`, so
`s_0 lambda_j, ..., s_0 lambda_(k+1)` are independent.

*Surjection.* The map of the statement is the product of the homomorphisms above. Its
image is the cyclic submodule of `S^(k+1)` generated by
`(s_0 lambda_1, ..., s_0 lambda_(k+1))`, which is `S^(k+1)` by Lemma 4.0(1). `[]`

The only place where simplicity enters is Lemma 4.0(2): the elements `r` with `Sr` of
finite dimension form a two-sided ideal. In the non-simple ring of Section 6.2 the
simple module of a failure has dimension one over its endomorphism ring, and the
conclusion fails for every `k >= 1`, since `S^2` is not cyclic there.

**Corollary 4.2.** Let `R` be simple and not Artinian and `N` a module. Suppose there
are `n != 0` in `N` and an integer `b >= 1` such that, for every simple module `S'`
with `E' = End_R(S')` and every `y != 0` in `nR`, `Hom_R(yR, S')` has dimension at most
`b` over `E'`. Then `Z(N)` lies in no maximal right ideal; for `N` in the standing class
this is `Winf(N)`.

*Proof.* If `Z(N)` lies in a maximal right ideal `m`, Theorem 4.1 with `k = b` gives
`y != 0` in `nR` and a surjection `yR -> S^(b+1)`. Composition with it embeds
`Hom_R(S^(b+1), S)`, of dimension `b + 1` over `E`, in `Hom_R(yR, S)`. `[]`

**Remark 4.3.** The proof gives more for a single `y != 0`: if `y = n' mu` with
`n' != 0`, then `yr -> s_0 mu r` is a homomorphism `yR -> S`. So in a failure at `m`,
`ann_S(ann(y)) = {phi(y) : phi in Hom_R(yR, S)}` contains `s_0 mu` for every `mu` with
`y` in `N mu`.

For `b = 1` the hypothesis says that every cyclic submodule of `nR` has only scalar
places in the sense of ledger row CF-53. The hypothesis is strong: it fails in the
example of Section 6.1, where `Winf` holds for another reason and the conclusion of
Theorem 4.1 is satisfied for many simple modules. So Theorem 4.1
alone does not contradict the structure of a 1-critical module.

## 5. The left form over a domain

**Proposition 5.1.** Let `R` be a ring, `I` a right ideal, `N = R/I`, `m_0 = 1 + I`, and
`m` a maximal right ideal.

1. Let `r` be an element such that `xr = 0` implies `x = 0`. Then `r` acts injectively
   on `N` iff `I ∩ Rr = Ir`, iff `Tor_1^R(N, R/Rr) = 0`.
2. If `R` is a domain, then `Z(N)` lies in `m` iff `I ∩ Rr = Ir` for every `r` outside
   `m`, iff `Tor_1^R(N, R/Rr) = 0` for every `r` outside `m`.
3. If `R` is a domain and `I = dR` with `d != 0`, then `Z(N)` lies in `m` iff
   `dR ∩ Rr = dRr` for every `r` outside `m`, iff left multiplication by `d` is injective
   on the left module `R/Rr` for every `r` outside `m`.

*Proof.* (1) `(x + I)r = 0` iff `xr` lies in `I`. Always `Ir` lies in `I ∩ Rr`. If `r`
acts injectively and `xr` lies in `I`, then `x` lies in `I` and `xr` in `Ir`.
Conversely, if `I ∩ Rr = Ir` and `xr = ir` with `i` in `I`, then `(x - i)r = 0`, so
`x = i` lies in `I`. The sequence of left modules `0 -> R -> R -> R/Rr -> 0`, whose first
map is `x -> xr`, is exact by the hypothesis on `r`; tensoring it with `N` shows that
`Tor_1^R(N, R/Rr)` is the kernel of `nu -> nu r` on `N`. (2) In a domain every `r != 0`
satisfies the hypothesis of (1), and elements outside `m` are nonzero; apply
Proposition 2.1(2)(ii). (3) Here `Ir = dRr`. If right multiplication by `r` on `R/dR` is
injective and `dy = xr`, then `xr` lies in `dR`, so `x = dx'`, and cancelling `d` in
`dx'r = dy` gives `y = x'r` in `Rr`. Conversely, if left multiplication by `d` on `R/Rr`
is injective and `xr = dy`, then `dy` lies in `Rr`, so `y = y'r`, and cancelling `r` in
`xr = dy'r` gives `x = dy'` in `dR`. `[]`

So over a domain a failure at `m` is a flatness statement: `N` has no `Tor_1` against
the cyclic left modules `R/Rr`, `r` outside `m`; for `N = R/dR` it says that `d` is a
non-zero-divisor on each of these left modules, a condition symmetric in `d` and `r`.
Since `m_0 d = 0`, `d` itself lies in `m` in a failure. [W21-F] Proposition 3.5 proves
the analogue of `Winf` in an injective module by dividing by `r`; in `N` the
corresponding statement would be a pair `d`, `r` with `r` outside `m` and
`dR ∩ Rr != dRr`, and nothing here produces one.

## 6. Two worked examples

### 6.1 The Weyl algebra `A_2` at `x_1`

Let `k` be a field of characteristic 0 and `R = A_2` the algebra generated by
`x_1, x_2, d_1, d_2` with `d_i x_i - x_i d_i = 1` and all other pairs of generators
commuting. `R` is a simple Noetherian domain. Let `N = R/x_1R`, `m_0 = 1 + x_1R`,
`I = x_1R`. Write `A` and `B` for the copies of `A_1` generated by `x_1, d_1` and by
`x_2, d_2`, so `R = A ⊗_k B`, and `L = A/x_1A`.

*`N` is in the standing class.* `N` is Goldie-torsion because `R` is a right Ore domain
and `I != 0`. Since `d^j x = x d^j + j d^(j-1)` in `A`, the classes `[d_1^j]`, `j >= 0`,
form a basis of `L`, with `[d_1^j] d_1 = [d_1^(j+1)]` and `[d_1^j] x_1 = j [d_1^(j-1)]`. And
`N = L ⊗_k B`, with `A` acting on the first and `B` on the second factor. Every
`R`-submodule `U` of `N` is `L ⊗ J` with `J = {b : [1] ⊗ b in U}`, a right ideal of `B`:
if `u = sum_(i <= t) [d_1^i] ⊗ b_i` lies in `U` with `b_t != 0`, then
`u x_1^t = t! [1] ⊗ b_t`, so `[1] ⊗ b_t` lies in `U` (characteristic 0), hence also
`[d_1^t] ⊗ b_t = ([1] ⊗ b_t) d_1^t`, and induction on `t` applied to
`u - [d_1^t] ⊗ b_t` puts every `[1] ⊗ b_i` in `U`. So the submodule lattice of `N` is
that of right ideals of `B = A_1`. As `B_B` is 1-critical (`A_1` is not Artinian, and
`B/J` has finite length for every right ideal `J != 0`, since `B/bB` is holonomic for
`b != 0`; a standard fact), `N` is 1-critical, and it is cyclic.

*The Weyl relation is the obstruction.* With the convention above,
`d_1 (1 - x_1 d_1) = d_1 - (x_1 d_1 + 1) d_1 = -x_1 d_1^2` lies in `I`, so
`m_0 d_1 (1 - x_1 d_1) = 0`, while `x_1 d_1` lies in `I = ann(m_0)`. Hence
`ann(m_0) + ann(m_0 d_1) = R`: `W(I)`, `W0(N)` and `Winf(N)` hold. In the form of
Proposition 2.1(2)(iv): `m_0 = m_0 d_1 x_1` because `d_1 x_1 = 1 + x_1 d_1` is `1`
modulo `I`, and `x_1` lies in `I`, which lies in every maximal right ideal over `Z(N)`.
So no maximal right ideal carries an eigen-place, and the reason is the relation
`d_1 x_1 - x_1 d_1 = 1` itself. With the opposite convention `x_1 d_1 - d_1 x_1 = 1` the
same computation gives `m_0 = m_0 (-d_1) x_1` and `ann(m_0 d_1)` contains
`1 + x_1 d_1`. (The convention `d_1 x_1 - x_1 d_1 = 1` is checked symbolically in
`research/lane_W22_A_check.py`; the opposite convention was checked by the audit.)

*Unbounded tops without a failure.* Let `T` be a simple right `B`-module and
`S = L ⊗ T`. By the argument above (with `T` in place of `B`), `S` is a simple
`R`-module. Every homomorphism `phi: L ⊗ J -> L ⊗ T` has the form `1 ⊗ psi` with
`psi` in `Hom_B(J, T)`: an element `sum [d_1^i] ⊗ t_i` killed by `x_1` has `t_i = 0` for
`i >= 1`, so `phi([1] ⊗ b) = [1] ⊗ psi(b)`, `psi` is `B`-linear, and
`phi([d_1^i] ⊗ b) = phi([1] ⊗ b) d_1^i`. In particular `End_R(S) = End_B(T)`. Now let
`U = L ⊗ J` be a nonzero cyclic submodule of `N` and `0 != b` in `J`. The submodule
`L ⊗ bB = ([1] ⊗ b)R` of `U` is isomorphic to `N` because `bB` is isomorphic to `B`.
For every `k` choose `t_1, ..., t_k` in `T`, linearly independent over `End_B(T)`
(Lemma 4.0(2) for `A_1`, with `r = 1`); then `B -> T^k`, `1 -> (t_1, ..., t_k)`, is onto
by Lemma 4.0(1), and tensoring with `L` gives a surjection `L ⊗ bB -> S^k`. So the
module-level conclusion of Theorem 4.1 holds in `A_2` at `x_1` for every simple module of
the form `L ⊗ T`, although `Winf(N)` holds, and the hypothesis of Corollary 4.2 fails for these
`S`.

### 6.2 The ring of [W21-F] Remark 3.6

Let `p >= 3`, `O = F_p[x]`, `B'` the ring of sums of `u^n c_n` with `cu = u c^p`, and
`N = O` with `f·c = fc`, `f·u = f^p`. By [W21-F] Remark 3.6, `B'` is a domain that is
neither simple nor right Noetherian, `N = 1·B'` is cyclic and uniform, its submodules
are the ideals `fO`, `ann(g) = (u - g^(p-1))B'` for `g != 0`, and `Winf(N)` holds.

*Winf fails at every proper nonzero submodule.* Let `f` be a nonconstant polynomial and
`Y = fO = f·B'`, a cyclic submodule. Its zero-divisor span is
`a_Y = uB' + f^(p-1)B'`. Indeed every generator `u - g^(p-1)`, `g` in `Y`, lies in the
right side. Conversely, for `c != 0` in `O`, `a_Y` contains
`(u - f^(p-1)) - (u - (fc)^(p-1)) = f^(p-1)(c^(p-1) - 1)`; the polynomials
`(x - b)^(p-1) - 1`, `b` in `F_p`, have no common zero in an algebraic closure (the zeros
of the `b`-th one are the elements of `F_p` other than `b`), so `1` is an
`O`-combination of them, and `f^(p-1)` lies in `a_Y`. Then `g^(p-1)` lies in
`f^(p-1)O`, so `u` lies in `a_Y`. The right ideal `a_Y` is two-sided, since
`cu = uc^p`, `u f^(p-1)` lies in `uB'` and `c f^(p-1) = f^(p-1) c`. The map
`sum u^n c_n -> c_0` is a ring homomorphism `B' -> O` with kernel `uB'`, so
`X = B'/a_Y` is `O/f^(p-1)O`, of finite length, and nonzero. Hence `Winf(Y)` fails;
explicitly, for an irreducible factor `pi` of `f`, the two-sided ideal
`m_pi = uB' + piB'` is a maximal right ideal (`B'/m_pi` is the field `O/piO`) containing
`a_Y`. (Checked for `p = 3, 5, 7` and three choices of `f` in
`research/lane_W22_A_check.py`.)

*Comparison with Sections 2 to 5.* With `Y` in place of `N`: `a_Y` is not the
annihilator of an element, since `f^(p-1)` lies in `a_Y` and not in any `ann(g)`; `X`
has finite length; every element outside `a_Y` acts injectively on `Y`; and `a_Y` is a
two-sided ideal, so `P = B'`. The consequences of `Ra = R` fail: `B' a_Y = a_Y`, and
`a_Y` is not idempotent, since modulo `uB'` its square is `f^(2(p-1))O`. The simple
module `S = B'/m_pi` has dimension one over `End(S) = O/piO`, so `S^2` is not cyclic,
every `Hom(yB', S)` has dimension at most one, and the conclusion of Theorem 4.1 fails
for every `k >= 1`: here the hypothesis of Corollary 4.2 holds with `b = 1`, and only
the simplicity of `R` is missing. Proposition 5.1(3) holds with `d = u - f^(p-1)` and
`m = m_pi`, by Proposition 5.1 itself. So this example satisfies every conclusion of
Sections 2, 3 and 5 that does not depend on `Ra = R`. A proof of `Winf` therefore has
to use `Ra = R` and its consequences, Lemma 4.0(2), or a further property of `R`, such
as right Noetherianity, that this ring lacks.

## 7. The orbit of the generator, and the first gap

For a maximal right ideal `m` let `C_m` be the set of finite products `c_1 c_2 ... c_t`
(`t >= 1`) of elements outside `m`; it is closed under multiplication and contains
`1`. Let `C(M)` be the set of elements acting injectively on a module `M`.

**Lemma 7.0.** Let `M` be a module and `n` in `M`.

1. `C(M)` is closed under multiplication, and `C(M)` is the complement of `Z(M)`.
2. `Z(M)` lies in `m` iff `C_m` lies in `C(M)`, iff `C_m` does not meet `Z(M)`.
3. If `C_m` does not meet `ann(n)`, then `nc != 0` and `ann(nc)` lies in `m` for every
   `c` in `C_m`, and `0` is not in `C_m`.

*Proof.* (1) A product of injective maps is injective. (2) If `Z(M)` lies in `m`, every
element outside `m` lies in `C(M)`, and so do their products. Conversely, the elements
outside `m` lie in `C_m`. (3) `c` and `0` are not in `ann(n)`. If `r` in `ann(nc)` lies
outside `m`, then `cr` lies in `C_m` and in `ann(n)`. `[]`

**Theorem 7.1 (Theorem 4.1 on one orbit).** Let `R` be simple and not Artinian, `M` a
module, `n` in `M` and `m` a maximal right ideal such that `C_m` does not meet
`ann(n)`. Then the conclusion of Theorem 4.1 holds for `n`.

*Proof.* The proof of Theorem 4.1 uses the failure only through three facts, which
Lemma 7.0(3) supplies here: the products `n_j = n c_1 ... c_(j-1)` and
`y = n lambda_1` are nonzero, because `c_1 ... c_(j-1)` and `lambda_1` lie in `C_m`;
`lambda_j != 0`, because `lambda_j` lies in `C_m`; and `ann(n_j)` lies in `m`. The
choice of the `c_j` uses only `lambda_(j+1) != 0`, `S = s_0 R` and Lemma 4.0. `[]`

**Corollary 7.2 (finite colength).** Let `R` be simple and not Artinian and `m` a
maximal right ideal. Every right ideal `J` with `R/J` of finite length contains a
product of elements outside `m`.

*Proof.* Let `n = 1 + J` in `M = R/J`, of length `l`. If `C_m` did not meet
`J = ann(n)`, Theorem 7.1 with `k = l` would give a submodule `yR` of `M` with a
quotient `S^(l+1)`, of length `l + 1`. `[]`

*Example.* In `A_1` (characteristic 0, `d x - x d = 1`) let `m = xA_1` and
`J = x^t A_1`, of colength `t`. The elements `d` and `x d - j` (`j >= 1`) lie outside
`m`, since `1·d` and `1·(xd - j) = -j` are nonzero in `A_1/xA_1`, and
`d (xd - 1)(xd - 2) ... (xd - t) = x^t d^(t+1)` lies in `J` (induction on `t`, using
`d^(t+1) x = x d^(t+1) + (t+1) d^t`; checked in `research/lane_W22_A_check.py`).

**Proposition 7.3 (a dense orbit).** Let `R`, `N` be in the standing class and `m` a
maximal right ideal.

1. Every right ideal strictly containing `I` meets `C_m`. Equivalently, for every
   nonzero submodule `K` of `N` some `lambda` in `C_m` has `m_0 lambda` in `K`.
2. `Z(N)` lies in `m` iff no `ann(n)`, `n != 0`, meets `C_m`. In that case each
   `ann(n)`, `n != 0`, is a right ideal maximal among those that do not meet `C_m`,
   and `a` meets `C_m`.

*Proof.* (1) If `J` strictly contains `I`, then `R/J` is a proper quotient of `N`,
of finite length by (N1); apply Corollary 7.2. The equivalence takes
`J = {r : m_0 r in K}`. (2) The first sentence is Lemma 7.0(2). Each nonzero `nR` is in
the standing class by (N1), so (1) applies to it: every right ideal strictly containing
`ann(n)` meets `C_m`. If `a != R`, then `a` strictly contains `ann(n)` by Proposition
2.1(5); if `a = R`, it contains `1`. `[]`

So in a failure at `m` the elements outside `m` can push the generator `m_0` into every
nonzero submodule, and never to `0`; every annihilator `ann(n)` is maximal among the
right ideals avoiding the monoid `C_m`. In a commutative Noetherian domain with
`N = R/p` and `p` inside `m`, `C_m` is the complement of `m` and the orbit `m_0 C_m`
does not meet the submodule `J/p` when `J` lies in `m`; the density in (1) is where
simplicity enters.

**7.4 The suggested sources of a contradiction.** None of them contradicts a failure on
its own.

- *Number of generators.* Quotients of cyclic modules are cyclic, and `S^k` is cyclic
  for every `k` (Lemma 4.0). The module-level conclusion of Theorem 4.1 holds in
  `A_2` at `x_1` for every simple module `L ⊗ T` (Section 6.1), where `Winf` holds.
- *Finite length of `X = R/a`.* In a failure each homomorphism `yr -> s_0 lambda_j r` of
  Theorem 4.1 is the restriction of `beta_(n_j)` followed by `X -> S`,
  `x_0 -> s_0`, so the surjection `yR -> S^(k+1)` factors through the submodule of
  `X^(k+1)` generated by `(x_0 lambda_1, ..., x_0 lambda_(k+1))`, and `X^(k+1)` has
  length `(k+1)` times that of `X`. The direct argument gives no conflict. The one interaction found is
  with `P`: a `lambda` in `P` has `s_0 lambda` in `Omega`, so at most
  `dim_E Omega <= length(X)` of the independent vectors `s_0 lambda_j` come from
  elements of `P`, and for large `k` the products `lambda_j` leave `P`.
- *`R` finitely generated projective over `P`.* Every maximal right ideal `a = m` of
  every simple right Noetherian ring that is not Artinian has the ring-level properties
  of Propositions 2.1(5) and 3.1(2): `R/a` of finite length, `Ra = R`, `a^2 = a`,
  `P != R`, `R` finitely generated projective over `P` with `k >= 2`. In `A_1`, with
  `a = xA_1`, the idealizer is `P = k + xA_1` and the relation is
  `1 = d·x + 1·(-xd)` with `x, -xd` in `a`. In `A_2` at `x_1` the same Weyl relation,
  with `x_1` and `-x_1 d_1` in `I`, is the witness `m_0 = m_0 d_1 x_1` of Section 6.1:
  a relation `1 = x_1 alpha_1 + ... + x_k alpha_k` gives a witness as soon as all but
  one of the terms `m_0 x_j alpha_j` vanish.

**7.5 First gap.** For `N = R/I` in the standing class, a failure at `m` is exactly the
condition `(R \ I)(R \ m) ⊆ R \ I`: `ur` in `I` and `r` outside `m` force `u` in `I`
(Proposition 2.1(2) with `ann(m_0 u) = (I : u)`). The tools of this note turn a
failure into contradiction only when some cyclic submodule has bounded multiplicity of
`S` (Corollaries 4.2, 7.2), and in the 1-critical module of Section 6.1 the
multiplicities are unbounded. The first unproved implication is:

> Let `R` be simple and right Noetherian, `N = m_0 R` cyclic, 1-critical and
> Goldie-torsion, and `m` a maximal right ideal. If the orbit `n C_m` avoids `0` for
> every `n != 0` in `N` (it meets every nonzero submodule of `nR` by Proposition 7.3),
> then a contradiction follows.

The hypothesis is the failure itself; what the note adds is that the density half is
proved and that the bounded-tops route does not settle it in general. A ring in which a failure is consistent
must contain a right ideal `I`, with `R/I` 1-critical and Goldie-torsion, such that
every `(I : u)`, `u` outside `I`, is maximal among the right ideals avoiding `C_m`.
A stronger statement that would suffice, and that is the natural target of the orbit
mechanism, is `Worb(N)`: for every maximal right ideal `m`, `C_m` meets `I`. It holds
in `A_2` at `x_1`: for `m` containing `I`, `d_1` and `1 - x_1 d_1` lie outside `m`
(for `d_1`: otherwise `1 = d_1 x_1 - x_1 d_1` lies in `m`; for `1 - x_1 d_1`: `x_1 d_1`
lies in `I`, which lies in `m`) and `d_1 (1 - x_1 d_1) = -x_1 d_1^2`
lies in `I`; for other `m` an element of `I` outside `m` suffices. `Worb` implies
`Winf`; the converse is not known.

**Non-claims.** `Winf` is neither proved nor refuted for the standing class. No ring is
claimed in which a failure occurs. Theorem 4.1 and Corollary 7.2 are not claimed to be
new; the finite-colength statement may be classical. The examples of Section 6 are
checks of the statements, not evidence for the open implication.
