# Regular-point windows: S at the transfinite anchor d_2 and all rational Fuchsian anchors of T

Wave-9 lane evidence (task W9-T-two-chart-gluing), 2 November 2026. Independent
proof-audit (note sha256 a3f16b52...a889): Lemma 2.1 (Ostrowski/Kolchin-type algebraic
independence under (H_res)), Lemma 2.2 (stable submodules of unipotent Fuchsian
connections), Proposition 2.3 with Remark 2.4, Theorem 3.1 (regular-point coefficient
window: fixed-I with no Noetherian, dimension or centre-size hypothesis) and Theorem
4.1 (fixed-I and S at d_2 = x + z_2/(z_1-1) + z_3/(z_1-2) and at every
x + Σ beta_i/(z_1 - p_i), beta_i in C_b, distinct p_i in Q \ {0}) PASS; checker 42/42
re-run by the reviewer. Editorial: Prop. 5.1 for delta(d_2) = omega is audited in
docs/lane-W8-T-euler-window.md (not used in proofs); the two-chart gluing route is
SUPERSEDED, not refuted; the localization-extension remark is unaudited. Checker:
`python3 -I research/lane_W9_T_check.py` (~12 minutes).

---

# W9-T: fixed-I at the two-point Fuchsian anchor d_2 of T. One regular-point chart replaces the two-chart gluing

Wave-9 lane W9-T-two-chart-gluing, 2 November 2026. Modes: DISCOVER (FALSIFY branch not needed).
Written proofs with self-audit only; nothing here is independently audited.

Checker: `python3 -I check_W9T.py` (exact sympy arithmetic in T; two full S certificates at d_2,
module data cross-checked by an independent implementation; 42 checks, about 12 min). It supports the
proofs and does not replace them.

Conventions: PLAN.md Section 1 and COMMON.md. Right modules, products in the displayed order.
References: [W5T] = docs/lane-W5-T-transfinite-testbed.md, [W6T] = docs/lane-W6-T-localization-transfer.md
(audited, PR-33), [W8T] = wave8/T/W8-T-harder-testbed.md (under review; only its notation, its
Proposition 5.1 for delta(d_2) = omega, and its observations about d_2 are used, and none of them is
load-bearing for the theorems below).
Notation of T as in [W5T]/[W6T]/[W8T]: C = E^{-1}P (Nagata domain over Q, blocks p_m), delta(z_i) = 1+z_{i+1},
epsilon = d/dz_1, S = C[theta;delta], T = S[x;delta'], delta'|_C = epsilon, delta'(theta) = 0,
C_b = C ∩ ker epsilon, theta' = theta - (1+z_2)x, S_1 = C_b[theta';delta]. Fixed-I at dR means: for every f in R
and every 0 != t in R there is H in R with dR + (f+Ht)R = R.

## 0. Results

(A) **Fixed-I, hence S, holds at d_2 = x + z_2/(z_1-1) + z_3/(z_1-2) in T** (Theorem 4.1), for every offset and
every tail. More generally at every

    d = x + sum_{i=1}^s beta_i (z_1 - p_i)^{-1},   p_1,...,p_s in Q \ {0} distinct,  beta_1,...,beta_s in C_b arbitrary.

delta(d_2) = omega ([W8T] Prop. 5.1; not re-proved here and not used).

