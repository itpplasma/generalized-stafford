# A transfinite testbed outside finite-stage transfer: T = C[theta;delta][x;delta']

Wave-5 lane evidence (task W5-T-uncovered-testbed), 1 November 2026. Independent
proof-audit (note sha256 3fee00f3...da055): PASS on every load-bearing scope
(Theorems 1.2-1.3 delta-simplicity and constants via Jacobi--Trudi; S and T; Theorem
4.1: the datum (x, theta, y_1) lies in no PR-6 eligible stage; (4.2) and Proposition
4.3; Lemma 5.2). Repairs: (i) Proposition 3.1 should state Z(R) = Q (filter by total
(theta,x)-degree; commuting with y_2 removes top terms containing theta, then y_1 gives
n c_{0n} = 0); this also closes Proposition 6.3's transcendence over the centre of R;
(ii) Theorem 5.3(b) works in S_D[p]: the top coefficient s_n Q_{b0}(x-bar) is nonzero
since S_D is a domain and x-bar is transcendental over Q; (iii) §0(E) overstates:
Proposition 6.3 refutes (Alg) only as a global hypothesis, not the merge route at the
X_g that arise; Proposition 6.1 needs the colon-transversality standing hypotheses.
Exclusions of PR-5/14/15 (via [MR] 6.5.6) and of ultraproducts rest on recollected
citations; Ore-localization, crossed-product and hidden Weyl presentations are not
excluded. Checker: `python3 -I research/lane_W5_T_check.py` (130 assertions).

---

# W5-T: a simple Noetherian ring with infinite centre outside the finite-stage producer, and what the transfinite mechanism sees there

Wave-5 lane W5-T-uncovered-testbed, mode DISCOVER, 1 November 2026. Written
proofs. Unaudited; self-audit only. Checker: `python3 -I check_W5T.py` (exact
arithmetic, 130 assertions; it supports, does not replace, the proofs).

Conventions: PLAN.md Section 1 and COMMON.md. Rings are unital; right modules;
dim/Kdim = right Gabriel--Rentschler dimension (deviation of the submodule
lattice). (F1): a strictly increasing map of posets from the submodule lattice
of N (or any poset) into that of M gives dev(source) <= Kdim M. [W4C] = 
docs/lane-W4-C-transfinite-testbed.md, [FD] = docs/finite-data-compression-2026-10-31.md,
[CLF] = docs/controlled-lifting-frontier.md §5.1, [CT] = colon transversality,
[L2b] = bilateral merge, [CCB] = coordinate-compression-boundaries.md.

## 0. Results

(A) **A concrete delta-simple non-locally-finite derivation on the Nagata
domain over Q (closes W4-C Q3 gap (i)).** Enumerate the Nagata variables
z_{m,j} as z_1, z_2, ... block by block and put y_i = 1+z_i, delta(y_i) = y_{i+1}.
Then C is delta-simple and C^delta = Q (Theorems 1.2, 1.3). The proof is a flow
argument: the delta-Taylor map at each maximal ideal is injective because the
truncated flow coordinates are algebraically independent, which reduces to the
Jacobi--Trudi evaluation det[1/(L+j-i)!] = f^{(L^N)}/(NL)! > 0.

