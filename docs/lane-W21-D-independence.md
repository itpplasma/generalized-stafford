# Lane W21-D: a non-simple, non-Noetherian model in which the dimension-one lemma list holds for full tails while the analogue of claim C fails

Lane W21-D (wave 21, Cell F), mode FALSIFY, 11 November 2026. Written proofs.
Independent proof-audit at 7faadee (task W21-D-R): Sections 3 and 4 PASS; Sections 2
and 5 and the reader pass REPAIR (textual and statement scope); all repairs applied,
no lemma changed. Not formalized, no novelty or priority claim. Mechanism: a model
outside the class of simple right Noetherian rings in which the listed lemmas hold,
for the subquotients of one module and for full tails, while the analogue of claim C
fails. Exact checker for the identities of Section 3:
`python3 research/lane_W21_D_check.py`.

Cited repository results: [P] = [PLAN](../PLAN.md) Sections 1 and 4 (goal G3, packet
P-S, claim C); [H] = [hereditary monoform](hereditary-monoform-obstruction-2026-10-31.md)
Sections 2 and 3 (extension closure, finite length); [core] = [core theorem](core-theorem.md)
Lemma 3.4 (escape); [L4] = [lane L4](lane-L4-rp-candidate.md) Section 2 (the ring `R_P`);
ledger rows by id from the [idea ledger](idea-ledger.md).

## 0. Results

This note contains no counterexample to C in a simple right Noetherian ring, and it
does not decide either of the two one-hypothesis relaxations of C (a simple ring that
is not right Noetherian; a prime right Noetherian ring that is not simple). It proves:

(A) **Covering model (Theorem 3.2, Proposition 3.4).** For every prime `p >= 3` there are
a right and left Ore domain `B`, a faithful cyclic Noetherian uniform 1-critical right
`B`-module `N = B/I` and an element `t` with `BtB = B` such that `I + HtB` is proper for
every `H`. The ring `B` is neither simple nor one-sided Noetherian. Every lemma of the
dimension-one list of Section 1 holds for every subquotient of `N` when "nonzero tail"
is read as "full tail" (a tail generating `B` as a two-sided ideal) and "regular
annihilator" as "full annihilator"; full elements are closed under products. The restriction to
subquotients of `N` cannot be dropped: the Ore condition read with "full" fails for
the module `B/(z-1)B`, whose generator has annihilator `(z-1)B`, which contains no full
element. Interpretation (not a theorem): an argument that uses simplicity only through
the listed lemmas, applied to subquotients of the module at hand, to full tails and to
full annihilators, and right Noetherianity only through the Ore condition and the
ascending chain condition on the module, cannot prove C at 1-critical modules. The
note does not show that the list exhausts the dimension-one theory of the repository.

(B) **Restriction (Lemma 4.1, Proposition 4.2, Corollary 4.3).** For every subring `R` of
`B` that contains `t`, the right ideal `ann_R(1) + HtR` of `R` is proper for every `H`
in `R`. If such an `R` is simple and right Noetherian with `ann_R(1) != 0`, then G3
fails for `R`. A subring `R` containing `t` whose places are faithful (`R ∩ m_a B = 0` for
every `a`, equivalently every `S_a` is a faithful `R`-module), in particular a simple
one, contains no field other than `F_p` and is not spanned by its units, so it is not a
crossed product of a division ring by a group. No simple subring containing `t` is
known.

(C) **Necessary conditions (Lemmas 2.1 to 2.3, Corollary 2.4).** Equivalent forms of
`C(I,t)`; a 1-critical counterexample has zero radical; if all places of `R/I` are
scalar, then `HI + I = R` if and only if `H` lies in no idealizer of a maximal right
ideal over `I`. With residue fields inside `F_q`, a failure of `HI + I = R` for all `H`
forces `H^q - H` to lie in a maximal right ideal over `I` for every `H`; this cannot
occur if `R` contains, as a unital subring, a division ring with more than `q` elements.

(D) **Filter for prime rings (Lemma 5.1).** In a prime right Noetherian ring whose
nonzero ideals each contain a nonzero normal element, claim C at a module with only
faithful subquotients follows from the same statement over a simple right Noetherian
localization `R'` (the direction from `R` to `R'`, for the fixed module).

(E) Two statements about maximal submodules and about the passage from `C'` to C hold
only with a qualifier (Remark 2.5).

## 1. Conventions and notation

Rings are nonzero, associative and unital; subrings share the identity; modules are
right modules; products keep their displayed order. Regular means regular on both
sides. A module is **Goldie-torsion** if each of its elements is annihilated by a
regular element. `Kdim` is the Gabriel--Rentschler (deviation) dimension. A module `N`
is **critical** if `Kdim N/N_1 < Kdim N` for every nonzero submodule `N_1`, and
**1-critical** if moreover `Kdim N = 1`, that is, every proper quotient of `N` has
finite length. A family of proper subgroups of `N` whose union is `N` is a **covering**
of `N`. For an element `sum u^n c_n` of the ring `B` of Section 3, its `u`-degree is the
largest and its `u`-order the smallest `n` with `c_n != 0`. In Sections 3 and 4 the
letter `B` denotes the model ring and `a` a point of `K^x`; where the identity G3 is
quoted there, its offset is written out as `0` and its tail as `t`.

