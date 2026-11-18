# Orthant selection and the affine identity in the two-copy ring

Task RC4-P. Mode: DISCOVER. Written proof candidate; not independently audited.

The support restriction in the faithful lattice theorem can be imposed in
every coordinate of its chosen flag. This strengthened induction allows
opposite-chart height patching to be performed twice. The result is the
full prescribed affine identity for every divisor in \(R^{(2)}\), without
a monic normal form.

The proof uses the faithful lattice theorem
[W62-F](lane-W62-F-lattice-flag.md), including its relative induction,
translated-box avoidance and compact-direction construction. It does not
use or promote the monic-divisor result of RC4-X.

## 1. Orthant strengthening of the faithful lattice theorem

Use the hypotheses and notation of W62-F. Thus
\(A=\bigoplus_{g\in G}A_g\) is strongly graded by a finite-rank lattice,
its neutral ring is right Noetherian, and
\(C\subseteq Z(A_0)\) is a commutative Noetherian domain of regular
coefficients such that
\(A_0\otimes_C\operatorname{Frac}C\) is simple Artinian. The grading acts
faithfully on \(C\). Fix a basis \(w_1,\ldots,w_r\) of \(G\), and write
\(g=\sum_h g_h w_h\).

**Theorem 1 (orthant selection).** Given finitely many regular
\(d_i\in A\), arbitrary \(f_i\in A\), nonzero \(t_i\in A\), and integers
\(b_1,\ldots,b_r\), there is one \(H\in A\) such that

\[
 \operatorname{supp}H\subseteq
       \left\{\sum_h g_h w_h:\ g_h\le b_h\text{ for every }h\right\},
                                                               \tag{1}
\]

and every right ideal

\[
                  d_iA+(f_i+Ht_i)A                            \tag{2}
\]

contains a nonzero two-sided ideal of \(A\). If \(A\) is simple,
all the ideals (2) equal \(A\).

Reversing any basis vectors gives the corresponding independent lower
support bounds. This is a statement about the multiplier in the direct
relative induction. No rank reduction or subsequent fixed-tail
transformation is applied to that multiplier.

*Proof.* Strengthen the relative assertion (2) in W62-F by retaining an
upper bound for each flag coordinate already introduced.

Put \(D_j=\sum_{h\le j}\mathbb Z w_h\). For a finite list
\(L_i\supseteq D_j\), the strengthened assertion is that the same
coefficient-ideal conclusion of W62-F holds with \(H\in A_{D_j}\) and

\[
                 g_h\le b_h\qquad(1\le h\le j)                 \tag{3}
\]

on every degree \(g\) of \(H\). Induct on the same lexicographic pair
\((\max_i\operatorname{rank}L_i,j)\). When \(j=0\), (3) is empty and
the coefficient-matrix selection is unchanged. Normalizing the offset
and replacing an anchor or a face input by a right multiple never
changes the multiplier or its support.

There are exactly three places where the proof constructs multiplier
terms.

1. **The initial face solution.** The exposed-face calls have smaller
   maximum subgroup rank and the same \(D_j\). Apply the strengthened
   induction to their finite list with all bounds \(b_1,\ldots,b_j\).
   Their common \(H_0\) satisfies (3). Undoing the right translations of
   the face inputs changes only their right cofactors. If there are no
   face inputs, \(H_0=0\) satisfies every bound.
2. **The compact-direction corrections.** The normalized directions
   satisfy
   \(\lambda|D_{j-1}=0\) and \(\lambda(w_j)=1\). Hence for
   \(g\in D_j\), \(\lambda(g)=g_j\), independently of its earlier
   coordinates. Every retained-highest-part cutoff therefore remains
   valid if those earlier coordinates are made more negative.

   The avoidance step in W62-F works along every sequence of translated
   lattice boxes whose side lengths tend to infinity. Choose such boxes
   inside (3), with their \(j\)-th coordinates also below the current
   preservation cutoff. For example, after incorporating that cutoff
   into \(b_j\), take the \(h\)-th interval
   \([b_h-3n,b_h-n]\) for each \(h\le j\). The finite collection of
   dense-orbit prime tests is simultaneously avoided in some such box.
   The ensuing additive avoidance chooses a homogeneous correction in
   that degree. Each correction satisfies every bound in (3).

   The finite-branching ascending-chain termination argument is
   unchanged. The face protection for directions outside the compact
   sets is also unchanged: its error estimate expressly permits
   arbitrary \(D_{j-1}\)-coordinates at sufficiently low \(j\)-th
   coordinate. Thus its uniform estimate holds on this smaller set of
   corrections.
