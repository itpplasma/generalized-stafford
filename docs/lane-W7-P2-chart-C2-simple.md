# Chart C2 is simple for a polygon class of R_P: S at 1+w+z

Wave-7 lane evidence (task W7-P2-C2-finite-length), 1 November 2026. Independent
proof-audit (note sha256 73494a1a...a3a3): T1 (beta-stable right ideals of
B = K(z)*Z^2 have finite codimension under hyperbolic beta), L2, L3, T4 and C5
(S at every anchor of the class, including 1+w+z, via the C2 finite-length transfer)
PASS. Repairs: R1 the equality dR_{C2} = (w+u^y rho0)R_{C2} is false in general (a unit
on the left; e.g. d = z+u1 w); only R_{C2}/dR_{C2} ≅ R_{C2}/(w+b)R_{C2} is used, and
(deg, ord) = (deg p0 - deg p1, ord p0 - ord p1) is unchanged; R2 the lowest term in
the injectivity step is alpha^{-m}(b); R3 the checker runs 40 checks. The class is
called 'class 𝒮' below (not property S). C5 rests on the C2 version of the
finite-length transfer and W3 Lemma 3 (PR-7 level). Checker:
`python3 -I research/lane_W7_P2_check.py` (illustration for P = [[2,1],[1,1]]).

---

# Chart C2 of R_P: (R/dR)_{C2} is simple for C2-segment anchors, so S holds at d = 1+w+z

Wave-7 worker note, task W7-P2-C2-finite-length, mode DISCOVER, 1 November 2026. No independent
review yet. Packet P-C1 (finite centre), case (P) of R_P. Conventions: PLAN.md Section 1, right
modules, products in the order written.

## 0. Setting and results

Notation of W3 (`docs/lane-W3-A-two-charts.md`) and L4. K = F_p(mu1,mu2). P in GL_2(Z) is
hyperbolic, with |tr P| > 2 and irrational eigenvalues. We write u^x = u1^{x1}u2^{x2} and
mu^m = mu1^{m1}mu2^{m2}. The relations are: z u^x z^{-1} = mu^x u^x, w u^x w^{-1} = u^{Px},
w mu^m w^{-1} = mu^{Pm} and wz = zw. Chart C2 = K[z^{±1}], with Gamma2 = {u^x w^n} = Z^2 ⋊_P Z
(W3 Lemma 1(b), trivial cocycle). Put L2 := K(z) and

  R_{C2} = ⊕_{x,n} L2 u^x w^n,   B := ⊕_x L2 u^x = L2 * Z^2 ⊂ R_{C2},   R_{C2} = ⊕_n w^n B.

The rules are these. f u^y = u^y τ_y(f) with τ_y(f)(z) = f(mu^y z), and K is fixed. f w = w σ^{-1}(f),
where σ(mu^m) = mu^{Pm} and z is fixed. u^x w = w u^{P^{-1}x}. (All are checked exactly in
`check_lane_P2.py`, parts A, B and D.) A *right R_{C2}-module structure on an L2-space V* is the same
as two kinds of additive bijections: U_x (v ↦ vu^x), which are τ_x-semilinear, and W (v ↦ vw),
which is σ^{-1}-semilinear. They must satisfy U_y U_x = U_{x+y} and W U_x = U_{P^{-1}x} W. B is
Z^2-graded: B_x = u^x L2, a product of nonzero homogeneous elements is nonzero, and the units of
B are the elements u^x f with f ≠ 0.

**The class 𝒮.** It consists of the d ∈ R_P such that, up to units of R_P on either side,
d = u^a p0(z) + u^b p1(z) w with p0, p1 ∈ K[z^{±1}] \ {0} and

  (deg p0, ord p0) ≠ (deg p1, ord p1)   (deg = largest, ord = smallest z-exponent).

Examples: 1+w+z, 1+u1w+z, c0 + c1 w + c2 z (c_i ∈ K^×), u^a(c0+c2z) + c1 u^b w, 1+w+z^2,
z^5 + w. In R_{C2} we have dR_{C2} = (w + u^y ρ0)R_{C2}, with y = a-b and
ρ0 = p0 / p1(mu^{y}z) ∈ L2^×. The condition says (deg ρ0, ord_0 ρ0) ≠ (0,0). For d = 1+w+z,
y = 0 and ρ0 = 1+z.

* **Theorem 1 (finite codimension).** Let β be a ring automorphism of B with β(B_x) = B_{P^{-1}x}
  for all x. Every nonzero β-stable right ideal J of B has dim_{L2}(B/J) < ∞.