**The claims ([P]).** Let `R` be simple and right Noetherian. **G3**: for every regular
`d`, every `a != 0` and every `B` there are `H, U, V` with `1 = dU + (B + Ha)dV`.
**C**: for every right ideal `I` that contains a regular element and has `R/I` critical,
and every `t != 0`, there is `H` with `I + HtR = R`. C is equivalent to G3, and also to
the same statement without "critical" (ledger EQ-1, EQ-3). The element `t` is the
**tail**; in `G(L; s)` below, `x` is the **offset**. **Cell F** is the case of C in
which `R/I` is 1-critical and the centre of `R` and the endomorphism rings of the
subquotients of `R/I` may be finite.

**The dimension-one lemma list.** For a simple right Noetherian ring `R`:

- (L1) Ore condition: finitely many elements of a Goldie-torsion module have a common
  regular annihilator.
- (L2) Faithfulness: `Ws != 0` for every nonzero module `W` and every `s != 0`.
- (L3) Finite length ([H] Section 3): `G(L; s)` for every Goldie-torsion module `L` of
  finite length and every `s != 0`.
- (L4) Extension closure ([H] Section 2): if `0 -> A -> D -> D' -> 0` is exact, the
  modules are Goldie-torsion, and `G(A; s)`, `G(D'; s)` hold for all `s != 0`, then
  `G(D; s)` holds for all `s != 0`.
- (L5) Escape ([core] Lemma 3.4): if `W` is Goldie-torsion with a left action of a
  division ring `E` commuting with `R`, `g != 0` in `W` and `s != 0`, then `gRs` lies
  in no finite-dimensional `E`-subspace of `W`.
- (L6) Universal inclusion (any ring): `(f + g)R` contains `f ann(g) + g ann(f)`.

| Symbol | Meaning |
| --- | --- |
| `ann(x)` | right annihilator of a module element `x`, a right ideal |
| `Max(I)` | set of maximal right ideals containing the right ideal `I` |
| `II(m)` | idealizer `{c in R : cm in m}`, the largest subring in which `m` is a two-sided ideal |
| `S_m`, `Delta_m` | `R/m` and its endomorphism ring `II(m)/m`, a division ring (the residue ring of `m`), for a maximal right ideal `m` |
| `(m : X)` | `{H in R : HX in m}` for a subset `X` of `R` |
| `C(I,t)` | "there is `H` in `R` with `I + HtR = R`"; for `N = R/I`: some `h` in `N` has `htR = N` |
| `C'(I)` | "there is `H` in `R` with `HI + I = R`" |
| full element | `s` with `RsR = R` |
| place of `N` | a surjection of `N` onto a simple module |
| scalar place | a simple quotient `S` of `N` with `Hom_R(N,S)` of dimension one over `End_R(S)` |
| `G(L; s)` | "for every `x` in `L` there is `h` in `L` with `L = (x + hs)R`", `R` the ring acting on `L` |

## 2. Forms of the claim and necessary conditions

**Lemma 2.1 (forms).** Let `R` be a ring, `I` a right ideal, `N = R/I`, `e = 1 + I`
and `t` in `R`.

1. For `H` in `R`: `I + HtR = R` if and only if `Ht` lies in no member of `Max(I)`. So
   `C(I,t)` fails if and only if the left ideal `Rt` lies in the union of `Max(I)`.
2. `C(I,t)` holds if and only if `e = htr` for some `h` in `N` and `r` in `R`, if and
   only if some generator `h` of `N` has `ann(h) + tR = R`.
3. `C(I,t)` holds if and only if some `h` in `N` has `htR + Rad(N) = N`.
4. If `RtR = R`, then `htR = N` if and only if `h` generates `N` as a module over the
   idealizer `T = {c : ctR in tR}` of `tR`.

*Proof.* (1) `I + HtR` is a right ideal, so it is proper if and only if it lies in some
`m` in `Max(I)`, that is, `Ht` in `m`. (2) `htR = N` if and only if `e` is in `htR`;
and `htR = N` if and only if `hR = N` and `hR/htR = 0`, where `hR/htR` is isomorphic to
`R/(tR + ann(h))`. (3) A proper submodule of the cyclic module `N` lies in a maximal
one, which contains `Rad(N)`. (4) If `htR = N` then `hT` contains `htR = N`. If
`hT = N` then `htR = (hT)tR`, because `TtR = tR`, and `(hT)tR = NtR = eRtR = N`. `[]`

**Lemma 2.2 (zero radical).** Let `R` be simple and right Noetherian, `N = R/I` cyclic,
1-critical and Goldie-torsion, `t != 0`, and suppose `C(I,t)` fails. Then `Rad(N) = 0`,
so `I` is the intersection of `Max(I)`, and `Max(I)` is infinite. Every `h` in `N` has
`pi(h)t = 0` for some place `pi` of `N`.

