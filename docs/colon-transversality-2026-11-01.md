# Colon transversality: exact forms, stratified one-merge reduction and a total-failure example

Wave 2, lane L2c, mode DISCOVER, 1 November 2026. Independent proof-audit (note
sha256 545c7497...937b): S1, S2, S3, S5, S6 (Prop. 5.1) PASS; S4 scope repair and
the first-gap quantifier repair ('for infinitely many lambda') applied here.
Checker: `python3 -I research/check_L2c_example.py` (368 assertions). Conventions:
PLAN.md Section 1, [TD] = [transfinite descent](transfinite-descent-2026-11-01.md),
[L2b] = [bilateral merge](bilateral-merge-2026-11-01.md). R is nonzero, simple, right
Noetherian, with an infinite central field k; right modules; dim = Gabriel--Rentschler
dimension, -1 for 0. I is a regular-containing right ideal, M = R/I, q: R -> M.
Datum (x,t), t != 0; f = x + Ht, J = I + fR, e = dim R/J >= 0, A_f = (I:f),
z = q(f); second sources g in Rt, w = q(g), A_g = (I:g). f_lambda = f + lambda g.
"Good" means J + gA_f = R (what Fix(J) with tail tb, b in A_f regular, supplies).

**L2b lemmas relied on, re-verified here.** Theorem 2.1 (bilateral inclusion:
Q_inf(f,g) is contained in I + f_lambda R for lambda != 0) and Theorem 4.1 (one-merge
formula). I rechecked both proofs line by line. Points checked: Q_inf = Q_N once the chain
stabilises, so f(Q_inf:g) is contained in Q_inf; r_0K is contained in K; phi is injective;
X ≅ R/Q_inf via r+K -> fr+Q_inf; f_lambda ≡ f(1+lambda r_0) mod Q_inf. No error found.
Lemma 1.1 of L2b is not used below.

## 0. Results

(A) Exact forms of (S2) (Prop. 1.1, 1.2). R/(A_f+A_g) ≅ wR/wA_f ≅ zR/zA_g ≅
(zR ⊕ wR)/(z,w)R. Hence (S2) says that A_f acts on w as the identity, up to dimension
< e. The strong form A_f + A_g = R is equivalent to w ∈ wA_f. It forces some
c ∈ 1 + A_f with wc = 0, so R/cR maps onto the gamma-critical module wR. When g is good,
(S2) is equivalent to dim (zR ∩ wR)/(zR ∩ wA_f) < e. (S2) is the opposite of the
restricted family of [TD §6], which asks for wA_f = 0.

(B) Stratified one-merge reduction (Thm 2.2). For good g, let X^{>e} = X/t_{≤e}(X) be
the quotient of X = X_g by its largest submodule of dimension <= e. Outside a finite set
of lambda: dim R/(I+f_lambda R) < e iff dim coker(1 + lambda phi-bar on X^{>e}) < e. The
e-stratum and everything below it are therefore automatic. The whole obstruction lives on
X^{>e}, the part of X with no nonzero submodule of dimension <= e, and phi-bar is
injective there.

(C) Algebraic merge criterion (Cor. 2.3, Thm 2.4). If phi-bar is algebraic over k on
X^{>e}, then cofinitely many lambda descend. If every injective endomorphism of every
proper cyclic quotient of every infinite-dimensional critical cyclic module is algebraic
over k, then the fixed-I theorem holds for every I. This is a conditional class theorem.
Whether the class is nonempty at Kdim >= omega is NOT established. In a counterexample,
at a minimizer, phi-bar_g on X_g^{>e} is transcendental over k for EVERY good g.

(D) Mechanism (1) reduces to one-merges (Prop. 3.1). Exchanging f and g gives the same
line. Every k-affine family through f, of any dimension, is a union of one-merge lines
f + k g' with g' in its span. At a minimizer every point satisfying T is bad. So "the bad set is a
curve" cannot hold unless some one-merge already succeeds.

(E) Mechanism (4): total failure at e = 0 (Example 4.1, checked exactly). In A_2(Q),
I = x_1(x_1-1)R + x_1x_2R, f = 1-x_1, g = x_2+x_1-x_1x_2, b = x_1. Then fb ∈ I and
J = (x_1-1)R + x_2R has dim 0, so e = 0. The second source is better than good: fR + gbR = R. Yet
I + f_lambda R = x_1R + (1+lambda x_2)R has dimension exactly 0 = e for EVERY lambda. The
merge lowers nothing. This sharpens DI-22, where the residual did drop from 1 to 0.

