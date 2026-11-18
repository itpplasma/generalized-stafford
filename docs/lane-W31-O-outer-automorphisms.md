# Coefficient selection by outer automorphisms

Let \(D\) be a division ring with infinite centre \(K\). An inner
automorphism sends \(x\) to \(cxc^{-1}\) for some \(c\in D^\times\).
Write \(\operatorname{Out}(D)\) for the quotient of the automorphism
group by its inner automorphisms. In a crossed product \(R=D*G\), the
homogeneous units induce a homomorphism \(G\to\operatorname{Out}(D)\).

**Theorem 1.** Suppose \(G\) is amenable and
\(G\to\operatorname{Out}(D)\) is injective. For every finite list of
left regular \(d_i\), nonzero \(t_i\) and arbitrary \(f_i\) in \(R\),
one \(H\in D\) satisfies
\[
                   d_iR+(f_i+Ht_i)R=R\quad\text{for every }i.           \tag{1}
\]
Here left regular means \(d_ix=0\) implies \(x=0\). In particular,
for two-sided regular \(d\), nonzero \(a\) and arbitrary \(B\), putting
\(t=ad,\ f=Bd\) gives \(1=dU+(B+Ha)dV\) for some \(U,V\in R\).

The proof varies \(H\) in finitely many directions in \(D\). At maximum
matrix rank the first varying coefficient of every kernel relation
vanishes modulo the image. Independence of outer automorphisms separates
the rows even when the automorphisms agree on the centre.

## Independence and specialization

**Lemma 2.** Suppose \(\tau_1,\ldots,\tau_n\) are automorphisms of
\(D\) with distinct classes in \(\operatorname{Out}(D)\). If
\[
                      \sum_i l_i\tau_i(b)r_i=0 \quad(b\in D),          \tag{2}
\]
where \(l_i,r_i\in D\), then \(l_i=0\) or \(r_i=0\) for each \(i\).
The conclusion also holds for coefficients in the quotient division ring
\(D(\mathbf Z)\) of a polynomial ring in finitely many commuting central
indeterminates.

*Proof.* Discard terms with a zero factor and absorb each \(r_i\) into
the map by replacing \(\tau_i\) with
\(\rho_i(b)=r_i^{-1}\tau_i(b)r_i\). If the remaining maps admit a
left-linear relation as functions, take a shortest one and normalize
its first coefficient to 1. Evaluating at \(yb\) and subtracting
\(\rho_1(y)\) times the relation at \(b\) eliminates its first term.
Minimality gives \(a_i\rho_i(y)=\rho_1(y)a_i\) for every remaining
coefficient \(a_i\ne0\), contrary to distinct outer classes. A
one-term relation fails at \(b=1\).

For rational coefficients clear one common left denominator of the
\(l_i\) and one common right denominator of the \(r_i\). These
denominators are independent of \(b\). If both factors of one term
are nonzero, their polynomial numerators remain nonzero at some common
central specialization. Indeed each has a \(K\)-linear coordinate of
its coefficients giving a nonzero polynomial over the infinite field
\(K\). The specialized identity contradicts the first part. \(\square\)

We use two rank facts for polynomial matrices with central variables.
First, evaluation cannot increase rank, including partial evaluation
in the centre of a coefficient division-ring extension. An invertible
square submatrix at a point remains invertible generically. Translate
the variables by that point and embed the polynomial ring in a division
ring of iterated Laurent series. The matrix with invertible constant
term has a formal power-series inverse there. Gaussian elimination
preserves rank on extension of division rings. Second, an invertible
generic submatrix \(P\) stays invertible wherever a suitable nonzero
polynomial \(q\) over \(D\) is nonzero. Clear a common right denominator
in \(P^{-1}\) to obtain \(PQ=qI\) with \(Q\) polynomial.

## A coordinate in each image

**Lemma 3.** In each of finitely many systems let \(A,C,E\) be matrices
over \(D\) with \(n\) rows, where \(C,E\) have the same shape. The
columns of \(A\) and those of \(E\) are separately independent, and their
total number \(m\) exceeds \(n\). Assign to the rows automorphisms
\(\tau_i\) with distinct outer classes within that system. There is one
\(H\in D\) such that the right column space of each matrix
\[
             [\,A,\ C+\operatorname{diag}(\tau_i(H))E\,]                \tag{3}
\]
contains a coordinate vector of its target \(D^n\).

*Proof.* Group the distinct restrictions \(\tau_i|_K\) from all systems
as in the field embedding lemma. In characteristic zero take the distinct
restrictions as \(\gamma_c\) and set \(w_i=1\). In characteristic \(p\)
choose one representative per Frobenius class, so that
\(\tau_i(\lambda)=\gamma_{c(i)}(\lambda)^{w_i}\) on \(K\), with
\(w_i=p^{n_i}\), \(n_i\ge0\). Repeated restrictions have the same
representative and weight. The tuples \((\gamma_c(\lambda))_c\) are
Zariski dense over \(K\). [Field embedding lemma](lane-W31-D-division-coefficients.md)

