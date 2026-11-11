# W22-B: the chart module at the anchor d_* = w - 1 + (1 - u_1) z is simple

Task W22-B, mode FALSIFY, 11 November 2026, packet P-C1. Two independent proof-audits
at 8709d8d: Sections 1-3 PASS (task W22-B-RA), Sections 4-7 PASS (task W22-B-RB); wording and
statement-scope remarks applied, no proof step changed. Corollary 2 inherits the PR-7 review level of the
imported transfer. Not formalized, no novelty or priority claim. Checker: `python3 -I research/lane_W22_B_check.py` (exact
identities of the ring `R_P`, the eigen data used in Section 5, and one control identity; ALL PASS).

**Question.** In the test ring `R_P` let `d_* = w - 1 + (1 - u_1) z`, the first anchor of the class `𝒰`
(W16, Proposition N). Its chart-C2 module is not simple (W16, Proposition N). Is its chart-C1 module
`M_1 = A/d_*A` of finite length, so that the finite-length transfer gives S at `d_*`?

**Results.**

1. *Theorem 1.* For every prime `p` and every hyperbolic `P`, the right `A`-module `M_1 = A/d_*A` is
   simple.
2. *Corollary 2.* For every prime `p` and every hyperbolic `P`, `G(R/d_*R)` holds, and S holds at `d_*`:
   for all `a != 0` and all `B` there are `H, U, V` with `1 = d_*U + (B + Ha) d_*V`. This rests on the
   imported finite-length transfer (W6-H Theorem A, chart C1) and W3 Proposition 6, at their recorded
   review levels.
3. *Reusable.* Lemma 2.1: for every anchor `w + t` with `t != 0`, every nonzero submodule of the chart-C1
   module has a finite-dimensional quotient. Lemma 3.2: every finite-dimensional `A`-module has a
   `C_1`-lattice stable under `z^{±1}` and `w^{±1}`. Proposition 4.1: canonical orders attached to the
   eigenforms of `P`.
4. *Control.* Proposition 7.1: for `P = [[2,1],[1,1]]` and every `p`, the anchor
   `w + t'` with `t' = -(u_1^{-1} + u_2^{-1}) + (mu_1^{-1}u_1^{-1} + mu_2^{-1}u_2^{-1}) z`, also in `𝒰`,
   has a chart-C1 module that is not simple. So Theorem 1 does not extend to all of `𝒰` as stated.

The proof of Theorem 1 runs as follows. A nonzero proper submodule of `M_1` would leave a nonzero quotient
`V` that is finite-dimensional over `L_1 = K(u_1,u_2)` (Lemma 2.1). Inside `V` the image `v` of the
generator lies in a lattice with polynomial coordinates (Section 3). Two monomial valuations of `L_1` whose
weights are the two signs of an eigenform of `P` then give two canonical orders on `V`, and the defining
relation of `d_*` fixes or bounds both values at `v` (Section 5). The bounds force a nonzero order level
whose leading term is fixed by `z`. Pushing it with `w^2` and rescaling by monomials yields infinitely
many independent `z`-eigenvectors in one finite-dimensional graded piece, a contradiction.

## 1. Notation, conventions, imported results

Right modules; products in the order written; `G(X)` means: for every `x in X` and every `s != 0` in `R`
there is `h in X` with `X = (x + hs)R`.

* `p` is a prime, `K = F_p(mu_1, mu_2)`, `mu^m = mu_1^{m_1} mu_2^{m_2}`, `u^x = u_1^{x_1} u_2^{x_2}`,
  `e_1 = (1,0)`, `e_2 = (0,1)`. `C_1 = K[u_1^{±1}, u_2^{±1}]`, `L_1 = Frac C_1 = K(u_1, u_2)`.
* `P in GL_2(Z)` is hyperbolic: no eigenvalue is a root of unity (L4, Section 2).
  *Fact F.* The eigenvalues of `P` are real, irrational and of absolute value different from 1. Indeed,
  non-real eigenvalues `λ, λbar` satisfy `|λ|^2 = |det P| = 1`; an algebraic integer whose conjugates all
  have absolute value 1 is a root of unity (Kronecker). A real eigenvalue of absolute value 1 is `±1`, and
  a rational eigenvalue is an integer dividing `det P = ±1`. Hence `P^{-1}` has exactly one eigenvalue
  `ρ` with `0 < |ρ| < 1`; put `ε = sign ρ`.
* `θ` and `α` are the automorphisms of `C_1` (and of `L_1`) with `θ(u^x) = mu^x u^x`, `θ|_K = id`,
  `α(u^x) = u^{Px}`, `α(mu^m) = mu^{Pm}`. They commute.
* `R = R_P` (L4, Section 2): `z u^y z^{-1} = mu^y u^y`, `w u^x w^{-1} = u^{Px}`, `w mu^m w^{-1} = mu^{Pm}`,
  `wz = zw`. For `c in C_1`: `c z = z θ^{-1}(c)` and `c w = w α^{-1}(c)` (checker B1, B2).