(F) Mechanism (3) reduces to a restricted-source call (Prop. 5.1). Within the Fix(J)
fibre, a prescribed annihilator L transverse to A_f forces w ∈ ann_M(L) ∩ Mt. That is the
[TD §6] restricted-correction problem with A_f replaced by L. It is not supplied by Fix
or by finite tests.

Nothing here closes the first gap. Section 6 states the first gap in a sharpened form.

## 1. Exact forms of colon transversality

**Prop. 1.1.** For all f, g:

    R/(A_f + A_g) ≅ zR/zA_g ≅ wR/wA_f ≅ (zR ⊕ wR)/(z,w)R.

Moreover A_f + A_g = R iff w ∈ wA_f iff z ∈ zA_g. If A_f + A_g = R then some c ∈ 1 + A_f
has wc = 0, so wR is a quotient of R/cR. Hence dim R/cR >= dim wR, which equals gamma when
M is gamma-critical and w != 0.

*Proof.* R -> zR, r -> zr, is onto with kernel A_f, and it maps A_g onto zA_g. Hence
zR/zA_g ≅ R/(A_f + A_g). The case of w is symmetric. For the direct sum, the map
zR ⊕ wR -> R/(A_f+A_g), (zr, ws) -> r - s, is well defined because zr = zr' forces
r - r' ∈ A_f, and similarly for w. It is onto. Suppose r - s = a + c with a ∈ A_f and
c ∈ A_g. Then (zr, ws) = (z(s+c), ws) = (z,w)s + (zc, 0) = (z,w)(s+c), since wc = 0. So the
kernel is (z,w)R. If 1 = a + c with a ∈ A_f and c ∈ A_g, then w = wa + wc = wa ∈ wA_f.
Conversely, w = wa with a ∈ A_f gives 1 - a ∈ A_g. In that case c := 1 - a satisfies
c ∈ 1 + A_f, since -a ∈ A_f, and wc = 0. So r -> wr factors through R/cR. In a
gamma-critical M every nonzero submodule has dimension gamma. QED.

So (S2), dim R/(A_f+A_g) < e, says: the diagonal (z,w) generates zR ⊕ wR up to dimension
< e. Equivalently, A_f acts on w as the identity up to dimension < e. This is a condition
inside modules of dimension gamma, never a finite-length condition at a level <= e
([TD §2]). [TD §6] corrections satisfy wA_f = 0. That is the opposite extreme: it gives
R/(A_f+A_g) = R/A_g ≅ wR, of dimension gamma.

**Prop. 1.2 (under goodness).** If zR + wA_f = M, then wR = wA_f + (zR ∩ wR). So
wR/wA_f ≅ (zR ∩ wR)/(zR ∩ wA_f), and (S2) holds iff dim (zR∩wR)/(zR∩wA_f) < e. In
particular, a good g with zR ∩ wR contained in wA_f satisfies A_f + A_g = R.

*Proof.* By the modular law, wR = wR ∩ (zR + wA_f) = wA_f + (wR ∩ zR), because
wA_f ⊆ wR. Then wR/wA_f ≅ (zR∩wR)/(zR∩wR∩wA_f), and zR∩wR∩wA_f = zR∩wA_f. QED.

## 2. Stratified one-merge reduction

For a f.g. module Y and an ordinal e, t_{≤e}(Y) is the sum of all submodules of dimension
<= e. It is f.g. by Noetherianity. It has dimension <= e by the max formula
(McConnell--Robson 6.2.4). It is fully invariant. Put Y^{>e} = Y/t_{≤e}(Y). Then
Y^{>e} = 0 iff dim Y <= e.

**Lemma 2.1 (level-e pencil for endomorphisms).** Let Y be f.g. with dim Y <= e, and let
psi be an injective endomorphism of Y. Then for all but finitely many lambda ∈ k,
dim coker(1 + lambda psi) < e.

*Proof.* If dim Y < e there is nothing to prove. Otherwise V = F_e(Y) has finite length
([TD §2 item 2]). F_e is exact, so Psi = F_e(psi) is a monomorphism, hence an automorphism
of V (length count). For distinct a_1,...,a_m ∈ k, the subobjects K_i = ker(Psi - a_i)
are independent. The operator P_i = prod_{j != i}(Psi - a_j) acts on K_i as the nonzero
scalar prod_{j != i}(a_i - a_j) and kills every K_j with j != i. These operators give the
projections, so the sum of the K_i is direct. Hence at most length(V) of the K_a are
nonzero. For lambda != 0, 1 + lambda Psi = lambda(Psi + lambda^{-1}), and this is mono,
hence iso, unless K_{-lambda^{-1}} != 0. So for cofinitely many lambda,
F_e(coker(1+lambda psi)) = coker(1 + lambda Psi) = 0. Then coker(1+lambda psi) lies in
T_{<e}, so its dimension is < e ([TD §2 item 2]). QED.