For a finite list \(b_1,\ldots,b_s\in D\) introduce independent central
variables \(Z_{cj}\), put \(F=D(\mathbf Z)\), and write
\[
 h_i=\sum_{j=1}^{s}\tau_i(b_j) Z_{c(i)j}^{w_i},
 \qquad M=[\,A,\ C+\operatorname{diag}(h_i)E\,].                        \tag{4}
\]
Choose a finite list maximizing the sum of the generic ranks of all
\(M\) and all matrices \([M,e_i]\), where \(e_i\) runs through the
coordinate vectors of each system. These integers are bounded.
Extending the list cannot lower any of the ranks, by specializing
the new variables to zero. All these ranks therefore stay fixed in
every extension of the chosen list.

Suppose one system has no coordinate in its generic image. This
remains true after any extension. In every extension its kernel has
the same positive dimension \(k=m-\operatorname{rank}M\), and for
each \(i\) the image has a left annihilating row \(\ell\) with
\(\ell_i\ne0\). We show that all its kernel vectors \((u,v)\) satisfy
\(Ev=0\), treating the distinct weights \(w_i\) in increasing order
and proving each step for every extension.

Fix an extension and a weight \(w\). For all smaller weights assume
the assertion already proved. Define over \(D\) the right subspace
\[
       L=\{(u,v)\in D^m:(Ev)_i=0\text{ if }w_i<w\}.                    \tag{5}
\]
The kernel of \(M\) lies in \(L_F\), the scalar extension of \(L\).
The restriction to \(L_F\) has rank \(\dim_D L-k\), both here and
after adding any new direction \(b\in D\). In the enlarged matrix
substitute the same new central variable \(T\) for all variables of
that direction. The restricted matrix \(M(T)|_L\) still has rank
\(\dim_D L-k\) over \(F(T)\): partial specialization bounds it above
and its value at \(T=0\) bounds it below. On \(L\) the first possible
perturbation has degree \(w\). Its \(i\)-th row at that degree acts
as \(\tau_i(b)(Ev)_i\) when \(w_i=w\), and as zero otherwise.

Every \(z=(u,v)\in\ker M\) lifts to a kernel vector of the restricted
matrix of the form \(z(T)=z+O(T^w)\) over \(F[[T]]\). In a fixed
\(D\)-basis of \(L\), take a square pivot submatrix of size
\(\dim_D L-k\) invertible at zero. Hold the free coordinates of \(z\)
fixed and solve the pivot rows using its power-series inverse. These
solutions satisfy every row by equality of ranks over \(F(T)\). For
rank zero take the constant vector \(z\). Applying any \(\ell M=0\)
to \(M(T)z(T)=0\) now gives at degree \(w\)
\[
                  \sum_{i:w_i=w}\ell_i\tau_i(b)(Ev)_i=0
                         \qquad(b\in D).                               \tag{6}
\]
Both outside factors are independent of \(b\). For each \(i\) of
weight \(w\), choose \(\ell_i\ne0\). Lemma 2 gives \((Ev)_i=0\).
This completes the induction for every extension. Independence of
the columns of \(E\) gives \(v=0\), and that of \(A\) gives \(u=0\),
contrary to \(k>0\).

Thus already at the chosen list every generic image contains a
coordinate. Keep one full-rank square submatrix of each \(M\)
invertible by avoiding the product of nonzero \(K\)-coordinate
polynomials of its denominators. The independent choices
\(Z_{cj}=\gamma_c(\lambda_j)\), \(\lambda_j\in K\), form a dense set
by the field embedding lemma in each column of variables. All ranks
of \(M\) are retained there, while the augmented ranks cannot rise.
The element \(H=\sum_j b_j\lambda_j\) gives (3) in every system.
\(\square\)

*Proof of Theorem 1.* Use a finite Følner set and the right \(D\)-basis
\((u_g)\) of homogeneous units as in the finite support construction.
Its independent columns are the translates \(d u_j\) and disjointly
supported translates \(t u_j\). The rows use
\(\tau_g(b)=u_g^{-1}bu_g\). Their outer classes are distinct. Lemma 3
therefore puts some \(u_g\) in \(dR+(f+Ht)R\) for every triple, with
the same \(H\). Multiplication on the right by \(u_g^{-1}\) proves (1).
[Finite support construction](lane-W31-D-division-coefficients.md)

## A finite kernel on outer automorphisms

**Corollary 4.** If \(R=D*G\) is simple and right Noetherian and the
kernel \(J\) of \(G\to\operatorname{Out}(D)\) is finite, then \(R\)
satisfies the affine identity for all its regular \(d\), nonzero \(a\)
and arbitrary \(B\). Its finitely generated Goldie-torsion right
modules are cyclic, and its right ideals are two-generated.

