# Affine recovery controlled by residual simple quotients

Research note, 23 November 2026. DISCOVER; submitted for independent audit.
Base: `generalized-stafford` at `21f8dd75fa343f620c2460ed80e27d32d75c03c7`.

A finite-colength cyclic source in a direct power supplies a rank bound
for an affine family in the original module. If the number of parameters
exceeds the overlapping residual-head multiplicity plus the logarithm of
the number of projective tests, that family contains a generator.
The proof retains the existing source exactly. The required bound is
conditional; universal torsion cyclicity is not proved.

## 1. Statement

Let \(R\) contain a central field \(k=\mathbb F_q\). All modules are
right modules. Fix \(r\ge1\), \(u=(u_1,\ldots,u_r)\in M^r\),
\(b\in R\), and \(y\in M\). Put

\[
 L=\sum_{j=1}^r u_jR,\qquad C=(yb)R,\qquad
 U=M^r/uR,\qquad V=M/C.
\]

Assume that \(U,V\) have finite length, every \(u_jb=0\), and
\(M=L+C\). The theorem below requires no simplicity, Noetherianity,
or regularity assumption. Section 3 supplies these data in the torsion
setting.

Let \(\mathcal S\) represent the simple quotient types of \(V\). For
\(S\in\mathcal S\), write

\[
 D_S=\operatorname{End}_R(S),\quad
 W_S=\operatorname{Hom}_R(V,S),\quad d_S=\dim_{D_S}W_S,\quad
 K_S=\operatorname{Hom}_R(U,S),\quad e_S=\dim_{D_S}K_S.
\]

These division rings act on Hom spaces on the left by postcomposition;
\(k\) is central in each \(D_S\). Regard \(W_S\subseteq\operatorname{Hom}_R(M,S)\)
and \(K_S\subseteq\operatorname{Hom}_R(M^r,S)\) through the quotient maps.
The integers \(d_S,e_S\) are multiplicities in the semisimple heads,
not composition lengths. For \(0\ne g\in W_S\), define

\[
 \rho_g=\dim_{D_S}\operatorname{span}_{D_S}
                   \{g(u_1),\ldots,g(u_r)\}.
\]

Assume the projective sets \(\mathbb P_{D_S}(W_S)\) are finite. This
means that each type has either \(d_S=1\) or finite \(D_S\). Their sizes
are \(p_S=1\) when \(d_S=1\), including infinite \(D_S\), and

\[
 p_S=\frac{|D_S|^{d_S}-1}{|D_S|-1}\qquad(D_S\text{ finite}).
\]

**Theorem 1 (Affine recovery).** For every \(0\ne g\in W_S\),

\[
 \rho_g=r-\dim_{D_S}\bigl(K_S\cap(D_Sg)^r\bigr)
          \ge\max\{1,r-e_S\}.                              \tag{1}
\]

If

\[
 \sum_{S\in\mathcal S}\ \sum_{[g]\in\mathbb P_{D_S}(W_S)}
                          q^{-\rho_g}<1,                    \tag{2}
\]

then some \(\lambda\in k^r\) gives

\[
 z=y+\sum_j u_j\lambda_j,\qquad zb=yb,\qquad M=zR.          \tag{3}
\]

In particular, it suffices that

\[
 \sum_Sp_Sq^{-\max\{1,r-e_S\}}<1.                          \tag{4}
\]

If \(V\ne0\), set \(P=\sum_Sp_S\) and \(E=\max_Se_S\). The simple
sufficient condition is

\[
                         r>E+\log_qP.                      \tag{5}
\]

If \(V=0\), take \(\lambda=0\); no projective tests are needed.

## 2. Proof

Centrality of \(k\) makes every candidate in (3) satisfy \(zb=yb\),
so \(C\subseteq zR\).
Thus \(M/zR\) is a quotient of the finite-length module \(V\). It
vanishes exactly when no nonzero simple-target map \(g\in W_S\) kills
\(z\): every nonzero finite-length module has a simple quotient.

Fix \(S,g\ne0\), and abbreviate \(D=D_S\). The map

\[
 D^r\longrightarrow\operatorname{Hom}_R(M^r,S),\qquad
 (a_j)\longmapsto(a_jg)_j
\]

