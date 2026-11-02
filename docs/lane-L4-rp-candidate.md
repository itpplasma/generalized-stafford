# Lane L4: finite-centre candidate catalogue and the class-N ring R_P

Wave-1 lane evidence (task L4-integral-falsifier), 1 November 2026. Mode FALSIFY.
No counterexample to S or G2 was found. Subsequent audited work proves S at
`w-1` and every other finite-T anchor, with arbitrary nonzero tail and
offset: see [the difference-source producer](lane-L4c-difference-generic-source.md).
The catalogue and bounded controls below retain their original scopes. Independent proof-audit (candidate sha256
d6e51d82...dbe) verdicts and repairs, which take precedence over the worker text below:

- **Catalogue (Section 1): PASS.** Skew polynomial / Laurent rings over division
  rings have length(R/dR) <= deg d (covered by the semilocal-head producer when
  simple; D[x;s] is never simple); K[x;delta] in characteristic p is commutative or
  has infinite centre; crossed products F_q*G with G infinite polycyclic-by-finite
  are never simple (this includes quantum tori and twisted group algebras over
  finite fields); finite-image field crossed products have infinite centre. The
  claim that 'class N' is the only uncovered field-crossed-product territory is
  proved only for polycyclic-by-finite G.
- **R_P (Section 2): REPAIR applied here.** R_P is a simple right and left
  Noetherian domain with centre F_p and Kdim <= 4. The worker's step 'the
  degree-1 component forces F = K, G' = G' is FALSE (F = F_p(mu1^2, mu2^2) gives
  another presentation). Replacement, **Lemma R**: every division subring of R_P
  lies in K (nonzero elements are trivial units k·u_g, and 1 + k·u_g is not a unit
  for g != 1); in any crossed-product presentation F*G' the induced map G' -> G is
  onto and an element over u acts trivially on F, so no presentation has a
  faithful action. This excludes PR-7 Theorem 1, PR-8, PR-18 and PR-19 for all
  presentations; PR-7 Theorem 2 is excluded for every strong grading since
  C_R(F) ⊇ C_R(K) = T ⊋ F. PR-9 at d = w+1 is excluded (orbits of points over the
  algebraic closure closed under P and Frobenius; comaximality by the
  Nullstellensatz). Exclusion from PR-5/PR-14 only because they need an infinite
  central field. NOT excluded: PR-6, PR-10, PR-11, PR-12, PR-20, PR-21, PR-22, PR-25.
- **Lemma 3.1 (exact reduction for anchors w-1 in T[w^±;alpha]): PASS** for any T, alpha.
- **Lemma 4.1 (point-module obstruction): REPAIR.** Valid for H in T, or H in
  C[w^±] with p = 2; the general criterion wrongly assumes (λe_0)H = λ(e_0H) for
  H containing w. The drawn consequences (z-free H, H = c + z^l, H = mu1 + z
  obstructed; mu1·z + z^2 escapes) stand. 'Not uniform in H' is trivial and does
  not exclude an H-dependent family of obstructions.
- **Certificates: PASS**, independently verified without the worker's ring code:
  `python3 -I research/lane_L4/check_rp_certificates_independent.py
  research/lane_L4/certificate_C_anchor.json research/lane_L4/certificate_w_anchor.json`
  (C-anchor d = 1+u+v, a = u+1, B in {0,u}, H = z+z^2; w-anchor d = w+1, a = u+1,
  H = mu1+z). Grid hits and K-linear screens were not re-verified and are heuristic.
- **Remark 3.3 (finite return): PASS** as a complete proof for d = 1+u+v,
  a = u+1 and every B in C, in any characteristic, with H = z+z^3+z^9; these are
  controls for the quantum finite-return producer, not progress on general inputs.

---

# L4 integral falsifier: candidate catalogue, the candidate R_P, exact reductions

Conventions as in PLAN.md section 1 (right modules, two-sided regular, order kept).
Status words: PROVED (complete argument here), SKETCH (argument given, not audited),
HEURISTIC (computational evidence only).

