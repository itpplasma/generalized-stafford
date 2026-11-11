# W23-C: the function field of a 1-critical module does not split Cell F

Task W23-C, mode DISCOVER, 11 November 2026, packet P-C1 (Cell F, finite centre).
Two independent proof-audits at 38c0320: Theorem 3 PASS; the rest REPAIR,
applied below. Checker: `python3 -I research/lane_W23_C_check.py` (112 exact
checks, PASS, including one negative control that must fail); it checks the
twisted automorphism, the module structure and the orbit facts used in
Theorem 3, not the written arguments.

**Question.** For a cyclic 1-critical Goldie-torsion module `N`: (i) does
bounded colength (`sup L(x) < infinity` over `x != 0` in `N` or in `Nt`) give
(C)? (ii) does a finite function field `D_N` force bounded colength? (iii)
does Theorem E (ledger CF-49) run with a commutative subring of `D_N` in place
of endomorphisms of `N`? Positive answers to (i) and (ii), or to (ii) and
(iii), would split Cell F into a rigid and a structured side.

**Results.**

1. *Proposition 1.* Bounded colength never occurs: for every 1-critical `N`
   over a simple ring, every nonzero submodule `N'` and every `t != 0`, the
   colength `L(y)` is unbounded on `N't \ 0`. The rigid side is empty.
2. *Lemma 2.* `D_N` is the directed union of the groups
   `Hom_R(xR, N) ≅ N[ann(x)]` (the twins of `x`). `D_N` is finite iff these
   groups have bounded finite size. `D_N = Z(R)` iff `N[ann(x)] = Z(R) x` for
   every `x != 0` iff every map from a nonzero submodule to `N` is a central
   scalar multiple of the inclusion; then distinct nonzero submodules are not
   isomorphic.
3. *Theorem 3 (rigid 1-critical module).* A simple Noetherian domain `R'` with
   centre `F_p`, a twist of the test ring `R_P`, has the cyclic 1-critical
   Goldie-torsion module `X' = R'/(w-1)R'` with zero socle and infinite head,
   `D_{X'} = F_p` and `Hom(J', J) = F_p` for all nonzero submodules
   `J' ⊆ J`. Prescribed affine cyclicity `G` holds on every submodule, by the
   audited difference-source theorem (L4c Theorem 1, PR-49), which uses no
   endomorphism. So finite `D_N` occurs together with unbounded colength and
   with (C).
4. *Proposition 4.* The quotient pencil is the selection of
   Proposition 4(c) (W19-M Lemmas 1.1-1.2) inside the twin group
   `N[ann(n_1)]`, which contains the selection group `Lambda(n_1)` of
   Theorem E and lies in the group `ann_N(sb)` that parametrizes the CF-22
   shift group `Ns ∩ ann_N(b)`. When `D_N` is finite, the span criterion of
   Proposition 4(c) fails for the twin group whenever `V != 0`. A statement of
   Theorem-E type over `D_N` holds only through Proposition 4(e): the scalar
   part of the proof of Theorem E uses products in `Lambda` and characters on
   `Hom_R(M,S)`, hence `Lambda ⊆ End_R(M)` for one module `M`.
5. *Test cases (Section 5).* `D_N = F_p(z)` at `R_P`, `w - 1`;
   `D_N = Frac A_1(Q)` at `A_2(Q)`, `x_1`; at the CF-42 instance
   `Hom(N', N) = F_p` for all nonzero submodules `N' ⊆ N` of `R_P/dR_P`.

Hence neither (i) with (ii) nor (ii) with (iii) closes Cell F. What remains
is (C) at a module with finite `D_N` (Section 6).

## 0. Notation and inputs

Conventions are those of the packet: `R` is simple and right Noetherian,
modules are right modules, products keep their order. `G(X)`: for every `x`
in `X` and every `s != 0` some `h` in `X` has `X = (x + hs)R`; `G_0(X,s)`: some
`h` in `X` has `X = hsR`. Property (C) at `(N,t)` is `G_0(N,t)`. A module `N`
is *1-critical* if it has Krull dimension 1 and every quotient by a nonzero
submodule has finite length; every nonzero submodule of such `N` is again
1-critical and of infinite length, and `N` is uniform. For a right ideal `U`
put `N[U] = {n in N : nU = 0}`; for `x` in `N`, `ann(x)` is its right
annihilator and `L(x)` the length of `N/xR`; for a submodule `N'`,
`N't = {nt : n in N'}`, an additive subgroup and not in general a submodule.
An element `n` is a *twin* of `x` if `ann(n) ⊇ ann(x)`, that is `n` in
`N[ann(x)]`; `N` is *twin-rigid* if `N[ann(x)] = Z(R) x` for every `x != 0`.
`D_N` is the direct limit of `Hom_R(N', N)` over the nonzero submodules `N'`,
with restriction maps; for 1-critical `N` these are exactly the submodules of
finite colength, and `D_N` plays the role of the endomorphism ring of `N` in
Mod-`R` modulo the finite-length modules (that identification is not used).
`Q` denotes the rationals.

