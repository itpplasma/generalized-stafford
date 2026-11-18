# Coefficient selection over valued division rings

Let \(D\) be a division ring of characteristic \(p>0\) with a
nontrivial real valuation \(\nu:D^\times\to\mathbb R\). Thus
\(\nu(xy)=\nu(x)+\nu(y)\), \(\nu(0)=+\infty\) and
\(\nu(x+y)\ge\min(\nu(x),\nu(y))\). No completeness is required.

**Theorem 1.** Let \(D*G\) be a crossed product by an amenable group
acting faithfully modulo inner automorphisms on \(D\). For every finite
list of left regular \(d_i\), nonzero \(t_i\) and arbitrary \(f_i\)
in \(R=D*G\), some \(H\in D\) gives
\[
                     d_iR+(f_i+Ht_i)R=R\qquad\text{for every }i .       \tag{1}
\]
This includes finite coefficient centre and automorphisms that move
the valuation. If \(R\) is simple and right Noetherian, amenability
follows from the right strong rank condition. Taking \(t=ad,\ f=Bd\)
gives the affine identity for every regular \(d\), nonzero \(a\) and
arbitrary \(B\).
[Kropholler–Lorensen, Theorem A](https://arxiv.org/pdf/1901.10001#page=2)

The proof perturbs a coefficient at which finitely many matrix ranks
are maximal. The linear term in a kernel relation then has at least
twice the valuation of the perturbation. Independent automorphisms
isolate that linear term one row at a time.

**Lemma 2.** For finitely many nontrivial real valuations
\(\nu_i\) of \(D\), some \(\pi\in D^\times\) has \(\nu_i(\pi)>0\)
for every \(i\).

*Proof.* For each \(i\) choose \(x_i\) of positive \(\nu_i\)-value.
All valuations are trivial on \(\mathbb F_p^\times\). For every \(j\)
with \(\nu_j(x_i)=0\) let \(\bar x_i\) be its image in the residue
division ring at \(j\). Choose a monic irreducible
\(P_i\in\mathbb F_p[X]\) of degree at least two which kills none of
these finitely many residues. Each algebraic residue excludes only
its minimal polynomial, and there are infinitely many irreducibles.
The element \(y_i=x_i P_i(x_i)^{-1}\) has value
\[
 \nu_j(y_i)=
 \begin{cases}
 \nu_j(x_i),&\nu_j(x_i)>0,\\
 0,&\nu_j(x_i)=0,\\
 (1-\deg P_i)\nu_j(x_i),&\nu_j(x_i)<0.
 \end{cases}                                                           \tag{2}
\]
At either nonzero value the extreme term of \(P_i(x_i)\) is unique.
Thus \(y_i\) has nonnegative value everywhere in the list and positive
value at \(i\). Their product works in any fixed order. \(\square\)

**Lemma 3.** In each of finitely many systems let \(A,C,E\) be matrices
over \(D\) with \(n\) rows, \(C,E\) of the same shape, \(A,E\) separately
of full column rank, and their total column count \(m>n\). Associate
automorphisms \(\tau_i\) to the rows, pairwise distinct modulo inner
automorphisms within each system. For one \(H\in D\) each right
column space of
\[
                    M(H)=[A,\ C+\operatorname{diag}(\tau_i(H))E]       \tag{3}
\]
contains a coordinate vector.

*Proof.* Apply Lemma 2 to all \(\nu\circ\tau_i\) and set
\(a_i=\nu(\tau_i(\pi))>0\). Give vectors and matrices the minimum
valuation of their entries. Then \(\nu(PQ)\ge\nu(P)+\nu(Q)\).
If \(\nu(W)>0\), \(I+W\) is invertible over \(D\) and its inverse
has nonnegative entry valuations. Indeed
\(\nu((I+W)x)=\nu(x)\) for every nonzero column \(x\), giving
injectivity and hence surjectivity in finite dimension. Applying the
equality to the columns of the inverse gives its bound.

Choose \(H\) maximizing the sum of the ranks of all \(M(H)\) and all
\([M(H),e_i]\), with \(e_i\) the coordinate vectors of their respective
targets. For any fixed \(b\in D\) and all sufficiently large integers
\(N\), replacing \(H\) by \(H+b\pi^N\) preserves all these ranks.
Indeed the perturbations tend to zero in every row. An invertible
square submatrix \(P\) stays invertible under a perturbation \(Q\)
when \(\nu(P^{-1}Q)>0\). Ranks therefore cannot decrease, and their
sum was maximal.

Fix a system and suppose it has no coordinate in its image at some
maximizer. At every maximizer where this system has no coordinate,
each row \(i\) has a left annihilator \(\ell\) of \(M(H)\) with
\(\ell_i\ne0\). We prove at all these maximizers that every vector
\(z=(u,v)\) of its right kernel satisfies \((Ev)_i=0\) for every
\(i\). Induct on the distinct values \(a_i\) in increasing order.
For the current value \(a\), restrict the source to
\[
                 L=\{(u,v)\in D^m:(Ev)_i=0\text{ for }a_i<a\}.         \tag{4}
\]
By induction this contains the whole kernel, both at the chosen \(H\)
and at \(H+b\pi^N\) for large \(N\). The two full matrices have the
same rank, the absence of coordinates persists, and therefore their
restrictions to \(L\) have the same rank as each other.

Use a fixed \(D\)-basis of \(L\), and choose a square pivot of that
rank at \(H\). On \(L\), the perturbation
\(\delta M=M(H+b\pi^N)-M(H)\) has valuation at least \(Na-c_b\) in
this basis, for a constant \(c_b\) independent of \(N\).
Each \(z\in\ker M(H)\) lifts to a vector \(z_N\in L\) killed by the
perturbed matrix, with
\(\nu(z_N-z)\ge Na-c'_b\). To see this, fix its free coordinates
and solve the pivot equations. The perturbed pivot inverse is bounded
in valuation from below by the preceding inverse estimate. The other
rows follow from equality of ranks. For rank zero use \(z_N=z\).
The estimate holds in the original coordinates as well, with the
constant adjusted for the fixed basis change.

For any fixed \(\ell M(H)=0\) we have
\(\ell\,\delta M z=-\ell\,\delta M(z_N-z)\).
Both vectors on the right of the matrices belong to \(L\), so
\[
 \nu\!\left(\sum_i\ell_i\tau_i(b)\tau_i(\pi)^N(Ev)_i\right)
                              \ \ge\ 2Na-c''_b .                        \tag{5}
\]
Let \(J=\{i:\ell_i\ne0,\ a_i\ge a\}\). The rows
\((\ell_i\tau_i(b))_{i\in J}\), \(b\in D\), span the full left row
space. Otherwise they kill a common nonzero column, contradicting
independence of outer automorphisms in (2) of the coefficient selection
lemma. Its proof over \(D\) uses no condition on the centre.
[Independence, Lemma 2](lane-W31-O-outer-automorphisms.md)

Choose \(|J|\) values \(b\) giving an invertible matrix. Multiplying
(5) for these finitely many values by its fixed inverse gives, for
each \(i\in J\),
\[
                   \nu\big(\tau_i(\pi)^N(Ev)_i\big)\ge 2Na-C            \tag{6}
\]
with \(C\) independent of \(N\). For \(a_i=a\) a nonzero \((Ev)_i\)
would give value \(Na+\nu((Ev)_i)\), contradicting (6) for large
\(N\). Choosing \(\ell_i\ne0\) at each such row completes the
induction. Now \(Ev=0\) gives \(v=0\) and \(Au=0\) gives \(u=0\).
The kernel has dimension at least \(m-n>0\), a contradiction. The
same maximizing \(H\) therefore works for all the systems. \(\square\)

*Proof of Theorem 1.* In the finite support construction take the
columns \(du_j\) for a Følner set, and the columns \(fu_j,tu_j\)
on a subset where the \(tu_j\) have disjoint supports. Left regularity
and disjointness give the separate column independences and the
Følner inequality gives \(m>n\). At row \(g\), left multiplication
by \(H\) acts on the right coefficient by left multiplication by
\(\tau_g(H)=u_g^{-1}Hu_g\). Distinct degrees give distinct outer
classes. Lemma 3 puts a homogeneous unit in the required right ideal
for each triple. Right multiplication by its inverse proves (1).
[Finite support construction](lane-W31-D-division-coefficients.md)

## Finite coefficient centre

Let \(k=\mathbb F_p\) and \(L=k(x_{ijh}:i,j,h\in\mathbb Z)\). Let
\(\theta,\tau,\beta\) shift the first, second and third index. Put
\(D=L(v;\theta)\), the division ring of skew rational functions with
\(vc=\theta(c)v\), and extend \(\tau,\beta\) to fix \(v\).
Give each \(x_{i0h}\) value one and each other variable value zero,
using minimum monomial weight on polynomials and differences on
fractions. The shift \(\theta\) preserves this integer valuation of
\(L\). The minimum coefficient value on skew Laurent polynomials
in \(v\) is multiplicative: initial forms multiply in the skew
Laurent ring over the associated graded domain of \(L\). It therefore
extends to \(D\), and \(\tau\) moves it. Comparing coefficients of
\(cf=\rho(f)c\) in skew Laurent series
for \(0\ne c\in D,\ f\in L\) gives \(\rho=\theta^h\) on \(L\) for
the least degree \(h\). Hence the centralizer of \(L\) is \(L\),
\(Z(D)=L^\theta=k\), and \(\tau^a\beta^b\) is inner only if
\(a=b=0\). The fixed-field equality follows by moving the
finite support of a rational function to disjoint variables.

Write \(B=D[s^{\pm1};\beta]\) and \(R=B[w^{\pm1};\tau]\) with
\(\tau(s)=s\). This simple Noetherian domain satisfies (1) with finite
coefficient centre. Simplicity follows by the shortest-support
commutator argument. The right quotient \(R/(w-1)R\) identifies with
\(B\), acted on by \(B\) on the right and by \(w\) as \(\tau^{-1}\).
Every nonzero submodule contains \(bB\) for some \(b\ne0\), and
Laurent division makes \(B/bB\) finite dimensional over \(D\).
The submodules \((s-1)^nB\) descend strictly by cancellation and
Laurent width. Thus the quotient is \(1\)-critical.

At \(d=t=w-1,\ f=0\), each central \(H\) leaves \(dR\) proper.
For \(H=x_{000}\),
\(H(w-1)-(w-1)\tau^{-1}(H)=\tau^{-1}(H)-H\) is a nonzero element of
\(D\). [Shortest-support argument and right certificate](lane-W31-O-outer-automorphisms.md)
