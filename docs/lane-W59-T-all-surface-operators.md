# All operators on the surface with every stabilizer line

Let \(C\) be a commutative Noetherian domain with a faithful action
\(\sigma\) of \(G=\mathbb Z^2\), and let \(R=C*G\) be a simple
crossed product. Use the Euclidean distance on \(\mathbb R^2\).
For a prime \(P\) with rank-one stabilizer \(G_P\), let
\(D_P=\mathbb R G_P\) be its stabilizer line through the origin.

**Theorem.** Suppose each \(0\ne b\in C\) admits a finite set of
lines \(\mathcal E_b\) and a finite bound \(M_b\) such that
\[
     b,\sigma_s(b)\in P,\quad \operatorname{rank}G_P=1,\quad
       D_P\notin\mathcal E_b
          \quad\Longrightarrow\quad \operatorname{dist}(s,D_P)\le M_b
                  \qquad(s\in G).                                      \tag{1}
\]
Then for every finite list of nonzero \(d_i,a_i\in R\) and arbitrary
\(B_i\in R\), there is one \(H\in R\) and elements \(U_i,V_i\in R\)
such that
\[
                           1=d_iU_i+(B_i+Ha_i)d_iV_i.                    \tag{2}
\]
In particular (2) holds at **every** nonzero divisor in the
[finite-centre surface order](lane-W59-F-one-coefficient-all-slopes.md).

*Proof.* Place three unit coefficients at the vertices of a large
triangle in the support of a multiplier. In each unhandled direction
one orientation exposes a single vertex far from the stabilizer line.
The two equations at the divisor force a prime to contain both a
coefficient and its translate by that vertex.

By the [fixed-tail equivalence for domains](lane-W38-T-fixed-tail.md)
it suffices to prove \(dR+H dR=R\) at every \(d\ne0\). Write
\(d=\sum_{h\in F}b_h u_h\), where \(F\) is its support and
\(b_h\ne0\). Set \(M=1+\max_h M_{b_h}\). List the rational lines
in the union of the \(\mathcal E_{b_h}\) and the lines spanned by
nonzero differences in \(F-F\). For each take an integral character
with that kernel. Include one arbitrary nonzero character for the
case of a trivial stabilizer. Orient them to take positive values
at a common integral vector \(w\ne0\).

**The three vertices.** Take an integral vector \(v\) independent of
\(w\). Choose a positive rational \(\varepsilon\) small enough that
all listed characters are negative at \(-w\pm\varepsilon v\).
Start the multiplier at the single unit \(u_{s_0}\), with
\(s_0=Lw\) for a positive integer \(L\). Increase \(L\) so that
the closed disk of radius \(M\) about the origin lies in the interior
of the cone with apex \(s_0\) and rays \(-w\pm\varepsilon v\).
Indeed the origin lies on its interior axis and the distances to
the two boundary lines grow linearly with \(L\).

Apply the [highest-part construction](lane-W58-G-prime-stabilizers.md)
in the listed directions. Each correction has support in a translate
of a fixed finite set by \(-Nw\), where \(N\) may be increased at
that step. Require all these supports to lie strictly inside the cone
and keep all previously obtained highest parts. Retain expressions
\(dU+(Hd)V\) having highest part one in each listed direction.
Reserve a point \(s_*=-N_*w\) strictly inside the cone, so low that
adding any \(b u_{s_*}\), \(b\in C\), preserves those parts.

Complete the triangle by two integral vertices
\[
                  s_\pm=s_0+T(-w\pm\varepsilon v)
\]
for a sufficiently large integer \(T\) divisible by the denominator of
\(\varepsilon\). The triangle then contains the disk, \(s_*\) and all
previous correction supports in its interior. Add \(u_{s_+}+u_{s_-}\)
to \(H\). Both terms lie arbitrarily low in every listed direction,
so the monics persist. Finally apply the
[field-chart calculation](lane-W58-G-prime-stabilizers.md) with the
current offset \(Hd\) and tail \(u_{s_*}d\). It chooses \(b\in C\)
for the reserved term so that the ultimate ideal
\[
                           I=dR+H dR
\]
meets \(C\) nontrivially. The three vertex coefficients are units and
the listed monics remain in \(I\).