(B) **New producer: the regular-point window (Theorem 3.1).** Let S' be simple with Q central,
L = Q[z]_{(z)} (rational functions regular at z = 0), R_0 = (S' ⊗ L)[∂; d/dz]. Let g_1..g_s in L satisfy

    (H_res)  no nontrivial Q-linear combination of g_1, ..., g_s is the derivative of an element of Q(z)

(e.g. g_i = 1/(z - p_i), p_i distinct, nonzero), and let beta_1..beta_s in S' pairwise commute with each
ad_{beta_i} locally nilpotent on S'. Then fixed-I holds at dR_0 for d = ∂ + sum beta_i ⊗ g_i. No dimension,
centre-size or Noetherian hypothesis is used.

(C) **The key lemma replaces the global Euler grading** (Proposition 2.3): every submodule of R_0/dR_0 = S' ⊗ L
is J_0 ⊗ L with J_0 a right ideal of S' stable under left multiplication by every beta_i. Its proof uses formal
horizontal sections at the regular point z = 0 (unipotent monodromy, since the residues ad_{beta_i} are
nilpotent) and the algebraic independence of the logarithms ∫g_i over Q(z) (Lemma 2.1, a residue argument).
Consequently every Q-linear "coefficient" of a generator lies in J_0, and the window can be placed at
**regular** points c, where the leading Laurent coefficient is free of beta: no Hermite projectors and no
Lagrange interpolation are needed.

(D) **The two-chart gluing route is unnecessary, not defeated** (Section 5). z_1 - 1 and z_1 - 2 are already units
of T, so the "two Euler charts" are not localizations that separate the singular points; what d_2 lacked was a
replacement for the grading, which (C) supplies in one chart. (H_res) is necessary for (C) (Remark 2.4).

(E) **FALSIFY branch:** by (A) no invariant can obstruct every H at d_2; no counterexample.

## 1. The ring R_0 and the module M = R_0/dR_0

Let S' be a ring with Q ⊆ Z(S'). Put L = Q[z]_{(z)} ⊆ Q(z); it is a DVR with uniformizer z, L ⊆ Q[[z]] via Taylor
expansion at 0, and (z - c)^{-1} is in L for every c in Q \ {0}. Put A = S' ⊗_Q L (S' commutes with L) and
R_0 = A[∂; d/dz], so ∂a = a∂ + a' with a' = (id ⊗ d/dz)(a); S' commutes with ∂.

Fix gamma = sum_{i=1}^s beta_i ⊗ g_i in A and d = ∂ + gamma.

**Lemma 1.1.** R_0 = A ⊕ dR_0 as abelian groups. With q: R_0 -> M := R_0/dR_0 identified with A, the right
action is

    m·a = ma (a in A),      m·∂ = -D(m),   D(m) := m' + gamma m.

Submodules of M are exactly the right ideals J of A with D(J) ⊆ J, equivalently (for right ideals) with
Delta(J) ⊆ J where

    Delta(m) := m·(-∂ - gamma) = m' + [gamma, m],    Delta(s ⊗ f) = s ⊗ f' + sum_i [beta_i, s] ⊗ g_i f.