Inputs, each used as stated:

* (L4b) [L4b](lane-L4b-rp-critical-anchor.md), audited (FA-16): Lemma 2.1 (a
  nonzero `alpha`-stable ideal of `C` has finite `K`-codimension), Lemma 2.2
  (`C` has no nonzero proper `theta`-stable ideal), Lemma 3.2 (induction of
  finite-length `C`-modules to `T` has finite length), Section 4
  (`F^alpha = F_p` for `F = Frac(C)`; `A = F[z^{±1};theta]` is a right PID in
  which every nonzero right ideal has a unique generator
  `z^m + c_{m-1}z^{m-1} + ... + c_0`, `c_0 != 0`; (B.1)), and the argument of
  Section 5.
* (L4c) [L4c](lane-L4c-difference-generic-source.md), audited (PR-49):
  Theorem 1 (for `R = T[w^{±1};alpha]` simple, `K` a central subfield of `T`,
  `T ⊗_K L` right Noetherian, and `sigma = alpha|_K` with full finite-orbit
  separation, every `R`-module finite over `T` satisfies `G`); Section 6 and
  Lemma 6.1 (these hypotheses for the `T` and `sigma` of `R_P`; the elements
  `b_j = 1 + mu^{P^j e_1}` are irreducible and pairwise non-associate).
* (W19-E) [W19-E](lane-W19-E-endomorphisms.md), audited (CF-51): the proof of
  Lemma 1.1 (`R_P/dR_P` is `T`-torsion-free and every nonzero submodule `N'`
  has `N' ⊗ R_D = E_d`) and Theorem 1, for `P = [[2,1],[1,1]]`.
* (W19-M) [W19-M](lane-W19-M-noncentral-merge.md), audited (CF-49):
  Lemma 1.2 (selection), Theorem E and its proof, (A2).
* (P1), (P2): packet items 1 (finite-length modules satisfy the affine form)
  and 2 (extension closure of `G`).

## 1. Bounded colength never occurs

**Proposition 1.** Let `N` be a module all of whose nonzero submodules are
faithful (automatic over a simple ring), `N'` a submodule of infinite length
and `t != 0`. For every `k` there is `y != 0` in `N't ⊆ Nt ∩ N'` with
`length(N/yR) >= k`. In particular a 1-critical `N` over a simple ring has
`sup L = infinity` on `Nt \ 0` and on `N't \ 0`.

*Proof.* Since `N'` has infinite length, it has a chain
`N' = M_0 ⊋ M_1 ⊋ ... ⊋ M_{k+1}`; put `N_k = M_k`, which is nonzero with
`length(N'/N_k) >= k`. `N_k` is faithful, so `N_k t != 0`; take `y != 0` in
`N_k t ⊆ N_k`. Then `yR ⊆ N_k` and
`length(N/yR) >= length(N'/N_k) >= k`. `[]`

*The minimal-colength attempt.* Let `N` be 1-critical and suppose (C) fails
at `(N,t)`. Let `y_0` have minimal colength `l` on `Nt \ 0`; then `l >= 1`. If `g` in `Nt` lies outside `y_0R` and `ann(y_0) + ann(g) = R`, then
`(y_0 + g)R = y_0R + gR ⊋ y_0R` (packet item 5), and `y_0 + g != 0` lies in
`Nt` with colength `< l`. So at a minimal `y_0` no element of `Nt \ y_0R` has
an annihilator comaximal with `ann(y_0)`. This is the exchange form (g) of
the packet (EQ-5, EQ-10) at `f = y_0`; minimality is not used beyond it.

## 2. Twins and the function field

**Lemma 2.** Let `N` be a module of infinite length in which every quotient
by a nonzero submodule has finite length (for instance a 1-critical module).

(a) Every nonzero map `phi: N' -> N` from a nonzero submodule is injective
with image of finite colength. Restrictions are injective, so `D_N` is the
union of the `Hom_R(N', N)`, and it is a division ring.

(b) For `x != 0`, `phi |-> phi(x)` is a bijection
`Hom_R(xR, N) -> N[ann(x)]`, and every element of `D_N` is represented on
some nonzero cyclic `xR`.

(c) `D_N` is finite iff the groups `N[ann(x)]`, `x != 0`, have bounded finite
size, and then `|D_N| = max_x |N[ann(x)]|`. `D_N = Z(R)` iff `N` is
twin-rigid iff `Hom_R(N', N) = Z(R)·incl` for every nonzero `N'`. In that case
an isomorphism between nonzero submodules is a central scalar, so distinct
nonzero submodules are not isomorphic.