*Proof.* If `Rad(N) != 0`, then `N/Rad(N)` has finite length, so (L3) gives `h` with
`htR + Rad(N) = N`, against Lemma 2.1(3). If `Max(I)` were finite, `N` would embed in a
finite direct sum of simple modules. The last assertion is Lemma 2.1(1) applied to a
representative `H` of `h`. `[]`

This sharpens the infinite-head condition of [H] (theorem, item 4) for 1-critical
modules; the `omega`-critical analogue under an infinite centre is Corollary 4.2 of
[lane W21-B](lane-W21-B-offset-freedom.md).

**Lemma 2.3 (scalar places).** Let `R` be a ring, `I` a right ideal, `N = R/I`.

1. For `m` in `Max(I)` the map `H -> (r + I -> Hr + m)` induces an isomorphism of left
   `Delta_m`-spaces `(m : I)/m -> Hom_R(N, S_m)`. For `H` in `R`: `HI + I = R` if and
   only if `H` lies in no `(m : I)`, `m` in `Max(I)`. Always `II(m)` lies in `(m : I)`.
2. If every simple quotient of `N` is a scalar place, then `(m : I) = II(m)` for all `m`
   in `Max(I)`, and `HI + I = R` if and only if `H` lies in no `II(m)`. So `C'(I)` fails
   if and only if `R` is the union of the subrings `II(m)`, `m` in `Max(I)`.
3. In the situation of (2) let `q` be a prime power with `x^q = x` for every `x` in
   every `Delta_m` (for example every `Delta_m` is a subfield of `F_q`). If `C'(I)`
   fails, then for every `H` in `R` the element `H^q - H` lies in a member of `Max(I)`.
   In particular `C'(I)` holds if some `H^q - H` is a unit, for instance if `R`
   contains, as a unital subring, a division ring with more than `q` elements.

*Proof.* The plan is to identify `(m : I)/m` with `Hom_R(N, S_m)`. (1) The map
`r + I -> Hr + m` is well defined if and only if `HI` lies in `m`; it is zero if and
only if `H` is in `m`; every homomorphism `theta : N -> S_m` arises from any `H` with
`H + m = theta(e)`, `e = 1 + I`. Left multiplication by `II(m)` corresponds to
composition with `Delta_m`. The right ideal `HI + I` is proper if and only if it lies in
some `m` in `Max(I)`, that is, `HI` in `m`. Since `I` lies in `m`, `II(m)I` lies in `m`.
(2) The canonical surjection corresponds to `H = 1`; if it spans `Hom_R(N,S_m)` over
`Delta_m`, then `(m : I) = II(m)·1 + m = II(m)`. (3) `II(m) -> Delta_m` is a ring
homomorphism with kernel `m`, so `H` in `II(m)` gives `H^q - H` in `m`. A unit lies in no
proper right ideal. In a division ring `D` with more than `q` elements some `H` has
`H^q != H`: otherwise `D` is commutative by Jacobson's theorem and consists of roots of
`X^q - X`. Then `H^q - H` is a unit of `D`, hence of `R`. `[]`

**Corollary 2.4.** (i) Let `R = K*G` be a crossed product over an infinite field `K` of
characteristic `p`, for instance the test ring `R_P` ([L4] Section 2, ledger FA-12).
Then `C'(I)` holds at every right ideal `I` all of whose places are scalar with finite
residue rings of bounded order. (ii) If `C'(I)` fails at a right ideal with scalar
places and residue rings inside `F_q`, then every division ring contained in `R` as a
unital subring has at most `q` elements, and no element `H^q - H` of `R` is a unit.

*Proof.* Immediate from Lemma 2.3(3). In (i) the residue rings are finite fields of
characteristic `p` and lie in one `F_q`, `q = p^n`, `n` the least common multiple of
their degrees. `[]`

Corollary 2.4 concerns the claim `C'(I)` only (the right ideal `I` in the place of the
tail). In the model of Section 3 the places are
scalar with residue field `F_p`, `C'(I)` holds with `H` a constant outside `F_p`, and
`C(I,t)` fails for another tail (Remark 3.5); an infinite subfield does not exclude a
failure of `C(I,t)`.

**Remark 2.5 (two qualifiers).** (a) Let `N` be 1-critical and `htR != 0`. The maximal
submodules of `N` containing `htR` are those of the finite-length module `L = N/htR`.
They give finitely many isomorphism classes of simple quotients, but their number is
finite if and only if every simple module that occurs at least twice in `L/Rad(L)` has
a finite endomorphism ring; it is infinite when `L` is the square of a simple module
with infinite endomorphism ring. (b) `C(I,t)` follows from `C'` at the intersection of
`I` and `tR`. To derive C from `C'` at essential right ideals, this intersection must be
essential. That holds when `I` and `tR` are essential, for example in a right Ore
domain, or for regular `t` in a simple right Noetherian ring with `R/I` Goldie-torsion;
it is the scope of ledger row UM-6.

## 3. A covering model