* **Lemma 2 (rank-one modules).** If V = ē L2 is a one-dimensional right B-module, ē u^x = ē λ_x,
  then deg λ_x = ord_0 λ_x = 0. If V is a one-dimensional right R_{C2}-module, ē w = ē ρ, then
  deg ρ = ord_0 ρ = 0.
* **Lemma 3 (regular lattices).** Let O be the local ring of L2 at z = ∞ (or at z = 0). Every
  finite-dimensional right R_{C2}-module V has an O-lattice Λ with U_x(Λ) = Λ for all x.
* **Theorem 4 (simplicity).** For d ∈ 𝒮 the R_{C2}-module M_2 := (R/dR)_{C2} is simple.
* **Corollary 5.** For d ∈ 𝒮, in particular d = 1+w+z, G(R/dR) holds. Hence S holds at d for every
  a ≠ 0 and every B.
* **Remark 6 (sharpness).** For d = w - 1 (that is, ρ0 = 1) the module M_2 has a one-dimensional
  quotient (the natural module L2), so it is not simple. The degree condition cannot simply be
  dropped from Theorem 4.

## 1. The module M_2 and β-stable right ideals

Let d ∈ 𝒮 and normalise dR_{C2} = (w + b)R_{C2} with b = u^y ρ0 ∈ B^×. Let e be the class of 1
in M_2 = R_{C2}/(w+b)R_{C2}. Then e w = -e b, and e w^{-1} = -e α(b)^{-1}, where α denotes
conjugation by w on B. So M_2 = eB. The map B → M_2, β' ↦ eβ', is injective: if
(w+b)r ∈ B with r = Σ_{n=m}^{m'} w^n r_n and r_m, r_{m'} ≠ 0, then (w+b)r has the nonzero
components w^{m'+1}r_{m'} and w^m α^{m}(b) r_m. These lie in different w-degrees, so the product
is not in B. Hence M_2 ≅ B as right B-modules.

The B-submodules are eJ for right ideals J of B. We have e j w = e w α^{-1}(j) = -e b α^{-1}(j),
and in the same way for w^{-1}. So eJ is an R_{C2}-submodule iff β(J) = J, where
β(c) := b α^{-1}(c) b^{-1}. (Here b α^{-1}(J) = β(J) b = β(J), because β(J) is a right ideal and
b is a unit.) Also β(u^x f) = u^y ρ0 u^{P^{-1}x} σ^{-1}(f) ρ0^{-1} u^{-y} ∈ B_{P^{-1}x}, so β is as
in Theorem 1. For d = 1+w+z this gives β(u^x) = u^{P^{-1}x}(1+mu^{P^{-1}x}z)/(1+z) (checked in
part C). The quotient M_2/eJ ≅ B/J is generated by v0 := ē and satisfies v0 w = -v0 u^y ρ0.

## 2. Proof of Theorem 1

For f = Σ u^x f_x ∈ B \ {0}, write supp f ⊂ Z^2 and NP(f) for its convex hull. For a primitive
η ∈ Z^2, the η-initial form in_η f is the sum of the terms with minimal η·x. Its support lies on
a lattice segment whose lattice length we call len_η(f); a single point has length 0. Put
ℓ_η(J) := min{len_η f : f ∈ J \ {0}}.

(i) *Finiteness.* Fix f0 ∈ J \ {0}. If ℓ_η(J) > 0, then len_η(f0) > 0, so the η-face of NP(f0) is
an edge. This happens for only finitely many primitive η.

(ii) *Invariance.* For f ∈ J, β(f) ∈ J and supp β(f) = P^{-1} supp f, because β maps each nonzero
homogeneous term to a nonzero homogeneous term. Since η·P^{-1}x = (P^{-T}η)·x, we get
in_η β(f) = β(in_{P^{-T}η} f). P^{-1} preserves lattice lengths, so len_η β(f) = len_{P^{-T}η}(f).
With β(J) = β^{-1}(J) = J this gives ℓ_η(J) = ℓ_{P^{-T}η}(J).

(iii) So E := {η : ℓ_η(J) > 0} is a finite P^{-T}-stable set of primitive vectors. Any η ∈ E then
satisfies P^{-kT}η = η for some k ≥ 1, so P^k has eigenvalue 1. This contradicts hyperbolicity.
Hence E = ∅. For every primitive η some f ∈ J has a monomial η-initial form. For irrational
directions every initial form is a monomial.

(iv) *Reduction.* For each η ∈ S^1 pick f_η ∈ J with in_η f_η = u^{a_η}c_η. Its gap
min_{y ∈ supp f_η, y ≠ a_η} η·(y - a_η) is positive and stays above half its value on an open
arc around η. By compactness there are finitely many f_1..f_k (with vertices a_i), δ > 0 and
D := max_i max_{y∈supp f_i}|y - a_i| such that: for every η ∈ S^1 some i has
η·(y - a_i) > δ for all y ∈ supp f_i \ {a_i}.