*Proof.* Every nonzero submodule has finite colength in `N`, hence infinite
length; so `N` has no nonzero finite-length submodule, and `N` is uniform
(two nonzero submodules meeting in `0` would embed one of them into a
finite-length quotient). (a) A nonzero kernel would make the image a nonzero
finite-length submodule of `N`; there is none. A nonzero image has finite
colength; the inverse of `phi` on `phi(N')` gives the inverse in `D_N`. (b) is
`Hom_R(R/U, N) = N[U]`, and every nonzero submodule contains a nonzero
cyclic one. (c) Finitely many distinct elements of `D_N` have a common
domain, which contains some nonzero `xR` because `N` is uniform; by (a) they
stay distinct on `xR`, so their number is at most `|N[ann(x)]|`; conversely
`Hom_R(xR, N)` embeds in `D_N`. This gives the first sentence. The field
`Z(R)` acts on `N` by endomorphisms, so `Z(R) ⊆ D_N`. If `D_N = Z(R)`, each
`phi` defines the same element of `D_N` as some `c·incl` with `c` in `Z(R)`,
so they agree on some `xR`; then `phi - c·incl` has a nonzero kernel and
vanishes by (a). The remaining implications are immediate. `[]`

*Remark 2.1 (where quotient endomorphisms come from).* By Lemma 2(a) every
nonzero element of `D_N` is an isomorphism between nonzero submodules. If `N`
is isomorphic to a proper submodule by `phi`, then `phi` is an injective
endomorphism with `phi(N) ⊊ N`, and it is transcendental over the prime
field `k` of `R` (a subfield of `Z(R)`). Indeed, if `phi` were algebraic over
`k`, then `k[phi]` would be a commutative domain inside `D_N`, so `phi` would
have an irreducible minimal polynomial `f != X`, hence `f(0) != 0`; `f(phi)`
lies in `End_R(N)`, which embeds in `D_N` by Lemma 2(a), so `f(phi) = 0`;
writing `f = f(0) + X g` gives `phi ∘ g(phi) = -f(0) id_N`, so `phi` is
surjective, a contradiction. When `D_N = Z(R)`, only central scalars occur,
whatever the colength; Theorem 3 shows that this case occurs.

## 3. A rigid 1-critical module

Fix a prime `p` and `P` in `GL_2(Z)` without an eigenvalue that is a root of
unity. Let `K, C, theta, alpha, T` be as in L4b Section 1:
`K = F_p(mu_1,mu_2)`, `C = K[u_1^{±1},u_2^{±1}]`, `T = C[z^{±1};theta]` with
`zc = theta(c)z`, `theta(u_i) = mu_i u_i`, `alpha(u^x) = u^{Px}`,
`alpha(mu^m) = mu^{Pm}`. Put `F = Frac(C)`, `lambda = 1 + mu_1` in `K`, and
define `alpha'` on `T` by `alpha'(c) = alpha(c)` for `c` in `C` and
`alpha'(z) = lambda z`. Let `R' = T[w^{±1};alpha']` (`wt = alpha'(t)w`),
`X' = R'/(w-1)R'` and `A = F[z^{±1};theta]`. For `n >= 1` put
`I_n = (u_1^n - 1, u_2^n - 1)C`.

**Lemma 3.1.** If `c` in `F^×` and `i` in `Z` satisfy `alpha(c) = lambda^i c`,
then `i = 0`.

*Proof.* `A_0 = F_p[mu^{±1},u^{±1}]` is a UFD with fraction field `F`, and
`alpha` restricts to a monomial automorphism of `A_0`. The elements
`b_j = alpha^j(lambda) = 1 + mu^{P^j e_1}` are irreducible and pairwise
non-associate in `F_p[mu^{±1}]` (L4c Lemma 6.1); they stay prime in `A_0`, a
Laurent ring over `F_p[mu^{±1}]`, and non-associate, since the units of `A_0`
are monomials. Let `v_j` be the `b_j`-adic valuation. Since `alpha` maps
`b_{j-1}` to `b_j`, `v_j(alpha(c)) = v_{j-1}(c)`, so
`v_{j-1}(c) = v_j(c) + i·[j = 0]`. For `j >= 1` this gives
`v_0(c) = v_1(c) = v_2(c) = ...`, and for `j <= -1` it gives
`v_{-1}(c) = v_{-2}(c) = ...`. Only finitely many `v_j(c)` are nonzero, so
all vanish, and the relation at `j = 0` reads `0 = 0 + i`. `[]`

**Lemma 3.2.** `Frac(T)^{alpha'} = F_p`.

*Proof.* The skew Laurent series ring `F((z;theta))` is a division ring
containing `T`, hence `Frac(T)`. The map
`sum c_i z^i |-> sum alpha(c_i) lambda^i z^i` is an automorphism of it that
extends `alpha'` (multiplicativity uses `alpha theta = theta alpha` and
`theta(lambda) = lambda`; checker (2)), so it extends `alpha'` on `Frac(T)`.
A fixed series has `alpha(c_i) lambda^i = c_i` for all `i`: by Lemma 3.1,
`c_i = 0` for `i != 0`, and `c_0` lies in `F^alpha = F_p` (L4b Section 4). `[]`

**Theorem 3.** (a) `alpha'` is an automorphism of `T`, and `R'` is a simple
left and right Noetherian domain with centre `F_p`.

(b) `X'` is `T_T` with `t·w = alpha'^{-1}(t)`; its `R'`-submodules are the
right ideals `J` of `T` with `alpha'(J) = J`.