Fix a prime `p` and an algebraically closed field `K` of characteristic `p`. Let
`O = K[Gamma]` be the group algebra of `Gamma = Z[1/p]`, with basis `z^gamma`, and
`O_k = K[z_k, z_k^{-1}]` with `z_k = z^(1/p^k)`; `O` is the union of the Laurent
polynomial rings `O_k`. The Frobenius map `phi(f) = f^p` is a ring automorphism of `O`.
For `a` in `K^x` and `gamma = i/p^k` put `a^gamma = b^i`, `b` the `p^k`-th root of `a`;
`ev_a : O -> K`, `z^gamma -> a^gamma`, is a ring homomorphism with kernel `m_a`. For a
finite subset `Z` of `K^x` let `J_Z` be the intersection of the `m_a`, `a` in `Z`
(`J_Z = O` for empty `Z`).

**Lemma 3.1 (the ring O).**

1. The units of `O` are the `c z^gamma`, `c` in `K^x`.
2. The maximal ideals of `O` are the `m_a`, `a` in `K^x`.
3. The nonzero radical ideals of `O` are the `J_Z`, and `J_Z` lies in `J_Z'` if and
   only if `Z` contains `Z'`. Distinct `m_a` are comaximal, so `O/J_Z` is the product of
   the `O/m_a`, `a` in `Z`.
4. An ideal `J` of `O` satisfies `phi(J) = J` if and only if it is radical.
5. `O` is not Noetherian.

*Proof.* Everything is reduced to the Laurent polynomial ring `O_0` by the fact that
`f^(p^k)` lies in `O_0` for `f` in `O_k`. (1) A unit of `O` is a unit of some `O_k`,
hence a monomial. (2) `O` is integral over `O_0`, since `z_k^(p^k) = z`. For a maximal
ideal `m` the field `O/m` is integral over the image of `O_0`, which is therefore a
field; so `m` meets `O_0` in a maximal ideal `(z - a)O_0`. If `f` is in `m` and in
`O_k`, then `f^(p^k)` is in `O_0` and in `m`, so `ev_a(f)^(p^k) = 0` and `f` is in `m_a`.
Thus `m = m_a`. (3) Let `J` be a nonzero radical ideal. Its intersection with the
principal ideal domain `O_0` is radical and nonzero (it contains `f^(p^k)` for `f` in
`J` and in `O_k`), hence generated by the product `g` of the `z - a`, `a` in a finite
set `Z`. For `f` in `O_k`: `f` in `J` if and only if `f^(p^k)` in `gO_0` (as `J` is
radical), if and only if `ev_a(f) = 0` for all `a` in `Z`. So `J = J_Z`. If `a` is in
`Z'` and not in `Z`, then `g` lies in `J_Z` and not in `m_a`. (4) If `J` is radical and
`f^p` is in `J` then `f` is in `J`, so `phi^{-1}(J)` lies in `J`, and `phi(J)` lies in
`J` always. Conversely, if `phi^{-1}(J)` lies in `J` and `f^n` is in `J`, choose
`p^k >= n`; then `f = phi^{-k}(f^(p^k))` is in `J`. (5) `z_k - 1 = (z_{k+1} - 1)^p`, and
`z_{k+1} - 1` is not in `(z_k - 1)O`: otherwise `(z_{k+1} - 1)^(p-1) g = 1` for some
`g`, although `z_{k+1} - 1` is in `m_1`. `[]`

Let `B` be the skew Laurent ring with left and right `O`-basis `u^n`, `n` in `Z`, and

    c u = u phi(c)          (c in O).

Elements are written `sum u^n c_n`, and `(u^n c)(u^m d) = u^(n+m) phi^m(c) d`. Let
`N = O` with the right `B`-action `f·c = fc`, `f·u = phi(f)`, and put

    I = (u - 1)B,        t = u - z.

So `f·t = f^p - fz`. For `a` in `K^x` let `S_a = O/m_a`, identified with `K` by `ev_a`:
`k·c = k ev_a(c)`, `k·u = k^p`.

**Theorem 3.2.** Assume `p >= 3`.

1. `B` is a right and left Ore domain. Its nonzero ideals are the `J_Z B`; in particular
   `m_a B` is a proper ideal with `B/m_a B = K[u, u^{-1}; phi]`, a domain, and `B` is
   not simple. An element is full if and only if it lies in no `m_a B`; full elements
   are closed under products. `B` is neither right nor left Noetherian.
2. `t` is full.
3. `N = B/I` by `f -> u^0 f + I`, and `N` is faithful.
4. The submodules of `N` are `0` and the `J_Z`. So `N` is cyclic, Noetherian, uniform,
   not Artinian, `Rad(N) = 0`, and every proper quotient `N/J_Z` is the direct sum of
   the pairwise non-isomorphic simple modules `S_a`, `a` in `Z`. In particular `N` is
   1-critical. `End_B(S_a) = F_p`, and `Hom_B(N, S_a) = F_p ev_a`: every place is scalar.
5. `t` acts on `S_a = K` by `k -> k^p - ak`, a surjection whose kernel has `p`
   elements.