## 1. Catalogue of finite-centre / outside-producer candidates

| # | Class | Simple? | Right Noeth.? | Verdict | Status |
|---|---|---|---|---|---|
| K1 | D[x;s,d], D[x,x^-1;s] over any division ring D, s an automorphism | sometimes | yes (right PID) | every R/dR has finite length (<= deg d); covered by the finite-length / semilocal-head producer (PR-9) whenever simple. Not a candidate | PROVED (1.1) |
| K2 | D[x;s] with s non-surjective | no (x generates a proper ideal) | not in general | excluded | PROVED (1.1) |
| K3 | K[x;delta], K a field of char p | iff delta not algebraic | yes | K finite => delta=0 => not simple. K infinite => K^p is central and infinite; Kdim 1. Covered (Theorem A or K1) | PROVED (1.2) |
| K4 | D[x;delta], D division, char p | sometimes | yes | Kdim 1, finite-length quotients: covered by K1-type argument | PROVED (1.1) |
| K5 | Crossed products F_q * G (finite coefficient field; includes all twisted group algebras and quantum tori over F_q), G polycyclic-by-finite infinite | NEVER | yes | excluded | PROVED (1.3) |
| K6 | Field crossed products K*G, G polycyclic-by-finite, image of G in Aut(K) finite, K infinite | possible | yes | K^G central and infinite, Kdim <= h(G) finite: Theorem A (G0) | PROVED (1.4) |
| K7 | K*G with faithful action | | | PR-7 (control) | (existing) |
| K8 | **K*G with infinite image AND nontrivial kernel ("nonfaithful class N")** | possible | yes | **genuine C-fin territory**: finite centre possible, finite delta. Explicit member R_P below, proved simple, Noetherian, centre F_p, outside PR-7 (both theorems), PR-8, PR-9 (at d=w+1), Theorem A, filtered producers | PROVED (section 2) |
| K9 | char-p Weyl / enveloping algebras | no (finite over centre) | yes | excluded | classical |
| K10 | Lorenz non-Morita-domain orders, Cohn semifirs / Jategaonkar right PBDs | ? | ? | not analysed computationally in this cycle (E8, E5 rows stay OU) | none |

### 1.1 One-variable skew polynomial rings over division rings
Let s be an automorphism of D. Right division with remainder holds in D[x;s,d]
(leading coefficient of g q is g_n s^n(q_k), solvable for q_k since s is onto), so
every right ideal is principal and generated by an element of least degree. Right
ideals between dR and R are gR with d in gR, so d = g h and deg g <= deg d; a strict
chain dR < g_1R < g_2R < ... < R has strictly decreasing deg g_i. Hence length(R/dR)
<= deg d. Finite length is a special case of the semilocal-head producer (PR-9, and
Stafford's Kdim-1 case). The Laurent version is identical (normalize the lowest
term to degree 0). If s is not onto, the ideal generated by x consists of elements
with zero constant term (x a = s(a) x), so D[x;s] is not simple.

### 1.2 Differential polynomial rings over fields in characteristic p
delta(a^p) = p a^(p-1) delta(a) = 0, and x a^p = a^p x + delta(a^p) = a^p x, so K^p
lies in Z(K[x;delta]). If K is finite, K = K^p and delta(K) = delta(K^p) = 0, so the
ring is the commutative K[x], not simple. If K is infinite, K^p is infinite and
central; the ring is a PID (Kdim 1), covered by Theorem A and by 1.1.