* `A = R_{C1}` is the localization of `R` at `C_1 \ {0}` (W3, W6-H), `A_T = L_1[z^{±1}; θ]`, and
  `A = ⊕_n w^n A_T` with `w a = α(a) w`. `A_T` is a left and right principal ideal domain.
  For `s in A_T \ {0}`, `ℓ_z(s)` is the top minus the bottom `z`-degree; it is additive on products
  (W16, proof of Theorem O) and `ℓ_z∘α = ℓ_z`. `dim_{L_1} A_T/sA_T = ℓ_z(s)` (division with remainder).
* `d_* = w + t_*`, `t_* = -1 + (1 - u_1) z = -1 + z(1 - mu_1^{-1} u_1)` (checker B3).
  For `d = w + t` with `t in A_T \ {0}`, `M_1(d) := A/dA`, with generator `ē`; when `t` lies in `T`, so
  that `d` lies in `R`, `M_1(d) = (R/dR) ⊗_R A`.
* *Finite-dimensional `A`-modules.* An `A`-module `V` with `dim_{L_1} V = n < ∞` carries the additive
  bijections `Z(x) = x·z` and `W(x) = x·w`. They satisfy `Z(xc) = Z(x) θ^{-1}(c)`,
  `W(xc) = W(x) α^{-1}(c)` for `c in L_1`, and `ZW = WZ`. For `x in V`,

      x·d_* = W(x) - x + Z(x)(1 - mu_1^{-1} u_1).                                   (1.1)

  Indeed `x(1 - u_1)z = x z (1 - θ^{-1}(u_1)) = Z(x)(1 - mu_1^{-1} u_1)`.

**Imported results.**

* (I1) W16 Lemma 1(c) (audit PASS), applied to the domain `A_T` with the automorphism `α`: for
  `d = w + t`, `t in A_T \ {0}`, put `P_0 = 1`, `P_L = α^L(t) ··· α(t)`. Then
  `M_1(d) ≅ 𝔇 = ⋃_{L >= 0} P_L^{-1} A_T ⊂ Frac(A_T)`, `ē ↦ 1`, with `x·w = Φ(x) = -t α^{-1}(x)` and
  `A_T` acting by right multiplication. The lemma is stated for any ring with an automorphism and any
  domain; `A_T` is an Ore domain.
* (I2) W6-H Theorem A, chart C1 (audit PASS at PR-7 review level): if `D` is a finitely generated
  Goldie-torsion right `R`-module and `D ⊗_R A` has finite length over `A`, then `G(D)`.
* (I3) W3 Proposition 6 (audit PASS): for regular `d`, `G(R/dR)` holds if and only if S holds at `d` for
  all `a != 0` and all `B`.

W3 and W6-H work with `R_P` for an arbitrary prime and an arbitrary hyperbolic `P` (W3, Section 1).

## 2. Nonzero submodules of the chart module are cofinite

**Lemma 2.1.** Let `d = w + t` with `t in A_T \ {0}`, and let `Y` be a nonzero `A`-submodule of
`M_1(d)`. Then `M_1(d)/Y` is finite-dimensional over `L_1`, and it is spanned by the image of `A_T`.

*Proof.* The strategy is to compare the codimensions of `Y` in the nested free `A_T`-modules
`P_L^{-1}A_T` and to show with `w` that they do not grow. Identify `M_1(d) = 𝔇` by (I1).

(a) `Φ(P_L^{-1}A_T) = P_{L-1}^{-1}A_T` for `L >= 1`. Indeed `α^{-1}(P_L) = P_{L-1} t` (checker C1 for
`t = t_*`, and in general by the definition of `P_L`), so for `s in A_T`,
`Φ(P_L^{-1}s) = -t (P_{L-1}t)^{-1} α^{-1}(s) = -P_{L-1}^{-1} α^{-1}(s)`, and `α^{-1}(A_T) = A_T`.

(b) `P_{L-1}^{-1}A_T ⊆ P_L^{-1}A_T`, because `P_{L-1}^{-1} = P_L^{-1} α^L(t)`. So `𝔇` is an ascending
union.

(c) `Y_L := Y ∩ P_L^{-1}A_T` is nonzero for every `L >= 0`: for `0 != y in Y`, write `P_L y = g c^{-1}`
with `g, c in A_T \ {0}` (right fractions in the right Ore domain `A_T`); then `0 != y c in Y_L`.
Under `x ↦ P_L x`, `P_L^{-1}A_T ≅ A_T` as right `A_T`-modules, and `Y_L` corresponds to a nonzero right
ideal `g_L A_T`. Hence `e_L := dim_{L_1} P_L^{-1}A_T / Y_L = ℓ_z(g_L)` is finite.