6. For every `f` in `N` there is `a` in `K^x` with `f·t` in `m_a`. Hence `ftB != N`
   for all `f` in `N`, that is, `I + HtB != B` for every `H` in `B`.

*Proof.* Conjugation by `K` makes every ideal of `B` homogeneous, which reduces ideals
of `B` and submodules of `N` to `phi`-stable ideals of `O`; item 6 separates the
non-units of `O`, which lie in some `m_a`, from the units `c z^gamma`, where an exponent
condition gives a zero.
(1) Lowest terms multiply, so `B` is a domain. Let `Q` be the fraction field of `O`;
`phi` extends to `Q`. The ring of polynomials `sum u^n c_n`, `n >= 0`, with
coefficients in `Q` has a division algorithm on both sides (`phi` is an automorphism of
`Q`), so its localization `B_Q = sum u^n Q` at the powers of `u` is a principal right
and left ideal domain. Every element of `B_Q` is `b c^{-1}` and `c'^{-1} b'` with
`b, b'` in `B` and `c, c'` nonzero in `O` (for the left form take `c'` as the product of
the `phi^{-n}(d_n)`, `d_n` a denominator of the `n`-th coefficient). A common right
multiple in `B_Q` of two nonzero elements of `B` becomes one in `B` after right
multiplication by a common denominator; similarly on the left. Ideals: let `J` be an
ideal and `b = sum u^n b_n` in `J`. For `lambda` in `K` and `m` in the support,
`lambda b - b phi^m(lambda)` equals the sum of the
`u^n (phi^n(lambda) - phi^m(lambda)) b_n`; choosing `lambda` with
`phi^n(lambda) != phi^m(lambda)` for the other `n` in the support removes the `m`-th
term and multiplies the others by units of `K`. By induction on the size of the support
every `u^n b_n` is in `J`, so `J` is the sum of the `u^n (J ∩ O)`. Since
`u^{-1} c u = phi(c)`, the ideal `J ∩ O` is `phi`-stable, hence `0` or some `J_Z` by
Lemma 3.1; conversely each `J_Z B` is an ideal. A proper nonzero ideal `J_Z B` lies in
`m_a B` for `a` in `Z`, which gives the description of full elements; the quotient
`B/m_a B` is a skew Laurent ring over `K`, a domain, so the complement of the union of
the `m_a B` is multiplicatively closed. For an ideal `J_0` of `O` the right ideal
`J_0 B` and the left ideal `B J_0` meet `O` in `J_0`, so Lemma 3.1(5) gives strictly
ascending chains on both sides.
(2) For `c` in `K`: `c t - t phi(c) = (phi(c) - c) z`, a unit if `c` is not in `F_p`.
(3) `b -> 1·b` is `B`-linear and onto, and `1·(u - 1) = 0`. Since `u^n - 1` is in
`(u - 1)B`, every `b = sum u^n c_n` is congruent to `sum c_n = 1·b` modulo `I`. If
`N b = 0`, then `sum phi^n(lambda) c_n = 0` for all `lambda` in `K`. Choose `M` with
`M + n >= 0` on the support and put `lambda = mu^(p^M)`: then
`sum mu^(p^(M+n)) c_n = 0` for all `mu` in `K`. Comparing the coefficients of each
`z^gamma` gives polynomials in `mu` with infinitely many roots, so all `c_n = 0`.
(4) Submodules are the ideals `J` of `O` with `phi(J) = J`; apply Lemma 3.1. A nonzero
element of `O_k` vanishes at finitely many `a`, so the `m_a` intersect in zero. An
endomorphism of `S_a` commutes with `K`, so is multiplication by some `kappa` with
`kappa^p = kappa`; a homomorphism `theta : N -> S_a` satisfies
`theta(f) = theta(1) ev_a(f)` and `theta(1) = theta(1·u) = theta(1)^p`. The
annihilators `m_a` of the `S_a` in `O` are distinct. (5) `K` is algebraically closed.
(6) If `f` is not a unit of `O`, it lies in some `m_a`, and so does
`f·t = f(f^(p-1) - z)`. If `f = c z^gamma`, then `f^(p-1) - z = z(c^(p-1) z^delta - 1)`
with `delta = (p-1)gamma - 1`. Here `delta != 0`, because `1/(p-1)` is not in `Z[1/p]`
for `p >= 3`. Write `delta = i/p^k` with `i != 0`, choose `b` in `K^x` with
`b^i = c^(1-p)` and put `a = b^(p^k)`; then `a^delta = c^(1-p)` and `f·t` is in `m_a`.
Each `m_a` is a proper submodule. `[]`

**Corollary 3.3 (the module is covered).** Assume `p >= 3`. In the model, `N` is the
union over `a` in `K^x` of the preimages of `S_a[t] = {k : kt = 0}`, each of which is a
line over `End(S_a) = F_p`; every nonzero element of `N` lies in finitely many `m_a`;
`S_a t = S_a` for all `a`.