is injective, with image \((Dg)^r\). Evaluation at \(u\) has kernel
\(K_S\), and on this subspace its image is precisely the \(D\)-span
of the \(g(u_j)\). Rank-nullity proves the equality in (1) and the
bound \(r-e_S\). Also \(g\) kills \(C\), so \(M=L+C\) and \(g\ne0\)
ensure that some \(g(u_j)\ne0\). Hence \(\rho_g\ge1\).

The parameter map

\[
 B_g:k^r\longrightarrow S,\qquad
 B_g(\lambda)=\sum_jg(u_j)\lambda_j
\]

is \(k\)-linear. Its image has \(k\)-dimension \(\sigma_g\ge\rho_g\),
because a \(k\)-basis of that image spans its \(D\)-span. Bad parameters
satisfy \(B_g(\lambda)=-g(y)\); their fraction is exactly zero or
\(q^{-\sigma_g}\), and therefore at most \(q^{-\rho_g}\).
Multiplying \(g\) on the left by a nonzero element of \(D\) changes
neither the bad set nor these ranks. A union bound over projective
classes proves (2)--(3). Equation (1) gives (4), whose sum is at most
\(Pq^{E-r}\), proving (5). No independence of the \(u_j\), or
disjointness of bad fibers, is required. \(\square\)

The sharper union bound sums \(q^{-\sigma_g}\) only over classes for
which \(-g(y)\in\operatorname{im}B_g\). The displayed criterion (2)
is its bound in terms of the \(D_S\)-ranks and the residual \(U\).

## 3. Construction in dimension at most one

**Proposition 2.** Let \(R\) be simple and right Goldie, and let \(M\)
be Noetherian, Goldie-torsion, and of Krull dimension at most one.
For every \(r\ge1\), there are \(u,b,y\) with \(U,V\) of finite
length, \(u_jb=0\) for every \(j\), \(M=L+C\), and regular \(b\).
This construction needs no central-field hypothesis and makes no assertion
that the projective test sets are finite.

**Proof.** [RC8, Lemma 1](lane-RC8-G2-compatible-presentations.md),
with initial vector zero, correction module \(M^r\), level one, and
tail one, gives \(u\) with \(U=M^r/uR\) of finite length. Goldie
torsion supplies a common regular \(b\) annihilating its coordinates.
The coordinate map \(U\twoheadrightarrow M/L\) shows that \(M/L\)
has finite length. RC8's equation (2) gives \(\bar y_0\in M/L\)
with \(M/L=(\bar y_0b)R\). Lift to \(y_0\in M\), so
\(M=L+(y_0b)R\).

Apply RC8, Lemma 1, with initial vector \(y_0b\), correction module
\(L\), level one, and tail \(b\). It gives \(l\in L\) such that
\(M/(y_0b+lb)R\) has finite length. Set \(y=y_0+l\). Since
\(lb\in L\), we retain \(M=L+(yb)R\), as required. The zero module
uses zero vectors and \(b=1\). \(\square\)

## 4. Consequence and exact boundary

If \(M\) in Proposition 2 is noncyclic and \(R\) contains
\(\mathbb F_q\), a constructed datum may have a repeated type
\(d_S\ge2\) with infinite \(D_S\). In the finite-projective-set
case, \(V\ne0\) and the quantities \(E,P\) defined above must satisfy

\[
 P\ge q^{\max\{1,r-E\}},\qquad
 \text{equivalently }P\ge q\text{ and }E+\log_qP\ge r.       \tag{6}
\]

Indeed failure of (3) forces the sums in (2) and (4) to be at least
one, while the latter is at most \(Pq^{-\max\{1,r-E\}}\).
Here \(P\) counts projective simple-quotient tests of the single
residual \(M/(yb)R\); \(E\) measures the multiplicity of those same
types in \(M^r/uR\).

Exact retention and affine-fiber counting are already proved in
[W21-E, Proposition 2.7](lane-W21-E-window-sieve.md). The additional
step here is the rank comparison (1) with the finite residual \(U\),
together with the construction in Proposition 2. No historical novelty
claim is made.

**First gap.** RC7/RC8 do not produce data satisfying (2) or bound
\(E,P\) sufficiently to imply (5). Enlarging the tuple can shrink its
common annihilator and enlarge the residual \(V\). Repeated residual
types with infinite Schur division rings also remain outside the finite
count. No universal G1, G2, or G3 conclusion follows at present.

The [companion finite check](../research/check_affine_recovery_heads.py)
tests the retained-source identity, rank formula, and affine counting
on finite module models. It tests the bare lemma, not the simple-Goldie
application; these controls do not replace the proof above.