(d) `e_L = e_{L-1}` for `L >= 1`. `Y` is an `A`-submodule and `w` is a unit of `A`, so `Φ(Y) = Y`. With
(a) and injectivity of `Φ`, `Φ(Y_L) = Y_{L-1}`. Hence `Φ` induces an additive bijection
`P_L^{-1}A_T / Y_L → P_{L-1}^{-1}A_T / Y_{L-1}` with `Φ(xc) = Φ(x) α^{-1}(c)` for `c in L_1`. A bijection
that is semilinear for the field automorphism `α^{-1}` of `L_1` preserves dimension.

(e) The inclusion of (b) induces an injective `L_1`-linear map
`P_{L-1}^{-1}A_T / Y_{L-1} → P_L^{-1}A_T / Y_L` (its kernel is `Y_L ∩ P_{L-1}^{-1}A_T = Y_{L-1}`). Both
spaces have dimension `e_0` by (d), so the map is onto: `P_L^{-1}A_T ⊆ P_{L-1}^{-1}A_T + Y`. By induction
`P_L^{-1}A_T ⊆ A_T + Y` for all `L`, so `𝔇 = A_T + Y` and `𝔇/Y ≅ A_T / (Y ∩ A_T)` has dimension `e_0`. ∎

**Corollary 2.2.** Let `d = w + t`, `t in A_T \ {0}`. If no finite-dimensional `A`-module `V` contains a
vector `v != 0` with `v·d = 0`, then `M_1(d)` is simple. Conversely, if such `V, v` exist, then
`M_1(d)` is not simple.

*Proof.* `M_1(d) ≅ 𝔇 ⊇ A_T` is nonzero by (I1). Let `0 != Y ⊊ M_1(d)`. By Lemma 2.1,
`V = M_1(d)/Y` is a nonzero finite-dimensional `A`-module, and the image `v` of `ē` is nonzero (it
generates `V`) with `v·d = 0`. For the converse, `ē ↦ v` defines
a homomorphism `M_1(d) → V` with nonzero finite-dimensional image `vA`. Its kernel is a proper submodule,
and it is nonzero because `M_1(d) ≅ 𝔇` contains `A_T = ⊕_l z^l L_1`, which is infinite-dimensional
over `L_1`. ∎

## 3. Stable lattices

`C_1` is a unique factorization domain. Let `𝒫` be its set of height-one primes `q = fC_1`, `f`
irreducible; `C_{1,q}` is a discrete valuation ring with uniformizer `f`, and `⋂_q C_{1,q} = C_1`. The
automorphisms `θ, α` permute `𝒫`, and `θ^{-1}(C_{1,q}) = C_{1,θ^{-1}q}`, `α^{-1}(C_{1,q}) = C_{1,α^{-1}q}`.
The units of `C_1` are `κu^y` with `κ in K^×`. For a finite-dimensional `L_1`-space `V`, a
`C_{1,q}`-lattice is a finitely generated `C_{1,q}`-submodule spanning `V` (free of rank `dim V`), and a
`C_1`-lattice is a finitely generated `C_1`-submodule spanning `V`.

**Lemma 3.1 (free action).** If `θ^a α^b(q) = q` for some `q in 𝒫` and `(a,b) in Z^2`, then `a = b = 0`.

*Proof.* Let `q = fC_1`. Then `θ^aα^b(f) = κu^y f` for a unit `κu^y`. Since `f` is not a unit, its
support has at least two points. `θ` rescales coefficients by nonzero `mu`-powers and `α^b` maps `u^x` to
`u^{P^b x}` and applies `σ^b` to coefficients, so the Newton polygon `Q = conv(supp f)` satisfies
`P^b Q = Q + y`, and `dim Q >= 1`. If `b != 0`, the linear map `P^b` maps the edges of `Q` onto the edges
of `Q + y`, so it permutes the finite set of edge vectors of `Q` taken up to sign. Some power `P^{bk}`,
`k >= 1`, then maps an edge vector to plus or minus itself, and `P` has an eigenvalue that is a root of
unity, contrary to hyperbolicity. So `b = 0`, `supp f = supp f + y`, hence `y = 0`, and
`θ^a(f) = κf` says `mu^{ax} = κ` for all `x in supp f`. For distinct `x, x'` in the support,
`mu^{a(x - x')} = 1`, so `a = 0`, because `mu_1, mu_2` are algebraically independent over `F_p`. ∎

**Lemma 3.2 (stable lattice).** Let `V` be an `A`-module with `dim_{L_1} V = n < ∞`, fix an `L_1`-basis
`e_1, ..., e_n` and put `std_q = ⊕ e_i C_{1,q}`, `std = ⊕ e_i C_1`. There are `C_{1,q}`-lattices `Λ_q`
(`q in 𝒫`) with

* (i) `Λ_q = std_q` for all but finitely many `q`, and
* (ii) `Z(Λ_q) = Λ_{θ^{-1}q}` and `W(Λ_q) = Λ_{α^{-1}q}` for every `q`.

For every family with (i) and (ii), `Λ = ⋂_q Λ_q` is a `C_1`-lattice with `Z(Λ) = Λ = W(Λ)`.

