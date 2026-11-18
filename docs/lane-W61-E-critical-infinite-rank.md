# Critical principal quotients of infinite generic coefficient rank

For every integer \(s\ge1\) there is a simple Noetherian domain
\(R=C*\mathbb Z^2\) with centre \(\mathbb F_5\) and a normal coefficient
domain \(C\) of dimension \(s\) such that \(M=R/(u-1)R\) is critical
of right Gabriel–Rentschler dimension \(s\) and
\[
                \dim_{\operatorname{Frac}C}
                     (M\otimes_C\operatorname{Frac}C)=\aleph_0 .          \tag{1}
\]
Here \(u\) is one basis unit. Critical means that every quotient by a
nonzero submodule has smaller dimension. The entire ring satisfies the
[simultaneous affine Stafford identity](lane-W58-G-prime-stabilizers.md). Thus even dimension-one critical
quotients with a two-term defining relation can fall outside the
[finite generic rank theorem](lane-W61-L-finite-generic-rank.md).

*Proof.* A unit twist distinguishes the Laurent degrees. In a normalized
pivot row, a coefficient mixing two degrees would have incompatible
orders at a prime. This forces submodules to split by degree. In degree zero the submodule is
an ideal of a polynomial ring over the fixed field.

**The coefficient ring.** Let \(k=\mathbb F_5\). Take algebraically
independent \(x_i,t_j,z_{h,j}\), where \(i,j\in\mathbb Z\) and
\(1\le h\le s\). Put
\[
 Y_h=z_{h,0},\quad
 K_0=k(t_j,z_{h,j}-Y_h:j\in\mathbb Z,\ 1\le h\le s),\quad
 K=K_0(x_i:i\in\mathbb Z),\quad C=K[Y_1,\ldots,Y_s].                  \tag{2}
\]
Let \(\alpha\) shift just the \(x_i\) forward by one. Let \(\beta\) shift
the other index \(j\) forward by one and fix all \(x_i\). These commuting
automorphisms preserve \(C\) and \(K\). Define the iterated skew Laurent
ring, with invertible generators \(u,v\), by
\[
       uc=\alpha(c)u,\qquad vc=\beta(c)v,\qquad vu=t_0uv\quad(c\in C).   \tag{3}
\]
Indeed \(c\mapsto\beta(c),\ u\mapsto t_0u\) defines an automorphism
of the first skew Laurent ring since the coefficient actions commute
and \(t_0\) is a unit. Thus \(R\) is a Noetherian domain.

For \(mn\ne0\), high powers of \(\alpha^m\beta^n\) move each finite
set of the original independent variables off itself. Its fixed field
in \(\operatorname{Frac}C=k(x_i,t_j,z_{h,j})\) is therefore \(k\).
There is no proper nonzero ideal of \(C\) stable under this automorphism:
take a polynomial in the ideal with least leading monomial in graded
lexicographic order and normalize its leading coefficient to one.
Each \(Y_h\) is sent to itself plus a coefficient in \(K\), so
subtracting the original polynomial from its transform gives zero by
minimality. The polynomial is a nonzero fixed scalar. In particular
the faithful group action is simple on \(C\). In a nonzero two-sided
ideal of \(R\), translate a least-support element to have nonzero
constant term. Its commutators with \(C\) have smaller support and
must vanish. Faithfulness forces that element to be in \(C\), giving
simplicity. The same commutation test gives \(Z(R)=k\). A nonzero
prime of \(C\) cannot be stabilized by any mixed element
\(\alpha^m\beta^n\), hence its stabilizer is contained in one of the two
coordinate axes. The [prime-stabilizer theorem](lane-W58-G-prime-stabilizers.md)
gives the simultaneous identity for all nonzero divisors and tails in \(R\).

**The submodule lattice.** Write \(e_j\) for the class of \(v^j\) in
\(M\). Normal form in the iterated Laurent ring gives
\(M=\bigoplus_{j\in\mathbb Z}e_j C\): in each degree \(j\) the relation
on the left identifies consecutive powers of \(u\) in the right
coefficient basis \(u^i v^j\). This proves (1). Define
\[
 \lambda_0=1,\qquad
 \lambda_j=\prod_{p=-j}^{-1}t_p\quad(j>0),\qquad
 \lambda_j=\prod_{p=0}^{-j-1}t_p^{-1}\quad(j<0).
\]
Moving \(u\) past \(v^j\) by (3), then moving the resulting product
of \(t\)'s to the right of \(v^j\), gives
\[
               (e_j c)u=e_j\lambda_j\alpha^{-1}(c).                     \tag{4}
\]
For \(i\ne j\), the ratio \(\lambda_i/\lambda_j\) has nonzero order
at some variable \(t_p\), whereas \(\alpha^{-1}(h)/h\) has order zero
there for every \(h\in K^\times\), since \(\alpha\) fixes \(t_p\)
and permutes the other independent \(x_i\). Also \(K^\alpha=K_0\)
by disjoint shifts of the \(x_i\).

Let \(N\subseteq M\) be a right \(R\)-submodule. Intersect \(N\) with
the \(K\)-span of a finite set of basis vectors \(e_jY^\nu\), where
\(Y^\nu=\prod_hY_h^{\nu_h}\). This intersection is stable under
\(u^{\pm1}\). Put any basis of it in reduced row echelon form with a
fixed ordering of the columns. Applying (4) to a pivot row of degree
\(i\) and dividing by \(\lambda_i\) preserves all pivot entries, so
uniqueness gives the original row. An entry \(h\) in degree \(j\)
therefore satisfies \(h=\lambda_i^{-1}\lambda_j\alpha^{-1}(h)\).
It is zero for \(i\ne j\) and belongs to \(K_0\) for \(i=j\).
Every element has finite support, so \(N\) splits by degree and its
degree-zero part is the \(K\)-span of its elements over \(K_0\).
Since it is stable under the \(Y_h\), this part equals \(e_0 KJ\),
where \(J\) is an ideal of \(D=K_0[Y_1,\ldots,Y_s]\).

The degree-\(j\) part is the degree-zero part times \(v^j\), since
\(v\) is an invertible degree shift. Conversely, for any ideal \(J\)
of \(D\), the direct sum of all \((e_0 KJ)v^j\) is stable under
\(v^{\pm1}\), \(C\) and \(u^{\pm1}\): the degree-zero piece is stable
under \(C,u^{\pm1}\), and conjugation by \(v\) preserves their subring.
Its intersection with \(e_0D\) is \(e_0J\) by extension of fields.
This yields an inclusion-preserving bijection, with inclusion-preserving
inverse, between submodules of \(M\) and ideals of \(D\).

For completeness the regular module of this polynomial ring is
\(s\)-critical. Induct on \(s\), starting with a field. For any nonzero
proper ideal, choose a nonzero polynomial in it. Over the infinite field
\(K_0\) a linear change makes this polynomial monic in \(Y_s\) up to a
scalar, using a vector where its top homogeneous part is nonzero.
The quotient by the ideal is then finite over the polynomial ring on
\(s-1\) variables, so has dimension at most \(s-1\) by induction,
exactness of dimension and restriction of scalars. In any descending
chain of ideals every nonzero successive factor is a submodule of
such a quotient, except possibly the last factor of a chain ending at
zero. Thus \(D\) has dimension at most \(s\). The chain of powers of
\(Y_s\) has successive factors of dimension \(s-1\), giving equality.
The lattice bijection preserves the descending-chain definition of
dimension on every interval, proving the asserted criticality of \(M\).