(c) For every nonzero `alpha'`-stable right ideal `J`, `JA = A` and `T/J` has
finite `T`-length. `X'` is cyclic, Goldie-torsion and 1-critical, with zero
socle and infinitely many pairwise non-isomorphic simple quotients.

(d) For nonzero submodules `J' ⊆ J` of `X'`, `Hom_{R'}(J', J) = F_p·incl`.
Hence `D_{X'} = F_p`, `End_{R'}(J) = F_p`, and distinct nonzero submodules
are not isomorphic.

(e) `G(J)` holds for every submodule `J` of `X'`; in particular (C) holds at
`(J, t)` for every nonzero `J` and every `t != 0`.

*Proof.* (a) `alpha'(zc) = lambda z alpha(c) = lambda theta(alpha(c)) z =
alpha(theta(c)) lambda z = alpha'(theta(c)z)`, and the map with
`z |-> alpha^{-1}(lambda)^{-1} z` is inverse (checker (2)). `R'` is a domain,
Noetherian by the skew Hilbert basis theorem over the Noetherian `T`. Every
element of `R'` is uniquely `sum c_{a,b} z^a w^b` with `c_{a,b}` in `C`, and
`z^a w^b k = theta^a alpha^b(k) z^a w^b` for `k` in `C`. The action
`(a,b) |-> theta^a alpha^b` on `C` is faithful: on `u^x` it gives
`mu^{aP^b x}u^{P^b x}`, so `P^b = I`, `b = 0`, then `a = 0`. In a nonzero ideal
take `x` of least support, moved by a unit `(z^{a_0}w^{b_0})^{-1}` (which
rescales coefficients by elements of `K^×`) to contain `(0,0)`. For `k` in
`C`, `xk - kx = sum c_{a,b}(theta^a alpha^b(k) - k) z^a w^b` has smaller
support, hence vanishes, so faithfulness gives `x` in `C \ 0`. The ideal's
intersection with `C` is a nonzero ideal stable under conjugation by `z`,
that is `theta`-stable, hence `C` (L4b Lemma 2.2). The same coefficient
comparison puts a central element in `C`, fixed by `theta` and `alpha`, hence
in `F^alpha = F_p`.

(b) The relation `(t·w)·s = (t alpha'(s))·w` holds (checker (3)), so `T` is
a right `R'`-module; `r |-> 1·r` sends `sum w^n t_n` to `sum t_n`, and its
kernel is `(w-1)R'` because `w^n - 1` lies in `(w-1)R'` for all `n` (as for
`R_P` in L4b Section 1). Submodules are the right ideals stable under
`alpha'^{±1}`.

(c) `C \ 0` is an Ore set of `T` stable under `alpha'`, so `alpha'` extends
to `A` and `JA` is `alpha'`-stable. Let `g = z^d + ... + c_0` be its
normalized generator. Then `alpha'(g) lambda^{-d} = z^d + sum_{i<d}
alpha(c_i) lambda^{i-d} z^i` (checker (4)) is again normalized and generates
`JA`, so it equals `g`; at `i = 0` this gives `alpha(c_0) = lambda^d c_0`, and
Lemma 3.1 forces `d = 0`, so `JA = A`. Every element of `JA` is `jc^{-1}`
with `j` in `J` and `c` in `C \ 0` (common right denominators), so
`1 = jc^{-1}` gives `c = j` in `J ∩ C \ 0`. The ideal `J ∩ C` is
`alpha`-stable (`alpha'(J) = J` and `alpha' = alpha` on `C`), so
`C/(J ∩ C)` is finite-dimensional over `K` (L4b Lemma 2.1). The class `e` of
1 generates `M = T/J`, and `eC ≅ C/(J ∩ C)` has finite `C`-length; L4b
Lemma 3.2 applied to the surjection `eC ⊗_C T -> M` gives finite `T`-length,
hence finite `R'`-length.

The ideal `I_1 = (u_1 - 1, u_2 - 1)C` satisfies `alpha(I_1) = I_1`, so the
right ideals `I_1^k T = ⊕_i I_1^k z^i` are submodules, strictly decreasing
with zero intersection (Krull). Hence `X'` is not Artinian, and with the
previous paragraph it is 1-critical; it is Noetherian, cyclic, and
Goldie-torsion (`w - 1` is regular in the domain `R'`). Nonzero right ideals
of the Ore domain `T` meet, so a simple submodule would lie in every
`I_1^k T`; the socle is zero.