*Proof.* R_0 = ⊕_j ∂^j A (free right A-module; commutators lower ∂-degree). Induction on ∂-degree:
∂^j a = d ∂^{j-1} a - gamma ∂^{j-1} a gives R_0 = A + dR_0; d r has ∂-degree deg r + 1 >= 1 for r != 0, so
A ∩ dR_0 = 0. For m in A: m∂ = ∂m - m' = dm - gamma m - m', so q(m∂) = -(m' + gamma m). A and ∂ generate R_0,
so these formulas determine the action, and K ⊆ M is a submodule iff it is a right ideal of A closed under D.
Since m·gamma = m gamma, closure under D is equivalent to closure under Delta for right ideals. For s ⊗ f:
[gamma, s ⊗ f] = sum_i (beta_i s - s beta_i) ⊗ g_i f, because L is commutative and central in A. QED.

## 2. Unipotent Fuchsian classification

**Lemma 2.1 (independence of logarithms).** Let K be a field of characteristic 0, g_1..g_s in K[z]_{(z)} with
(H_res) over K, and l_i in zK[[z]] with l_i' = g_i. Then l_1..l_s are algebraically independent over K(z) inside
K((z)).

*Proof.* d/dz on K((z)) restricts to d/dz on K(z). Suppose the ideal of relations
{P in K(z)[X_1..X_s] : P(l) = 0} is nonzero. Order monomials by graded lex (a well-order) and pick P in it with
minimal leading monomial X^mu, normalized to leading coefficient 1. Put P~ = P^D + sum_i g_i ∂P/∂X_i, where P^D
applies d/dz to the coefficients. By the chain rule P~(l) = d/dz(P(l)) = 0. The coefficient of X^mu in P~ is
d/dz(1) = 0; every other monomial of P^D is below X^mu; every monomial of ∂P/∂X_i has total degree <= |mu| - 1,
hence is below X^mu. By minimality P~ = 0. If |mu| = 0 then P = 1 and P(l) = 1 != 0; so n := |mu| >= 1. Write P_n,
P_{n-1} for the homogeneous parts. Degree n of P~ = 0 gives P_n^D = 0, so P_n has coefficients in
ker(d/dz on K(z)) = K. Degree n-1 gives P_{n-1}^D + sum_i g_i ∂P_n/∂X_i = 0. As P_n != 0 has degree n >= 1 and
char K = 0, some ∂P_n/∂X_i != 0; pick a monomial X^nu of degree n-1 at which kappa_i := coefficient of X^nu in
∂P_n/∂X_i (in K) is nonzero for some i. Then d/dz(c_nu) = -sum_i kappa_i g_i with c_nu in K(z), contradicting
(H_res). QED.

For g_i = 1/(z - p_i) with p_i in K distinct, (H_res) holds: the Laurent expansion at p_j of a derivative f' of
f in K(z) has zero (z - p_j)^{-1}-coefficient, while that of sum kappa_i/(z - p_i) is kappa_j.

**Lemma 2.2 (classification).** Let K, g_i be as in Lemma 2.1 and L_K = K[z]_{(z)}. Let V be a finite-dimensional
K-space with pairwise commuting nilpotent endomorphisms N_1..N_s, and nabla = 1 ⊗ d/dz + sum_i N_i ⊗ g_i on V ⊗ L_K.
Let N ⊆ V ⊗ L_K be an L_K-submodule with nabla(N) ⊆ N. Then N = W ⊗ L_K with W = {w in V : w ⊗ 1 in N}, and
N_i W ⊆ W for all i.

*Proof.* Let l_i in zK[[z]] with l_i' = g_i, and Phi = exp(-sum_i N_i l_i), a polynomial in the commuting nilpotents
with coefficients in K[[z]], Phi(0) = id, Phi^{-1} = exp(sum N_i l_i). Since the N_i commute,
Phi' = -(sum N_i g_i) Phi, so nabla(Phi y) = Phi y' for y in V ⊗ K[[z]].

Step 1. N^ := K[[z]]·N ⊆ V ⊗ K[[z]] is nabla-stable (nabla(gn) = g'n + g nabla n). X := Phi^{-1} N^ is d/dz-stable.
Put W' = X(0) = {x(0) : x in X} = {n(0) : n in N} (Phi(0) = id). For x = sum x_k z^k in X, d^k x/dz^k is in X, so
k! x_k is in W'. Hence X ⊆ W' ⊗ K[[z]].

Step 2. For n in N, Phi^{-1} n = sum_alpha (N^alpha n) l^alpha / alpha! (finite sum over multi-indices) lies in
W' ⊗ K[[z]], and N^alpha n lies in V ⊗ K(z). Apply a basis of the dual of V/W': each component is a polynomial
relation over K(z) satisfied by l_1..l_s, hence trivial by Lemma 2.1. So N^alpha n is in W' ⊗ K(z) for every alpha;
alpha = 0 gives n in W' ⊗ K(z) ∩ V ⊗ L_K = W' ⊗ L_K. So N ⊆ W' ⊗ L_K.

Step 3. Pick n_1..n_r in N with n_j(0) a basis of W'. They are K(z)-independent (a relation sum r_j n_j = 0 can be
scaled by a power of z so that all r_j are in L_K and not all r_j(0) vanish; evaluate at 0). So they form a
K(z)-basis of W' ⊗ K(z). Step 2 with alpha = e_i gives N_i n_j in W' ⊗ K(z), hence N_i(W' ⊗ K(z)) ⊆ W' ⊗ K(z) and
N_i W' ⊆ W'. So W' ⊗ L_K is nabla-stable and Q := (W' ⊗ L_K)/N is a finitely generated L_K-module with a
connection; it is torsion since N ⊗ K(z) = W' ⊗ K(z). Its annihilator I is a nonzero ideal, and for f in I and
y in Q, 0 = nabla(fy) = f'y + f nabla(y) = f'y, so f' is in I. In the DVR L_K, I = z^k L_K, and k z^{k-1} in z^k L_K
forces k = 0. So Q = 0 and N = W' ⊗ L_K; then W = W'. QED.

**Proposition 2.3 (submodules of M).** In Section 1 assume moreover (H_res) for g_1..g_s, that the beta_i
pairwise commute, and that each ad_{beta_i} is locally nilpotent on S'. Then every submodule of M = A is
J = J_0 ⊗ L, where J_0 = {s in S' : s ⊗ 1 in J} is a right ideal of S' with beta_i J_0 ⊆ J_0 for all i. Conversely
every such J_0 ⊗ L is a submodule. Consequently, for v in A and every Q-linear lambda: L -> Q,

    (id ⊗ lambda)(v) lies in J(v)_0,   where J(v) = vR_0,

and vR_0 = M iff 1 is in J(v)_0.

*Proof.* Let J be a submodule and v in J, v = sum_k s_k ⊗ f_k. Let V ⊆ S' be the Q-span of all
ad_{beta_1}^{a_1} ... ad_{beta_s}^{a_s}(s_k); it is finite-dimensional (commuting, locally nilpotent operators)
and stable under every ad_{beta_i}, on which these act as commuting nilpotents. V ⊗ L ⊆ A (flatness over Q) is
Delta-stable, and Delta restricted to it is nabla of Lemma 2.2 with K = Q, N_i = ad_{beta_i}|_V (Lemma 1.1).
N := J ∩ (V ⊗ L) is an L-submodule (J is a right ideal, L ⊆ A central-commutative with S') and Delta-stable.
Lemma 2.2 gives N = W ⊗ L with W ⊆ J_0. So v in J_0 ⊗ L. Hence J ⊆ J_0 ⊗ L ⊆ J (the latter as J is a right
ideal). J_0 is a right ideal of S'. For j in J_0 run the same construction with v = j ⊗ 1: then
N = J ∩ (V ⊗ L) = W ⊗ L with j in W = {w in V : w ⊗ 1 in J} ⊆ J_0, and the stability clause N_i W ⊆ W of
Lemma 2.2 gives ad_{beta_i}(j) in J_0, so beta_i j = ad_{beta_i}(j) + j beta_i is in J_0. Conversely, for such J_0,
J_0 ⊗ L is a right ideal of A and D(j ⊗ f) = j ⊗ f' + sum_i beta_i j ⊗ g_i f lies in J_0 ⊗ L. The consequence:
v in J(v) = J(v)_0 ⊗ L gives v = sum j_k ⊗ h_k with j_k in J(v)_0, so (id ⊗ lambda)(v) = sum lambda(h_k) j_k is in
J(v)_0. Finally J = A iff 1 in J_0. QED.

**Remark 2.4 ((H_res) is necessary for 2.3).** S' = A_1(Q) = Q<y,eta>, [eta,y] = 1, s = 1, beta = y, g = 1
(= d z/dz). Then Delta(eta ⊗ 1 + 1 ⊗ z) = [y, eta] ⊗ 1 + 1 ⊗ 1 = 0. As Delta(ma) = Delta(m)a + m Delta(a), the
right ideal vA with v = eta + z is a submodule; it is proper (eta-degree), but if it were J_0 ⊗ L then eta and 1
would lie in J_0. (This says nothing against fixed-I at ∂ + y.)

## 3. The regular-point window

**Theorem 3.1.** Let S' be a simple ring with Q ⊆ Z(S'); L, A, R_0 as in Section 1; g_1..g_s in L with (H_res);
beta_1..beta_s in S' pairwise commuting with ad_{beta_i} locally nilpotent on S'; d = ∂ + sum_i beta_i ⊗ g_i.
Then for every f in R_0 and every 0 != t in R_0 there is H in A ⊆ R_0 with dR_0 + (f + Ht)R_0 = R_0. If S' is
a domain, then R_0 is a domain and S holds at (R_0, d) for all a != 0 and all B.

*Proof.* Write t = sum_{b=0}^{B} ∂^b a_b with a_b in A and a_B != 0, and m = q(f) in A. Write a_B = sum_{k=1}^n s_k ⊗ f_k
with f_1..f_n in L linearly independent over Q and all s_k != 0. Let Z ⊆ Q be the finite set of rational poles of
the g_i, of the L-components of m (in a fixed representation) and of the a_b, together with 0. Put
Gamma = Q \ Z (infinite). For c in Gamma write a(c) = sum s_k f_k(c) for a = sum s_k ⊗ f_k in A regular at c, and use
the ring homomorphism A -> S' ⊗ Q((w)), w = z - c (Laurent expansion at c; w central). For k >= 1 let
lambda_{c,k}: L -> Q be the coefficient of w^{-k}; id ⊗ lambda_{c,k} reads the w^{-k}-coefficient in S'.

(i) Leading term. For sigma in S' and b >= 0,

    (-D)^b(sigma ⊗ w^{-1}) ∈ b! sigma ⊗ w^{-1-b} + S' ⊗ w^{-b} Q[[w]].

Induction: -D(X) = -X' - gamma X; if X = b! sigma w^{-1-b} + Y with Y in S' ⊗ w^{-b}Q[[w]], then
-X' = (b+1)! sigma w^{-2-b} - Y' with Y' in S' ⊗ w^{-1-b}Q[[w]], and gamma X lies in S' ⊗ w^{-1-b}Q[[w]] because
gamma is regular at c. Hence, since a_b is regular at c,

    (sigma ⊗ w^{-1})·t = sum_b (-D)^b(sigma ⊗ w^{-1}) a_b  has  lambda_{c,B+1}-coefficient  B! sigma a_B(c),

(for b < B the pole order at c is <= b+1 <= B). For c' != c in Gamma, (sigma ⊗ (z-c')^{-1})·t has poles only at c',
at poles of the g_i and of the a_b, so it is regular at c; m is regular at c.