**Theorem 2.2.** Let g be good. Let (X, phi) be the pair of [L2b Thm 4.1], so that
R/(I+f_lambda R) ≅ coker(1+lambda phi) for lambda != 0. Let phi-bar be the induced
endomorphism of X^{>e}. Then:

(i) phi-bar is injective;

(ii) there is a finite set E ⊂ k such that for every lambda ∉ E ∪ {0}:

    dim R/(I + f_lambda R) < e   iff   dim coker(1 + lambda phi-bar : X^{>e} -> X^{>e}) < e.

In particular, if dim X_g <= e, then cofinitely many lambda descend.

*Proof.* (i) Put Y = t_{≤e}(X). Then phi(Y) ⊆ Y by full invariance. Suppose phi(x) ∈ Y.
Then phi(xR) ⊆ Y, and phi is injective, so xR ≅ phi(xR) has dimension <= e. Hence
x ∈ Y. (ii) For theta = 1 + lambda phi and the phi-stable sequence 0 -> Y -> X -> X^{>e} -> 0,
the cokernel functor gives an exact sequence

    coker(theta|_Y) -> coker(theta) -> coker(theta-bar) -> 0.

So dim coker(theta-bar) <= dim coker(theta) <= max(dim coker(theta|_Y), dim coker(theta-bar)).
By Lemma 2.1, applied to psi = phi|_Y (injective, dim Y <= e), dim coker(theta|_Y) < e
outside a finite set E. QED.

So Lemma 2.1 handles the e-stratum and everything below it automatically. A counterexample
must therefore have, for every good g, X_g^{>e} != 0, that is D_g = dim X_g > e (as L2b
already noted). It also needs dim coker(1 + lambda phi-bar_g) >= e for cofinitely many
lambda. This happens on a module that has no nonzero submodule of dimension <= e.

**Cor. 2.3 (algebraic merge criterion).** Let g be good. Suppose some nonzero p ∈ k[s] has
p(phi-bar) = 0 on X^{>e}. Then for all but finitely many lambda,
dim R/(I+f_lambda R) < e, and any finite test list satisfied by f is satisfied by
f_lambda.

*Proof.* Write p = s^m p_1 with p_1(0) != 0. Since phi-bar is injective (Thm 2.2(i)),
p_1(phi-bar) = 0. Take lambda != 0 with p_1(-lambda^{-1}) != 0. Then
gcd(p_1, s + lambda^{-1}) = 1 in k[s]. Choose a, c with a p_1 + c (s + lambda^{-1}) = 1.
Then c(phi-bar)(phi-bar + lambda^{-1}) = 1, so 1 + lambda phi-bar is invertible and its
cokernel is 0. Theorem 2.2(ii) finishes. The tests follow from the ordinary pencil at f
([TD §2 item 4]). QED.

**Cor. 2.3' (counterexample constraint).** If rho_I is a limit and f is a minimizer with
residual e >= 0, then for every good g the endomorphism phi-bar_g of X_g^{>e} != 0 is
transcendental over k, so k[phi-bar_g] ≅ k[s]. (Proof: if phi-bar_g were algebraic,
Cor. 2.3 would give a lambda with residual < e keeping T, contradicting minimality.
The hypothesis that rho_I is a limit is superfluous.)

**Theorem 2.4 (conditional class theorem).** Suppose R has property (Alg): for every
infinite ordinal gamma and every gamma-critical cyclic R/I, every injective endomorphism
of every nonzero proper cyclic quotient of R/I is algebraic over k. Then the fixed-I
theorem holds for every regular-containing right ideal of R.

*Proof.* Transfinite induction on dim R/I using [TD Lemma 6.1]. The base Fix(<omega) is
the finite-dimensional fixed-I theorem with infinite centre
(fixed-ideal-finite-dimension-2026-11-01.md). Limit steps are unions. For the step, let
R/I be gamma-critical with gamma >= omega, and fix a datum (x,t,T). [TD Thm 3.2] gives
f = x + Ht satisfying T with dim R/J < lambda(gamma) <= gamma. So J ⊋ I, and dim R/J < gamma.
Choose b ∈ A_f regular. Fix(J) with offset 0 and tail tb gives g = H_2t with J + gbR = R,
so g is good. If Q_inf(f,g) = R, then I + f_lambda R = R for every lambda != 0. Otherwise
X ≅ R/Q_inf(f,g) is a nonzero proper cyclic quotient of R/I. It is proper because
Q_inf ⊇ gA_f, which is not contained in J ⊇ I. Transport phi along X ≅ R/Q_inf. By (Alg),
p(phi) = 0 for some nonzero p. The Bezout argument of Cor. 2.3, applied to phi on all of X,
makes 1 + lambda phi invertible for cofinitely many lambda. Then coker(1 + lambda phi) = 0,
so I + f_lambda R = R, and the ordinary pencil keeps T. QED.