3. **The preceding-subgroup correction.** Let \(H_1\) be the multiplier
   after the compact construction. Choose the same integral homogeneous
   \(y\) of degree \(-Nw_j\) as in W62-F, with \(N\) large enough for the
   preservation cutoff and for \(-N\le b_j\). In the call at \(j-1\),
   impose the earlier bounds \(b_1,\ldots,b_{j-1}\) on \(H'\).
   Then \(H'y\) has these earlier bounds and \(j\)-th coordinate
   \(-N\). Consequently \(H=H_1+H'y\) satisfies (3).

The final prime-orbit contradiction in W62-F depends only on the
retained directional relations and the preceding-subgroup coefficient
ideal. Both have been obtained without alteration. This proves the
strengthened relative assertion. At \(j=r\), its nonzero invariant
coefficient ideal generates a nonzero two-sided ideal, proving the
theorem. \(\square\)

The distinction from the original statement is material: a single
half-space bound does not imply (1). The proof above restricts each
choice in the induction and invokes its induction hypothesis with all
the bounds simultaneously.

## 2. A height patch that retains a second support bound

We state the part of the rank-one patch that will be used twice.
Let \(T=C(X,Y;\sigma,b)\) be a simple right Noetherian generalized Weyl
algebra with

\[
 Xc=\sigma(c)X,\quad Yc=\sigma^{-1}(c)Y,\quad
 YX=b,\quad XY=\sigma(b),
                                                               \tag{4}
\]

where \(b\) is central in \(C\), \(X,Y\) are regular, and
\(bC+\sigma^j(b)C=C\) for every \(j\ge1\).
Give it the first grading \(\deg X=1,\deg Y=-1,\deg C=0\).
Suppose it also has a commuting integer grading \(\nu\) with
\(\nu(X)=\nu(Y)=0\), extending to both Laurent charts.

**Lemma 2 (patch with a retained bound).** Assume that each of
\(T_X\) and \(T_Y\) has the finite-list affine identity with a multiplier
whose support can be bounded below simultaneously:

- in the exponent of its Laurent variable \(X\), respectively \(Y\);
- in the grading \(\nu\).

Then, for every finite list of regular \(d_i\in T\), arbitrary
\(f_i\in T\), nonzero \(t_i\in T\), and integer \(L\), there is a common
\(H\in T\), supported in \(\nu\)-degrees at least \(L\), for which

\[
                         d_iT+(f_i+Ht_i)T=T.                    \tag{5}
\]

*Proof.* The opposite-chart argument of W45-G is performed with the
additional bound retained on both of its multipliers.

In \(T_Y\), choose a common \(H_-\) with nonnegative \(Y\)-exponents and
\(\nu\)-degrees at least \(L\). Nonnegative \(Y\)-exponents put \(H_-\)
in \(T\). Clear each pair of right cofactors by a common right power of
\(Y\), obtaining

\[
             Y^{m_i}=d_iA_i+(f_i+H_-t_i)B_i,\qquad A_i,B_i\in T.
                                                               \tag{6}
\]

In \(T_X\), use offsets \(f_i+H_-t_i\). Choose its common \(H_+\) with
\(\nu\)-degrees at least \(L\), nonnegative \(X\)-exponents, and first
degrees so high that

\[
           \min\deg(H_+t_iB_i)>-m_i                            \tag{7}
\]

whenever the product is nonzero. One first-degree lower bound suffices
for the finite list. Put \(H=H_-+H_+\), which lies in \(T\) and retains
the bound on \(\nu\). Clearing the second-chart right cofactors gives

\[
 \begin{split}
  X^{n_i}&\in I_i:=d_iT+(f_i+Ht_i)T,\\
  Y^{m_i}+H_+t_iB_i&=d_iA_i+(f_i+Ht_i)B_i\in I_i.              \tag{8}
 \end{split}
\]

For completeness, the height contradiction uses the exact right-module
order. Give the zero vector height zero. If a nonzero vector \(v\) is
killed by a power of \(X\), let
\(h\ge1\) be its least such exponent and set \(w=vX^{h-1}\ne0\).
Then \(w\sigma(b)=wXY=0\), and

\[
 (vY)X^{h+1}=0,\qquad
 (vY)X^h=w\sigma^{1-h}(b)\ne0.                               \tag{9}
\]

The final inequality follows from the comaximality of
\(\sigma^{1-h}(b)\) and \(\sigma(b)\). Thus \(vY^m\) has height
\(h+m\). A homogeneous element of first degree \(k\) maps \(v\) to a
vector of height at most \(\max(0,h-k)\); coefficients cannot increase
height because \(cX^h=X^h\sigma^{-h}(c)\).

If \(v=1+I_i\ne0\), (8) gives finite height \(h\). Its second line has
\(vY^{m_i}\) of height \(h+m_i\), whereas (7) puts every term of
\(vH_+t_iB_i\) at height at most \(h+m_i-1\). They cannot add to zero.
If \(n_i=0\), the first line already says \(I_i=T\).
The case \(m_i=0\) is covered by the same height comparison.
\(\square\)

The proof also works without the auxiliary grading \(\nu\), by omitting
its bound. Clearing cofactors imposes no bound on their \(\nu\)-degrees;
only the supports of the two multipliers are being retained.

## 3. Four Laurent charts of the two-copy ring

Let

\[
 K=\mathbb F_p(s_i,r_i:i\in\mathbb Z)
\]

for any prime \(p\). Let \(R=R^{(2)}\) have the generators and relations
of W64-X2:

\[
 \begin{gathered}
 X_ik=\sigma_i(k)X_i,\qquad Y_ik=\sigma_i^{-1}(k)Y_i,\\
 X_1Y_1-Y_1X_1=s_0,\qquad X_2Y_2-Y_2X_2=r_0,
 \end{gathered}                                                  \tag{10}
\]

and the generators from different copies commute. The two coefficient
shifts act on the independent \(s\)- and \(r\)-sequences, respectively.
Put \(z_i=Y_iX_i\) and \(D=K[z_1,z_2]\).

We use the structural facts proved in W64-X2, Proposition 2: \(R\) is a
simple Noetherian domain, with centre \(\mathbb F_p\). These hypotheses,
the two Laurent embeddings, and all boundary comaximalities can also be
read directly from its iterated generalized Weyl presentation.

**Lemma 3.** Each of

\[
 R_{X_1,X_2},\quad R_{Y_1,X_2},\quad
 R_{X_1,Y_2},\quad R_{Y_1,Y_2}                              \tag{11}
\]

is a simple right Noetherian crossed product of \(D\) by \(\mathbb Z^2\).
The lattice action on \(D\) is faithful. Consequently Theorem 1 gives
the full finite-list affine identity in each chart, with any prescribed
lower bounds in both displayed Laurent exponents.

*Proof.* Invert the displayed commuting generators. The omitted generator
in each pair is its inverse multiplied by the corresponding \(z_i\) or
translate of \(z_i\). Thus the chart has a homogeneous basis of units
over \(D\), and the two lattice automorphisms are
\(\sigma_1^{\pm1}\) and \(\sigma_2^{\pm1}\). They act faithfully already
on \(K\): a nonzero lattice vector shifts at least one independent
sequence by a nonzero integer.

Each chart is an Ore localization at powers of the displayed regular
generators. Every nonzero ideal contracts nontrivially after right
clearing, so simplicity is retained. Every right ideal is generated
by its contraction, so right Noetherianity is retained. The coefficient
ring \(D\) is a commutative Noetherian domain. Theorem 1 applies with
neutral ring \(D\) and generic neutral ring \(\operatorname{Frac}D\).
To obtain lower bounds, choose the negatives of the two displayed
Laurent degrees as the lattice basis in that theorem. \(\square\)

**Lemma 4 (one remaining Laurent coordinate).** In each of \(R_{X_2}\)
and \(R_{Y_2}\), every finite list of affine inputs has one common
multiplier with support above any prescribed bound in the exponent of
\(X_2\), respectively \(Y_2\).

*Proof.* First use \(T=R_{X_2}\). As a rank-one generalized Weyl algebra
in the first pair it has coefficient ring

\[
               C=K[z_1,z_2][X_2^{\pm1};\sigma_2].
\]

The element \(z_1\) is central in \(C\), since \(\sigma_2(z_1)=z_1\).
Distinct \(\sigma_1\)-translates of \(z_1\) differ by a nonzero sum of
independent \(s_j\), hence by a unit of \(K\), so the comaximalities
required in Lemma 2 hold. The auxiliary grading is the \(X_2\)-exponent.
Its two charts are \(R_{X_1,X_2}\) and \(R_{Y_1,X_2}\), whose simultaneous
two-coordinate bounds are supplied by Lemma 3. Lemma 2 gives the
assertion for \(R_{X_2}\).

For \(T=R_{Y_2}\), replace \(X_2\) by \(Y_2\) and its lattice action by
\(\sigma_2^{-1}\). The first-copy calculation and its comaximalities are
unchanged. Use the other two charts in (11). \(\square\)

## 4. The full affine theorem for \(R^{(2)}\)

**Theorem 5.** For every prime \(p\), every finite nonempty list of
nonzero \(d_i,t_i\in R^{(2)}\), and arbitrary \(f_i\in R^{(2)}\), there
exist one \(H\in R^{(2)}\) and separate \(U_i,V_i\in R^{(2)}\) such that

\[
                         1=d_iU_i+(f_i+Ht_i)V_i
                         \quad\text{for every }i.              \tag{12}
\]

In particular, for all \(d_i,a_i\ne0\) and all offsets \(B_i\), one common
\(H\) satisfies

\[
                         1=d_iU_i+(B_i+Ha_i)d_iV_i.             \tag{13}
\]

*Proof.* Apply the height patch to the second pair. Its coefficient ring is

\[
             C'=K\langle X_1,Y_1\rangle[z_2],
\]

where \(z_2\) is central. Its distinct \(\sigma_2\)-translates differ by
nonzero sums of independent \(r_j\), so they are pairwise comaximal.
Lemma 4 supplies the affine identities in both Laurent charts with
arbitrarily high \(X_2\)- and \(Y_2\)-exponents. Lemma 2, now with no
auxiliary grading, gives (12).

More explicitly, solve first in \(R_{Y_2}\) with the common multiplier
in nonnegative \(Y_2\)-degrees. It is integral. Clear its right cofactors
to retain \(Y_2^{m_i}\) for each input. Solve next in \(R_{X_2}\) at
the resulting offsets, with its common multiplier high enough in
\(X_2\)-degree to satisfy (7) for every retained expression. It too is
integral. Their sum gives (8), and the second-copy height contradiction
proves (12). Thus every offset and tail is retained at both stages.

Taking \(f_i=B_id_i\) and \(t_i=a_id_i\) in (12) gives (13), with all
products in the displayed order. The tails remain nonzero because
\(R^{(2)}\) is a domain. \(\square\)

The usual consequences are cyclicity of every finitely generated
Goldie-torsion right module and two generators for every right ideal,
by the canonical [module and ideal reductions](unmarked-cyclicity-2026-11-01.md).
These are assertions for this exact class, not for arbitrary simple
right Noetherian rings.

## 5. Dependencies, checks, and non-claims

The new content is the coordinate-by-coordinate support induction of
Theorem 1 and its composition through the two height patches. The
unchanged mathematical inputs are:

- W62-F's relative faithful lattice theorem and its translated-box and
  compact-direction arguments;
- W45-G's right-module height computation, reproduced in (9);
- the simple Noetherian domain structure of \(R^{(2)}\) from W64-X2,
  Proposition 2.

No coefficient-ideal hypothesis is imposed on
\(K\langle X_2,Y_2\rangle[t_1]\). No one-sided support assertion is
silently replaced by an orthant assertion. Neither a monic normal form
nor the periodic specialization argument of RC4-X occurs in this proof.

The companion checker
[research/lane_RC4_P_patching.py](../research/lane_RC4_P_patching.py)
checks the ordered retained-expression identity, the finite support
inequalities in both patching directions, and small-characteristic
height controls with formal independent coefficients. These are
algebraic controls, not a proof of the lattice induction.

## Cycle record

**TASK / MODE / RESULT:** RC4-P / DISCOVER / written all-input class theorem.

**CLAIM AND SCOPE:** The multiplier in the faithful lattice theorem can
be restricted to any coordinate orthant translate. Every finite list of
regular anchors, arbitrary offsets, and nonzero tails in the exact
finite-centre two-copy ring \(R^{(2)}\), over every \(\mathbb F_p\), has
the integral common affine multiplier (12)–(13).

**EVIDENCE:** Strengthened relative induction in Theorem 1; opposite-chart
patch with a retained second bound; two successive applications to the
four faithful lattice charts. Independent audit remains required.

**FIRST GAP:** None within Theorem 5, assuming the named unchanged
dependencies. For universal G3, no construction represents every simple
right Noetherian ring by these faithful charts and commuting generalized
Weyl boundaries.

**SURVIVING CONDITIONAL SUFFIX:** The same iterated patch can be applied
to another ring only after its chart hypotheses, support bounds, regular
Ore denominators, and boundary comaximalities are verified.

**NON-CLAIMS:** No universal G1–G3 result; no inference from finite
computations; no claim that the earlier monic-only result already supplied
the marked identity.

**LEDGER:** Proposed positive resolution of FA-39 at all inputs; new
orthant-support version of PR-138. The monic-normal-form obstruction CF-59
remains true but is bypassed for this ring.

**NEXT DISTINCT ACTION:** Independently audit the strengthened induction,
its exact support quantifiers, and all four-chart and height-patch sides;
then look for a verified chart construction in a further open class.
