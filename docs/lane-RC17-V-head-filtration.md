# Head-filtration descent at infinite centre beyond finite Krull dimension

**Question.** Let R be simple right Noetherian with infinite centre k, and let
R/I be cyclic torsion of limit Krull dimension. When does the fixed-I theorem
hold, that is, for every x ∈ R and t ≠ 0 some H gives I + (x+Ht)R = R?

**Answer.** Whenever the head filtration of R/I has finite length jd(R/I)
(Theorem H). The two-call descent of the core theorem runs word for word with
Krull dimension replaced by jd. Since jd ≤ Kdim + 1, Theorem A' is the special
case of finite Kdim. The wall is jd = ω.

Results of task RC17-V. CC marks a step checked line by line by the
controller. No step has had an independent audit.

## 0. Setting

T is the category of Goldie-torsion right modules, germs and tests are as in
[core theorem §3](core-theorem.md#3-germs-and-source-selection), and π_S denotes
the exact quotient T → T/S for a localizing subcategory S. For a Noetherian
object Z, Rad Z is the intersection of its maximal subobjects and hd Z = Z/Rad Z
its head.

**Definition.** S_0 = {0}. Given S_n, let S_{n+1} be the class of X ∈ T such that
π_{S_n}(Y) has a head of finite length for every finitely generated Y ⊆ X. For
finitely generated X put jd(X) = min{n : X ∈ S_n}, or ω if there is none.

## 1. Heads and the filtration

**Lemma 1.** Let Z be a Noetherian object of a Grothendieck category. (CC)
1. If C + Rad Z = Z, then C = Z.
2. For an epimorphism Z → Z'', hd Z'' is a quotient of hd Z, and every map from
   Z to a semisimple object kills Rad Z.
3. For a subobject A, l(hd Z) ≤ l(hd A) + l(hd Z/A) in N ∪ {∞}.

*Proof.* (1) A proper C lies in a maximal P ⊇ Rad Z. (2) Preimages of maximal
subobjects are maximal. (3) Choose maximal V_1, …, V_r with
V_{i+1} ⊉ V_1 ∩ … ∩ V_i. Then Z/∩V_i ≅ ⊕ Z/V_i is semisimple of length r. The
image of A is a semisimple quotient of A and has length at most l(hd A). The
cokernel is a semisimple quotient of Z/A and has length at most l(hd Z/A). If
the sum is finite, a maximal choice of r gives Rad Z = ∩V_i. ∎

**Lemma 2.** Each S_n is a localizing subcategory of T, and S_n ⊆ S_{n+1}. (CC)

*Proof.* Induction on n. Closure under submodules is built in. For quotients,
lift a finitely generated submodule and use Lemma 1(2). For an extension
A ⊆ B and finitely generated Y ⊆ B, Y ∩ A is finitely generated, and Lemma 1(3)
applies to π(Y) ⊇ π(Y ∩ A). A finitely generated submodule of a direct sum lies
in a finite subsum. Finally π_{S_n} kills S_n. ∎

**Lemma 3.** (CC)
1. T_{<n} ⊆ S_n, so jd(X) ≤ Kdim X + 1.
2. If X is finitely generated and X/X' ∈ S_N for every nonzero X' ⊆ X, then
   X ∈ S_{N+1}.

*Proof.* (1) Induction on n through a critical series: factors of Kdim < n die
under π_{S_n}, and an n-critical factor becomes simple or zero. So π_{S_n}(Y) has
finite length. (2) Every nonzero subobject of π_{S_N}(X) is π_{S_N}(X') with
X' ≠ 0 and π_{S_N}(X/X') = 0. So π_{S_N}(Y) is zero or simple for every Y ⊆ X. ∎

**Transfer.** Core Lemmas 3.1–3.6 hold in T/S for every localizing subcategory S
of T, with tests whose targets have finite length in T/S. Their proofs use only
the Gabriel-quotient facts of core input I2 (exactness, lifting of subobjects,
the section functor G with Hom_T(S, GV) = 0), finite length of the target,
central scalars, and the escape Lemma 3.4 in G(Q_1) ∈ T. None of these depends
on S = T_{<e}. (CC)

## 2. The descent

**Lemma 4 (one merge lowers jd).** Let n ≥ 0, Q ⊇ I with R/Q ∈ S_{n+1}, and
f, g ∈ R with R/(Q+fR) ∈ S_n and Q ⊆ I + (f+λg)R for all λ ∈ k^×. Then for all
but finitely many λ, R/(I+(f+λg)R) ∈ S_n, and f + λg keeps every finite test
list that f satisfies. (CC)

*Proof.* Z = π_{S_n}(R/Q) is Noetherian with head H of finite length. The germ of
f in H is epic because π_{S_n}(R/(Q+fR)) = 0. Pencil stability makes the germ of
f + λg epic for cofinitely many λ. The image of (f+λg)R then maps onto H, so it
is Z by Lemma 1(1). Since Q ⊆ I + (f+λg)R, this module equals Q + (f+λg)R. ∎

**Theorem H.** If jd(R/I) = N < ω, then for every x ∈ R and t ≠ 0 some H gives
I + (x+Ht)R = R. N merges suffice. It is enough that every datum (x, t, test
list) has a source f ∈ x + Rt satisfying the tests with R/(I+fR) ∈ S_N. (CC)

*Proof.* For 0 ≤ h ≤ N let P(h) say: every (x, t ≠ 0, L) has f = x + Ht satisfying
L with R/(I+fR) ∈ S_{N−h}. P(0) is core Lemma 3.6. For P(h) ⇒ P(h+1) put
n = N − h − 1.
1. First call: f satisfying L with J = I + fR and R/J ∈ S_{n+1}. If R/J ∈ S_n, stop.
2. Otherwise H_J = hd π_{S_n}(R/J) is nonzero of finite length, and the image of
   the unit germ of R/J in H_J is epic.
3. Choose b regular with fb ∈ I. Apply P(h) at offset 0 and tail tb, with the one
   extra test that the germ in H_J be epic. It returns H_2tb. Put g = H_2t and
   Q = I + gbR, so R/Q ∈ S_{n+1}.
4. The image of gbR generates H_J, so π_{S_n}(R/(J+gbR)) = 0 by Lemma 1(1), and
   Q + fR = J + gbR.
5. (f+λg)b − fb = λgb with λ central gives Q ⊆ I + (f+λg)R for every λ ≠ 0.
6. Lemma 4 gives λ ≠ 0 with f + λg = x + (H+λH_2)t satisfying L and
   R/(I+(f+λg)R) ∈ S_n.

At h = N, I + fR = R. ∎

**Corollaries.** (CC)
1. Theorem A' is Theorem H with N = Kdim R/I + 1.
2. If jd(R/K) ≤ N for all K ⊋ I, then jd(R/I) ≤ N + 1 by Lemma 3(2), so the
   fixed-I theorem holds. At an ω-critical R/I this gives DI-92 at every level,
   with X_g = 0.
3. In the rational trace domain of PR-76, N = R/(z−1)R has jd(N) = 2: N/JN ∈ S_1
   for J ≠ 0 because C/J is semilocal, and N ∉ S_1 because N maps onto
   ⊕_{i ≤ r} N/m_iN for every r. Theorem H recovers PR-76 at d = z − 1 with one
   merge after any first source.
4. In the Nagata ring, the bound "residual dimension ≤ h + 5" of PR-64 becomes
   R/(I+fR) ∈ S_{h+6} by Lemma 3(1).

## 3. Shape of a failure

**Proposition E.** Let g ∈ Rt with Q_∞(f,g) + fR = R, (X, φ) = (X_g, φ_g) as in
[bilateral merge Theorem 4.1](bilateral-merge-2026-11-01.md), λ ∈ k^× and
μ = −1/λ. Then I + (f+λg)R ≠ R iff X has a maximal V with φ(V) ⊆ V and φ ≡ μ
on X/V. Distinct μ give distinct V, so at most l(hd X_g) values of λ fail. (CC)

*Proof.* R/(I+(f+λg)R) ≅ coker(1+λφ) is nonzero iff (1+λφ)X ⊆ V for a maximal V,
iff φ(x) − μx = λ^{-1}(x + λφ(x)) ∈ V for all x. The operators
∏_{j≠i}(φ − μ_j) separate the quotients X/V_{μ_i}. ∎

**Failure at an ω-critical R/I.** If the fixed-I theorem fails at (x, t), then
(CC)
1. jd(R/K) is unbounded over K ⊋ I, so jd(R/I) = ω (Corollary 2),
2. for every f ∈ x + Rt∖I and every good g, every μ ∈ k^× is an eigen-point value
   of φ_g, so hd X_g has infinite length,
3. for every N some datum of the descent has no source with residual in S_N.

This adds to DI-52, where every nonzero submodule has zero radical.

## 4. First gap and open questions

- **First gap.** R/I ω-critical over a simple right Noetherian ring with infinite
  centre ⇒ sup_{K ⊋ I} jd(R/K) < ω. Without it the same problem returns one level
  up: every residual has finite jd, with no uniform bound.
- jd(T/xT) in the Nagata ring. Via End_T(T/xT) = D_0[b;η] and the lattice
  isomorphism N ↦ N ⊗ S for S = A_1(Q)/∂A_1(Q), a finite value would prove G for
  (T/xT) ⊗ S over T ⊗_Q A_1(Q).
- G at jd = ω, for instance in a twisted Nagata block ring whose blocks keep
  infinitely many closed points.
- At N = 1, Theorem H is weaker than PR-9, which needs no centre hypothesis.

## Cycle record

```text
TASK / MODE / RESULT: RC17-V / DISCOVER / new E2 producer (Theorem H), threshold lemma open
CLAIM AND SCOPE: fixed-I theorem whenever jd(R/I) < omega, any Krull dimension, infinite centre (E1 used only through central pencils)
EVIDENCE: proofs above, controller-checked (CC), no computation
FIRST GAP: omega-critical R/I => bounded jd of proper quotients
NON-CLAIMS: no proof of DI-92 in general, no counterexample, no audit, nothing at finite centre, no novelty claim
LEDGER: PR-157, DI-141, DI-92 updated
NEXT DISTINCT ACTION: independent audit of Lemmas 2 and 4, the transfer and Theorem H, then jd(T/xT)
```

## 5. Test-free uniform bound

Fix \(t\ne0\) and a finite integer \(N\ge0\). Suppose that for every regular
\(s\in R\) there is \(H\in R\) such that
\[
 R/(I+HtsR)\in\mathcal S_N.                                          \tag{4}
\]
Then for every \(x\in R\) and every finite list of the tests used in
Theorem H, some \(f\in x+Rt\) satisfies the tests and \(I+fR=R\).

Choose \(f_0\in x+Rts\) satisfying the tests and a regular \(b\) with
\(f_0b\in I\). Apply (4) at \(sb\) and put \(g=Hts\). For all nonzero
central scalars \(\lambda\),
\[
 I+gbR\subseteq I+(f_0+\lambda g)R.                                  \tag{5}
\]
Pencil stability chooses \(\lambda\) so that \(f_0+\lambda g\) satisfies the
original tests. Its residual belongs to \(\mathcal S_N\) by (4) and (5).
This supplies the initial bound uniformly for offsets, tests and tails \(ts\).
The induction in Theorem H applies to this family because its second call uses
tail \(tsb\), and products of regular elements are regular. At the final
step the residual lies in \(\mathcal S_0=0\).

The same conclusion follows from a uniform finite Krull-dimension bound on
(4), since Lemma 3 places those residuals in one finite filtration level.
For an \(\omega\)-critical \(R/I\), failure at \(t\) therefore forces the
least residual filtration level, minimized over \(H\), to be unbounded as
\(s\) ranges over regular elements. This does not provide the uniform bound.
The argument supplies the extra tests missing from the unconstrained source
minimum in [the earlier note](ordinal-source-minima-2026-11-01.md#6-exact-boundary-of-the-conclusion).