Honest scope. (Alg) is strong. For R = A_1(S) and X = R/xR ≅ S[y], End(X) contains the
action of S. So (Alg) fails whenever S has elements transcendental over k = Z(R) acting
injectively, but those modules are uninformative by [L2b §5(d)]. No ring of infinite Krull
dimension is shown to satisfy (Alg). Only the X_g^{>e} that actually arise need it.

## 3. Mechanism (1): symmetric exchange and multi-parameter pencils

**Prop. 3.1.** (a) Exchanging the roles of f and g gives the same family: for mu != 0,
g + mu f = mu f_{1/mu}, and dividing by the central unit mu returns the line f + k^× g.
Q_inf(f,g) is symmetric in f and g by its definition. Exchange produces no new merge.
(We do not claim Q_inf(f,g) = Q_inf(f, f_lambda); that is false in general, since
(Q:f_lambda) can be strictly larger than (Q:f).)
(b) Let g_1,...,g_m ∈ Rt and (lambda_i) ∈ k^m \ {0}. Then f + sum lambda_i g_i =
f + lambda g' with g' = lambda^{-1} sum lambda_i g_i ∈ Rt, for any lambda != 0 occurring
among the lambda_i. So the residual on a k-affine family through f is the residual of a
one-merge with some g' in the k-span of the g_i.
(c) At a minimizer, every point satisfying T of every such family has residual >= e. So a
"bad set is a proper curve" argument proves descent only if it exhibits a direction g'
whose one-merge succeeds. That is the question of Section 2 again, for g' in the span.

*Proof.* All three are immediate. QED.

**Remark 3.2.** The source class is closed under F -> Fu for u ∈ 1 + Rt, because
F r t ∈ Rt. It is also closed under F -> F + c for c ∈ Rt. So "general merges"
F = fu + gv, with u ∈ 1 + Rt and v ∈ Rt, reach x + (fR + gR)t, hence exhaust x + Rt
when fR + gR = R (not in general: f = g = x_2, t = 1 reaches only x_2R). The pencil structure
gives inclusions only on lines (Thm 2.1 of L2b). No multi-parameter inclusion beyond
I + f(A_g ∩ A_h) + g(A_f ∩ A_h) + h(A_f ∩ A_g), which is weaker, was found.

## 4. Mechanism (4): total failure of a good merge at e = 0

**Example 4.1.** R = A_2(Q) with [d_i, x_i] = 1. Put d = x_1(x_1-1),
I = dR + x_1x_2R, f = 1 - x_1, g = x_2 + x_1 - x_1x_2, b = x_1. As a datum take
(x,t) = (f, g), so that f = x + 0·t and g = 1·t ∈ Rt. Then:

1. fb = -d ∈ I, and b is regular, so b ∈ A_f.
2. J = I + fR = (x_1-1)R + x_2R, and R/J ≅ Q[d_1,d_2] is holonomic of dimension 0. So e = 0.
3. 1 = g x_1 + f(x_1 + 1 - x_1x_2). So fR + gbR = R, and a fortiori J + gA_f = R: g is good.
4. For every lambda ∈ Q^×: I + f_lambda R = x_1R + (1+lambda x_2)R. This is proper, of
   dimension exactly 0 = e. For lambda = 0 the residual is also e.

*Proof.* (1)-(3) are identities among commuting elements of Q[x_1,x_2]. For (2):
x_2 = x_1x_2 + f x_2, x_1 - 1 = -f, and both generators of I lie in (x_1-1)R + x_2R.
For (4): x_1 = g x_1 + d(x_2-1) ∈ I + gA_f, and [TD Prop. 4.2(a)] (reviewed) gives
I + gA_f ⊆ I + f_lambda R. So x_1R ⊆ I + f_lambda R. Also I ⊆ x_1R and
f_lambda = (1+lambda x_2) + x_1(lambda - 1 - lambda x_2). Hence the equality.
Properness: the functional sum_beta p_beta(x) d^beta -> p_0(0, -1/lambda) kills
x_1R + (1+lambda x_2)R and takes the value 1 at 1 (normal-form argument of [TD Thm 5.2]).
R/(x_1R + (x_2 + lambda^{-1})R) is the holonomic delta module, of dimension 0. QED.

