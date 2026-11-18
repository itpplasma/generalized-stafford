# Locally finite kernels in simple crossed products

A group is locally finite if every finitely generated subgroup is
finite. Let \(R=D*G\) be a simple right Noetherian crossed product
of a division ring \(D\), and write \(K=Z(D)\). The outer action
is the action on \(D\) modulo conjugations by elements of \(D^\times\).

**Theorem.** Suppose the kernel of the action on \(K\) is locally
finite, or \(K\) is infinite and the kernel of the outer action is
locally finite. For every two-sided regular \(d\), nonzero \(a\)
and arbitrary \(B\) in \(R\), there are \(H,U,V\in R\) such that
\[
                          1=dU+(B+Ha)dV .                               \tag{1}
\]
Consequently every finitely generated Goldie-torsion right module is
cyclic, and every right ideal has at most two generators.

*Proof.* Let \(J\) denote the kernel in the applicable hypothesis
and put \(T=D*J\). As a \(G/J\)-graded ring \(R\) has degree-zero
part \(T\). For every right ideal \(I\) of \(T\), projection onto
degree zero gives \(IR\cap T=I\). Ascending chains therefore show
that \(T\) is right Noetherian.

Every regular element \(t\in T\) is a unit. Its support generates
a finite subgroup \(F\subset J\), and multiplication by \(t\)
is injective on the finite right \(D\)-space \(D*F\). Surjectivity
gives a right inverse there, hence an inverse by injectivity.
The ascending chain condition on ideals gives prime ideals of \(T\)
whose finite product is zero. Indeed a maximal ideal among the
two-sided ideals containing no such finite product would be nonprime.
Two strictly larger ideals with product contained in it would each
contain a product of primes, a contradiction. The intersection of
all primes is therefore nilpotent. It is invariant under the
homogeneous units of \(R\), so its left
and right extensions to \(R\) agree and are nilpotent. Simplicity
makes the radical zero. Goldie's theorem now identifies \(T\) with
its semisimple Artinian classical quotient ring, since all regular
elements are units. [Goldie's theorem, McConnell–Robson 2.3.6, cited in §1](lane-W24-D-finite-kernel.md)

In each case \(K\subset Z(T)\). For a primitive idempotent \(e\in T\),
the corner \(eRe\) is a crossed product of \(\Delta=eTe\) by the
subgroup of \(G/J\) stabilizing the simple block of \(e\). Indeed two
primitive idempotents in that block are equivalent, and the equivalence
multiplied by a homogeneous unit gives a homogeneous corner unit. The
construction uses only semisimplicity of \(T\).
[Homogeneous corner units, Lemma 3.1](lane-W24-D-finite-kernel.md)

For the kernel on \(K\), the corner action is faithful already on
\(Ke\). For the kernel of the outer action, a homogeneous unit of
outer-trivial degree can be corrected to commute with \(\Delta\).
Extending it by the matrix units of the simple block gives a nonzero
element of the same coset degree commuting with \(D\). Each nonzero
homogeneous coefficient must then implement an inner action, hence
its degree lies in \(J\). The corner outer action is faithful, and
\(Z(\Delta)\) contains the infinite field \(Ke\). These arguments use only
the finite matrix size of a simple Artinian block. Each element of
\(D*G\) has finite support even for an infinite \(J\).
[Matrix-unit calculation (7)](lane-W31-O-outer-automorphisms.md)

The corner is right Noetherian and has finite positive uniform
dimension, so its grading group is amenable by the right strong rank
condition. Central or outer coefficient selection gives (1) in the
corner. Full-corner ascent and the module implications give the
assertions in \(R\).
[Kropholler–Lorensen, Theorem A](https://arxiv.org/pdf/1901.10001#page=2) ·
[Central selection](lane-W31-D-division-coefficients.md) ·
[Outer selection](lane-W31-O-outer-automorphisms.md) ·
[Ascent, Lemma 4.1](lane-W24-D-finite-kernel.md)

**Example.** Fix an odd prime \(p\). Take independent variables
\(c_{ij}\) indexed by \(\mathbb Z^2\), write
\(L=\mathbb F_p(c_{ij})\), \(K=\mathbb F_p(c_{ij}^2)\), and let two
commuting automorphisms of \(L\) translate the two indices.
The squarefree monomials in the \(c_{ij}\) form a \(K\)-basis of \(L\).
On each finite set of indices the independent sign changes separate
the monomials, and adjoining the square roots bounds the degree
above by their number. The field \(L\) is thus a twisted group algebra
over \(K\) of the direct sum of one cyclic group of order two per index.

In \(M_2(K)\) the matrices \(X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\)
and \(Z=\operatorname{diag}(1,-1)\) satisfy
\(X^2=Z^2=1,\ XZ=-ZX\). The four matrices \(1,X,Z,XZ\) form a
basis. Tensoring gives the kernel algebra \(M_2(L)=K*J\), where
\(J=(\mathbb Z/2)^{(\mathbb Z^2)}\times(\mathbb Z/2)^2\).
Extend the translations to fix the matrices. The resulting ring
\(R=M_2(L*\mathbb Z^2)\) uses ordinary skew Laurent generators for
the two translations and is a crossed product over \(K\) by
\(J\rtimes\mathbb Z^2\). Faithfulness on \(L\) and the shortest-support
argument give simplicity of \(L*\mathbb Z^2\), and iterated skew
Laurent extension gives Noetherianity. The kernel on \(K\) is exactly
\(J\). It is infinite locally finite, and its algebra is a matrix ring.