*Proof.* The strategy is to transport one lattice along each orbit of `<θ, α>` on `𝒫`, using that only
finitely many steps of the transport fail to preserve `std` and that the plane grid stays connected
outside a finite box. Let `M_Z, M_W in GL_n(L_1)` be the matrices of `Z, W` in the basis `e`. Since
`Z(Σ e_j c_j) = Σ_i e_i Σ_j (M_Z)_{ij} θ^{-1}(c_j)`, we have `Z(std_q) = std_{θ^{-1}q}` whenever
`M_Z in GL_n(C_{1,θ^{-1}q})`, which holds for all but the finitely many `q` such that an entry of `M_Z` or
`M_Z^{-1}` has a pole at `θ^{-1}q` (finitely many, because `θ^{-1}` is a bijection). The same holds for `W`
and `α^{-1}q`.

`Z^2` acts on `𝒫` by `(a,b)·q = θ^{-a}α^{-b}(q)`, freely by Lemma 3.1. Fix an orbit `O`; for `q_0 in O`,
`g ↦ g·q_0` is a bijection `Z^2 → O`. Consider the grid graph on `Z^2` with edges `{g, g + (1,0)}` and
`{g, g + (0,1)}`. Call `{g, g + (1,0)}` bad if `Z(std_{g·q_0}) != std_{(g+(1,0))·q_0}`, and
`{g, g + (0,1)}` bad if `W(std_{g·q_0}) != std_{(g+(0,1))·q_0}`. By the previous paragraph there are
finitely many bad edges in all orbits together. If `O` has none, put `Λ_q = std_q` on `O`. Otherwise let
`B` be a finite box containing every endpoint of a bad edge of `O`. The vertices outside `B` span a
connected subgraph all of whose edges are good. Re-choose `q_0` as a point `g_0·q_0` with `g_0` outside
`B`, and put `Λ_{(a,b)·q_0} = Z^a W^b(std_{q_0})`; this is well defined since `ZW = WZ`, and it is a
`C_{1,(a,b)·q_0}`-lattice because `Z^aW^b` is a bijection semilinear for `θ^{-a}α^{-b}`. Property (ii)
holds on `O` by construction. Along a good edge, `Λ = std` at one end if and only if at the other, so
`Λ_q = std_q` on the component of good edges containing all vertices outside `B`. Hence (i).

Given (i) and (ii), let `q_1, ..., q_r` be the primes with `Λ_q != std_q`, `q_j = f_jC_1`. Choose `N` with
`f_j^N std_{q_j} ⊆ Λ_{q_j} ⊆ f_j^{-N} std_{q_j}` and put `c = Π_j f_j^N`. Since `c` is a unit at every
other prime, `c·std_q ⊆ Λ_q ⊆ c^{-1}·std_q` for all `q`, so `c·std ⊆ Λ ⊆ c^{-1}·std` by
`⋂_q C_{1,q} = C_1`. Hence `Λ` is a `C_1`-submodule of a finitely generated module over the Noetherian
ring `C_1` and spans `V`. Finally `Z(Λ) = ⋂_q Z(Λ_q) = ⋂_q Λ_{θ^{-1}q} = Λ`, because `Z` is bijective and
`θ^{-1}` permutes `𝒫`; likewise `W(Λ) = Λ`. ∎

**Lemma 3.3 (pole lemma).** Let `(Λ_q)` satisfy (i) and (ii) of Lemma 3.2 and `Λ = ⋂_q Λ_q`. If
`v in V` satisfies `W(v) in Σ_{l = l_0}^{l_1} Z^l(v) C_1`, then `v in Λ`, and hence `W^k(v) in Λ` for every
`k in Z`. By (1.1) this applies to every `v` with `v·d_* = 0`.

*Proof.* For `q = fC_1` and `x in V` let `e_q(x)` be the least `k >= 0` with `x f^k in Λ_q`; it exists
because `Λ_q` spans `V`, and it does not depend on the choice of `f`. Then
`e_q(x + y) <= max(e_q(x), e_q(y))` and `e_q(xc) <= e_q(x)` for `c in C_1`. Since
`Z(x f^k) = Z(x) θ^{-1}(f)^k`, `θ^{-1}(f)` generates `θ^{-1}q` and `Z(Λ_q) = Λ_{θ^{-1}q}`, we get
`e_{θ^{-1}q}(Z x) = e_q(x)`, hence `e_{θ^{-l}q}(Z^l x) = e_q(x)`; likewise `e_{α^{-1}q}(Wx) = e_q(x)`.
Let `E = {q : e_q(v) > 0}`. It is finite, since `v in std_q = Λ_q` for all but finitely many `q`. The
hypothesis gives `e_q(Wv) <= max_l e_q(Z^l v)`, i.e. `α^{-1}(E) ⊆ ⋃_l θ^{-l}(E)`. Suppose `E` meets an
orbit `O` and identify `O` with `Z^2` as in Lemma 3.2. Then `F = E ∩ O` is finite and nonempty and
`F + (0,1) ⊆ ⋃_l (F + (l,0))`. For `g in F` with the largest second coordinate, `g + (0,1)` has a second
coordinate exceeding every element of the right-hand side, a contradiction. So `E = ∅` and `v in Λ`. The
last claim holds because `W^{±1}(Λ) = Λ`. ∎