Let b' ∈ B and let x ∈ supp b' have maximal norm r > R0 := D^2/(2δ). Put η = -x/r and choose i
as above. With f_i = u^{a_i}c + (rest) and s := τ_{x-a_i}(c)^{-1} b'_x, the element
b' - f_i u^{x-a_i} s has no term at x. Its new terms sit at x' = x + y - a_i with
|x'|^2 = r^2 + 2x·(y - a_i) + |y - a_i|^2 < r^2 - 2δr + D^2 < r^2. Induction on (maximal norm,
number of support points of that norm) then shows that b' ≡ Σ_{|x|≤R0} u^x b''_x mod J. So the
classes of u^x with |x| ≤ R0 span B/J over L2. ∎

## 3. Proof of Lemma 2

(B-part) Commutativity of the action gives λ_x τ_x(λ_y) = λ_y τ_y(λ_x). The degree is additive and
τ-invariant, so n(x) := deg λ_x is a homomorphism. Leading coefficients satisfy
lc τ_x(f) = (mu^x)^{deg f} lc f. Comparing leading coefficients gives mu^{n(y)x - n(x)y} = 1.
Since mu1 and mu2 are multiplicatively independent, n(y)x = n(x)y in Z^2. Taking x = e1, y = e2
gives n = 0. The proof for ord_0, with lowest coefficients, is the same.

(R_{C2}-part) We have ē u^x w = ē ρ σ^{-1}(λ_x) and ē w u^{P^{-1}x} = ē λ_{P^{-1}x} τ_{P^{-1}x}(ρ).
Since u^x w = w u^{P^{-1}x}, setting y = P^{-1}x gives

  ρ · σ^{-1}(λ_{Py}) = λ_y · τ_y(ρ).                                                     (∗)

By the B-part, ℓ_y := λ_y(∞) ∈ K^× is defined, and y ↦ ℓ_y is a character. Since
τ_y(ρ)/ρ → mu^{c y} at ∞ with c = deg ρ (part E), (∗) at ∞ gives σ^{-1}(ℓ_{Py}) = ℓ_y mu^{cy}.
For η ∈ R^2 let ν_η be the monomial valuation of K: ν_η(Σ a_m mu^m) = min η·m. It is
multiplicative because initial forms multiply in F_p[mu^{±1}]. It satisfies
ν_η(σ^{-1} f) = ν_{P^{-T}η}(f). Put f(η) := (ν_η(ℓ_{e1}), ν_η(ℓ_{e2})). This f is continuous,
positively homogeneous and linear on the cones of a complete rational fan, and ν_η(ℓ_y) = ⟨f(η),y⟩.
The relation becomes P^T f(Qη) = f(η) + cη with Q = P^{-T}, and iterating it gives
(P^T)^k f(Q^kη) = f(η) + kcη. Take k ∈ {1,2} such that Q^k has a positive eigenvalue of modulus
> 1. Its eigenray is irrational, so it lies in the interior of a fan cone σ0 on which f = M is
linear. A thin cone N ⊂ σ0 around the ray satisfies Q^kN ⊆ N. On the open set N we get
(P^T)^k M (P^T)^{-k} = M + kcI, and taking traces gives 2kc = 0, so c = 0 (part F). At z = 0 the
same argument with χ_y = λ_y(0) and c_0 = ord_0 ρ gives c_0 = 0. ∎

## 4. Proof of Lemma 3

Fix an L2-basis E of V, with U_x(E) = E A_x and W(E) = E C. Then A_{x+y} = A_y τ_y(A_x) and
A_{P^{-1}x} = C σ^{-1}(A_x) τ_{P^{-1}x}(C)^{-1}. Since τ and σ preserve ord := ord_∞ (resp. ord_0),
the function h(x) := -ord A_x is subadditive. Also h(x) + h(-x) ≥ h(0) = 0, and
|h(P^{-1}x) - h(x)| is bounded. So g(x) := lim_k h(kx)/k exists and is finite, sublinear and
P-invariant. It is basis-independent, since a change of basis alters h by a bounded amount.
Extended to R^2 it satisfies |g(v)| ≤ L|v|_1, so it is Lipschitz and continuous. For an eigenvector
a of P with |eigenvalue| < 1 we get |g(±a)| = |g(±P^k a)| → 0. Likewise g(±b) = 0 for the
expanding eigenvector b, using P^{-k}. Then g(x) ≤ g(αa) + g(βb) = 0 and g(x) ≥ -g(-x) ≥ 0, so
g ≡ 0.