### 1.3 Crossed products over a finite field are never simple
Let R = F_q *_{s,c} G with G infinite polycyclic-by-finite.
(a) G has a nontrivial normal free abelian subgroup A: take a characteristic
poly-(infinite cyclic) subgroup N of finite index; its last nontrivial derived term
is abelian, finitely generated, torsion-free, characteristic in N, hence normal in G.
(b) The kernel N_0 of G -> Aut(F_q) has finite index; A_1 = A cap N_0 is nontrivial,
free abelian, normal. The commutator form beta(x,y) = u_x u_y u_x^-1 u_y^-1 on A_1
takes values in F_q^* (roots of unity of order dividing q-1). Put A' = {x^(q-1)}:
characteristic in A_1, hence normal in G, nontrivial, and beta(x^(q-1),y^(q-1)) =
beta(x,y)^((q-1)^2) = 1. So L = F_q*A' is a commutative twisted group algebra of a
free abelian group of rank r >= 1, hence a Laurent polynomial ring over F_q
(products of basis units commute and give a multiplicative K-basis).
(c) Conjugation by each u_g is a ring automorphism of L. Ring automorphisms map
maximal ideals with residue field F_q to such ideals; there are exactly (q-1)^r of
them (F_q-points of the torus), at least one (augmentation). Their intersection I is
a nonzero proper G-stable ideal of L. Since R is a free left L-module on coset
representatives of A' and I is G-stable, IR = sum I u_g is a proper nonzero
two-sided ideal. QED. (If G is finite, R is finite, so regular elements are units.)
This excludes quantum tori, twisted group algebras and all crossed products of
finite fields by polycyclic-by-finite groups as candidates.

### 1.4 Finite image means infinite centre
If the image of G in Aut(K) is finite and K is infinite, K^G is infinite (Artin)
and every k in K^G commutes with K and with each u_g, so Z(R) is infinite; Kdim R <=
h(G) < infinity (iterated skew-Laurent bound) so every regular d has finite integer
delta and Theorem A applies.

## 2. The candidate R_P (class N)