(B) **The testbed T.** S = C[theta;delta] is a simple Noetherian domain with
centre Q and Kdim S = omega. Let epsilon = d/dz_1 on C and R = S[x;delta'] with
delta'|_C = epsilon, delta'(theta) = 0 (so R is the ring of differential
operators of C for the two commuting derivations delta, epsilon). R is a simple
right and left Noetherian domain with Q in its centre, R/xR is omega-critical
with delta(x) = Kdim(R/xR) = omega exactly, and Kdim R >= omega+1 (Section 3).

(C) **Non-coverage, proved.** No simple right Noetherian subring of R that
contains x, theta and y_1 has finite Kdim(A/xA) (Theorem 4.1). Hence the
datum (d,a,B) = (x, theta, y_1) lies in no eligible stage, and the finite-stage
local theorem of PR-6 does not apply to the anchor x. Theorem A and every
producer whose hypothesis bounds delta or Kdim R finitely are excluded; x does
not act locally nilpotently on R/xR. S at (T, x) is OPEN; its exact
reformulation is (4.2). The tail theta is settled for every offset
(Proposition 4.3), so T may still turn out covered by a new argument. This closes W4-C Q3 gaps (i), (ii), (iv), (v) in the
reverse direction (Section 4.3).

(D) **The Weyl control A_1(S) is outside PR-6 too, but degenerate.** The same
proof shows A_1(S) has data outside every eligible stage. Its explicit anchors of
dimension omega are covered by coefficient windows: x (PR-22), and also the
non-coordinate Galois-twisted anchor x^2 - y_1 (new Lemma 5.2/Theorem 5.3, no
dimension or centre hypothesis). In such coefficient-lattice modules the
transfinite merge is trivial: the window second source has I + gA_f = R, so
X_g = 0 (Proposition 6.1). Nothing extractable for E2.

(E) **In T the algebraic merge criterion cannot apply.** End_R(R/K) for every
cyclic quotient of R/xR is computed (Lemma 6.2). The omega-critical R/xR has a
proper cyclic quotient S/n_mS with an injective endomorphism transcendental over
the centre. So property (Alg) of [CT Thm 2.4] fails in T (Proposition 6.3). A
proof of S in T must use cokernel smallness of 1 + lambda phi-bar for infinitely
many lambda without algebraicity. Spectrally empty transcendental endomorphisms,
left multiplication by c with every c - mu a unit, show this is a genuinely
weaker condition (Remark 6.4). No counterexample to S is claimed.

## 1. The coefficient domain and the shift derivation

Notation of [CLF §5.1] over Q: P = Q[z_{m,j}: m >= 1, 1 <= j <= m],
p_m = (z_{m,1},...,z_{m,m}), E = P \ U_m p_m, C = E^{-1}P, n_m = p_mC. Enumerate
the variables block by block, z_1 = z_{1,1}, z_2 = z_{2,1}, z_3 = z_{2,2}, ...,
so block m is B_m = {m(m-1)/2+1, ..., m(m+1)/2} and B_1 = {1}. Put y_i = 1+z_i.

**Lemma 1.1 (recalled, [CLF §5.1], proved there over Q).** C is a Noetherian
domain. Its maximal ideals are exactly the n_m, and n_m ∩ P = p_m. Every nonzero
element lies in finitely many n_m. For c != 0, C/cC has finite classical (=GR)
dimension, and Kdim C = omega. Each y_i is a unit of C: modulo p_m it is 1 or
1 + z_i != 0.

Define delta on P by delta(y_i) = y_{i+1} (equivalently delta(z_i) = 1+z_{i+1});
it extends uniquely to C. delta^k(y_1) = y_{k+1}, so delta is not locally finite
on P or C.

**Lemma 1.2a (criterion).** C is delta-simple iff for every m and every nonzero
a in P some delta^k(a) lies outside p_m.

*Proof.* If a != 0 has all delta^k(a) in p_m, the ideal of C they generate is
nonzero, delta-stable, and inside n_m, so it is proper. Conversely let J be a
nonzero proper delta-stable ideal of C. Then J lies in some n_m (Lemma 1.1). A
nonzero p/e in J gives a = p in J ∩ P, and delta^k(a) lies in J ∩ P ⊆ n_m ∩ P = p_m
for all k. QED.

**Theorem 1.2.** C is delta-simple.

*Proof.* Fix m and a nonzero a in Q[y_1,...,y_N]. Let u_j (j not in B_m) be
independent indeterminates. Let psi: P -> Q[u] be the Q-algebra map with
psi(y_i) = 1 for i in B_m and psi(y_j) = u_j otherwise; psi kills p_m. In
characteristic 0, exp(t delta) = sum_k t^k delta^k/k! is a ring homomorphism
P -> P[[t]] (Leibniz). So psi(exp(t delta)(a)) = a(Y_1(t),...,Y_N(t)), where

    Y_i(t) = psi(exp(t delta) y_i) = sum_{k>=0} psi(y_{i+k}) t^k/k!   in Q[u][[t]].

If every delta^k(a) were in p_m, every t-coefficient on the left would vanish, so
a(Y(t)) = 0. We show Y_1,...,Y_N are algebraically independent over Q in the
domain Q[u][[t]], so a(Y) != 0, and Lemma 1.2a gives delta-simplicity.

Suppose not. Let F != 0 in Q[T_1..T_N] be of minimal degree with F(Y) = 0. Some
partial derivative of F is nonzero, of smaller degree, so the vector
v = (dF/dT_i (Y))_i is nonzero. Each d/du_j acts coefficientwise as a derivation
of Q[u][[t]], and applying it to F(Y) = 0 gives sum_i v_i dY_i/du_j = 0. Choose
L >= max(N, max B_m) and the N columns j = L+1, ..., L+N; they are not in B_m.
Since u_j occurs in Y_i exactly in the term u_j t^{j-i}/(j-i)!, we get
dY_i/du_j = t^{j-i}/(j-i)!. The determinant of this N x N block is

    t^{NL} det[1/(L+j'-i)!]_{i,j'=1..N} = t^{NL} s_{(L^N)}(exp) = t^{NL} f^{(L^N)}/(NL)! != 0,

by Jacobi--Trudi with the exponential specialization h_n -> 1/n!. Here f^lambda
counts standard Young tableaux; checker §1 verifies the value exactly for N <= 6.
Multiplying v by the adjugate gives v = 0, a contradiction. QED.

**Theorem 1.3.** C^delta = Q.

*Proof.* Let c = p/e be a constant with p, e in P. Then delta(p)e = p delta(e), so
exp(t delta) p · e = p · exp(t delta) e in P[[t]]: the map exp(t delta) is a ring
homomorphism fixing p/e after localization. Use psi with every psi(y_j) = u_j
free (no block fixed). Then G(T,T') = p(T)e(T') - p(T')e(T) vanishes at
(Y(t), Y(0)), where Y(0) = (u_1..u_N). The 2N x 2N Jacobian with respect to
u_1..u_N and u_{L+1}..u_{L+N} is block triangular, [[I,0],[*,J]], with J as
above. So the 2N series are algebraically independent and G = 0. Choose a
rational point T' with e(T') != 0. Then p = (p(T')/e(T'))e, so c is in Q. QED.

**Lemma 1.4 (delta-closure).** Every delta-stable subring C' of C with
Q ⊆ C' and y_1 in C' contains P. Hence C is a localization of C'. Every element
is u/e with u in C' and e in C' ∩ C^×. So, for every ideal J of C, J ∩ C'
generates J, and J -> J ∩ C' is strictly increasing.

*Proof.* We have y_{k+1} = delta^k(y_1) in C', so z_i = y_i - 1 is in C'. Thus
P ⊆ C' and E ⊆ C' ∩ C^×. For J ⊊ J' take c = p/e in J' \ J. Then p = ec lies in
J' ∩ C', and p is not in J. QED.

## 2. The simple ring S

S = C[theta;delta] with theta c = c theta + delta(c).

**Proposition 2.1.** S is a simple right and left Noetherian domain with
Z(S) = Q. Kdim S = omega, and S_S is omega-critical.

*Proof.* S is Noetherian: Hilbert basis theorem for Ore extensions
(McConnell--Robson 1.2.9), and C is Noetherian. It is a domain: leading
coefficients. Simplicity: let I be a nonzero ideal and n its least theta-degree.
The leading coefficients of degree-n elements, with 0, form an ideal of C, and it
is delta-stable: theta s - s theta has degree <= n and leading coefficient
delta(c_n). So some s = theta^n + lower lies in I. If n > 0, then s y_1 - y_1 s
has degree n-1 and leading coefficient n delta(y_1) = n y_2 != 0, a
contradiction. Thus I ∩ C != 0. This intersection is delta-stable, so it contains
1 (Theorem 1.2). Centre: an element sum c_i theta^i commuting with y_1 has
degree 0 by the same leading term. It lies in C and commutes with theta, so it
lies in C^delta = Q (Theorem 1.3). Dimension: [W4C Theorem 2] (audited; its
'Consequences' paragraph needs only that each C/cC has finite dimension, which
Lemma 1.1 gives) yields Kdim S = omega and S_S omega-critical. QED.

## 3. The testbed T

Let epsilon = d/dz_1 (= d/dy_1) on P, extended to C. Then [epsilon, delta] = 0.
On generators, epsilon(delta(y_i)) = epsilon(y_{i+1}) = 0 and
delta(epsilon(y_i)) = delta(0 or 1) = 0. Two derivations agreeing on
generators agree on P and on its localization C. Define delta' on S by
delta'|_C = epsilon and delta'(theta) = 0. This is consistent with
theta c - c theta = delta(c) exactly because [epsilon,delta] = 0. Put

    R := S[x; delta'],   x s = s x + delta'(s),

so x c = c x + dc/dz_1, x theta = theta x, theta c = c theta + delta(c).

**Proposition 3.1.** R is a simple right and left Noetherian domain, and Q lies
in its centre (so the centre is infinite).

*Proof.* R is a Noetherian domain as an Ore extension of one. delta' is outer.
If delta' = ad_s, then deg_theta s <= 1, because [s,c] has degree
deg s - 1 >= 1 otherwise, while epsilon(c) is in C. Writing s = s_0 + s_1 theta
gives s_1 delta(c) = epsilon(c) for all c in C. At c = y_1 this gives
s_1 = 1/y_2; at c = y_2 it gives y_3/y_2 = 0. That is false. Simplicity: let I
be a nonzero ideal and n its least x-degree. Leading coefficients form a nonzero
ideal of S, hence S, so r = x^n + r_{n-1}x^{n-1} + ... lies in I. If n >= 1, then
for s in S the element rs - sr has degree <= n-1 with x^{n-1}-coefficient
n delta'(s) + r_{n-1}s - s r_{n-1}. Minimality forces delta' = ad(-r_{n-1}/n),
which contradicts outerness. So I ∩ S != 0 and I = R. Q is central because R is
a Q-algebra. QED.

**Proposition 3.2 (the anchor x).** M := R/xR is isomorphic to S as a right
S-module, with x acting by m.x = -delta'(m). Its submodules are exactly the
delta'-stable right ideals of S. Moreover

    delta(x) = Kdim_R(R/xR) = omega,   R/xR is omega-critical,   Kdim R >= omega+1.

*Proof.* R = ⊕_i x^i S and xR = ⊕_{i>=1} x^i S, so M = S as a right S-module.
For s in S, sx = xs - delta'(s), which is -delta'(s) modulo xR. An R-submodule is
an S-submodule stable under x, that is, a right ideal N with delta'(N) ⊆ N.

Upper bound: the submodule lattice of M (and of each quotient M/N) is a subposet
of the right-ideal lattice of S (of S/N). By (F1), Kdim M <= Kdim S_S = omega
(Proposition 2.1). For N != 0, Kdim(M/N) <= Kdim_S(S/N) < omega, because S_S is
omega-critical. So M is omega-critical once Kdim M >= omega.

Lower bound: let C_♭ be the Nagata ring of the blocks m >= 2. That is,
P_♭ = Q[z_i : i >= 2], E_♭ = P_♭ \ U_{m>=2} p_m^♭ and C_♭ = E_♭^{-1}P_♭. The proof
of [CLF §5.1] applies verbatim: Kdim C_♭ = omega, and C_♭/z_{m,1}C_♭ has dimension
m-1. A nonzero e in E_♭ omits z_1, so it is not in p_1 = (z_1). It is not in p_m
for m >= 2 either, so E_♭ ⊆ E and C_♭ ⊆ C, inside ker epsilon.

Claim: aC ∩ C_♭ = a for every ideal a of C_♭. Let c be in C_♭ and e in E with
ec in a[z_1] ⊆ C_♭[z_1]. (C is the localization of C_♭[z_1] at E, since
P ⊆ C_♭[z_1] ⊆ C.) Write e = sum_k e_k z_1^k with e_k in P_♭. Then e_k c is in a
for all k. If all e_k lay in one maximal ideal p_m^♭C_♭ (m >= 2), then e would
lie in p_m, contradicting e in E. So the e_k generate C_♭ and c is in a. This
proves the claim.

For an ideal a of C_♭, the ideal aC is epsilon-stable, because
epsilon(a c) = a epsilon(c). So the right ideal aCS is delta'-stable:
delta'(bs) = epsilon(b)s + b delta'(s). Also aCS ∩ C = aC: S = ⊕ Ctheta^i, and
JS ⊆ ⊕ Jtheta^i for any ideal J of C. Hence a -> aCS is a strictly increasing map
from the ideals of C_♭ into the submodules of M, and (F1) gives
Kdim M >= Kdim C_♭ = omega. Finally Kdim R >= delta(x) + 1 = omega+1 by
[W4C Theorem 1], easy half: x^iR/x^{i+1}R is isomorphic to R/xR. QED.

Also, x does not act locally nilpotently on M. z_1 - 1 is a unit of C (it is -1
modulo p_1 and nonzero modulo the other p_m). For v = (z_1-1)^{-1} in C ⊆ M,
v.x^m = (-1)^m epsilon^m(v) = m!(z_1-1)^{-m-1} != 0. So M is not in the
x-torsion category T_x of [CCB §1], and Kashiwara's equivalence does not apply to
the natural coordinate.

## 4. Non-coverage

### 4.1 Finite stages

**Theorem 4.1.** Let A ⊆ R be a subring that is simple and right Noetherian and
contains x, theta and y_1. Then Kdim_A(A/xA) >= omega. In particular A is not an
eligible stage ([FD §1]: some regular nonunit has infinite delta). So the datum

    (d, a, B) = (x, theta, y_1)    (anchor x, nonzero tail theta, offset y_1)

lies in no eligible stage. The same holds for every finite subset whose
generated subring contains x, theta, y_1.

*Proof.* (1) A has characteristic 0 and is simple, so its centre is a field
containing the image of Z. Nonzero central elements of a simple ring are units,
so Q ⊆ A. (2) C' := A ∩ C is a subring containing Q and y_1. It is
delta-stable: for c in C', delta(c) = theta c - c theta lies in A ∩ C. By
Lemma 1.4, P ⊆ C' and J -> J ∩ C' is strictly increasing on ideals of C.
(3) For an epsilon-stable ideal J of C, (JR + xR) ∩ C = J. Under M = S
(Proposition 3.2), (JR + xR)/xR is the R-submodule generated by J. That is the
least delta'-stable right ideal containing J, namely JS, and JS ∩ C = J.
(4) Define, for ideals a of C_♭, J_a = aC (epsilon-stable, J_a ∩ C_♭ = a) and

    Phi(a) = ((J_a ∩ C')A + xA)/xA,   a submodule of A/xA.

Phi is order-preserving. It is strict: if a ⊊ a', then J_a ⊊ J_a', and by (2)
there is u in (J_a' ∩ C') \ J_a. Then u is in Phi(a') (lifted). If it were in
(J_a ∩ C')A + xA ⊆ J_aR + xR, then (3) would put u in J_a, which is false.
(5) A is right Noetherian, so A/xA has a Krull dimension. By (F1) it is
>= Kdim C_♭ = omega. Finally, x is regular in the domain A and is not a unit of
R, hence not a unit of A. QED.

No Weyl coefficient extraction and no structure theorem for A are needed. The
proof uses only that theta in A makes A ∩ C delta-closed, that the
delta-closure of one variable is the whole polynomial ring (non-local-finiteness
of delta), and that the comparison (3) runs through R/xR.

### 4.2 The other producers, and the open target

| Producer (ledger) | Status at (T, d = x) | Reason |
| --- | --- | --- |
| Theorem A, PR-1, PR-3, PR-4, PR-13 | not applicable | delta(x) = omega. In a simple ring the intrinsic and ordinary dimensions agree ([FD §3]) |
| PR-2, Cor. B | not applicable | Kdim R >= omega+1 |
| PR-6 finite stages | not applicable | Theorem 4.1 |
| PR-6 ultraproducts | not applicable (countably incomplete ultrafilters) | R is countable, while such ultraproducts of infinite rings have cardinality >= 2^aleph_0 (Chang--Keisler, recollection). The construction is a closure of rings already satisfying (1) anyway |
| PR-5, PR-14, PR-15 (filtered) | not applicable | Such a filtration would give Kdim R <= Kdim gr < omega (McConnell--Robson 6.5.6, recollection) |
| PR-10 (corners) | vacuous | R is a domain, so its only idempotents are 0 and 1 |
| PR-16 (Kdim 1), PR-24 (Weyl A_n), PR-25 (singular anchors) | not applicable | dimension, ring, and regular anchor respectively |
| PR-22 (coordinate parents) | not applicable in the natural presentation | R is not presented as A_1(S'') or D_S, and x is not locally nilpotent on R/xR (§3). Hidden Weyl presentations are NOT excluded |
| PR-6 Ore localization, PR-7/8/17/18/19 (crossed products), PR-9 (semilocal head), PR-11/12 (tensor, geometric families), PR-20/21/23/26 | NOT excluded | hypotheses not tested here |

Exact form of S at (T, x). Write f = sum_i x^i f_i, so that q(f) = f_0. Then
q(fx) = q(f).x = -delta'(f_0). And the delta'-stable right ideal generated by u
is sum_{k>=0} delta'^k(u)S. Hence

    S holds at d = x  ⟺  for all a in R\{0} and m_0 in S there is h in S with
    sum_{k>=1} delta'^k(m_0 + h.a) S = S,                           (4.2)

where h.a is the action of a on M = S (h = q(H) ranges over all of S). This is
an equivalent restatement, not a premise. For a = 1, B = 0, the source H = z_1
already works, since 1 = x z_1 - z_1 x. The general case is OPEN.

**Proposition 4.3 (tail theta, every offset).** (4.2) holds for a = theta and
every m_0 in S. Hence S holds at (T, x) for a = theta and every B.

*Proof.* h.theta = h theta. Write m_0 = c_0 + m' theta with c_0 in C. Taking
h = -m' + w_1 with w_1 in C free gives v = m_0 + h theta = c_0 + w_1 theta.

Key lemma: if a right ideal W of S contains some theta + gamma with gamma in C,
then W ∩ C is a delta-stable ideal. For b in W ∩ C, both (theta+gamma)b and
b theta lie in W, and their difference is delta(b) + gamma b. Since gamma b is
in W, so is delta(b). By Theorem 1.2, W ∩ C is then 0 or C.

Case epsilon^k(c_0) != 0 for some k >= 2. Take w_1 = z_1. Then
delta'(v) = epsilon(c_0) + theta and delta'^k(v) = epsilon^k(c_0) for k >= 2, all
in W := sum_{k>=1} delta'^k(v)S. By the key lemma, W ∩ C is a nonzero
delta-stable ideal, so W = S.

Case epsilon^2(c_0) = 0. Take w_1 = z_1^3/6. Then delta'^3(v) = theta and
delta'^2(v) = z_1 theta. So W contains theta z_1 - z_1 theta = delta(z_1) = y_2,
a unit. QED.

The same elementary pattern settles further spot cases, for example a = z_2 with
m_0 = theta^5, using h = z_1 theta + z_1^2 theta/2. These use only that every
delta(z_i) = y_{i+1} is a unit and that the key lemma makes W ∩ C delta-stable.
So T may again turn out to be covered, by a new argument. (4.2) for general
a in R (positive x-degree, non-unit S-coefficients with z_1-poles) is OPEN.

### 4.3 Status of the W4-C Q3 gaps

(i) delta-simplicity of a non-locally-finite derivation on the Nagata domain:
closed (Theorem 1.2). (ii) Kdim Z >= Kdim(Z ∩ C): replaced by the sharper (and
proved) statement Kdim_A(A/xA) >= omega through the localization embedding
(Lemma 1.4, Theorem 4.1). (iv) 'a stage need not contain p or theta unless the
datum does': the datum now contains theta explicitly, and p is not needed.
(v) 'deviation >= omega of D unproved': closed via C = localization of C' and
the C_♭ embedding.

## 5. The Weyl control A_1(S), and a new coefficient-window lemma

Let R_1 = A_1(S) = S ⊗_Q A_1(Q), with [p,x] = 1 and x, p commuting with S.

**Proposition 5.1.** No simple right Noetherian subring A ⊆ R_1 containing
x, theta, y_1 has finite Kdim(A/xA). Hence the datum (x, theta, y_1) lies in no
eligible stage, and R_1 is outside the finite-stage producer, as is T.

*Proof.* As in Theorem 4.1, with R_1/xR_1 ≅ S[p] (submodules J'[p] for right
ideals J' of S, [L2b §5(d)]). For every ideal J of C, (JR_1 + xR_1) ∩ C = JS ∩ C = J,
so no epsilon-stability is needed. Use J -> ((J ∩ C')A + xA)/xA on all ideals of
C, together with Kdim C = omega. QED.

In R_1, however, d = x is covered by PR-22 (the window argument of [L2b §5(d)]).
Every Weyl coordinate of an S-algebra automorphism lies in the centralizer of S,
which is Z(S) ⊗ A_1(Q) = A_1(Q). The following lemma shows that coefficient
windows also cover anchors with no coordinate parent.

**Lemma 5.2 (coefficient-lattice anchors).** Let S' be a simple Q-algebra,
R' = A_1(S') and N = R'/xR' ≅ S'[p]. Let iota: R -> R' be an injective ring
homomorphism, and let M = iota^*N, the module N viewed over R. Suppose every
R-submodule of M is an R'-submodule. Then for every m in M and every nonzero t
in R there is h in M with (m + h.t)R = M. If M ≅ R/I, this is the fixed-I
theorem at I, with no dimension or centre hypothesis.

*Proof.* Write iota(t) = sum_{a,b} x^a p^b s_ab. Then
(sigma p^n).iota(t) = sum_c sigma P_c(n) p^{n+c}, where
P_c(n) = sum_{b-a=c} (n)_a s_ab and (n)_a is the falling factorial. Some
P_{c0} != 0, with a nonzero coefficient s* and 1 = sum_{i<=r} tau_i s* rho_i. Put

    h = sum_{i<=r} sum_{l=0}^{A} tau_i p^{n_il},

with A the maximal a, and distinct n_il in widely separated windows, disjoint
from the support of m. The coefficient of m + h.iota(t) at p^{n_il + c0} is
tau_i P_{c0}(n_il). The matrix [(n_il)_a]_{l,a} is invertible over Q, so each
tau_i s_{a,a+c0}, in particular tau_i s*, is a Q-combination of these
coefficients. Hence the coefficient right ideal contains
sum_i tau_i s* rho_i = 1. So m + h.iota(t) generates N over R'
(R'-submodules of N are J'[p]). The R-submodule it generates is an
R'-submodule by hypothesis, so it is N. Corrections are of the form h.t with h
arbitrary, because R -> M is onto. QED. (Checker §7: an exact toy instance over
M_2(Q) whose offset has proper content.)

**Theorem 5.3 (the Galois-twisted anchor x^2 - y_1).** In R_1 put d2 = x^2 - y_1.
Then: (a) Kdim(R_1/d2R_1) = omega, with lattice isomorphic to the right ideals of
S_D = D[theta; delta~], where D = C[xbar]/(xbar^2 - y_1) and
delta~(xbar) = y_2/(2 xbar). (b) No nonzero element of A_1(Q) acts locally
nilpotently on R_1/d2R_1, so d2 has no coordinate parent for any S-algebra
automorphism. (c) Nevertheless the fixed-I theorem holds at d2R_1, hence S at d2
for all a, B, by Lemma 5.2.

*Proof.* D is a domain because 1+z_1 is not a square in Frac C. It is finite
étale over C (2xbar is a unit, since xbar^2 = y_1), so delta extends uniquely to
delta~. D is delta~-simple: if a is a nonzero delta~-stable ideal and u != 0 is
in a, then the norm u·ubar lies in a ∩ C. So a ∩ C is a nonzero delta-stable
ideal of C, hence equal to C. Kdim D = omega: D = C ⊕ C xbar is free, so
JD ∩ C = J gives >= omega; D/a is finite over C/(a ∩ C), which has finite
dimension, so <= omega. So Proposition 2.1's proof and [W4C Thm 2]
give Kdim S_D = omega. Let R_D = A_1(S_D), which contains R_1. Define
sigma on R_D by sigma|_D = id, sigma(theta) = theta + delta~(xbar)p,
sigma(x) = x - xbar, sigma(p) = p. The defining relations are preserved:
[theta + delta~(xbar)p, x - xbar] = -delta~(xbar) + delta~(xbar)[p,x] = 0, and
the others are immediate. The inverse is given by the opposite signs, so sigma
is an automorphism with sigma(xR_D) = (x - xbar)R_D.

R_1 -> R_D/(x - xbar)R_D is onto, because xbar r ≡ x r. Its kernel is d2R_1:
(x - xbar)(a + xbar b) = (xa - y_1 b) + xbar(xb - a) lies in R_1 iff a = xb,
and then it equals d2 b. So M := R_1/d2R_1 ≅ iota^*N with N = R_D/xR_D ≅ S_D[p]
and iota = sigma^{-1}|_{R_1}. Explicitly, C and p act by right multiplication, x
acts as d/dp + rho_xbar, and theta acts as rho_theta - rho_{delta~ xbar} rho_p.

R-submodules are R_D-submodules. Let W = vR, and let b be the set of degree-0
elements of W. Then b is a right ideal of S_D: it is closed under C, under
xbar (s.x = s xbar on degree 0), and under theta
(s.theta' = s theta - s delta~(xbar) p with s delta~(xbar) in b already). Also
b[p] ⊆ W. The element iota(d2) = (x + xbar)^2 - y_1 acts as
d^2/dp^2 + 2 rho_xbar d/dp, lowering p-degree with top coefficient
2n s_n xbar (checker §6). n applications send s_n p^n + ... to
2^n n! s_n xbar^n in b, so s_n is in b. Induction puts every coefficient of v in
b. So W = b[p] = (content of v)[p], an R_D-submodule.

This gives (a) by (F1), using both inclusions of lattices, and gives (c) by
Lemma 5.2 applied to S_D, which is simple because D is delta~-simple. For (b):
the image of A_1(C) in M is D[p] with x = rho_xbar + d/dp. For q =
sum q_ab x^a p^b != 0 in A_1(Q) and v != 0 in Frac(D)[p], v.q has degree
deg v + b0 and leading coefficient Q_{b0}(xbar) lead(v). Here b0 is the maximal
b and Q_{b0} is a nonzero rational polynomial. This is nonzero because xbar is
transcendental over Q. So q acts injectively. QED.

The Euler anchor x p - alpha (alpha in Q \ Z) of [CCB §2] also lies in A_1(S).
Every submodule of its quotient ⊕_n e_n S is graded, because x p acts on e_n by
the distinct rationals alpha - n. Hence the submodules are ⊕ e_n J for right
ideals J of S, and windows apply. (Sketch only; not used.) **Lesson:** every
explicit omega-dimensional anchor of A_1(S) found here has a coefficient lattice
and is covered. The informative testbed is T, where M = (S, -delta') has no
Kashiwara description.

## 6. The transfinite mechanism

Notation of [L2b], [CT]: I = dR, datum (x', t), f = x' + Ht with residual
e >= 0, A_f = (I:f), g good if J + gA_f = R, X_g = R/K and phi_g as in
[L2b Thm 4.1].

**Proposition 6.1 (control: coefficient lattices).** In the situation of
Lemma 5.2, for every f with residual e >= 0 there is g in Rt with
I + gA_f = R. Such a g is good, Q_inf(f,g) = R, X_g = 0, and I + (f + lambda g)R = R
for every lambda != 0.

*Proof.* A_f contains a regular b, and tb != 0. Lemma 5.2 with offset 0 and tail
tb gives h with (h.tb)R = M, that is, I + HtbR = R for a lift H. Put g = Ht.
Then I + gA_f ⊇ I + gbR = R. [L2b Thm 2.1] gives I + f_lambda R ⊇ Q_inf ⊇ I + gA_f = R. QED.

So in the control the colon/bilateral machinery collapses onto 'S for the tail
tb', which is exactly the equivalence noted in [L2b §5]. No algebraic phi-bar
arises (X_g = 0), and there is no mechanism to extract. This confirms, with
proof, that A_1(S)-type anchors and the Galois-twisted d2 are uninformative for
E2.

**Lemma 6.2 (endomorphisms in T).** In T, for a delta'-stable right ideal
a ⊆ S, End_R(S/a) = {s in S : s a ⊆ a, delta'(s) in a}/a, acting by left
multiplication.

*Proof.* An R-endomorphism phi is S-linear, so phi(m) = s m with s = phi(1).
Commuting with x means s(-delta'(m)) ≡ -delta'(sm) = -delta'(s)m - s delta'(m)
mod a for all m, i.e. delta'(s)m in a for all m, i.e. delta'(s) in a (take
m = 1). Conversely such s define endomorphisms. QED.

**Proposition 6.3 ((Alg) fails in T).** For m >= 2, n_mS is a delta'-stable
right ideal, and S/n_mS is a proper nonzero cyclic quotient of the omega-critical
R/xR. Let c in C_♭ have transcendental image in C/n_m = K_m (for example
c = z_{m+1,1}). Then left multiplication by c is an injective R-endomorphism of
S/n_mS that is transcendental over Q = Z(S). So property (Alg) of
[CT Thm 2.4] fails for R, and that conditional class theorem cannot reach T.

*Proof.* n_m is generated by block-m variables, which epsilon kills, so n_m is
epsilon-stable and n_mS is delta'-stable. epsilon(c) = 0, and
c n_mS = n_m cS ⊆ n_mS, so Lemma 6.2 applies. S/n_mS = ⊕ (C/n_m)theta^i as a
left C-module, and left multiplication by c multiplies coefficients by the
image of c. For a nonzero rational polynomial pi, pi(c) is not in n_m, so pi(c)
acts injectively and nonzero. QED.

**Remark 6.4.** Algebraicity is not the right necessary condition. If c is in
C_♭ with c - mu a unit of C for every mu in Q (for example
c = z_{2,1} + z_{3,1}, which is nonzero modulo every p_m for every mu), then for
every epsilon-stable ideal b of C, left multiplication L_c on S/bS is an
R-endomorphism with 1 + lambda L_c invertible for every lambda. Its inverse is
L_{(1+lambda c)^{-1}}, and epsilon kills (1+lambda c)^{-1}. For b = n_m with
m >= 4, L_c is also transcendental over Q, as in Prop. 6.3. So in [CT Thm 2.2] the requirement
'coker(1 + lambda phi-bar) small for infinitely many lambda' can hold with
phi-bar transcendental. A counterexample to S in T would need, at a minimizer and
for every good g, coker(1 + lambda phi-bar_g) of dimension >= e for cofinitely
many lambda. Since End(S/a) in T consists of left multiplications by elements
s with sa ⊆ a and delta'(s) in a (Lemma 6.2), that means: the inducing element
has a 'cofinite cokernel spectrum' on X_g^{>e}. This is the precise target for a falsifier in T.

## 7. First gap and non-claims

FIRST GAP (positive direction): decide (4.2) in T for general tails. a = theta
is proved (Proposition 4.3); open are tails of positive x-degree and S-tails
with z_1-poles. Equivalently decide, for a minimizer at I = xR in T, whether
some good g has 1 + lambda phi-bar_g with cokernel of dimension < e for
infinitely many lambda. phi-bar_g is induced by left multiplication by an element
s with s K ⊆ K and delta'(s) in K, after the identification X_g ≅ S/K'
(Lemma 6.2).

NON-CLAIMS: no counterexample to S; S at (T, x) is not decided. Hidden Weyl or
crossed-product presentations of T are not excluded. PR-6 Ore localization,
PR-9, PR-11, PR-12, PR-20, PR-21, PR-23 and PR-26 are not excluded. The
cardinality and filtered-dimension citations are recollections. Theorem 5.3's
Euler remark is a sketch. Kdim R for T is only bounded below (omega+1).