(ii) Points. The vectors (f_1(c), ..., f_n(c)), c in any cofinite subset of Gamma, span Q^n (else a nonzero
Q-combination of the f_k would vanish at infinitely many points). So there are c_1..c_n there with
det(f_k(c_j)) != 0, and then s_1 = sum_j mu_j a_B(c_j) with mu_j in Q.

(iii) Window. S' is simple and s_1 != 0, so 1 = sum_{i=1}^r tau_i s_1 rho_i. Choose pairwise distinct points
c_{ij} in Gamma (i <= r, j <= n), block by block, with det(f_k(c_{ij}))_{k,j} != 0 for each i and coefficients
mu_{ij} with s_1 = sum_j mu_{ij} a_B(c_{ij}). Put

    H = h = sum_{i,j} tau_i ⊗ (z - c_{ij})^{-1}  in A,      v = q(f + Ht) = m + h·t.

By (i), (id ⊗ lambda_{c_{ij},B+1})(v) = B! tau_i a_B(c_{ij}). By Proposition 2.3 these lie in J(v)_0, so
tau_i s_1 = sum_j (mu_{ij}/B!) B! tau_i a_B(c_{ij}) is in J(v)_0 (Q central), and
1 = sum_i tau_i s_1 rho_i is in J(v)_0 (right ideal). Thus vR_0 = M, i.e. (f + Ht)R_0 + dR_0 = R_0.