*Proof.* Immediate from Theorem 3.2(4) to (6), since `f·t` is in `m_a` if and only if
`ev_a(f)` is in `S_a[t]`. `[]`

**Proposition 3.4 (the lemma list holds for full tails).** Assume `p >= 3`. In the
model:

1. (L2, L1) `Ws != 0` for every nonzero subquotient `W` of `N` and every full `s`.
   Finitely many elements of a subquotient of `N` have a common full annihilator.
2. (L3) `G(L; s)` holds for every subquotient `L` of `N` of finite length and every
   full `s`.
3. (L4) If `0 -> A -> D -> D' -> 0` is an exact sequence of subquotients of `N` and
   `G(A; s)`, `G(D'; s)` hold for all full `s`, then `G(D; s)` holds for all full `s`.
4. (L5) If `W` is a nonzero subquotient of `N` with a left action of a division ring
   `E` commuting with `B`, `g != 0` in `W` and `s` is full, then `gBs` lies in no
   finite-dimensional `E`-subspace of `W`.
5. (L6) holds, `B` is an Ore domain, and `N` has the ascending chain condition.

Nevertheless `G(N; t)` fails for the full tail `t` at the offset `0`, by Theorem 3.2(6).

*Proof.* The subquotients of `N` are listed first, and each item is checked on the two
types. They are the `J_Z'` and the `J_Z'/J_Z`, the latter being the direct sum of the
`S_a`, `a` in `Z` and not in `Z'`. No nonzero `J_Z'` has finite length, since `J_Z'`
strictly contains `J_Z''` for `Z''` the union of `Z'` and a further point; so the
subquotients of finite length are the `J_Z'/J_Z`.
(1) In any ring, `Ws = 0` gives `W = W·BsB = WsB = 0`. For `g != 0` in `O` the element
`u - g^(p-1)` is full (its image in every `B/m_a B` is nonzero) and
`g·(u - g^(p-1)) = 0`; a class `g + J_Z` is killed by the same element, and `0` by `1`.
For several elements `g_1, ..., g_n` use induction: if the full element `b` kills
`g_1, ..., g_(i-1)`, replace `b` by `b b'` with `b'` a full annihilator of `g_i·b`;
products of full elements are full.
(2) Let `L` be the direct sum of the `S_a`, `a` in a finite set `Y`. As the summands are
pairwise non-isomorphic, an element generates `L` if and only if all its components are
nonzero. For `s = sum u^n s_n` full and `a` in `Y` the map
`k -> k·s = sum phi^n(k) ev_a(s_n)` on `S_a = K` is additive and nonzero by (1), hence
has finite fibres (a suitable Frobenius power of it is a nonzero polynomial map). Choose
the component `h_a` outside the fibre over `-x_a`. (3) This is the proof of [H] Section
2: lift a generator `c = x + hs` of `D'`, take a full `b` with `cb = 0` by (1), note
that `sb` is full, and apply `G(A; sb)` at offset zero. (4) `End_B(W)` is a finite
product of copies of `F_p`: for `W = J_Z'/J_Z` by Theorem 3.2(4), and for `W = J_Z'`
because an endomorphism is multiplication by some `rho` in `Q` with `phi(rho) = rho`.
So `E = F_p` and finite-dimensional subspaces are finite. The additive map
`lambda -> g·(lambda s)`, `lambda` in `K`, has finite fibres: for `W = J_Z'` because
`O` is a domain and `s != 0`, for `W = J_Z'/J_Z` by the argument of (2) at a nonzero
component of `g`. So `gBs` is infinite. (5) The inclusion holds in any ring; the rest
is Theorem 3.2. `[]`

**Remark 3.5.** (i) In a simple ring every nonzero element is full, so Proposition 3.4
is the dimension-one lemma list with three changes: tails are full instead of nonzero,
annihilators are full instead of regular, and the modules are the subquotients of `N`.
Of the standing hypotheses the model lacks simplicity and right Noetherianity. What it
keeps of the first is that full elements are closed under products (not under sums and
differences); what it keeps of the second is the Ore condition and the ascending chain
condition on `N` (not on right ideals of `B`). (ii) `C'(I)` holds in the model: for `c`
in `K` outside `F_p`, `c(u - 1) - (u - 1)phi(c) = phi(c) - c` is a unit. (iii) For
`p = 2` the element `u - z` does not work (`f = cz` with `c^2 != c` gives the unit
`f·t = (c^2 - c)z^2`); `t = u^2 - z` does, with the same proofs, `delta = 3 gamma - 1`,
fullness from `c t - t phi^2(c) = (phi^2(c) - c)z`, and `S_a[t]` of dimension two over
`F_2`. (iv) The model has the features of Cell F. The centre of `B` is `F_p`: a central
element commutes with `K`, so it lies in `O`, and it commutes with `u`, so it is fixed
by `phi`. Every nonzero submodule of `N` has endomorphism ring `F_p`, zero socle and
zero radical, and every finite-length subquotient has endomorphism ring a product of
copies of `F_p` (proof of Proposition 3.4(4), Theorem 3.2(4)).

## 4. Restriction to subrings

