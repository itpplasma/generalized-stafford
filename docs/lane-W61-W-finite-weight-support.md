# Finite support in a quotient obstructing prescribed generation

Let \(R\) be a simple unital ring and \(A\subset R\) a commutative
Noetherian domain with the same identity, other than a field. For
every \(r\in R\) assume the bimodule \(ArA\), the group of finite sums
of products \(arb\) with \(a,b\in A\), is finite as a right \(A\)-module.
For every maximal ideal \(p\subset A\) also assume \(ArA/(ArA)p\)
has finite length as a **left** \(A\)-module. This second assumption
holds if \(A\) is affine over a central field of \(R\): its residue
fields are finite extensions by Zariski's lemma, so these quotients
have finite vector-space dimension over that field.

Let \(M\) be a Noetherian right \(R\)-module such that each cyclic
\(A\)-submodule has finite length. Its weights are the maximal ideals
\(p\) of \(A\) for which the primary space
\[
              M(p)=\{m\in M:m p^j=0\text{ for some }j\ge1\}
\]
is nonzero. If a prescribed class \(y+Mt\), \(y\in M,\ 0\ne t\in R\),
contains no generator, it contains some \(z\) such that
\(Q=M/zR\ne0\) has only finitely many weights. At one of these weights
\(Q(p)p^j\ne0\) for every \(j\ge1\). In particular, if for each
\(p\) there is a bound \(j(p)\) with \(M(p)p^{j(p)}=0\), every
prescribed class contains a generator. This includes all modules whose
restriction to \(A\) is semisimple. No grading on \(R\) is assumed.

*Proof.* Fix a cyclic submodule maximal among the prescribed choices.
A source supported at a sufficiently distant weight would enlarge
it. Finite bimodule fibres give the precise finite set of prohibited
weights.

Every vector is a sum of finitely many primary vectors, uniquely:
its cyclic coefficient module has finite length, so is killed by a
product of powers of distinct maximal ideals. The Chinese remainder
theorem gives the projections. In particular a quotient map of such
modules maps each primary part onto its corresponding primary part.

For \(r\in R\) and a maximal ideal \(p\), let \(F(r,p)\) be the finite
set of maximal ideals in the left support of \(ArA/(ArA)p\). If
\(m\in M(q)\) with \(q\notin F(r,p)\), then
\[
                              (mArA)_p=0.                                \tag{1}
\]
Indeed \((mA)\otimes_A(ArA/(ArA)p)=0\) by disjoint support over the
commutative ring \(A\). This tensor product maps onto
\(mArA/(mArA)p\). The latter module is therefore zero. The
module \(mArA\) is finite over \(A\) on the right, as an image of
\(ArA\). Localizing at \(p\) and applying Nakayama's lemma gives (1).

Choose \(z\in y+Mt\) with \(zR\) maximal among these cyclic submodules
by the ascending chain condition. Write \(1=\sum_i a_itb_i\), and
let \(P\) be the finite support of \(zA\). Then
\[
                   \operatorname{supp}_A(M/zR)
                      \subseteq\bigcup_{i,\ p\in P} F(a_it,p).           \tag{2}
\]
For if \(q\) were a weight outside the union, take \(m\in M(q)\)
with nonzero image in \(M/zR\). Some \(w_i=ma_it\) lies outside
\(zR\) since \(m=\sum_i w_i b_i\). Equation (1) makes the
finite-length modules \(w_iA\) and \(zA\) disjointly supported. Their
annihilators are comaximal, so right multiplication by elements of
\(A\) recovers both \(z\) and \(w_i\) from \(z+w_i\), even if one is zero.
This strictly enlarges \(zR\) within the prescribed choices and proves (2).

If \(Q\ne0\) and each of its finitely many primary components were
killed by some power of its prime, then the product of those powers
would annihilate \(Q\). This product contains a nonzero element
because \(A\) is a domain and its maximal ideals are nonzero. But
the annihilator in \(R\) of a nonzero right module over a simple ring
is zero. This proves the unbounded-exponent assertion. Bounds on
\(M(p)\) pass to \(Q(p)\) by surjectivity on primary parts.

**A single weight of unbounded exponent.** In the first Weyl algebra
\(R=\mathbb Q\langle x,\partial\rangle/([\partial,x]-1)\), take
\(A=\mathbb Q[x]\). Normal ordering shows \(ArA\) is contained in the
finite free right coefficient module spanned by
\(1,\partial,\ldots,\partial^d\), where \(d\) is the order of \(r\).
Thus both bimodule assumptions hold. In \(R/xR\), the classes of
\(\partial^n\) are a basis over \(\mathbb Q\), and
\[
           (\partial^n+xR)x=n\partial^{n-1}+xR\quad(n\ge1).
\]
There is one weight \((x)\) and its exponents are unbounded. The
module is simple: repeated right multiplication by \(x\) sends each
nonzero polynomial in \(\partial\) to a nonzero constant at its last
nonzero derivative. Thus every prescribed class has a generator:
if the offset is zero, simplicity of \(R\) gives \(Mt\ne0\), and a
nonzero vector generates. This realizes the necessary quotient support
pattern in a positive module.
