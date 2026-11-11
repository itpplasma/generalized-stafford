# W22-F: Lang descent through window groups

Wave-22 lane evidence (task W22-F, mode DISCOVER with a falsifier duty), 11 November
2026. Independent proof-audit at 0dbb800 (task W22-F-R): Sections 2-4 PASS, Lemma 5.1
REPAIR (a missing injectivity hypothesis for its final bound; Proposition 5.2 unaffected),
wording repairs; all applied. Checker: `python3 -I research/lane_W22_F_check.py` (24 assertions,
illustrating Lemma 4.1 and Proposition 5.2(c) only).

## 0. Outcome in brief

* **A connected group exists and respects the coset (Section 3).** For a finite-dimensional
  affine window Y = x̄ + U inside the marked coset x̄ + Mt, the elements of R that map the
  span of Y into itself and fix x̄ modulo U act on Y through a group P_Y. This group is the
  set of units of an affine-linear subspace of a finite-dimensional F_q-algebra, so it is
  a connected algebraic group over F_q. Its point stabilizers are connected as well. It
  preserves generators, the coset and base change. Its elements need not be units of R,
  so the unit shortage that defeats affine-unit descent (CF-31) does not apply.
* **Lang descent through P_Y is equivalent to S at the window (Proposition 3.3).** The
  window contains a rational generator if and only if some P_Y-orbit of geometric
  generators is Frobenius-stable. Lang's theorem adds content only when such an orbit is
  forced without a rational point being known. The forcing case proved here is an open
  orbit that meets the geometric generators.
* **Calibration at finite length (Section 4).** If M has finite length and every simple
  subquotient has a finite endomorphism field, then P_Y is transitive on the geometric
  generators of a suitable window of the head M/rad M, by Jacobson density, and Lang gives a rational
  generator. This recovers a special case of PR-16 and adds nothing to it.
* **Obstruction in the 1-critical testbed (Section 5).** In R_P at the anchor w − 1
  (End = F_p[z^±]), every window group of a coefficient window W_{n,B}t acts diagonally
  through End(U_B), because the right action commutes with left multiplication by z.
  So dim P_Y ≤ Δ², while the window has dimension nΔ. For n > Δ there is no open orbit,
  and the rational generators meet at least the Gaussian binomial [n−1, Δ−1]_p distinct
  orbits. The window group is therefore far from transitive. The exact failure is that
  density on windows is replaced by commutation with an endomorphism of infinite order.

S (claim C) is neither proved nor refuted at any new datum. The obstruction refutes a
mechanism on a named window family, not S.

## 1. Setting and notation

R is simple and right Noetherian with centre k = F_q, and F denotes the q-power Frobenius.
M is a finitely generated right R-module, x̄ ∈ M, 0 ≠ t ∈ R. For m ≥ 1 put
k_m = F_{q^m}, R_m = R ⊗_k k_m and M_m = M ⊗_k k_m. Let k̄ be an algebraic closure of k.

* A **window** is an affine subspace Y = x̄ + U with U a finite-dimensional k-subspace of
  Mt. Its span is V = k x̄ + U. Write Y_m = x̄ + U ⊗ k_m and Y(k̄) = ∪_m Y_m.
* The **geometric generators** of Y are G(k̄) = ∪_m G_m, where
  G_m = {y ∈ Y_m : yR_m = M_m}. The rational generators are G_1. Since R_{m'} is free
  over R_m for m | m', an element of Y_m lies in G_m iff it lies in G_{m'}; hence
  G_m = G(k̄) ∩ Y_m (W4-B §2, faithful flatness).
* F acts on V ⊗ k̄ through the second factor. It is a ring automorphism of R_m over R,
  so F(G(k̄)) = G(k̄).
* For a k-subspace V of M: Σ_V = {r ∈ R : Vr ⊆ V}, a k-subalgebra of R, and A_V is the
  image of Σ_V in End_k(V), acting on the right. A_V is a finite-dimensional k-algebra.
* For a finite-dimensional k-algebra B, the unit group B^× is viewed as the affine
  algebraic group over k whose k̄-points are the invertible elements of B ⊗ k̄.
* Δ, n, B, U_B, W_{n,B}, h^{(b)}: the R_P notation of W21-E Section 4, recalled in
  Section 5. [n, j]_p is the number of j-dimensional subspaces of F_p^n.