**Lemma 4.1 (restriction).** Let `B` be a ring, `N` a `B`-module, `t` in `B`, and let
`(M_a)` be a family of `B`-submodules of `N` whose union contains `Nt`. Let `R` be a
subring of `B` containing `t`, and `n_0` in `N` outside every `M_a`. Then `N' = n_0 R` is
a cyclic `R`-module and `htR != N'` for every `h` in `N'`.

*Proof.* `ht` lies in some `M_a`, so `htR` lies in the `R`-submodule `M_a ∩ N'`, which
does not contain `n_0`. `[]`

**Proposition 4.2 (subrings of the model with faithful places).** Let `p` be any prime
and `R` a subring of the ring `B` of Section 3 that contains `t = u - z` and meets
every `m_a B` in zero (this holds if `R` is simple). Then:

1. `R ∩ O = F_p`.
2. Every division ring contained in `R` as a subring is `F_p`, and every unit of `R`
   has the form `u^n c z^gamma`.
3. `R` is not spanned additively by its units. In particular `R` is not a crossed
   product of a division ring by a group.
4. If `R` is simple, it lies neither in the subring of elements of non-negative
   `u`-order nor in the subring of elements of non-positive `u`-degree.

*Proof.* The plan is to use that a nonzero element of `R ∩ O` is a unit of `O` and that
units of `B` are monomials. (1) A nonzero element of `R ∩ O` lies in no `m_a`, so it is
a unit `c z^gamma` of `O`. A difference of two units of `O` with distinct exponents is
neither zero nor a unit, so all exponents agree, and they vanish because `1` is in `R`.
For `c` in `R ∩ K` the element `ct - t phi(c) = (phi(c) - c)z` is in `R ∩ O`, hence in
`K`, so `phi(c) = c`. (2) Units of `B` are monomials `u^n c z^gamma` (lowest and highest
terms). If `x` is such a monomial with `(n, gamma) != (0, 0)`, then `1 + x` is neither
zero nor a unit, so a division subring lies in `R ∩ K`. (3) As an abelian group `B` is
the direct sum of the lines `u^n K z^gamma`, and every unit of `B` lies in one line. If
`R` is spanned additively by units, every element of `R` is a sum of elements of `R`
each lying in one line, so `R` contains the component of each of its elements in each
line. The components of `t` are `u` and `-z`, and `z` is not in `R` by (1). A crossed
product `D*G` is spanned by the units `d g`. (4) On either subring the coefficient of
`u^0` is a ring homomorphism to `O`; on a simple `R` it would be injective, so `R`
would be a commutative simple ring, a field, against (2) and `t` not in `F_p`. `[]`

**Corollary 4.3 (conditional).** Assume `p >= 3`, and let `B`, `N`, `t = u - z` be as in
Section 3. If `R` is a subring of `B` containing `t`, then with `I' = ann_R(1)` the
right ideal `I' + HtR` of `R` is proper for every `H` in `R`. If `R` is moreover simple
and right Noetherian and `I' != 0`, then G3 fails for `R`.

*Proof.* Lemma 4.1 with `n_0 = 1` and the family `(m_a)`, by Theorem 3.2(6); the module
`1·R` is `R/I'`. `R` is a domain, so a nonzero `d` in `I'` is regular, and G3 at
the anchor `d` with tail `t` and offset `0` would give `1 = dU + HtdV`, an element of `I' + HtR`. `[]`

## 5. A filter for prime rings

**Lemma 5.1 (normal elements).** Let `R` be a prime right Noetherian ring and `X` a
multiplicatively closed set of nonzero normal elements (`xR = Rx`) that meets every
nonzero ideal. Let `N` be a right `R`-module all of whose nonzero subquotients are
faithful. Then `X` is a right and left denominator set of regular elements,
`R' = RX^{-1}` is simple and right Noetherian, `N` is an `R'`-module with the same
submodules, and for `h` in `N` and `t` in `R`: `htR = N` if and only if `htR' = N`.

*Proof.* The plan is to show that each `x` in `X` acts bijectively on every submodule.
A nonzero normal `x` in a prime ring is regular, since `xr = 0` gives `xRr = Rxr = 0`,
and `rX` meets `xR` because `rx` is in `xR`; symmetrically on the left. A nonzero ideal
of `R'` meets `R` in a nonzero ideal, which contains an element of `X`, a unit of `R'`.
For a submodule `Y` of `N`, `Yx` is a submodule (`YxR = YRx`) and `Y/Yx` is killed by
the nonzero ideal `xR`, so `Y = Yx`; the kernel of `x` on `N` is a submodule killed by
`xR`, so it is zero. Hence `N` is an `R'`-module and every `R`-submodule is stable under
`x^{-1}`. In particular `htR` is an `R'`-submodule, so it equals `htR'`. `[]`

