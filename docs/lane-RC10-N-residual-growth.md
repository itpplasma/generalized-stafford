# Growth of the least residual under successive annihilators

Can a nonzero right ideal \(A\) of a simple right Noetherian ring \(R\)
satisfy \(xA\ne M\) for every \(x\) in a cyclic critical torsion module \(M\)?
For \(A=tR\) this is the [critical test for the full affine identity](cyclic-critical-reduction-2026-10-31.md#1-two-exact-reduction-theorems).

A first failure forces exponential growth over a finite centre and at least
one ordinal step per additional direction over an infinite centre. The
bound holds for **every** final vector. The idea is to impose relations in
several central variables so that only pure powers survive in the leading
terms. The [four-quotient argument](#four-quotients-from-two-corrections)
gives a separate test with just two corrections over any centre.

## The growth bound

The ring is nonzero and unital. Modules are right modules. Torsion means each vector is killed by a
two-sided regular element. Write \(\dim\) for right Gabriel–Rentschler
Krull dimension, with \(\dim 0=-1\). A nonzero module is critical if
every quotient by a nonzero submodule has smaller dimension.
For a Noetherian module \(V\) of dimension at most \(\alpha\), write
\(\ell_\alpha(V)\) for the number of dimension-\(\alpha\) factors in a
critical filtration. This is [additive](lane-RC7-G2-sharpened-normal-form.md#top-stratum-critical-length).
In dimension zero it is composition length.

Take a finitely generated torsion module \(M\). Starting at \(A_0=A\ne0\),
choose \(x_1,\ldots,x_r\in M\), \(r\ge1\), and set
\[
 U_i=x_i A_{i-1},\qquad A_i=A_{i-1}\cap\operatorname{ann}_R(x_i).
 \tag{1}
\]
Here \(\operatorname{ann}_R(x)=\{a\in R:xa=0\}\).
Require the diagonal map \(M\to\bigoplus_i M/U_i\) to be onto.
Equivalently \(U_i+\bigcap_{j<i}U_j=M\) at each step, by lifting one
coordinate at a time. All \(A_i\) are nonzero. For \(0\ne a\in A_{i-1}\),
a regular \(b\) killing \(x_i a\) gives \(0\ne ab\in A_i\).

For a right ideal \(B\) put \(d(B)=\min_{z\in M}\dim(M/zB)\).
Suppose \(e=d(A)\ge0\). For \(d(B)=e\) let \(c(B)\) be the least
\(\ell_e(M/zB)\) among vectors attaining this dimension.

**Theorem.** With \(k=Z(R)\), every list satisfying (1) and the diagonal
condition obeys
\[
\begin{array}{ll}
 |k|=q<\infty: & d(A_r)>e\quad\text{or}\quad
       d(A_r)=e,\quad c(A_r)\ge q^{r-1}c(A),\\
 |k|=\infty: & d(A_r)\ge e+(r-1).
\end{array} \tag{2}
\]
The addition is ordinal. When \(e=0\), the finite-field bound also
holds with \(c\) defined using the length of the semisimple head
(the quotient by the intersection of maximal submodules).
In particular the minimum at \(A_r\) requires no
compatibility with the earlier quotients.

## The polynomial family

Fix any \(z\in M\). In the central polynomial ring \(P=R[X_1,\ldots,X_r]\)
form the right module
\[
 V=M[X_1,\ldots,X_r]\big/\big((z+\textstyle\sum_i x_i X_i)A P\big).
 \tag{3}
\]
For finite \(k\) also impose \(X_i^q=X_i\) on \(V\).
The fibre at \(\lambda\in k^r\) is
\(P_\lambda=M/(z+\sum_i x_i\lambda_i)A\). Put \(F=M/zA_r\)
and \(F_i=M/(zA_r+U_i)\). The diagonal \(F\to\bigoplus_i F_i\)
is onto. Each \(P_\lambda\) is a quotient of \(F\).

Filter \(V\) by the images of the spans of monomials up to each monomial
in lexicographic order \(X_1>\cdots>X_r\). For \(a\in A_{i-1}\)
the relation in (3) reads
\[
 (x_i a)X_i=-za-\sum_{j>i}(x_j a)X_j . \tag{4}
\]
Thus the leading relations kill \(U_i X_i\), and \(zA_r\) vanishes
already in degree zero. Since \(U_i+U_j=M\) for \(i\ne j\), every
mixed monomial disappears. The associated graded module is a quotient of
\[
 F[X_1,\ldots,X_r]\big/\textstyle\sum_i \overline U_i X_i P,
 \qquad \overline U_i=(U_i+zA_r)/zA_r , \tag{5}
\]
with \(X_i^q=0\) in the finite case. Its coefficient bounds are \(F\)
at \(1\) and \(F_i\) at \(X_i^j\), \(j\ge1\).

**Finite centre.** Evaluation identifies \(V\) with
\(\bigoplus_{\lambda\in k^r}P_\lambda\) by polynomial interpolation.
When \(\dim F=e\), the finite filtration in (5) gives
\[
 q^r c(A)
 \le\sum_\lambda\ell_e(P_\lambda)
 \le\ell_e(F)+(q-1)\sum_i\ell_e(F_i)
 \le q\,\ell_e(F). \tag{6}
\]
The last step uses the diagonal surjection. At \(e=0\) the same
inequalities hold for head length, which is monotone on quotients and
subadditive on extensions by left exactness of maps to each simple module.
Minimizing gives (2), since \(A_r\subseteq A\).

**Infinite centre.** Each variable costs a dimension on the fibre side,
but the pure powers in (5) cost only one dimension in total. More precisely,
\[
 e+r\ \le\ \dim_P V\ \le\ \dim_R F+1. \tag{7}
\]
For the lower bound specialize one variable \(X\) at a time. For distinct
\(a_j\in k\) the descending chain \(V\prod_{j=1}^n(X-a_j)\) has
successive factors mapping onto the fibres at \(a_n\), since the preceding
product specializes there to a unit. Starting with final fibres of
dimension at least \(e\), the descending-chain definition gives one
successor per variable.

For the upper bound, taking leading terms preserves inclusions and strict
inclusions of submodules, by reduction in the well-ordered monomials.
Such a map bounds deviation from above by that of the target lattice,
by induction on the target deviation on each chain interval.
In (5) the positive powers form a direct sum of \(X_i F_i[X_i]\),
with the other variables acting by zero, and the quotient is \(F\).

For completeness, \(\dim_{R[X]} L[X]\le D+1\) for Noetherian \(L\)
of dimension \(D\ge0\). The leading coefficients of a submodule in
degrees \(0,1,\ldots\) form an ascending sequence in \(L\), eventually
constant. This also proves Noetherianity by lifting generators up to
stabilization and reducing degrees. In a descending chain of submodules
the stabilized coefficients descend, so consecutive stabilized quotients
have dimension \(<D\) eventually. For each such pair, the graded quotient
of the pair has a tail of the form \(H[X]\) up to degree shift with
\(\dim H<D\), and finitely many lower degrees of dimension at most \(D\).
By induction the tail has dimension at most \(D\) (the tail vanishes for \(D=0\)).
For a pair \(S'\subset S\) the induced filtrations give
\(\operatorname{gr}(S/S')=\operatorname{gr}S/\operatorname{gr}S'\),
so leading-term comparison bounds the actual factor by \(D\).
This proves the polynomial bound and (7). Comparing successors gives (2).

## Supply of directions

If the affine identity fails, take a cyclic critical counterexample \(M\)
of least dimension \(\delta\) over all nonzero tails in \(R\).
Take \(A=tR\) for the failing tail \(t\), possibly singular. For each
finitely generated torsion module \(Q\) of dimension \(<\delta\),
each \(y\in Q\) and each \(a\ne0\), some \(h\in Q\) gives
\(Q=(y+ha)R\) by
[critical filtration and extension](cyclic-critical-reduction-2026-10-31.md#3-the-extension-calculation-retaining-the-affine-tail).

Lists as in (1) with the diagonal condition exist for every \(r\).
With \(T=\bigcap_{j<i}U_j\), keep
\(\dim(M/T)<\delta\), starting with \(T=M\). Pick \(0\ne a\in A_{i-1}\).
Choose \(x_i a\) generating \(M/T\), taking \(x_i a\ne0\) by faithfulness
when \(T=M\). Then \(U_i+T=M\) and criticality gives
\(\dim(M/U_i)<\delta\). The embedding of \(M/(T\cap U_i)\) in
\(M/T\oplus M/U_i\) continues the construction.

For ordinary cyclicity in dimension one, take \(A=R\). The same
construction works at **every critical length** for any noncyclic \(M\)
of dimension one. After choosing \(x_i a\) modulo the finite-length
quotient \(M/T\), [relative dimension drop, Lemma 1](lane-RC8-G2-compatible-presentations.md#relative-dimension-drop)
with correction module \(T\) replaces \(x_i\) by \(x_i+n\), \(n\in T\),
so that \(M/(x_i+n)aR\) has finite length. With correction module
\(M\), initial vector zero and \(0\ne a\in B\), the same lemma gives
\(d(B)=0\) for each nonzero right ideal \(B\) in this noncyclic case.

The cost of adding one coordinate to
the tuple \(u=(x_1,\ldots,x_r)\) is the kernel in
\[
 0\longrightarrow M/zA_r\longrightarrow M^{r+1}/(u,z)A
 \longrightarrow M^r/uA\longrightarrow0. \tag{8}
\]
Indeed the last coordinate survives modulo exactly \(zA_r\).

## Four quotients from two corrections

Fix \(z\) attaining \(e,c(A)\), and put \(Z=zA\). Use (1) with \(r=2\).
For \(W_i=x_i(A_{i-1}\cap\operatorname{ann}_R z)\), require surjectivity
of the diagonal map
\[
 M\twoheadrightarrow M/Z\oplus M/W_1\oplus M/W_2. \tag{9}
\]
The construction above with first vector \(z\) supplies (9), since \(\dim(M/Z)<\delta\) in the critical
case and \(M/Z\)
has finite length in the dimension-one case.

The losses from restricting \(z\) are the common quotients
\[
 D_i=zA_{i-1}/zA_i
 \ \cong\ A_{i-1}/(A_i+(A_{i-1}\cap\operatorname{ann}_R z))
 \ \cong\ U_i/W_i . \tag{10}
\]
Both isomorphisms follow by taking kernels on \(A_{i-1}\).

**Claim.** If \(\dim D_1,\dim D_2\le e\), then
\[
             \ell_e(D_1)+\ell_e(D_2)\ \ge\ 3c(A). \tag{11}
\]

**Proof.** Write \(P(v)=M/vA\). Separate the four choices by the last
correction used. The diagonal map from \(M\) is onto
\[
 P(z)\oplus P(z+x_1)\oplus P(z+x_2)\oplus P(z+x_1+x_2). \tag{12}
\]
Indeed the first two coordinates factor through \(M/Z\) and \(M/W_1\)
respectively. Both last coordinates factor through \(M/W_2\).
They are jointly onto because their kernels sum to a submodule containing
\(W_2\) and, by subtraction, \(x_1 A\supseteq W_1\), hence all of \(M\).
Now use (9). All four coordinates kill \(zA_2\). Restricting (12) to
\(Z\) therefore maps \(Z/zA_2\) onto the last three summands. Its two
factors are \(D_1,D_2\), so each summand has dimension at most \(e\),
necessarily \(e\) by minimality. Additivity gives (11).

**Open step.** Choose the two corrections in (9) so that each \(D_i\)
has dimension at most \(e\) and \(\ell_e(D_i)\le c(A)\). This would
contradict (11) in every characteristic. It allows both losses to be
nonzero. For the [dimension-one normal form](lane-RC7-G2-sharpened-normal-form.md#sharpened-counterexample-normal-form)
with \(A=R\) and \(Z\) cyclic maximal, the target allows one simple
factor at each step. By (10), \(D_i\) embeds in \(M/W_i\), giving
\(\dim D_i<\delta\) in the critical case. In dimension one this gives
finite length without the required bound of one.