"Connected" means connected in the Zariski topology on k̄-points. An affine-linear
subspace of a k̄-vector space is irreducible, and so is every nonempty Zariski-open
subset of it. This elementary fact gives every connectedness statement below.

## 2. Lang's theorem and three consequences

**Theorem 2.0 (Lang).** Let H be a connected algebraic group over k = F_q. Then the map
H(k̄) → H(k̄), h ↦ h^{-1}F(h), is surjective.

Source: S. Lang, "Algebraic groups over finite fields", Amer. J. Math. 78 (1956),
555–563, doi:10.2307/2372673. The statement above is the main theorem of that paper. Its
item number inside the paper was not checked against the PDF. Because h ↦ h^{-1}F(h) is
onto, so are h ↦ F(h)^{-1}h and h ↦ hF(h)^{-1} (apply the theorem to h^{-1} and take
inverses). Only this surjectivity is used below, and the consequences are derived from it
here.

In Lemmas 2.1 to 2.3, P is a connected algebraic group over k acting on the right on an
affine space Y over k by an action defined over k, so that F(y·g) = F(y)·F(g).

**Lemma 2.1 (Frobenius-stable orbits have rational points).** Let O = y_0·P(k̄) be an
orbit with F(O) = O. Then O contains a point of Y(k).

*Proof.* Since F(y_0) ∈ O, there is g ∈ P(k̄) with F(y_0) = y_0 g. By Theorem 2.0 there
is h ∈ P(k̄) with hF(h)^{-1} = g. Then F(y_0 h) = F(y_0)F(h) = y_0 g F(h) = y_0 h, so
y_0 h ∈ O is rational. ∎

**Lemma 2.2 (one rational orbit when stabilizers are connected).** Let y ∈ Y(k), and
suppose the stabilizer P_y = {g : y g = y} is connected. Then the rational points of
y·P(k̄) form one P(k)-orbit. In particular they number at most |P(k)|.