Each `I_n` is `alpha`- and `alpha^{-1}`-stable: `alpha^{±1}(u_i^n)` is a
product of integer powers of `u_1^n, u_2^n`, which are `1` modulo `I_n`
(checker (6) for `n <= 4`). So `alpha` permutes the finitely many maximal
ideals over each `I_n`, and the `alpha`-orbit of a maximal ideal over some
`I_n` is finite. Below `O` ranges over these finite `alpha`-orbits, taken as
sets of maximal ideals; an orbit can lie over several `I_n` (the orbit
`{I_1}` lies over every `I_n`), and distinct orbits are disjoint. Let `I_O` be
the intersection of the members of `O`, an `alpha`-stable ideal. Then
`I_O T` is an `alpha'`-stable right ideal, hence a submodule, `T/I_O T = ⊕_k (C/I_O) z^k` is nonzero of finite
length (L4b Lemma 3.2), and it has a simple quotient `V_O`, generated by the
image of `1`, which `I_O` kills. As a right `C`-module the `k`-th summand is
supported on `theta^{-k}(O)`, so every element of `V_O` is a sum of primary
components at maximal ideals in `union_k theta^{-k}(O)`. If `m'` lies over
`I_n` and `theta^{-k}(m')` lies over `I_{n'}`, then in the residue field of
`theta^{-k}(m')` we have `u_i^{n'} = 1` and, from
`theta^{-k}(u_i^n - 1) = mu_i^{-kn} u_i^n - 1`, `u_i^n = mu_i^{kn}`; so
`mu_i^{knn'} = 1` and `k = 0` (the `mu_i` are not roots of unity). Let
`O != O'`. A nonzero element of `V_O` killed by `I_{O'}` would have a primary
component at a member of `O'` that equals `theta^{-k}(m')` for some `m'` in
`O`; then `k = 0` and that member lies in `O ∩ O'`, which is empty. So `V_O`
has no nonzero element killed by `I_{O'}`, and `V_O`, `V_{O'}` are not
isomorphic. For each prime `l != p`, a maximal ideal
containing `u_2 - 1` and an irreducible factor of `(u_1^l - 1)/(u_1 - 1)` lies
over `I_l`, and the image of `u_1` in its residue field has order `l`; these
maximal ideals are pairwise distinct and each orbit is finite, so there are
infinitely many orbits. Thus `X'` has infinitely many pairwise
non-isomorphic simple quotients and its head has infinite length.

(d) Let `phi: J' -> X' = T` be `R'`-linear, `J' != 0`. It is right
`T`-linear; fix `j_0 != 0` in `J'` and put `q = phi(j_0) j_0^{-1}` in
`Frac(T)`. For `j` in `J'` the Ore condition gives `j_0 a = j b`, `b != 0`, so
`phi(j) b = phi(j_0) a = q j b` and `phi(j) = qj`. Compatibility with `w`
gives `q alpha'^{-1}(j) = alpha'^{-1}(q) alpha'^{-1}(j)`, so `q` is
`alpha'`-fixed, and `q` is in `F_p` by Lemma 3.2. So
`Hom_{R'}(J', X') = F_p·incl` for every nonzero `J'`. This gives
`Hom(J', J) = F_p·incl` for `J' ⊆ J` and `End(J) = F_p`; `D_{X'} = F_p`,
since every element of `D_{X'}` is represented by such a map; and an
isomorphism between nonzero submodules is a scalar, so distinct nonzero
submodules are not isomorphic.

(e) L4c Theorem 1 applies to `R' = T[w^{±1};alpha']`: `R'` is simple by (a);
`K` is central in `T` and `alpha'` restricts to the same `sigma` on `K` as
`alpha`; the Noetherian property of `T ⊗_K L` and the orbit separation of
`sigma` concern only `T` and `sigma` and are proved in L4c Section 6. L4c
Sections 2-5 use only its hypotheses 1-3 and the skew relation
`wt = alpha(t)w`, never `alpha(z) = z`; the extension `alpha'_L` of `alpha'` to
`T_L = T ⊗_K L` (by the variable shift on `L`) is well defined because
`alpha'|_K = sigma` and `K` is central in `T`. Every submodule of `X' = T` is
finite over the Noetherian ring `T`. `[]`

*Reading.* At `R_P`, `w - 1` the simple quotients come in two families: those
over the polynomials `pi` in `F_p[z]` (the closed points of
`Spec End_R(N)`, W21-E Section 5) and the `C`-torsion ones. The twist
`alpha'(z) = lambda z` removes the first family and all endomorphisms with it.
At `X'` a simple quotient `T/J` has `ann_C(e) = J ∩ C`, nonzero because
`JA = A` (write `1 = jc^{-1}`), `alpha`-stable and of finite codimension (L4b
Lemma 2.1), so it lies over a finite `alpha`-stable set of closed points of
`Spec C`. These quotients are infinitely many (infinite head) and are
parametrized by no endomorphism ring. CF-16 gives a critical module with
endomorphism ring `F_p` of undetermined dimension between 1 and 4; Theorem 3
gives dimension exactly 1, a cyclic module, and a module on which (C) is
known.

## 4. The quotient pencil

Let `N` be 1-critical Goldie-torsion and `s != 0`. Take the data of the proof
of Theorem E (W19-M Section 2): `n_1` with `v = n_1 s != 0`; if `vR = N`, then
`G_0(N,s)` holds, so assume `vR != N`; a regular `b` with `vb = 0`, `n_2` with
`N = vR + n_2 sbR` (by (A2)), `y = n_2 s`, `Y = ybR`, `V = N/Y` (finite
length). Put

    Gamma_S = ann_N(sb) = {m in N : m s b = 0},    Gamma_Q = N[ann(n_1)],
    Gamma_Lambda = Lambda(n_1)  for a subring Lambda of End_R(N).