**The two relations at an extreme prime.** Suppose \(m=1+I\ne0\).
Take a prime of least height over its nonzero proper annihilator in
\(C\). On its orbit the support of \(mC\) is nonempty and finite
because those primes have the same height and are minimal over the
annihilator. The stabilizer has rank less than two by simplicity.
If a listed character kills it, the corresponding monic gives a
contradiction at a maximum of the orbit height, by the
[right support calculation](lane-W58-G-prime-stabilizers.md).

Otherwise the stabilizer spans an unlisted line \(D\). Of the two unit
real characters orthogonal to \(D\), choose an orientation \(\phi\)
exposing a single vertex \(s\) of the triangle. A triangle has no two
parallel edges, so one orientation always works. The disk contained
in its interior gives \(\phi(s)>M\). The character also exposes a
single exponent \(h\) of \(d\), by the difference lines in the list.
In the two operators \(d,Hd\) the leading coefficients are therefore
\(b_h\) and a unit times \(\sigma_s(b_h)\), respectively.

Choose a prime \(Q\) maximizing the height \(\ell(\sigma_g P)=-\phi(g)\)
in the support of \(mC\) on this orbit. For an operator killing \(m\)
whose unique highest term is \(b u_k\), necessarily \(b\in Q\):
otherwise \(mb\) survives at \(Q\), so \(mbu_k\) survives at
\(\sigma_{-k}Q\), where every lower term vanishes. Apply this first to
\(md=0\), then to \(mHd=0\), using the same maximizing input prime
\(Q\). It contains \(b_h\) and \(\sigma_s(b_h)\). Since \(G\) is abelian,
\(D_Q=D\), contradicting (1) because \(\operatorname{dist}(s,D)=\phi(s)>M\).
This proves (2).

**The surface calculation.** In the cited construction \(C=B[X]\),
\(K=\operatorname{Frac} B\), and \(X=y_0\). The primes of the principal
ideal domain \(B\) correspond to affine lattice lines \(\ell\). The
order \(\nu_\ell\) of a rational function in the variables \(y_i,s_i\)
is zero if \(\ell\) meets its finite set of \(y\)-indices at most
once. All nonzero shifts fix only \(\mathbb F_5\) in \(K(X)\). In
particular each nonconstant monic irreducible of \(K[X]\) has trivial
stabilizer up to association, since translation preserves monicity.

Fix \(b\in B[X]\setminus0\). Choose a finite set \(J\subset G\)
containing zero and all \(y\)-indices in rational expressions for the
coefficients of \(b\). Exclude directions spanned by nonzero differences
in \(J-J\). If \(b\) is nonconstant, there are only finitely many
shifts \(s\) for which \(b\) and \(\sigma_s(b)\) have a common factor
in \(K[X]\). Indeed each ordered pair of their original irreducible
factor types permits at most one shift by triviality of the stabilizers.
Choose the bound larger than the norms of all these shifts and larger
than the diameter of \(J\).

For every remaining shift the resultant in \(X\) supplies
\[
       0\ne r_s\in (b,\sigma_s(b))B[X]\cap B ,
       \qquad y\text{-indices of }r_s\ \subseteq J\cup(s+J).           \tag{3}
\]
The Sylvester determinant and its polynomial Bézout identity use only
the input coefficients; the translation of \(X\) adds \(y_s-y_0\),
accounted for by \(0\in J\). For constant \(b\) take \(r_s=b\).
A prime containing both inputs contains \(r_s\), so it contracts in
\(B\) to the prime of some affine line \(\ell\). If the prime has
rank-one stabilizer, this subgroup stabilizes \(\ell\), giving
\(D_P\) as its parallel line through zero. Outside the excluded
directions each of \(J,s+J\) meets \(\ell\) in at most one point.
If \(\operatorname{dist}(s,D_P)>\operatorname{diam}(J)\), the
projections of these two sets on the normal line are disjoint.
Thus their union meets \(\ell\) in at most one point and
\(\nu_\ell(r_s)=0\), contradicting contraction. This verifies (1)
for every coefficient and proves the all-operator assertion.