## 4. Canonical orders

**Eigenform and valuations.** Let `ρ` and `ε = sign ρ` be as in Fact F, and let `ξ: R^2 → R` be a nonzero
linear form with `ξ(P^{-1}x) = ρ ξ(x)` for all `x`; `-ξ` has the same property. `ξ` is injective on `Z^2`:
if `ξ(x_0) = 0` for some `0 != x_0 in Z^2`, then `ker ξ` is a `P^{-1}`-invariant line through `x_0`, so
`P^{-1}x_0` is a rational multiple of `x_0` and `P` has a rational eigenvalue, contrary to Fact F
(checker D0-D2). For `c = Σ c_x u^x in C_1 \ {0}` put `v_ξ(c) = min{ξ(x) : c_x != 0}`. By injectivity the
minimum is attained at a single monomial, the lowest monomials of a product multiply, and `v_ξ` extends to
a valuation of `L_1` with value group `Γ_ξ = ξ(Z^2)`. Its residue field is `K`: if `c = a/b` with
`a, b in C_1` and `v_ξ(c) = 0`, the lowest monomials are `κu^x` of `a` and `κ'u^x` of `b`, and
`v_ξ(c - κ/κ') > 0` because `κ'a - κb` has no monomial `u^x`. Write `O_ξ = {v_ξ >= 0}`. Then

* (V1) `v_ξ∘θ^{±1} = v_ξ`, since `θ` preserves supports;
* (V2) `v_ξ(α^{-1}(c)) = |ρ| v_{εξ}(c)`, since `α^{-1}(Σ c_x u^x) = Σ σ^{-1}(c_x) u^{P^{-1}x}` and
  `min ρξ = |ρ| min εξ`; consequently `v_{εξ}(α(c)) = |ρ|^{-1} v_ξ(c)` and `v_ξ(α^{±2}(c)) = ρ^{∓2} v_ξ(c)`;
* (V3) `v_ξ(c) + v_{-ξ}(c) = min_{supp c} ξ - max_{supp c} ξ <= 0` for `c in C_1 \ {0}`;
* (V4) `ρ^2 Γ_ξ = ξ(P^{-2} Z^2) = Γ_ξ`.

**Coordinate orders.** Let `V` be an `A`-module with `dim_{L_1} V = n < ∞`, with basis `e_1, ..., e_n`
and `std = ⊕ e_i C_1`. For `x = Σ e_i c_i` put `N_ξ(x) = min_i v_ξ(c_i)` (`N_ξ(0) = +∞`). Then
`N_ξ(x + y) >= min(N_ξ(x), N_ξ(y))` and `N_ξ(xc) = N_ξ(x) + v_ξ(c)`. There is a constant `C` such that
for both signs of `ξ` and all `x != 0`

    |N_ξ(Zx) - N_ξ(x)| <= C,      |N_ξ(Wx) - |ρ| N_{εξ}(x)| <= C.                       (4.1)

Indeed `Z(Σ e_j c_j) = Σ Z(e_j) θ^{-1}(c_j)` gives `N_ξ(Zx) >= min_j N_ξ(Ze_j) + N_ξ(x)` by (V1), and the
same for `Z^{-1}` gives the other bound. `W(Σ e_j c_j) = Σ W(e_j) α^{-1}(c_j)` gives
`N_ξ(Wx) >= min_j N_ξ(We_j) + |ρ| N_{εξ}(x)` by (V2), and `W^{-1}(Σ e_j c_j) = Σ W^{-1}(e_j) α(c_j)`
gives `N_{εξ}(x) >= min_j N_{εξ}(W^{-1}e_j) + |ρ|^{-1} N_ξ(Wx)`. Applying the second estimate of (4.1)
twice (once for `ξ`, once for `εξ`, and `ε^2 = 1`) gives a constant `C_2` with

    |N_ξ(W^{-2} y) - ρ^{-2} N_ξ(y)| <= C_2      for all y != 0.                            (4.2)

**Proposition 4.1 (canonical orders).** For `x in V` the limit
`Ô_ξ(x) = lim_{k → ∞} ρ^{2k} N_ξ(W^{-2k} x)` exists, and for all `x, y in V`, `c in L_1^×`:

* (O1) `|Ô_ξ(x) - N_ξ(x)| <= C_2 ρ^2 / (1 - ρ^2)` for `x != 0`; so `Ô_ξ(x) in R` for `x != 0`, and
  `Ô_ξ(0) = +∞`;