`Gamma_S` parametrizes the shift group `Gamma_S s = Ns ∩ ann_N(b)` of CF-22 and
of W19-M Section 5. The *quotient pencil* is the selection of
Proposition 4(c) inside `Gamma_Q`, whose elements are the values at `n_1` of
elements of `D_N` (Lemma 2(b)); Theorem E selects inside `Gamma_Lambda`.

**Proposition 4.** (a) `Gamma_Lambda ⊆ Gamma_Q ⊆ Gamma_S`, and `Gamma_Q` is
the set of values `phi(n_1)` of the elements `phi` of `D_N` represented on
`n_1R`.

(b) For every `m` in `Gamma_S`, `Y ⊆ (ms + y)R`.

(c) Let `Gamma ⊆ Gamma_S` be an additive subgroup such that for every simple
quotient `S` of `V` and every nonzero `h` in `Hom_R(V,S)` the
`D_S`-span of `h(Gamma s)` is infinite-dimensional. Then some `m` in `Gamma`
has `(ms + y)R = N`, so `G_0(N,s)` holds. The hypothesis for `Gamma` implies
it for every larger subgroup of `Gamma_S`. This is W19-M Lemmas 1.1-1.2, as
stated in W19-M Section 5, first item; it is not new.

(d) If `D_N` is finite, then `Gamma_Q` is finite, every span in (c) for
`Gamma = Gamma_Q` is finite-dimensional, and the span criterion of (c) fails
for `Gamma_Q` whenever `V != 0`.

(e) If every element of a commutative subring `Lambda ⊆ D_N` is represented
by a map `N' -> N'` on one nonzero submodule `N'`, then `Lambda ⊆ End_R(N')`,
and Theorem E for `N'` with (P1), (P2) gives `G(N)` whenever its hypotheses
hold for `N'`. This is the mechanism of W19-M Corollary 2.1 with packet
item 2.

*Proof.* (a) `sb` lies in `ann(n_1)`, so twins of `n_1` are killed by `sb`;
for `ell` in `Lambda`, `ell(n_1)` is a twin of `n_1`; Lemma 2(b) identifies
`Gamma_Q`. (b) `(ms + y)b = msb + yb = yb`. (c) W19-M Lemma 1.2 with the
finite-length quotient `N/Y`, the group `Gamma s` and the offset `y` gives
`m` with `(ms + y)R + Y = N`; (b) removes `Y`. Spans grow with `Gamma`.
(d) By Lemma 2(b), `|Gamma_Q| = |Hom_R(n_1R, N)| <= |D_N|`. (e) Theorem E for
`N'` gives `G(N')`, (P1) gives `G(N/N')`, and (P2) gives `G(N)`. `[]`

*Remark 4.1.* In the proof of Theorem E the selected element
`v' = ell(n_1)s + y` depends on `ell` only through `ell(n_1)`. The wide
hypothesis yields the span condition of (c) only on the wide simple quotients
of `V`, for the group `a(n_1)` with offset `ell_0(n_1)s + y`, where `a` is the
ideal of `Lambda` and `ell_0` the residue-class choice of that proof; on the
scalar quotients the selection is by residue classes. The scalar part uses
products in `Lambda` and characters on `Hom_R(M,S)`, hence
`Lambda ⊆ End_R(M)` for one module `M`. In CF-22 the shift `Za` with `ZadL`
in `dR` is, in `N = R/dR` with `s = ad` and `b = L`, the element `ms` with
`m = Z + dR` in `Gamma_S`. So both pencils select inside the CF-22 shift
group, with the additive-rank selection of CF-2 on wide quotients and
residue classes on scalar ones. Without a submodule as in (e) the products
leave every fixed domain: in
`A_2(Q)/x_1A_2(Q)` (Section 5.2) the element `q = x_2^{-1}` of `D_N` has `q^k`
defined exactly on `S_1 ⊗ x_2^k B`, with zero intersection.

## 5. Test cases

**5.1. `R_P`, `N = R_P/(w-1)R_P = T`.** `D_N = F_p(z)`. By the argument of
Theorem 3(d), every `q` in `D_N` is a left multiplication by an element of
`Frac(T)^alpha`; the coefficients of an `alpha`-fixed series in
`F((z;theta))` lie in `F^alpha = F_p`, so `q` lies in `F_p((z))`. Its domain
`J_q = {t : qt in T}` is `alpha`-stable with `J_q A = pi A`, `pi` in
`F_p[z]` (L4b (B.1)); from `q J_q ⊆ T` we get `q pi A = q J_q A ⊆ A`, so
`q pi` lies in `A ∩ F_p((z)) = F_p[z^{±1}]`. Conversely every element of
`F_p(z)` acts on some `pi T`. Colength is unbounded; (C) holds (PR-27, PR-49;
Theorem E with `Lambda = F_p[z^{±1}]`).