In the language of Section 2: Q_inf = x_1R, X = R/x_1R (dim 1 > e = 0, with no nonzero
finite-length submodule), X^{>0} = X, and phi = left multiplication by x_2, which is
transcendental. Theorem 2.2 correctly predicts no descent. Unlike [TD Thm 5.2], where the
residual dropped from 1 to 0, here a perfectly good second source (one with fR + gbR = R)
leaves the residual unchanged on the whole line. So "J + gA_f = R" (the Fix(J) output),
even combined with comaximality of fR and gbR in R itself, does not give even a one-step
drop. (S2) is the missing ingredient. Indeed dim R/(A_f + A_g) > 0 = e here: otherwise
(S2') together with goodness would give descent by [L2b Cor. 3.2], contradicting (4).
Q_inf = x_1R holds because x_1 ∈ I + gA_f ⊆ Q_inf, while x_1R ⊇ I has
(x_1R:f) = (x_1R:g) = x_1R (f ≡ 1 and g ≡ x_2 mod x_1R, and left multiplication by x_2
is injective on R/x_1R, which is free over A_1(x_2,d_2) on the basis d_1^i). Moreover t_{≤0}(X) = 0: X ≅ delta ⊗ A_1(x_2,d_2) and, by the density theorem,
every nonzero submodule is delta ⊗ L with L a nonzero right ideal of A_1, which is not
Artinian (left freeness alone would not exclude a finite-length right submodule). Finally r_0 = x_2, since g - f x_2 = x_1. M is not critical and gamma
is finite here: this is an obstruction to an inference, not a counterexample (S holds in
A_2 through other sources).

Checker: `python3 -I check_L2c_example.py`. It verifies (1)-(4) with exact operator-order
arithmetic: a convention control, the identities, and the functionals on random right
multiples for 5 values of lambda and for lambda = 0. 368 assertions, PASS.

## 5. Mechanism (3): prescribing the annihilator through the offset

Let G_J(b) = {g ∈ Rt : J + gbR = R}. Fix(J) gives G_J(b) != ∅ for every admissible offset
in Rt (offset g_0 b, tail tb).

**Prop. 5.1.** (a) G_J(b) is stable under g -> g + c for every c ∈ J ∩ Rt, in particular
c ∈ fRt, and under multiplication by k^×. On w this is w -> w + v with v ∈ zR ∩ Mt
(⊇ zRt). Such a change preserves (S1) and goodness, but changes A_g.
(b) (S1)+(S2) holds for g iff there is a right ideal L with dim R/(A_f + L) < e, together
with w ∈ ann_M(L) ∩ Mt and dim M/(zR + wR) < e. (Take L = A_g.)
(c) For L ⊄ A_f, every nonzero w ∈ ann_M(L) generates a quotient of R/L of dimension gamma
(M critical). So prescribing L reduces the problem to a restricted-source call: generate
M/zR up to dimension < e by an element of ann_M(L) ∩ Mt = Hom_R(R/L, M)(1) ∩ Mt.

*Proof.* (a) cb ∈ J. (b) and (c) unwind the definitions; for (c) use Prop. 1.1. QED.

So mechanism (3) is the [TD §6]/DI-24 restricted-correction problem with A_f replaced by a
transverse L. Fix(<gamma) returns unrestricted corrections. When ann_M(L) is finite over
the relevant division rings, the call becomes a whole-module pencil, which fails in
general (DI-9, Example 4.1). Tests at levels <= e cannot express (S2), which lives in zR,
of dimension gamma ([TD §2]). That last statement is a heuristic, not a proved
non-definability.

## 6. First gap (sharpened)

For gamma-critical M = R/I with gamma >= omega, and every f with residual e >= 0, find
g ∈ Rt that is good (J + gA_f = R) and such that the injective endomorphism phi-bar_g of
X_g^{>e} has dim coker(1 + lambda phi-bar_g) < e for infinitely many lambda (a single
lambda can fall in the finite exceptional set of Thm 2.2 or violate the tests). Sufficient:
X_g^{>e} = 0 (that is, dim R/Q_inf(f,g) <= e, implied by (S2') dim R/(A_f+A_g) <= e), or
phi-bar_g algebraic over k. Every one of these is impossible at a minimizer, so proving
any of them for every f is equivalent to rho_I = -1. No mechanism tried here supplies one.