* (O2) `Ô_ξ(x + y) >= min(Ô_ξ(x), Ô_ξ(y))`, `Ô_ξ(-x) = Ô_ξ(x)`, with equality
  `Ô_ξ(x + y) = min(Ô_ξ(x), Ô_ξ(y))` when `Ô_ξ(x) != Ô_ξ(y)`;
* (O3) `Ô_ξ(xc) = Ô_ξ(x) + v_ξ(c)`;
* (O4) `Ô_ξ(Zx) = Ô_ξ(x)`;
* (O5) `Ô_ξ(Wx) = |ρ| Ô_{εξ}(x)` and `Ô_ξ(W^2 x) = ρ^2 Ô_ξ(x)`;
* (O6) if `x != 0` and `W^{-2k}(x) in std` for all `k >= 0`, then `Ô_ξ(x) + Ô_{-ξ}(x) <= 0`.

*Proof.* (O1) With `a_k = ρ^{2k} N_ξ(W^{-2k}x)`, (4.2) gives `|a_{k+1} - a_k| <= C_2 ρ^{2k+2}`, and
`ρ^2 < 1`. (O2) `N_ξ` is ultrametric and `W^{-2k}` is additive; the equality case follows from
`Ô_ξ(x) >= min(Ô_ξ(x + y), Ô_ξ(-y))`. (O3) `W^{-2k}(xc) = W^{-2k}(x) α^{2k}(c)` and
`v_ξ(α^{2k}(c)) = ρ^{-2k} v_ξ(c)` by (V2), so `a_k` shifts by exactly `v_ξ(c)`. (O4) `Z` commutes with
`W^{-2k}`, and by (4.1) `N_ξ(Z W^{-2k}x)` and `N_ξ(W^{-2k}x)` differ by at most `C`, which `ρ^{2k}` kills.
(O5) By (4.1), `ρ^{2k} N_ξ(W W^{-2k}x) = |ρ| ρ^{2k} N_{εξ}(W^{-2k}x) + O(ρ^{2k})`; let `k → ∞`. Applying
this twice gives the second identity. (O6) If `0 != y in std` has a nonzero coordinate `c_j in C_1`, then
`N_ξ(y) + N_{-ξ}(y) <= v_ξ(c_j) + v_{-ξ}(c_j) <= 0` by (V3). Apply this to `y = W^{-2k}x`, multiply by
`ρ^{2k}` and let `k → ∞`. ∎

**Lemma 4.2 (graded pieces).** For `s in R` let `V^{>=s} = {x : Ô_ξ(x) >= s}`, `V^{>s} = {x : Ô_ξ(x) > s}`
and `G_s = V^{>=s}/V^{>s}`. By (O2) and (O3) these are `O_ξ`-modules, so `G_s` is a vector space over the
residue field `K`, on which `κ in K` acts by `x ↦ xκ`.

* (G1) `dim_K G_s <= n`.
* (G2) The set `S_ξ = {Ô_ξ(x) + Γ_ξ : x in V \ {0}} ⊆ R/Γ_ξ` has at most `n` elements, and
  multiplication by `ρ^2` permutes it.
* (G3) `Z` preserves `V^{>=s}` and `V^{>s}` and induces a `K`-linear map `Zbar` on `G_s`.
  `W^2` maps `V^{>=s}` onto `V^{>=ρ^2 s}` and `V^{>s}` onto `V^{>ρ^2 s}`. For `y in Z^2`, `x ↦ x u^y` maps
  `V^{>=s}` onto `V^{>=s + ξ(y)}` and `V^{>s}` onto `V^{>s + ξ(y)}`.

*Proof.* (G1) Let `x_1, ..., x_k in V^{>=s}` have `K`-independent images in `G_s`; we show they are
`L_1`-independent. Let `Σ x_i c_i = 0` with `c_i in L_1` not all zero, `μ = min v_ξ(c_i) in Γ_ξ`, and
`u^y` with `ξ(y) = μ`. Then `c_i' = c_i u^{-y} in O_ξ` has a residue `κ_i in K`, not all `κ_i` zero. The
images are independent, so `Ô_ξ(Σ x_i κ_i) = s`, while `Ô_ξ(x_i(c_i' - κ_i)) > s` by (O3). By (O2),
`Ô_ξ(Σ x_i c_i') = s < ∞`, so `Σ x_i c_i u^{-y} != 0`, a contradiction. (G2) If `x_1, ..., x_k` have
values in distinct cosets of `Γ_ξ`, then for `c_i in L_1` not all zero the nonzero terms `x_i c_i` have
pairwise distinct values by (O3), so `Σ x_i c_i != 0` by (O2); hence `k <= n`. By (O5) and bijectivity of
`W`, `ρ^2 S_ξ ⊆ S_ξ`; multiplication by `ρ^2` is an injective endomorphism of `R/Γ_ξ` by (V4), hence a
permutation of the finite set `S_ξ`. (G3) follows from (O4), (O5), (O3), and `Z(xκ) = Z(x) θ^{-1}(κ) =
Z(x) κ` for `κ in K`. ∎

## 5. Proof of Theorem 1