*U_1-step.* Take Λ0 = E O^n and Λ_k := Σ_{j=0}^k U_1^j(Λ0). Then Λ_{k+1} = Λ0 + U_1(Λ_k). U_1
is τ-semilinear and τ(O) = O, so U_1 induces a length-preserving surjection
Λ_{k+1}/Λ_k → Λ_{k+2}/Λ_{k+1}. The lengths ℓ_k are therefore non-increasing and eventually
constant, say equal to ℓ. Since g(e1) = 0, for every ε > 0 we have Λ_k ⊆ Λ0 t^{-(εk+c_ε)}, so
ℓ(k - k0) ≤ n(εk + c_ε). Hence ℓ = 0, so Λ^+ := Λ_{k0} is a lattice with U_1Λ^+ ⊆ Λ^+. The
index of U_1Λ^+ in Λ^+ is ord det A', where A' is the matrix of U_1 in an O-basis of Λ^+. Now
det A' is the λ_{e1} of the one-dimensional B-module Λ^nV, and its order is 0 by Lemma 2. So
U_1Λ^+ = Λ^+.

*U_2-step.* Repeat with Λ1 := Λ^+ and U_2. Every U_2^jΛ1 is U_1-invariant, because U_1 and U_2
commute. So the stable lattice Λ obtained satisfies U_1Λ = Λ and U_2Λ = Λ. ∎

(Λ^nV with U_x^∧ and W^∧ is a one-dimensional R_{C2}-module: the defining relations are functorial
for semilinear maps. Its ρ is det C.)

## 5. Proof of Theorem 4 and Corollary 5

Let J be a β-stable right ideal with 0 ≠ J ≠ B. By Theorem 1, V := B/J ≅ M_2/eJ is a nonzero
finite-dimensional R_{C2}-module, V = v0B, and v0 w = -v0 u^y ρ0. Let O = O_∞ and
t = z^{-1}. By Lemma 3 there is a U-stable lattice Λ. Then v0 ∈ Λt^{-m} for some m, and
Λ t^{-m} is U-stable, so

  Λ_v := Σ_x v0 u^x O ⊆ Λ t^{-m}

is finitely generated and torsion-free over the DVR O. It spans V because V = v0 B. So Λ_v is a
lattice of rank n = dim V. Also

  W(v0 u^x) = v0 w u^{P^{-1}x} = -v0 u^{y+P^{-1}x} τ_{P^{-1}x}(ρ0),   τ(ρ0) ∈ t^{-c} O^×,
  c = deg ρ0,

and y + P^{-1}x runs over Z^2. Hence W(Λ_v) = Λ_v t^{-c}. For an O-basis E of Λ_v, W(E) = E C
with t^cC ∈ GL_n(O), so deg det C = nc. Lemma 2 applied to Λ^nV gives deg det C = 0, so c = 0.
The same argument at z = 0, with O_0 and Lemma 3 at 0, gives ord_0 ρ0 = 0. This contradicts
d ∈ 𝒮. So the only β-stable right ideals are 0 and B, and M_2 ≠ 0 is simple. ∎

*Corollary 5.* R/dR is finitely generated and Goldie-torsion (R_P is a Noetherian domain, d ≠ 0),
and (R/dR)_{C2} = M_2 has length 1. Theorem A of W6-H, C2 version (audit PASS), gives G(R/dR).
W3 Proposition 6 (PASS) then gives S at d for all a ≠ 0 and all B. Units on either side do not
change R/dR up to isomorphism. ∎

*Remark 6.* L2 is a right R_{C2}-module via ℓ·(f u_γ) = γ^{-1}(ℓ f) (checked in part G), and
1·(w - 1) = 0. So L2 is a one-dimensional quotient of (R/(w-1)R)_{C2}. There ρ0 = 1 and the
argument above gives no contradiction, as it should.

## 6. What is not covered (first gap)

Theorem 4 needs both w-extreme coefficients of d (in R_{C2} = B[w^{±1};α]) to be units of B, and
w-length 1. For a general case-(P) anchor, for example d = c0 + c1 w + c2 z with c_i ∈ C1 not
monomials, one of these fails:

* If an extreme coefficient is a non-unit of B, then M_2 is not finitely generated over B, and
  Theorem 1 does not apply.
* For w-length r ≥ 2 with unit ends, M_2 ≅ B^r. Then two things are missing. (a) A rank and
  Dieudonné-determinant version of Theorem 1 for Φ-stable submodules of B^r. (b) A lattice with
  W(Λ) = Λt^{-s}, which needs a pure nonzero ∞- or 0-slope of d in w. Neither is done here.

Lemmas 2 and 3 hold for every finite-dimensional R_{C2}-module and are reusable.