*Example.* Let `R_0` be simple with centre `k`, `C` a commutative `k`-domain, and
suppose `R = R_0 ⊗_k C` is right Noetherian. Every nonzero ideal of `R` contains a
nonzero element of `C`: in a `k`-basis `(c_j)` of `C` take a nonzero element
`sum a_j ⊗ c_j` of the ideal with the fewest nonzero `a_j`; by simplicity of `R_0` one
may assume `a_1 = 1`; its commutators with `R_0 ⊗ 1` have fewer terms, so they vanish,
all `a_j` are central, and the element lies in `C`. Hence `R` is prime and Lemma 5.1
applies with `X` the nonzero elements of `C` (compare ledger rows BD-12, TA-6, PR-33).

In the rings of Lemma 5.1 a failure of C at a module `N` with only faithful
subquotients is a failure over the simple right Noetherian ring `R'`. Indeed every
nonzero `t'` in `R'` is `t x^{-1}` with `t` in `R` and `x` in `X`, and `ht'R' = htR'`
because `x^{-1}` is a unit; a regular `c` in `R` stays regular in `R'` (`c r x^{-1} = 0`
gives `cr = 0`, and `y^{-1} r c = 0` gives `rc = 0`), so annihilators over `R'` still
contain regular elements; and the submodule lattices coincide, so `Kdim` and
criticality coincide. Hence such rings cannot separate the
second relaxation from the original problem. Directed unions of simple right Noetherian
rings that satisfy G3 cannot separate the first relaxation from it: for a regular `d`
in `I` and a stage `R_i` containing `d` and `t`, G3 in `R_i` at `(d, t, 0)` gives `1`
in `I + HtR` (compare ledger rows PR-6, BD-6).

## 6. Non-claims and first gap

- No counterexample to C or G3 in a simple ring is claimed, and none to the weaker
  goals G1 and G2 of [P]. The ring `B` is not simple and not one-sided Noetherian; its
  simple modules `S_a` are not faithful.
- The two one-hypothesis relaxations are not decided: no simple, not right Noetherian
  Ore domain and no prime, not simple, right Noetherian ring with a failure of C at a
  module with only faithful subquotients was constructed or excluded.
- Proposition 3.4 concerns the listed lemmas only. It says nothing about arguments
  that use the ascending chain condition on right ideals of the ring, the fullness of
  sums of tails, an infinite centre, or endomorphism pencils.
- Lemma 2.3 and Corollary 2.4 concern the claim `C'(I)` and scalar places.
- No simple subring as in Corollary 4.3 is known, and none is shown not to exist.

**First gap (towards a counterexample).** The existence of a simple subring of `B`
containing `u - z` is unsupported. With right Noetherianity and `ann_R(1) != 0` it
would refute G3; without right Noetherianity it would settle the first relaxation only
after `1·R` is shown Noetherian, 1-critical and torsion (`ann_R(1) != 0`).

**First gap (towards a proof).** By Proposition 3.4, a proof of C at 1-critical modules
needs a consequence of simplicity or of right Noetherianity that fails in `B` and is
not one of the lemmas of Proposition 3.4. Two candidates are the fullness of nonzero
sums and differences of full elements and the ascending chain condition on right ideals
of the ring; which of them a proof can use is not decided here.

## 7. A noncyclic torsion module over the covering ring

For \(p\ge3\), the finitely generated Goldie-torsion \(B\)-module
\(N\oplus B/tB\) is not cyclic. Here \(B,N,t\) are the covering model of
Section 3, so this is not a counterexample over a simple Noetherian ring.

Suppose \((f,v+tB)\) generates, with \(f\in O\) and
\(v=\sum_j u^jv_j(z)\in B\). For each \(a\in K^\times\), take
\(\beta\in K^\times\) with \(\beta^{p-1}=a\). The map \(B/tB\to S_a\)
sending \(1+tB\) to \(\beta\) is well defined. Together with evaluation
\(N\to S_a\), it sends the proposed generator to
\[
 \bigl(f(a),\ \beta V(a)\bigr),\qquad
 V=\sum_j z^{(p^j-1)/(p-1)}v_j\in O.                               \tag{6}
\]
The exponents in (6) lie in \(\mathbb Z[1/p]\), also for negative \(j\).
Since \(\operatorname{End}_B(S_a)=\mathbb F_p\), this pair must be linearly
independent over \(\mathbb F_p\) for every \(a\). In particular \(f\) and
\(V\) are nonzero and
\[
 D=f^{p-1}-zV^{p-1}                                                   \tag{7}
\]
must have no zero in \(K^\times\).

Choose \(k\) with \(f,V\in K[w,w^{-1}]\), \(w=z^{1/p^k}\). The least and greatest exponents
of \(f^{p-1}\) are divisible by \(p-1\), while those of
\(zV^{p-1}=w^{p^k}V^{p-1}\) are congruent to \(1\) modulo \(p-1\).
The least exponents of the two terms differ, as do their greatest exponents.
Thus the extreme terms of \(D\) do not cancel and occur at distinct
exponents, so \(D\) is not a unit of \(K[w,w^{-1}]\). Since \(K\) is
algebraically closed, \(D\) has a nonzero root, contradicting (7).
Both summands are torsion because \(B\) is an Ore domain and their generators
are killed by nonzero elements.