**Theorem 1.** For every prime `p` and every hyperbolic `P in GL_2(Z)`, the right `A`-module
`M_1 = A/d_*A` is simple.

*Proof.* The strategy is to show that a nonzero finite-dimensional `A`-module `V` cannot contain a vector
`v != 0` with `v·d_* = 0`; Corollary 2.2 then gives simplicity. Suppose `V`, `v` exist, `n = dim_{L_1} V`.
Fix `ξ, ρ, ε` as in Section 4, with the sign of `ξ` chosen so that `ξ_1 := ξ(e_1) > 0` (possible since
`ξ(e_1) != 0`). Put `m = mu_1^{-1} u_1`, so `v_ξ(m) = ξ_1` and `v_{-ξ}(m) = -ξ_1`. By (1.1),

    W(v) = (v - Z(v)) + Z(v) m.                                                           (5.1)

*Step 1 (polynomial coordinates).* Let `Λ` be the lattice of Lemma 3.2. By Lemma 3.3, `W^k(v) in Λ` for
all `k in Z`. Choose the basis `e` of Section 4 with `Λ ⊆ std` (take any basis and divide it by a common
denominator of the coordinates of finitely many generators of `Λ`). Then `W^{-2k}(v) in std` for
`k >= 0`, and with `a = Ô_ξ(v)`, `b = Ô_{-ξ}(v)` (O6) gives

    a + b <= 0.                                                                            (5.2)

*Step 2 (the order `Ô_{-ξ}`).* By (O3) and (O4), `Ô_{-ξ}(Z(v) m) = b - ξ_1 < b`, while
`Ô_{-ξ}(v - Z(v)) >= b` by (O2) and (O4). So (O2) and (5.1) give `Ô_{-ξ}(W(v)) = b - ξ_1`. By (O5)
(applied to the form `-ξ`), `Ô_{-ξ}(W(v)) = |ρ| Ô_{-εξ}(v)`. Hence

    ε = +1:  |ρ| b = b - ξ_1, so b = ξ_1/(1 - |ρ|) > 0;        ε = -1:  |ρ| a = b - ξ_1.     (5.3)

*Step 3 (the leading term in `Ô_ξ` is fixed by `Z`).* Now `Ô_ξ(Z(v) m) = a + ξ_1 > a`. Suppose
`Ô_ξ(v - Z(v)) = a`. Then `Ô_ξ(W(v)) = a` by (O2), and `Ô_ξ(W(v)) = |ρ| Ô_{εξ}(v)` by (O5). If `ε = +1`,
then `|ρ| a = a`, so `a = 0`, while (5.2) and (5.3) give `a <= -b < 0`. If `ε = -1`, then `|ρ| b = a`;
with (5.3), `ρ^2 b = b - ξ_1`, so `b = ξ_1/(1 - ρ^2) > 0` and `a = |ρ| b > 0`, contradicting (5.2).
Hence

    Ô_ξ(Z(v) - v) > a.                                                                      (5.4)

*Step 4 (`a < 0`).* If `ε = +1`, `a <= -b < 0` by (5.2) and (5.3). If `ε = -1`, (5.3) gives
`b = |ρ| a + ξ_1`, and (5.2) gives `(1 + |ρ|) a <= -ξ_1 < 0`. (Checker D3 for six matrices `P`; D4 asserts the case `ε = -1` for two of them.)

*Step 5 (infinitely many eigenvectors in `G_a`).* By (G2) some `m_0 >= 1` has
`ρ^{2m_0} a ≡ a (mod Γ_ξ)`. By induction and (V4), `a - ρ^{2m_0 k} a in Γ_ξ` for all `k >= 0`:
`a - ρ^{2m_0(k+1)} a = (a - ρ^{2m_0} a) + ρ^{2m_0}(a - ρ^{2m_0 k} a)`. Let `x_k in Z^2` be the unique
vector with `ξ(x_k) = a - ρ^{2m_0 k} a`. Since `a != 0` and the numbers `ρ^{2m_0 k}` (`k >= 0`) are
pairwise distinct, the `x_k` are pairwise distinct. Put `y_k = W^{2m_0 k}(v) u^{x_k}`. By (O5) and (O3),
`Ô_ξ(y_k) = ρ^{2m_0 k} a + ξ(x_k) = a`. Since `ZW = WZ` and `θ^{-1}(u^x) = mu^{-x} u^x`,

    Z(y_k) - y_k mu^{-x_k} = W^{2m_0 k}(Z(v) - v) · mu^{-x_k} u^{x_k},

whose order is `ρ^{2m_0 k} Ô_ξ(Z(v) - v) + ξ(x_k) > a` by (5.4). So the classes `ybar_k in G_a` are
nonzero and satisfy `Zbar(ybar_k) = ybar_k mu^{-x_k}` (G3). The eigenvalues `mu^{-x_k} in K` are pairwise
distinct because `mu_1, mu_2` are multiplicatively independent. Eigenvectors of the `K`-linear map `Zbar`
with distinct eigenvalues are linearly independent, so `dim_K G_a = ∞`, contradicting (G1). ∎