Fix a prime p and P in GL_2(Z) hyperbolic (no eigenvalue a root of unity); scripts
use p=2, P=[[2,1],[1,1]] (columns P e1=(2,1), P e2=(1,1)). Let Gfull be the group
with normal forms mu^m u^x z^l w^n (m,x in Z^2; l,n in Z) and law

    (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n'),

i.e. u=(u1,u2), mu=(mu1,mu2) commute; z u^y z^-1 = mu^y u^y; mu central in
<mu,u,z>; w u^x w^-1 = u^(Px), w mu^m w^-1 = mu^(Pm), w z = z w. Associativity is
machine-checked (ring_rp.selftest). Lambda = <mu> is normal; S = F_p[Lambda]\{0} is a
two-sided Ore set (each group element conjugates S onto S and F_p[Lambda] is
commutative: for r = sum c_g g put s' = prod_g (g s g^-1); then s' r = r' s).
R_P := F_p[Gfull] S^-1 = K * G, K = F_p(mu1,mu2), G = Gfull/Lambda = Z^3 x Z.
T := K-span of u^x z^l (a quantum torus over K, K central in T); C := K[u^+-1,v^+-1];
alpha := conjugation by w, theta := conjugation by z; sigma := alpha|K (mu -> mu^P).

**(P1) Noetherian, domain.** F_p[Gfull] is Noetherian on both sides (Hall; Gfull is
polycyclic); Ore localization preserves this. G is poly-Z hence orderable, so K*G is
a domain (unique products); every nonzero element is regular; units are k*g only.

**(P2) Simple.** Let I != 0 be an ideal, x in I of minimal support, normalized to
coefficient 1 at the identity. For k in K, kx - xk has smaller support, so it is 0:
every g in supp x acts trivially on K, i.e. g in N = <u,v,z> (w^n acts on K by
mu -> mu^(P^n), nontrivial for n != 0). For h in N, u_h x u_h^-1 - x has smaller
support (N abelian modulo Lambda), forcing beta(h,g) = 1 for all h in N, g in supp x,
where beta(u,v)=1, beta(z,u)=mu1, beta(z,v)=mu2. For g = u^i v^j z^l:
beta(g,z) = mu1^-i mu2^-j and beta(g,u) = mu1^(-l)... so i=j=l=0. Hence x = 1 in I.

**(P3) Centre = F_p.** A central c = sum k_g g commutes with K, so supp c lies in N;
commuting with u,v forces z-degree 0 (mu^l != 1); commuting with z forces x = 0; so
c in K, and c is fixed by sigma. K^sigma = F_p: if f = P1/P2 in lowest terms in the
UFD F_p[mu^+-1] is sigma-fixed, sigma(P1) = (unit) P1, so the Newton polygon of P1
is mapped by P onto a translate of itself; P permutes its finitely many edge vectors,
so some power of P fixes an edge vector, impossible for hyperbolic P unless the
polygon is a point; then f is a monomial mu^m with Pm = m, so m = 0.

**(P4) Dimensions.** Kdim R_P <= h(G) = 4 (K*G with G poly-Z: iterated skew-Laurent
extensions raise Kdim by at most 1). So delta is a finite integer for every d: the
cell is C-fin (P-C1), not D-inf. T is simple (radical of beta trivial, same proof as
P2), has infinite centre K, and contains the commutative Laurent ring C.

**(P5) Outside the producers.**
- Theorem A / PR-1..PR-5: centre F_p, no infinite central subfield.
- PR-7 Theorem 1: every field-crossed-product presentation R = F*G' is K*G (units
  are k g, so F consists of units closed under addition, F subset K, and the degree-1
  component forces F = K, G' = G); the action of G on K has kernel N != 1.
- PR-7 Theorem 2: C_R(K) = T != K.
- PR-8: a division subring consists of units, hence lies in K, so the only
  division-coefficient presentation is again K*G with nonfaithful action; also
  Frac(T) is infinite over K.
- PR-9 at d = w+1: R/(w+1)R restricted to T is T_T with w acting by alpha^-1. For
  each finite alpha-orbit O of torsion points (zeta1,zeta2) in (F_p-bar^*)^2 (finite
  sets of N-torsion points are alpha-stable; infinitely many orbits), J_O = ideal of
  O in C is alpha-stable, and J_O T = sum_l z^l theta^-l(J_O) is an R-submodule
  (alpha, theta commute). A simple quotient S_O of R/J_OT has C-support inside
  union_l theta^-l(O) = {mu^-l zeta}; these sets are disjoint for distinct O (mu is
  transcendental over F_p-bar). So R/(w+1)R has infinitely many pairwise
  non-isomorphic simple quotients and its head is not of finite length.
- PR-6 (finite stages, Ore localization of a covered simple ring), PR-11 (tensor),
  PR-10/12 (corner, geometric families): no presentation of R_P of these shapes is
  known to me; I did NOT prove that none exists.

## 3. Exact reduction for anchors d = w - 1 (any skew Laurent ring)

Let R = T[w^+-1; alpha] (t w = w alpha^-1(t)), pi: R -> T, pi(sum w^n t_n) = sum t_n.
pi is right T-linear, surjective, ker pi = (w-1)R, and pi(r w) = alpha^-1(pi(r)).

**Lemma 3.1.** For f in R put phi = pi(f) and m = alpha^-1(phi) - phi. TFAE:
(i) 1 in (w-1)R + f(w-1)R; (ii) sum_j alpha^j(m) T = T;
(iii) there are finitely many s_j in T with sum_j s_j = 0 and sum_j alpha^j(phi) s_j = 1.
Proof. R/(w-1)R = T with t.w = alpha^-1(t); the class of f(w-1) is m, and the
R-submodule it generates is sum_j m.w^(-j) T = sum_j alpha^j(m) T. (ii)<=>(iii):
alpha^j(m) = phi_(j-1) - phi_j (phi_j := alpha^j(phi)), and
sum_j (phi_(j-1) - phi_j) t_j = sum_j phi_j (t_(j+1) - t_j); finitely supported
differences are exactly finitely supported sequences with sum 0. QED.
For B in R and a in T: pi(B + Ha) ranges over pi(B) + T a.
Explicit certificate: if sum_j alpha^j(m) t_j = s (s a unit), then
V = sum_j w^-j t_j gives pi(f(w-1)V) = s and f(w-1)V - s = (w-1)U, U computed by
left division (t_reduced.left_divide_by_wplus1); then 1 = d(-U s^-1) + f d (V s^-1).

**Lemma 3.2 (equivariant-point obstruction, explains the bounded failures).**
In R_P, the points Q_k = (mu1^-k, mu2^-k) satisfy ev_Qk o alpha = sigma o ev_Qk on C.
If phi in C (no z) and ev_Q(phi) in K^sigma = F_p for some alpha-equivariant point Q,
then every alpha^j(m) vanishes at Q, so (ii) fails. In particular every f with
pi(f) in F_p[u^+-1,v^+-1] fails at d = w-1 (ev_Q0 gives a value in F_p), and every
f with pi(f) = z^l c a, c in C, fails when a vanishes at Q_0 (the z^l factors out on
the left, all alpha^j(c a) lie in the alpha-stable ideal of Q_0). Proof: immediate
from ev_Q(alpha^j(m)) = sigma^j(sigma^-1(ev_Q phi) - ev_Q phi) = 0.
So escaping requires (a) coefficients in K \ F_p (non-central in R, central in T) and
(b) at least two z-degrees when the tail vanishes at an equivariant point. The
point-module computation (Y = sum K e_k, e_k.c = ev_Qk(c) e_k, e_k.z = e_(k-1),
e_k.w = sigma^-1-twist) shows that phi = (c0 + z c1) a with generic c0,c1 in K
escapes every obstruction of this point-module type; and the exact certificate in
certificate_w_anchor.json confirms that H = mu1 + z works for a = u+1.

**Remark 3.3 (coefficient anchors and tails, via finite return).** If d, a, B lie in C,
then Bd = dB lies in dR and Had = Hda, so S at (d,a,B) follows from the finite-return
lemma (docs/quantum-finite-return.md section 1, t = z, sigma = theta) applied to the
single element d' = da, once |Z_m(da)| is bounded. For d = 1+u+v, a = u+1 (p = 2):
if m contains d, theta^r(da) in m needs theta^r(d) in m (<= 2 values of r: three
equations 1 + mu1^r U + mu2^r V = 0 at distinct r have a nonvanishing 3x3 determinant
in the independent mu1, mu2) or theta^r(a) in m (mu1^r U = 1, at most one r); if m
contains a (U = 1), theta^r(a) in m forces r = 0 and theta^r(d) in m determines
V = (1+mu1^r)/mu2^r, injective in r. So |Z_m| <= 3 and H = z + z^3 + z^9 works.
(SKETCH: relies on the imported lemma, whose own review level is as recorded in the
repository.) The exact certificate in certificate_C_anchor.json uses H = z + z^2.

## 4. The point-module invariant (Lemma 4.1)

Y = prod_k K e_k with e_k.c = ev_Qk(c) e_k (c in C), e_k.z = e_(k-1),
(lambda e_k).w = sigma^-1(lambda) e_k is a right R_P-module (relations w lambda =
sigma(lambda) w, w u = u^(Pe1) w, z u = mu1 u z, wz = zw checked directly; the direct
sum is a submodule). If y != 0 in Y has yd = 0 and yfd = 0 then 1 is not in
dR + fdR (else y = y(dU + fdV) = 0). Exact consequences used in RESULT item 4:
- d = u+1: yd = 0 iff y in K e_0. For f = H(w+1): e_0 H = sum h_k e_k, and
  y f d = 0 iff lambda h_k in F_2 for all k != 0 (some lambda in K^*), i.e. iff the
  nonzero entries of (h_k)_{k != 0} are all equal. Thus H in R' = C[w^+-1] and
  H = mu1 + z fail; H = mu1 z + z^2 (entries mu1, 1) escapes.
- d, a, H in C: Had = dHa in dR, trivial failure (no module needed).
The invariant is non-additive and H-retaining; it is not uniform in H (a uniform
proper right ideal containing dR and Ha dR for all H would contain RadR = R).