*Proof.* Let y' = y g be rational, with g ∈ P(k̄). Then y F(g) = F(y g) = y', so
c = F(g)g^{-1} lies in P_y(k̄). P_y is defined over k, because y is rational. By
Theorem 2.0 for P_y there is s ∈ P_y(k̄) with F(s)^{-1}s = c. Put g' = s g. Then
F(g') = F(s)F(g) = F(s) c g = s g = g', so g' ∈ P(k), and y g' = y g = y'. ∎

**Lemma 2.3 (open orbits are Frobenius-stable).** If an orbit O contains a nonempty
Zariski-open subset of Y(k̄), then F(O) = O.

*Proof.* F is a bijection of Y(k̄) that maps closed sets to closed sets (the image of
{f = 0} is {f^F = 0}, where f^F has its coefficients raised to the q-th power). So F(O)
is an orbit containing a nonempty open set. Two nonempty open subsets of the irreducible
space Y(k̄) meet, and distinct orbits are disjoint. ∎

## 3. The window group

**Definition.** Let Y = x̄ + U be a window with span V = k x̄ + U. Put

    B_Y = {a ∈ A_V : Ua ⊆ U and x̄a ∈ k x̄ + U},

a k-subalgebra of End_k(V) containing 1. If x̄ ∉ U, write x̄a = ε(a)x̄ + u_a with
ε(a) ∈ k and u_a ∈ U. This decomposition is unique, and ε : B_Y → k is an algebra
homomorphism, since x̄ab = ε(a)ε(b)x̄ + (ε(a)u_b + u_a b). The **window group** is

    P_Y = {b ∈ B_Y^× : ε(b) = 1}   if x̄ ∉ U,        P_Y = B_Y^×   if x̄ ∈ U,

acting on Y ⊗ k̄ by y ↦ yb. Every b ∈ P_Y(k) is the action on V of some r ∈ R with
Vr ⊆ V; r need not be a unit of R.

**Proposition 3.1.** (a) P_Y is a connected affine algebraic group over k, a closed
subgroup of GL(V), and P_Y(k_m) maps Y_m onto Y_m for every m.
(b) Let b ∈ P_Y(k_m) and y ∈ V ⊗ k_m. Then b is the action of some r ∈ R_m with
(V⊗k_m)r ⊆ V⊗k_m, and (yb)R_m = yR_m. Hence P_Y(k̄) maps G(k̄) onto G(k̄) and its
complement in Y(k̄) onto that complement.
(c) For every y ∈ Y(k̄) the stabilizer (P_Y)_y is connected. If y is rational, it is
defined over k.

*Proof.* The strategy is to realize inverses by polynomials, so that every statement
becomes one about units of an affine-linear subspace of a finite-dimensional algebra.

(a) If b ∈ B_Y ⊗ k̄ is invertible in End(V ⊗ k̄), then by Cayley–Hamilton b^{-1} is a
polynomial in b, so it lies in B_Y ⊗ k̄. Thus B_Y^×(k̄) = (B_Y ⊗ k̄) ∩ GL(V ⊗ k̄). This is
a closed subgroup of GL(V), cut out by linear equations over k, and a nonempty open subset
of the affine space B_Y ⊗ k̄. When x̄ ∉ U, P_Y(k̄) is the set of invertible elements of
the affine-linear subspace 1 + (ker ε) ⊗ k̄. It is open in that subspace and contains 1,
hence irreducible, hence connected. The case x̄ ∈ U is the same with B_Y in place of
1 + ker ε. If y = x̄ + u with u ∈ U ⊗ k_m and ε(b) = 1, then
yb = x̄ + (u_b + ub) ∈ Y_m, and b^{-1} ∈ P_Y(k_m) gives surjectivity.

(b) Let Σ'_V = {r ∈ Σ_V : its image lies in B_Y}. Its image is B_Y, so the image of
Σ'_V ⊗ k_m ⊆ R_m in End(V ⊗ k_m) is B_Y ⊗ k_m, and r ↦ (action on V ⊗ k_m) is an algebra
homomorphism. Pick r realizing b and f ∈ k_m[X] with f(b) = b^{-1}. Then f(r) ∈ R_m maps
V ⊗ k_m into itself and acts as b^{-1}, so y = (yr)f(r) ∈ (yr)R_m ⊆ yR_m. Hence
(yb)R_m = yR_m. Since G_m = G(k̄) ∩ Y_m, the claim about G(k̄) follows.

(c) yb = y and ε(b) = 1 hold iff b − 1 lies in L_y = {c ∈ B_Y ⊗ k̄ : ε(c) = 0, yc = 0}
(drop ε(c) = 0 when x̄ ∈ U). So (P_Y)_y(k̄) is the set of invertible elements of the
affine-linear subspace 1 + L_y. It contains 1, so it is a nonempty open subset of an
irreducible space. If y is rational, L_y is defined over k. ∎

**Remark 3.2 (what changes against CF-31 and W4-B Proposition 4.1).** W4-B Prop 4.1(i)
blocks groups of R-automorphisms, which preserve annihilators. P_Y does not act by
module maps: ann(yr) = {s : rs ∈ ann(y)} differs from ann(y) in general. CF-31 needs
units 1 + r't of R; P_Y needs only elements of R that are invertible on V. So neither
obstruction applies.

**Proposition 3.3 (Lang descent at a window).** Let Y be a window and P = P_Y.
(a) G_1 ≠ ∅ iff some P(k̄)-orbit contained in G(k̄) is F-stable.
(b) If some orbit O contains a nonempty Zariski-open subset of Y(k̄) and meets G(k̄),
then G_1 ≠ ∅. This applies whenever P has an open orbit and G(k̄) is Zariski-dense in
Y(k̄).
(c) If O ⊆ G(k̄) is an F-stable orbit, then O ∩ G_1 is one P(k)-orbit, of size at most
|P(k)| ≤ q^{dim B_Y}.

*Proof.* (a) If y ∈ G_1, then F(yP(k̄)) = F(y)P(k̄) = yP(k̄), and yP(k̄) ⊆ G(k̄) by
3.1(b). Conversely, Lemma 2.1 gives a rational point of such an orbit, and it lies in
G(k̄) ∩ Y_1 = G_1. (b) By Lemma 2.3, F(O) = O. O ⊆ G(k̄) by 3.1(b), because O meets
G(k̄). Apply (a). A Zariski-dense G(k̄) meets every nonempty open set, in particular the
one inside O. (c) By (a) and Lemma 2.1, O has a rational point y. Apply Lemma 2.2 with
3.1(c). Finally P(k) ⊆ B_Y. ∎

So Lang descent through P_Y is S at the window restated (part (a)). Lang adds content
only through a reason for F-stability that does not pass through a known rational
generator, and part (b) is the reason proved here: an open orbit. Transitivity is the
other forcing case: if P_Y is transitive on a nonempty G(k̄), then G(k̄) is itself an
F-stable orbit, because F(G(k̄)) = G(k̄), and (a) applies.

## 4. Calibration: finite length with finite endomorphism fields

**Lemma 4.1 (affine parabolic groups are transitive).** Let K be a field, V a
finite-dimensional K-space, U ⊆ V a subspace and x_1, …, x_n ∈ V. The group
Π = {g ∈ GL(V) : gU = U, (g − 1)V ⊆ U} acts transitively on the set of K-independent
tuples (a_1, …, a_n) with a_j ∈ x_j + U.

*Proof.* Let a, a' be two such tuples with spans A, A', and let φ : A → A' be the
isomorphism a_j ↦ a'_j. Since a'_j − a_j ∈ U, φ maps A ∩ U onto A' ∩ U, and
A + U = A' + U. Extend φ|_{A∩U} to an automorphism ψ of U. Then g(a + u) = φ(a) + ψ(u) is
well defined on A + U, and it is injective: φ(a) = −ψ(u) forces φ(a) ∈ A' ∩ U, so
a ∈ A ∩ U and ψ(a + u) = 0. Extend g by the identity on a complement of A + U. Then
g ∈ GL(V), gU = U, (g − 1)a_j = a'_j − a_j ∈ U, (g − 1)U ⊆ U, and g a_j = a'_j. ∎

The checker (Part A) confirms the lemma by brute force in five cases over F_2 and F_3.

**Setting of the calibration.** Let N be a semisimple R-module of finite length,
N = ⊕_{i=1}^s S_i^{n_i} with pairwise non-isomorphic simple S_i, and assume each
E_i = End_R(S_i) is finite, hence a field F_{q^{a_i}} (Wedderburn). If M has finite length
and N = M/rad M, then rad M is superfluous in the finitely generated M, so a lift of a
generator of N in x̄ + Nt is a generator of M in x̄ + Mt. It therefore suffices to treat N.

Write x̄ = (x_{ij}) with x_{ij} ∈ S_i and X_i for the E_i-span of x_{i1}, …, x_{in_i}.
S_i t is a left E_i-subspace of S_i, and it is infinite-dimensional over E_i by escape
(core Lemma 3.4, as used in W4-B Prop 5.1). Choose E_i-subspaces U_i ⊆ S_i t of finite
dimension with U_i ∩ X_i = 0, put V_i = X_i ⊕ U_i, U = ⊕_i U_i^{n_i} ⊆ Nt and
Y = x̄ + U = ∏_{i,j} (x_{ij} + U_i).

**Proposition 4.2 (Lang reproves the calibration case).** In this setting P_Y is
transitive on G(k̄). Consequently, if G(k̄) ≠ ∅, then Y contains a rational generator.

*Proof.* The strategy is to realize the product of the groups of Lemma 4.1 by ring
elements through Jacobson density, and to check after base change that the generators
are exactly the tuples to which Lemma 4.1 applies.

(i) Realization. Let Q be the k-algebra of tuples (c_i), c_i ∈ End_{E_i}(V_i), with
c_iU_i ⊆ U_i and c_i ≡ λ·id on V_i/U_i for one λ ∈ k. By the density theorem for the
semisimple module ⊕_i S_i, whose endomorphism ring is ∏_i E_i, every (c_i) is the action
of some r ∈ R on ⊕_i V_i, coordinatewise on each S_i^{n_i}. Such an r maps V = kx̄ + U into
itself and x̄ to λx̄ + U. This gives an algebra homomorphism Q → B_Y with ε = λ, so the
group {c ∈ Q^× : λ = 1}, whose k̄-points include ∏_i Π_i (Π_i the group of Lemma 4.1 for
U_i ⊆ V_i over E_i, after base change), acts on Y ⊗ k̄ through P_Y.

(ii) Base change. Let m be divisible by every a_i; such m are cofinal, so G(k̄) is the
union of these G_m. Then E_i ⊗_k k_m ≅ k_m^{a_i} with primitive idempotents e_{iσ}. S_i
is cyclic over the Noetherian R, hence finitely presented, so
End_{R_m}(S_i ⊗ k_m) = E_i ⊗ k_m and Hom_{R_m}(S_i ⊗ k_m, S_{i'} ⊗ k_m) = 0 for i ≠ i'.
S_i ⊗ k_m is semisimple: if e = Σ_l α_l ⊗ β_l is the separability idempotent of
k_m ⊗_k k_m and π is an R-linear projection onto an R_m-submodule, then
Σ_l α_l π(β_l ·) is an R_m-linear projection onto it. Hence S_i ⊗ k_m = ⊕_σ S_{iσ}
with S_{iσ} = e_{iσ}(S_i ⊗ k_m) simple, pairwise non-isomorphic over all (i, σ), with
endomorphism field k_m. By density, y ∈ N_m generates iff for every (i, σ) the n_i
elements e_{iσ}y_{ij} are k_m-independent. They lie in e_{iσ}x_{ij} + U_{iσ} ⊆ V_{iσ},
where V_{iσ} = e_{iσ}(V_i ⊗ k_m) and U_{iσ} likewise. So G_m is the product over (i, σ)
of the sets of Lemma 4.1 for (V_{iσ}, U_{iσ}, (e_{iσ}x_{ij})_j) over K = k_m.

(iii) The group in (i) has k_m-points ∏_{i,σ} Π_{iσ}, acting factorwise, and is transitive
on G_m by Lemma 4.1. Two points of G(k̄) lie in a common G_m, so P_Y is transitive on
G(k̄). The last claim is the transitivity case after Proposition 3.3. ∎

**Remarks.** (1) G(k̄) ≠ ∅ as soon as dim_{E_i} U_i ≥ n_i. But then a rational generator
is also immediate: independent u_{i1}, …, u_{in_i} in U_i give independent x_{ij} + u_{ij},
because U_i ∩ X_i = 0. The calibration therefore recovers a special case of PR-16 and
says nothing new. Its use is diagnostic: transitivity comes from the density theorem,
which realizes every block-triangular map of the window by an element of R.
(2) If some E_i is infinite, E_i-independence inside a k-window need not be a
condition of the kind used here, and the proof does not apply. The density theorem
used in (i) is the Jacobson–Chevalley theorem for semisimple modules; no textbook item
number is claimed.

## 5. Obstruction: window groups along an endomorphism of infinite order

**Lemma 5.1 (endomorphism strings).** Let e ∈ End_R(M), let V_0 ⊆ M be a
finite-dimensional k-subspace and n ≥ 1, such that V = Σ_{i<n} e^iV_0 is a direct sum and
{v ∈ V : e^{n−1}v ∈ V} = V_0. Then every r ∈ Σ_V satisfies V_0r ⊆ V_0 and
(Σ_i e^ic_i)r = Σ_i e^i(c_ir). Hence restriction to V_0 is an injective algebra
homomorphism A_V → End_k(V_0), and dim A_V ≤ (dim V_0)². If moreover e is injective on
V_0, so that (c_i) ↦ Σ_i e^ic_i is a bijection V_0^n → V, then dim V_0 = dim V/n and
dim A_V ≤ (dim V/n)². (Without injectivity the last bound fails: for e = 0, V = V_0.)

*Proof.* For c ∈ V_0, cr ∈ V and e^{n−1}(cr) = (e^{n−1}c)r ∈ Vr ⊆ V, so cr ∈ V_0. Since e
is R-linear, (e^ic)r = e^i(cr). The action on V is thus determined by the action on V_0. ∎

**Setting ([W21-E](lane-W21-E-window-sieve.md) Sections 3 and 4).** R = R_P,
N = R/(w − 1)R = T with x·w = α^{-1}(x), End_R(N) = F_p[z^{±1}] acting by left
multiplication, k = F_p. Every element of T is uniquely Σ_l z^l x_l with x_l ∈ C. Fix
0 ≠ t ∈ C_0, a finite set B ⊆ Z² with Δ = |B|, U_B = Σ_{b∈B} F_p u^b, n ≥ 1, and
W = W_{n,B} = Σ_{i<n} z^iU_B. For h = Σ_i z^ih_i ∈ W with h_i = Σ_b h_{i,b}u^b let H(h) be
the n × Δ matrix (h_{i,b}); its columns are the coefficient vectors of the polynomials
h^{(b)} = Σ_i h_{i,b}z^i of degree < n. The window is Y = Wt, a window inside the coset Nt
of claim C (x̄ = 0).

**Proposition 5.2.** (a) Every a ∈ A_V (V = Wt) acts by H(h) ↦ H(h)Φ_a for a Δ × Δ
matrix Φ_a over F_p. Hence dim P_Y ≤ Δ², and the column space L(h) ⊆ F_p[z]_{<n} ⊗ k̄ is
constant on P_Y(k̄)-orbits.
(b) If n > Δ, no P_Y-orbit contains a nonempty open subset of Y(k̄). So Proposition
3.3(b) never applies to these windows.
(c) If 2 ≤ Δ ≤ n, the rational generators in Y meet at least [n−1, Δ−1]_p ≥
p^{(Δ−1)(n−Δ)} distinct P_Y(k̄)-orbits. They also meet at least (M_Δ(n) − n b_t)/p^{Δ²}
orbits, with M_Δ(n) and b_t as in W21-E Theorem 4.1(e).

*Proof.* (a) Left multiplication by z is an R-endomorphism of N, because zw = wz gives
z(w − 1)R = (w − 1)zR. Put V_0 = U_Bt ⊆ C_0. Then V = ⊕_{i<n} z^iV_0, since z^i(ct) has
the single coefficient ct in degree i. If v = Σ_{i<n} z^iv_i and z^{n−1}v ∈ V, then
v_i = 0 for i ≥ 1, so the hypothesis of Lemma 5.1 holds with e = z. As C is a domain,
c ↦ ct identifies U_B with V_0, and Lemma 5.1 gives z^ih_it ↦ z^iφ_a(h_i)t for one
φ_a ∈ End(U_B). In coordinates this is H ↦ HΦ_a. The columns of HΦ_a are combinations of
those of H, with equality of spans when Φ_a is invertible. Finally
dim P_Y ≤ dim A_V ≤ Δ².

(b) An orbit yP_Y(k̄) is the image of the morphism g ↦ yg, so its closure has dimension
at most dim P_Y ≤ Δ² < nΔ = dim Y. A set containing a nonempty open subset of the
irreducible Y(k̄) has closure of dimension nΔ.

(c) Let L ⊆ F_p[z]_{<n} be a Δ-dimensional subspace containing the constant 1, and let h
have H(h) with columns a basis of L. H(h) has rank Δ ≥ 2, so h is not of the form z^ic
(that form has one nonzero row). A monic irreducible π ≠ z dividing every h^{(b)} would
divide every element of L, including 1. By W21-E Theorem 4.1(d), ht generates N. By (a),
distinct L lie in distinct orbits. These L correspond to the (Δ−1)-dimensional
subspaces of F_p[z]_{<n}/F_p·1, of which there are [n−1, Δ−1]_p ≥ p^{(Δ−1)(n−Δ)}. For the
second bound, the orbit of a rational generator is F-stable, so by Proposition 3.3(c) it
contains at most |P_Y(F_p)| ≤ |A_V| ≤ p^{Δ²} rational generators, and there are
M_Δ(n) − n b_t of them (W21-E Theorem 4.1(e)). ∎

The checker (Part B) recounts M_Δ(n) by brute force from the criterion of Theorem
4.1(d) with b_t = 0, for p ∈ {2, 3}, Δ ∈ {2, 3} and n ≤ 4, and confirms that the
full-rank generators have at least [n−1, Δ−1]_p column spaces. For p = 2, Δ = 2, n = 4
there are 174 generators and 27 column spaces.

**Remarks.** (1) Lemma 5.1 is general: whenever a window is an e-string of length n for
some e ∈ End_R(M) injective on V_0, its window group has dimension at most (dim V/n)², so an open orbit
needs dim V ≥ n². Long strings defeat the mechanism.
(2) The strings cannot be shortened in R_P when ν_0(t) ≥ 1: for n = 1, Theorem 4.1(d)
shows that c ∈ U_B gives a generator only if ν_0(ct) = 0, which fails because every
maximal α-stable ideal containing t contains ct. Then Y = W_{1,B}t contains no generator.
(3) Scope. The proposition covers the coefficient windows W_{n,B}t and, through Lemma
5.1, every window that is a direct z-string with the stated top condition. Windows with
K-coefficients (for example inside Ct) are not covered, and their algebras A_V were not
computed. For Δ ≥ 2, S already holds on these windows (W21-E Theorem 4.1(g)), so the
proposition refutes the mechanism, not S.

## 6. Where the mechanism stops

* **Finite length.** Density makes the window algebra the full block-triangular algebra
  of each isotypic window (Proposition 4.2(i)). The window group is then transitive,
  and Lang applies.
* **1-critical with an endomorphism of infinite order (Cell F at R_P, anchor w − 1).** The
  right action commutes with End_R(M). Among coefficient windows, those of z-length 1
  contain no generator when ν_0(t) ≥ 1 (Remark (2) after Proposition 5.2), and on the
  longer z-strings the window algebra is diagonal (Lemma 5.1). First invalid implication: "the window group of a window that
  contains geometric generators has an open orbit" fails on W_{n,B}t for n > Δ
  (Proposition 5.2(b)). Its rational generators meet at least p^{(Δ−1)(n−Δ)} orbits
  (Proposition 5.2(c)).
* **Surviving conditional suffix.** Proposition 3.3(b) holds for every finite-centre datum:
  a window whose group P_Y has an open orbit meeting the geometric generators contains a
  rational generator. Geometric generators exist by CF-29 under (Reg_I) and (Fin_I), but
  CF-29 does not place one inside the open orbit. The premise "open orbit" is untested
  when End_R(M) is finite, where Lemma 5.1 gives nothing.
* **What Lang cannot add.** By Proposition 3.3(a), the mechanism through any window group
  is S at that window restated unless a forcing reason (open orbit or transitivity) is
  supplied. The reason must come from the ring, as density does at finite length.

## 7. Non-claims

* No proof or refutation of S, claim C or P-C1 at any datum not already settled.
* Proposition 5.2 concerns the window groups P_Y of the coefficient windows W_{n,B}t only.
  It says nothing about groups not built from R, about windows with K-coefficients, or
  about modules whose endomorphism ring is finite.
* Proposition 4.2 recovers a special case of PR-16 (finite length, finite endomorphism
  fields). It is a calibration, not a new proof route, and the rational generator is
  also immediate there.
* The item number of Lang's theorem inside Lang (1956) was not checked against the
  source, and no textbook numbering is claimed for the density theorem. The orbit lemmas
  of Section 2 are derived here from the surjectivity statement.
* Constructibility or density of G(k̄) is not established for any 1-critical window.
* The checker illustrates Lemma 4.1 and the counting in Proposition 5.2(c) at small
  parameters. It does not compute A_V in R_P; Proposition 5.2(a) rests on the written
  proof.

## Cycle record

```text
TASK / MODE / RESULT: W22-F / DISCOVER (with falsifier duty) / mechanism defined,
  calibrated and blocked. A connected window group exists and respects coset and
  generators; Lang descent through it is S restated unless an open orbit or
  transitivity is forced; forced at finite length by density; refuted on R_P
  coefficient windows by commutation with z. S not proved, no counterexample.
CLAIM AND SCOPE: Props 3.1, 3.3 (any simple right Noetherian R with centre F_q, any
  window); Lemma 4.1 and Prop 4.2 (finite length, finite endomorphism fields);
  Lemma 5.1 (any module, endomorphism strings); Prop 5.2 (R_P, N = R/(w-1)R, windows
  W_{n,B}t with t in C_0).
EVIDENCE: written proofs in this note; Lang (1956) for Theorem 2.0; W21-E Theorem
  4.1(d),(e) for the generator criterion and count; checker
  research/lane_W22_F_check.py (24 assertions).
FIRST GAP: "the window group of a window containing geometric generators has an open
  orbit" is false on W_{n,B}t for n > Delta (dim P_Y <= Delta^2 < n Delta).
SURVIVING CONDITIONAL SUFFIX: open P_Y-orbit meeting the geometric generators => a
  rational generator in the window (Prop 3.3(b)); untested when End_R(M) is finite.
NON-CLAIMS: Section 7.
LEDGER: CF-32 (premise made precise and tested), CF-31, CF-29, CF-30, CF-43, SJ-18, PR-16.
NEXT DISTINCT ACTION: compute window algebras A_V at a 1-critical module with finite
  endomorphism ring (CF-16 testbed), where Lemma 5.1 is silent.
```