**5.2. `A_2(Q)`, `N = A_2/x_1A_2`.** Write `A_2 = A^{(1)} ⊗ B` with
`B = A_1(x_2, y_2)` and `S_1 = A^{(1)}/x_1A^{(1)}`, simple with
`End(S_1) = Q` and `S_1[x_1] = Q s_0` (`s_0` the class of 1). By density the
submodules of `N = S_1 ⊗ B` are `S_1 ⊗ J`, `J` a right ideal of `B`, and a map
`S_1 ⊗ J -> N` sends `s_0 ⊗ j` into `N[x_1A_2] = s_0 ⊗ B`, so
`Hom(S_1 ⊗ J, N) = Hom_B(J, B) = {q in Frac B : qJ ⊆ B}`. Hence
`D_N = Frac(A_1(Q))`, the Weyl skew field, and `End(N) = A_1(Q)`. Colength is
unbounded; (C) holds by Theorem A (infinite centre).

**5.3. CF-42 instance, `P = [[2,1],[1,1]]`, `d = w^2 + w(u_1 - 3 - z) + 1 + z`
in `R_P`.** For nonzero submodules `N' ⊆ N` of `R_P/dR_P`,
`Hom(N', N) = F_p·incl`: a map `phi` localizes to an endomorphism of `E_d`
(by the proof of W19-E Lemma 1.1, `N' ⊗ R_D = E_d`), which is a scalar `c`
(W19-E Theorem 1); then `phi - c·incl` has `T`-torsion image, and `N` is
`T`-torsion-free (same proof). So every 1-critical submodule `N` has
`D_N = F_p`; whether `R_P/dR_P` has one is not decided here. `G` holds on every
submodule `N`: `N_{C2}` lies in `M_2`, which has length two (W21-C
Corollary 7.2), and W6-H Theorem A, C2 version, applies (PR-7 review level).

**5.4. Theorem 3, `X'`.** `D_{X'} = F_p`, colength unbounded, zero socle,
infinite head, `G` on every submodule (L4c).

| Module | `D_N` | `End_R(N)` | sup `L` | (C) |
| --- | --- | --- | --- | --- |
| `R_P/(w-1)R_P` | `F_p(z)` | `F_p[z^{±1}]` | infinite | holds |
| `A_2(Q)/x_1A_2(Q)` | `Frac A_1(Q)` | `A_1(Q)` | infinite | holds |
| CF-42, nonzero `N ⊆ R_P/dR_P` | `F_p` (if 1-critical) | `F_p` | infinite (if 1-critical) | holds (PR-7 level) |
| `X'` (Theorem 3) | `F_p` | `F_p` | infinite | holds |

## 6. What remains

The rigid side must be read as `D_N` finite, not as bounded colength. On it
the span criterion of Proposition 4(c) fails for the twin group `Gamma_Q`
whenever `V != 0` (Proposition 4(d)), Theorem E with `Lambda ⊆ End_R(N)`
gives nothing beyond (A2) at finite head (W19-M Section 4.2, CF-49), and the
additive selection that remains available is Proposition 4(c) with the full
group `Gamma_S = ann_N(sb)` of CF-22, whose span condition is not known. At
the sharpest case, twin-rigidity, the first unproved implication of this
route is

    N cyclic 1-critical Goldie-torsion with N[ann(x)] = Z(R) x for all x != 0
        =>  (C) at (N, t) for every t != 0.

`X'` satisfies it through finiteness over `T` and orbit separation (L4c), a
hypothesis twin-rigidity does not supply.

**Non-claims.** No universal (C) and no counterexample. (C) at `X'` is
imported from L4c. The existence of a 1-critical submodule at the CF-42
instance is not decided. Proposition 4(d) does not show that no element of
`Gamma_Q` gives a generator; a particular element may. The need for a common
stable submodule in Proposition 4(e) and Remark 4.1 describes how the proof
of Theorem E works, not a theorem. The claim about finite `Lambda` rests on
W19-M Section 4.2, which is self-audited. Nothing concerns Cell T or E2.

## 7. Checks

`python3 -I research/lane_W23_C_check.py`, 112 checks, exact over
`Z[mu^{±1}, u^{±1}, lambda^{-1}, alpha^{-1}(lambda)^{-1}]` (sympy works over
`Q`; no integer is inverted), hence modulo every prime: (1)
`alpha theta = theta alpha` on generators; (2) multiplicativity on random
elements of the coefficient formula `sum alpha(c_i) lambda^i z^i` for `alpha'`
(it equals `sum alpha(c_i)(lambda z)^i` because `theta(lambda) = lambda`),
and its inversion by the stated `alpha'^{-1}`; (3) the module axiom of
Theorem 3(b); (4) the normalization identity of Theorem 3(c); (5) `P^b != I`
for `0 < |b| <= 60` and the exponents `P^j e_1` (`|j| <= 30`) are pairwise
distinct and never opposite; (6) `alpha^{±1}` preserve `I_n` for
`n = 1..4`; (7) negative control, required to fail: with `lambda = 1 + u_1`,
not fixed by `theta`, the formula of (2) is not multiplicative (all six
random products fail).

## 8. Cycle record

