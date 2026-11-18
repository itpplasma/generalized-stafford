# The number of prescribed columns after taking direct sums

Let \(R\) be a unital ring, let \(d,t\in R\), and put \(N=R/dR\).
For \(j\ge1\) let \(k_{d,t}(j)\) be the least number of columns of
the form \(h t\), with \(h\in N^j\), generating \(N^j\) over \(R\).
Allow zero columns for the zero module and infinity if generation is
impossible. Equivalently it is the least \(k\) with a factorization
\[
     I_j=(d I_j)U+H(t I_k)V,\qquad
       H\in M_{j,k}(R),\quad V\in M_{k,j}(R).                           \tag{1}
\]
Indeed the columns generate the quotient by \((dI_j)R^j\) exactly
when the standard basis vectors lift by (1).

**Theorem.** For a nonzero simple right Noetherian ring, regular
\(d\) and nonzero \(t\), one has \(k_{d,t}(j)/j\to0\).
There is a two-sided Ore domain with a nonzero \(d\) such that
\(k_{d,d}(j)=2\) for **every** \(j\ge1\). Its scalar equation
\(1=dU+HdV\) fails although every diagonal amplification of size at least
two has a certificate using just two prescribed columns.

*Proof of the limit.* Choose \(1=\sum_{i=1}^l u_i t v_i\). Any generator
\(y\) of a generating list for \(N^j\) is the sum of
\((y u_i)t v_i\). Writing \(\mu\) for the minimum number of generators,
we obtain
\[
           \mu(N^j)\le k_{d,t}(j)\le l\,\mu(N^j).                     \tag{2}
\]
The [asymptotic generator theorem, §§3.1–3.2](source-retaining-compression-2026-11-01.md)
gives \(\mu(N^j)/j\to0\) since \(N\) is finitely generated and
Goldie-torsion. In particular, for any fixed original affine input,
all sufficiently large diagonal amplifications solve it. Clear the
offset on the right as in [equations (4)–(5) and (12)](lane-W40-L-singular-selection.md),
apply (1) to the resulting tail, and pad with zero columns up to \(j\).

**The finite stages.** Use the two-sided Noetherian domains \(S_n\)
of the [generic matrix construction, equations (2)–(3)](lane-W33-P-polynomial-fullness.md),
with generic element \(d_n\) and \(n\ge2\). They are finite over a
commutative affine algebra over the infinite field \(K=\mathbb F_p((x))\).
Over an algebraic closure of \(K\), the division coefficients of
degree \(n\) split into \(n\)-by-\(n\) matrices. Every geometric
coefficient fibre sends \(d_n\) to a matrix of nullity at most one.
For every \(j\ge1\),
\[
                      k_{d_n,d_n}(j)=1+\left\lceil\frac j{n-1}\right\rceil .
                                                                         \tag{3}
\]
For the lower bound, the \(j\) columns of \(d_n I_j\) in (1) and
the \(k\) additional columns give an ordinary factorization through
\(j+k\) copies of \(d_n\). The [exact ordinary width](lane-W33-P-polynomial-fullness.md)
is \(1+\lceil nj/(n-1)\rceil\).

For the upper bound, choose the entries of \(H\) in the constant division
algebra. After splitting, write these entries as matrices \(H_{i l}\)
over the algebraic closure, for \(1\le i\le j,\ 1\le l\le k\).
A fibre matrix \(D\) of nullity one has a left kernel line spanned by
a row \(w\). A nonzero row annihilating \(D I_j\) has blocks
\(\lambda_i w\). It also kills \(H(D I_k)\) exactly when
\[
    w\sum_{i=1}^j \lambda_i H_{i l}\in \langle w\rangle
                          \qquad(1\le l\le k).                         \tag{4}
\]
For fixed projective parameters \([\lambda]\in\mathbb P^{j-1}\)
and \([w]\in\mathbb P^{n-1}\), these are \(k(n-1)\) independent
linear equations in the entries: some \(\lambda_i\ne0\), so varying
\(H_{i l}\) gives every row modulo \(\langle w\rangle\), independently
in each column \(l\). The incidence has smaller dimension than the
parameter space of \(H\) when
\[
                         k(n-1)>j-1+n-1 .                              \tag{5}
\]
Its projection is closed since both projective spaces are proper.
The complement is therefore nonempty and open. In coordinates in a
\(K\)-basis of the division algebra, the \(K\)-rational tuples are
Zariski dense over the algebraic closure, so such a constant \(H\)
exists over \(K\). At fibres with \(D\) invertible the first block
already surjects. At every other fibre (4) excludes a nonzero left
kernel, so the combined block map is surjective. Nakayama and scalar
descent for its finite coefficient-module cokernel give the right
cofactors of (1) over \(S_n\). The integer on the right of (3) satisfies
(5), proving equality.

For a nonprincipal ultraproduct along \(n\to\infty\), right and left Ore
and the domain condition pass from the stages. For fixed \(j\), (3)
eventually equals two. Existence at two and failure at one in (1) both
pass to the ultraproduct. The [central norm ideal and infinite chain](lane-W33-P-polynomial-fullness.md)
exclude simplicity and right Noetherianity of this domain.