*Where the data of `d_*` enter.* Lemma 3.3 uses `W(v) in vC_1 + Z(v)C_1`. Steps 2 and 3 use that in
(5.1) the monomial `m` multiplies `Z(v)` alone, with `v_ξ(m) = ξ_1 != 0`. The prime `p` and the choice of
the hyperbolic `P` enter only through Fact F and Lemma 3.1.

## 6. S at d_*

**Corollary 2.** For every prime `p` and every hyperbolic `P`, `G(R/d_*R)` holds, and S holds at `d_*`
for all `a != 0` and all `B`.

*Proof.* `R` is a Noetherian domain (L4, (P1)) and `d_* != 0`, so `d_*` is regular, and `D = R/d_*R` is
cyclic and Goldie-torsion: for `r notin d_*R`, the right Ore condition gives `rs = d_*s' != 0` with
`s != 0`. By right exactness of `⊗_R A`, `D ⊗_R A = A/d_*A = M_1`, which is simple by Theorem 1 and so
has length one. (I2) gives `G(D)`, and (I3) gives S at `d_*`. ∎

The corollary inherits the review levels of (I2) (PR-7 level, as recorded in the W6-H audit) and (I3). It
settles the anchor named in the W16 audit repair (2) ("S still follows whenever `M_1` or `M_2` has finite
length ... undecided, including at `d_*`") in the `M_1` branch. The `M_2` branch stays as recorded: `M_2`
is not simple (W16 Proposition N).

## 7. Control: a non-simple chart module elsewhere in 𝒰

**Proposition 7.1.** Let `P = [[2,1],[1,1]]`, `p` any prime,
`t' = c_0 + c_1 z` with `c_0 = -(u_1^{-1} + u_2^{-1})`, `c_1 = mu_1^{-1}u_1^{-1} + mu_2^{-1}u_2^{-1}`, and
`d' = w + t'`. Then `d'` lies in `𝒰` and `M_1(d')` is not simple.

*Proof.* `t'` has `z`-degrees `0` and `1`, and `c_1` is not a `u`-monomial, so `d' in 𝒰` (W16, Section 2),
and `ℓ_z(t') = 1`. Let `V = L_1` with `Z = θ^{-1}`, `W = kα^{-1}`, `k = 1 - mu_1^{-1} in K`. Both maps are
bijective and semilinear as required, and `ZW = WZ` because `θ` and `α` commute and `θ^{-1}(k) = k`. Since
`A` is the skew group ring of `<z, w> ≅ Z^2` over `L_1` (`zw = wz`), this is an `A`-module. For
`η = 1 + u_1`,

    η·d' = kα^{-1}(η) + η c_0 + θ^{-1}(η c_1)
         = k(1 + u_1u_2^{-1}) - (1 + u_1)(u_1^{-1} + u_2^{-1})
           + (u_1^{-1} + u_2^{-1} + mu_1^{-1} + mu_1^{-1}u_1u_2^{-1}) = 0,

using `P^{-1}e_1 = (1,-1)` (checker E1, exact). Corollary 2.2 (converse part) gives the claim. ∎

In this control the relation `η·d' = 0` reads `W(η) = (η - Z(η))(u_1^{-1} + u_2^{-1})`: no `u`-monomial
carries `Z(η)` alone, and in the order `Ô_ξ` with `ξ(e_1) > 0` the leading term of `η` is `Z`-fixed but
has value `0`, the case that Step 5 cannot use. Whether `M_1(d')` has finite length is not decided here.

## 8. Non-claims

* No claim for any anchor of `𝒰` other than `d_*`. Proposition 7.1 shows that simplicity of `M_1` fails
  at another anchor of `𝒰`; no general criterion for `d = w + t` is stated or proved here.
* No claim about `M_2(d_*)` beyond W16 Proposition N, and no claim that `M_1(d')` of Section 7 has or lacks
  finite length, or that S holds or fails at `d'`.
* Corollary 2 is only as strong as the imported transfer (I2), recorded at PR-7 review level, and (I3).
* The checker verifies ring identities, the transport identity `α^{-1}(P_L) = P_{L-1}t_*` for `L <= 4`, the
  eigen data for six matrices `P` (the inequality `a < 0` of Step 4 is asserted only for the two
  matrices with `ε = -1`), and the control identity. Checks B1, B2 and C1 run for `P = [[2,1],[1,1]]`
  only; for general `P` those identities follow directly from the definitions. It does not
  verify Lemmas 3.1-3.3, Proposition 4.1 or Lemma 4.2; those rest on the written proofs.
* Independent proof-audits PASS (Sections 1-3 and 4-7, two auditors); no formalization; no literature search, so no novelty or attribution
  claim for the lattice, pole or canonical-order arguments (canonical orders are modelled on the
  Néron-Tate telescoping construction).