If S' is a domain, A ⊆ S' ⊗ Q(z) (a central localization of the domain S'[z]) is a domain and so is the Ore
extension R_0; then S follows with f = Bd, t = ad. QED.

Remarks. 1. Neither interpolation nor projectors are needed: at a regular point the leading Laurent coefficient
is a nonzero integer times sigma a_B(c). The singular structure enters only through Proposition 2.3.
2. With s = 1, g = 1/(z-1) this reproves the [W8T] Theorem 3.1 instances x + beta/(z_1 - 1) of T, by a different
mechanism, over L instead of the Euler chart.
3. Only (H_res), commutation of the beta_i, local nilpotence and simplicity of S' are used.

## 4. Application to T

**Theorem 4.1.** Let p_1..p_s in Q \ {0} be distinct and beta_1..beta_s in C_b. Put
d = x + sum_i beta_i (z_1 - p_i)^{-1} in T. Then for every f in T and every 0 != t in T there is H in T with
dT + (f + Ht)T = T. Hence S holds at (T, d) for all a != 0 and all B. In particular this holds at
d_2 = x + z_2/(z_1-1) + z_3/(z_1-2).

*Proof.* (a) Embedding. Let L = Q[z_1]_{(z_1)}. A polynomial q(z_1) with q(0) != 0 lies outside p_1 and outside every
p_m, m >= 2 (these meet Q[z_1] in 0), so q is in E and L ⊆ C. In T: S_1 and L commute (C_b ⊆ C is commutative;
theta' commutes with z_1 [W6T Lemma 2.3], hence with L); [x, g] = epsilon(g) = g' for g in L; S_1 commutes with x
([W6T] Lemma 2.3). So s ⊗ g -> s g is a ring map psi: S_1 ⊗ L -> T, and x psi(a) = psi(a) x + psi(a'), so psi extends
to phi: R_0 := (S_1 ⊗ L)[∂; d/dz] -> T, ∂ -> x. phi is injective: for r = sum a_j ∂^j in ker phi pick a common
denominator 0 != q in Q[z_1] ∩ E; q r lies in A_1(S_1) = (S_1 ⊗ Q[z_1])[∂], which embeds in T ([W6T] Lemma 2.3), so
q r = 0, and q is a non-zero-divisor of R_0 (it is invertible in S_1 ⊗ Q(z_1) ⊇ S_1 ⊗ L, and R_0 is free over
S_1 ⊗ L on the ∂^j). Identify R_0 with its image; then d = ∂ + sum beta_i ⊗ (z - p_i)^{-1} is in R_0.

(b) Hypotheses of Theorem 3.1. S_1 is simple with Q central ([W6T] Lemma 2.2) and a domain. The beta_i lie in the
commutative C_b, so they commute. ad_{beta_i} is locally nilpotent on S_1: [beta, c] = 0 for c in C_b and
[beta, theta'] = -delta(beta) is in C_b, so ad_beta(c theta'^j) = c [beta, theta'^j] has theta'-degree < j.
(H_res) holds for g_i = 1/(z - p_i) (Section 2). So fixed-I holds at dR_0.

(c) Sandwich. By [W6T] Lemma 2.4 every r in T is e^{-1} r_0 = r_0' e'^{-1} with e, e' in E ⊆ P ⊆ A_1(S_1) ⊆ R_0
and r_0, r_0' in A_1(S_1) ⊆ R_0. So for f, t != 0 in T take e_2 = e' (f = r_0' e'^{-1}) and e_1 = e (t = e^{-1} t_1):
f e_2 = r_0' and e_1 t e_2 = t_1 e' are in R_0, and t_1 e' != 0 since T is a domain. The one-anchor sandwich
transfer ([W6T] Theorem 4.1, PR-33) gives fixed-I at dT, and S since T is a domain. QED.

**Certificates (checker).** In the theta'-basis module T/d_2T = ⊕ theta'^j C (right coefficients):
- cert 1: offset theta, tail theta' (t = theta' d_2, B = 1, a_1 = theta'); s_1 = theta',
  1 = theta' z_2 y_3^{-1} - z_2 theta' y_3^{-1}; H = (z_1-3)^{-1} - z_2 (z_1-4)^{-1}. The checker confirms the
  predicted polar coefficients theta' at (z_1-3)^{-2} and -z_2 theta' at (z_1-4)^{-2}.
- cert 2: offset 0 (so H = 0 fails and the window is indispensable), tail (z_1+z_2)theta' (a_1 depends on z_1:
  a_1(c) = (c + z_2)theta', two points per tau); H = (z_1-3)^{-1} + (z_1-4)^{-1} - z_2(z_1-5)^{-1} - z_2(z_1-6)^{-1}.
In both cases an explicit V = x^2 b_2 + x^3 b_3 with b_2, b_3 in C (Cramer, the 2x2 minor having nonzero value
at the origin, hence a unit of C) satisfies q((B+Ha)d_2 V) = 1, computed as (v.x^2) b_2 + (v.x^3) b_3 with
v = q((B+Ha)d_2). The module data v, v.x^2, v.x^3 are cross-checked against an independent theta-basis
left-coefficient module implementation (W8-T style), into which (B+Ha)d_2 is fed via its T-normal form. The explicit V comes from linear
algebra, not from the proof; the certificates check the conclusion on two instances only.

## 5. The two-chart gluing question, and what remains

**Why gluing was not the missing piece.** z_1 - 1 and z_1 - 2 are in E, hence already units of T and of R_0. The
"Euler charts" A_1(S'')[(z_1 - p)^{-1}] of [W8T] are subrings, not localizations of T that make one singular
point disappear; T has no chart in which only one singularity is visible, and a PR-26-style comaximality
gluing would need such charts. The actual obstruction in [W8T] was that its window needed a global Euler grading
to split M into slots. Proposition 2.3 gives a grading-free description of all submodules at once (via the
regular point z_1 = 0, where d_2 has unipotent formal monodromy data ad_{z_2}, ad_{z_3}), and the window is then
placed at regular points. So the gluing route is superseded, not refuted; no gluing lemma for fixed-I is
claimed or disproved.

**FALSIFY.** An obstruction "for every H" at d_2 is excluded by Theorem 4.1. No counterexample.

**Remaining anchors of T outside every proved producer (candidates, not claims).**
1. Non-locally-nilpotent residues: d = x + theta'/(z_1 - 1) (ad_{theta'} acts on C_b by delta, not locally finite;
   Lemma 2.2 has no nilpotent N, and formal solutions involve exp(delta·log)).
2. Noncommuting locally nilpotent residues [beta_1, beta_2] != 0 (in an abstract S'; inside S_1 every
   ad-locally-nilpotent residue found so far lies in the commutative C_b). Phi = exp(-sum N_i l_i) then fails, and
   one would need the full unipotent (iterated-integral) solution; Lemma 2.2 is not claimed there.
3. Residue-dependent data, e.g. g = 1/(z_1-1)^2 alone (fails (H_res), but may be reached by automorphisms
   exp(ad_b)); and singular points p in C_b \ Q ([W8T] Theorem 4.1, re-run unaudited) combined with a second point.

## 6. Self-audit notes

- Lemma 2.1: the graded-lex minimality and the degree n-1 comparison are the only steps; (H_res) is used once.
- Lemma 2.2 Step 2 uses that the l^alpha-expansion of Phi^{-1}n has coefficients in V ⊗ K(z); true since
  N^alpha n is in V ⊗ L_K. Step 3 needs L_K to be a DVR whose only d/dz-stable ideals are 0 and L_K.
- Proposition 2.3 needs V ⊗ L ⊆ A injective (Q-flatness) and N an L-submodule: L acts by right multiplication and
  is central in A relative to S' (it commutes with S'), so this is the right ideal structure restricted.
- Theorem 3.1(i) uses that gamma is regular at c (c avoids poles of the g_i) and that the a_b are regular at c.
- Theorem 4.1(a) re-uses audited [W6T] Lemmas 2.2-2.4 verbatim, with no change of partner (z_1 itself).
- delta(d) = omega and criticality for these anchors are quoted from [W8T] Prop. 5.1 (self-audited there) and
  are not used.