*Proof.* The subring \(T=D*J\) is right Artinian. Its nilpotent
Jacobson radical is invariant under the homogeneous units and would
extend to a nilpotent two-sided ideal in \(R\), so \(T\) is semisimple.
Since \(J\) acts by inner automorphisms, \(K\subset Z(T)\).
At a primitive idempotent \(e\in T\), write \(\Delta=eTe\).
The corner \(eRe\) is a crossed product of \(\Delta\) by the subgroup
of \(G/J\) stabilizing the class of \(eT\). The field \(Ke\) lies in
\(Z(\Delta)\). [Corner construction, Lemma 3.1](lane-W24-D-finite-kernel.md)

Suppose a corner degree \(gJ\) acts on \(\Delta\) by an inner
automorphism. Correct a unit of that degree by a unit of \(\Delta\)
to obtain \(0\ne y\in eR_{gJ}e\) commuting with \(\Delta\), where
\(R_{gJ}=\bigoplus_{h\in gJ}D u_h\). Choose matrix units
\(E_{ij}\) in the simple block \(T_0\) of \(T\) containing \(e=E_{11}\).
Then
\[
                             y'=\sum_j E_{j1}y E_{1j}                   \tag{7}
\]
commutes with \(T_0\), by multiplying each \(E_{a1}\delta E_{1b}\)
on the two sides, \(\delta\in\Delta\). It has \(ey'e=y\). The block
identity is central in \(T\) and supports \(y'\) on both sides, so
\(y'\) commutes with \(D\). A nonzero coefficient \(c_hu_h\) of
\(y'\) satisfies \(c_h(u_h b u_h^{-1})=bc_h\) for every \(b\in D\).
Hence \(h\in J\), and \(gJ=J\). The corner thus acts faithfully in
\(\operatorname{Out}(\Delta)\).

The right Noetherian corner has finite positive uniform dimension.
It satisfies the right strong rank condition, so its grading group is
amenable. Apply Theorem 1 and full-corner ascent, followed by the
torsion-module and ideal implications.
[Kropholler–Lorensen, Theorem A](https://arxiv.org/pdf/1901.10001#page=2) ·
[Full-corner ascent, Lemma 4.1](lane-W24-D-finite-kernel.md) ·
[Generator consequences](unmarked-cyclicity-2026-11-01.md)

## A noncentral multiplier

Fix a prime \(p\). Let \(K=\mathbb F_p(b_j:j\in\mathbb Z)\) and
\(L=K(x_{ij}:i,j\in\mathbb Z)\) be rational function fields in
independent variables. Let \(\theta,\tau\) shift the first and second
indices of the \(x_{ij}\), respectively, fixing all \(b_j\), and let
\(\beta\) shift the \(b_j\), fixing the \(x_{ij}\). In the skew
rational function division ring \(D=L(v;\theta)\) the rule is
\(vf=\theta(f)v\). Extend \(\tau,\beta\) to fix \(v\). In skew
Laurent series, comparing coefficients in \(cf=\rho(f)c\) for
\(0\ne c\in D,\ f\in L\) shows \(\rho=\theta^h\) on \(L\) for the
least exponent \(h\) of \(c\). In particular the centralizer of
\(L\) in \(D\) is \(L\), by comparing every coefficient at
\(\rho=1\). Thus \(Z(D)=L^\theta=K\). A rational function uses
finitely many variables, so invariance under all shifts removes
every variable with an infinite orbit.

Form \(R=D[w^{\pm1};\tau][s^{\pm1};\beta]\), with \(\beta(w)=w\).
If \(\tau^i\beta^j\) is inner on \(D\), restriction to \(K\) gives
\(j=0\), and coefficient comparison gives \(\tau^i|_L=\theta^h\)
for some \(h\). The independent index shifts force \(i=h=0\).
The ring is right Noetherian by the skew Hilbert basis theorem and
Laurent localization. It is simple: in a nonzero two-sided ideal take
an element of shortest support and normalize its identity coefficient
to 1 by homogeneous units. Its commutators with \(D\) have shorter
support and vanish. A surviving nonidentity coefficient would make
the corresponding automorphism inner. This also gives
\(Z(R)=K^{\langle\beta\rangle}=\mathbb F_p\). The kernel of the
action on \(K\) contains the infinite group generated by \(\tau\).

For \(d=t=w-1\) and \(f=0\), \(dR\) is proper by width in the
\(w\)-degree over the domain \(D[s^{\pm1};\beta]\). Every \(H\in K\)
commutes with \(d\), hence \(dR+HdR=dR\). For \(c=x_{00}\in D\),
\[
                 c(w-1)-(w-1)\tau^{-1}(c)=\tau^{-1}(c)-c
                         \ \in D^\times .                              \tag{8}
\]
Right multiplication by the inverse gives (1). Thus restricting \(H\)
to the coefficient centre would already fail at this principal ideal.