```text
TASK / MODE / RESULT: W23-C / DISCOVER / route-changing obstruction for the
  function-field dichotomy in Cell F, with a rigid 1-critical testbed.
CLAIM AND SCOPE: (1) bounded colength never occurs (Prop. 1, any 1-critical N
  over a simple ring, also along N't); (2) D_N finite iff the twin groups
  N[ann(x)] have bounded finite size; D_N = Z(R) iff N is twin-rigid
  (N[ann(x)] = Z(R) x) (Lemma 2); Theorem 3: R' = T[w^±;alpha'],
  alpha'(z) = (1+mu1)z, simple Noetherian domain with centre F_p,
  X' = R'/(w-1)R' cyclic 1-critical, zero socle, infinite head,
  Hom(J',J) = F_p, G on every submodule (L4c); (3) the quotient pencil is the
  selection of Prop. 4(c) inside N[ann(n_1)] ⊆ ann_N(sb) (CF-22), and its
  span criterion fails whenever V != 0 if D_N is finite (Prop. 4). D_N
  computed: F_p(z) at R_P, w-1; Frac A_1(Q) at A_2, x_1; Hom(N',N) = F_p at
  the CF-42 instance.
EVIDENCE: written proofs Sections 1-5; imported L4b (FA-16), L4c Thm 1 and
  Lemma 6.1 (PR-49), W19-E Lemma 1.1 (proof) and Thm 1 (CF-51), W19-M
  Lemmas 1.1-1.2, Thm E, Cor. 2.1, Section 4.2 (CF-49), W21-C Cor. 7.2 with
  W6-H Thm A (PR-59, PR-7 review level); research/lane_W23_C_check.py, 112
  exact checks with a negative control; two independent audits at 38c0320
  (Theorem 3 PASS, the rest REPAIR, applied).
FIRST GAP: N cyclic 1-critical with N[ann(x)] = Z(R) x for all x != 0 => (C).
SURVIVING CONDITIONAL SUFFIX: Prop. 4(c): an additive subgroup of ann_N(sb)
  with infinite spans on the simple quotients of V gives G_0(N,s).
NON-CLAIMS: no universal (C), no counterexample; no 1-critical submodule
  claimed at the CF-42 instance; Prop. 4(d) does not exclude a generator in
  Gamma_Q; the common stable submodule of Prop. 4(e) describes Theorem E's
  proof, not a theorem; the finite-Lambda claim rests on the self-audited
  W19-M Section 4.2; nothing on Cell T.
LEDGER: related CF-2, CF-16, CF-22, CF-45, CF-49, CF-51, EQ-5, EQ-10, PR-49,
  PR-57, SJ-19, SJ-20; proposed CF-55, FA-20 and notes below.
NEXT DISTINCT ACTION: run the Lang window descent (CF-32) and the
  first-moment window count (SJ-18) at X', a 1-critical module with all
  quotient endomorphisms scalar where (C) is known: they calibrate the two
  open finite-endomorphism lanes of PLAN Section 5.
```

## 9. Proposed ledger rows

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| CF-55 (proposed) | Function-field dichotomy for Cell F: bounded colength (rigid) versus a commutative subring of the function field `D_N` (quotient pencil: the selection of W19-M Lemma 1.2 inside the twin group) | PROVED-OBSTRUCTION | Bounded colength never occurs, also along `N't` (Prop. 1); `D_N = F_p` occurs at a cyclic 1-critical module with zero socle and infinite head where C holds (FA-20); the quotient pencil selects in the twin group `N[ann(n_1)] ⊆ ann_N(sb)`, a subfamily of CF-22, and its span criterion fails whenever `V != 0` if `D_N` is finite (Prop. 4); reopen with a rigid-side hypothesis that holds at FA-20 and implies C, or an argument from twin-rigidity `N[ann(x)] = Z(R) x`; audited at 38c0320 (REPAIR applied) | W23-C |
| FA-20 (proposed) | Rigid 1-critical testbed: `R' = T[w^±;alpha']` with `alpha' = alpha` on `C`, `alpha'(z) = (1+mu_1)z`; `X' = R'/(w-1)R'` | PROVED-POSITIVE | Simple Noetherian domain, centre `F_p`; `X'` cyclic, 1-critical, zero socle, infinite head; `Hom(J',J) = F_p` for all nonzero submodules, so `D = F_p`, and CF-45, CF-49 give nothing beyond (A2) at finite head; `G` on every submodule by L4c Theorem 1; simple quotients only over finite `alpha`-stable sets of closed points of `Spec C`; calibration for CF-32 and SJ-18 at finite endomorphism rings; audited at 38c0320 (Theorem 3 PASS) | W23-C |

Notes for existing rows: CF-51, `Hom(N', N) = F_p·incl` for all nonzero
submodules `N' ⊆ N` of `R_P/dR_P` (Section 5.3); CF-16, FA-20 gives exact
critical dimension 1, a cyclic module and C known; CF-49, at `A_2(Q)`, `x_1`
the function field is `Frac A_1(Q)` and `End(N) = A_1(Q)` (Section 5.2).
