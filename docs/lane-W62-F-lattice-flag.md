# Prescribed generators for faithful lattice gradings

Let \(R=\bigoplus_{g\in G}R_g\) be strongly graded by a finite-rank
lattice \(G=\mathbb Z^r\), with right Noetherian neutral ring \(B=R_0\).
Let \(C\subseteq Z(B)\) be a commutative Noetherian domain of regular
coefficients with the same identity, such that \(B_K=B\otimes_C K\)
is simple Artinian for \(K=\operatorname{Frac}C\). Suppose the grading
acts faithfully on \(C\), with \(pc=\sigma_g(c)p\) for \(p\in R_g\).
For any finite nonempty list of regular \(d_i\), arbitrary \(f_i\) and
nonzero \(t_i\) in \(R\), there is one \(H\in R\) such that
\[
          d_iR+(f_i+Ht_i)R\text{ contains a nonzero two-sided ideal}
                              \quad\text{for every }i.                   \tag{1}
\]
Regular means a non-zero-divisor on both sides. If \(R\) is simple,
the right ideals in (1) equal \(R\). This gives
\(1=d_iU_i+(B_i+Ha_i)d_iV_i\) at arbitrary regular divisors,
nonzero tails \(a_i\) and offsets \(B_i\) by taking
\(f_i=B_id_i,\ t_i=a_id_i\). In this simple case one may choose \(H\)
and every \(V_i\) of matrix rank at most one in the classical
quotient ring. No single cyclic subaction has to act simply on \(C\);
in particular the theorem applies when \(B=C\) and different
nonzero coefficient primes are fixed in every lattice direction.

*Proof.* Fix a flag of lattice subgroups. At each step construct
leading relations for the primes whose orbit first becomes dense at
that level of the flag. The next correction has fixed low degree at
the current level and can move freely in the preceding subgroup.
Proper faces of the two supports control directions with unbounded
transverse coordinates.

Choose a lattice basis \(w_1,\ldots,w_r\) and put
\(D_j=\sum_{h\le j}\mathbb Z w_h\), with \(D_0=0\).
For \(L\subseteq G\) write \(R_L=\bigoplus_{g\in L}R_g\).
We prove the following relative assertion for every finite list of
subgroups \(L_i\supseteq D_j\), with inputs \(d_i,f_i,t_i\in R_{L_i}\)
as in (1):
\[
 \begin{gathered}
 H\in R_{D_j},\qquad
 C\cap \bigl(d_iR_{L_i}+(f_i+Ht_i)R_{L_i}\bigr)
    \text{ contains a nonzero }D_j\text{-invariant ideal of }C.          \tag{2}
 \end{gathered}
\]
For \(j>0\) the degrees of \(H\) at coordinate \(w_j\) may be
required to lie below any prescribed bound. At \(j=r\) a coefficient
ideal in (2) generates a nonzero two-sided ideal by the scalar
commutation rule. This proves (1).

**Localization and density.** Write \(S_L\) for \(R_L\) with the
nonzero elements of \(C\) inverted. We use the
[generic matrix description](lane-W62-S-strong-lattice-orders.md):
\(S_L=M_m(T_L)\), with \(T_L=\Delta*L\) a crossed product of a
division ring \(\Delta\), and the same matrix units for all \(L\).
This construction uses strong grading, the regular scalar denominators
and simplicity of \(B_K\). It does not use simplicity of a cyclic
action. Every regular right ideal \(dR_L\) contains a right multiple
of \(d\) with all its nonzero homogeneous terms invertible in \(S_L\):
clear a common right denominator of the entries of \(d^{-1}\) over
\(T_L\), then a scalar denominator in \(C\) as in the cited proof.
We may replace \(d\) by this right multiple throughout (2), since
the resulting right ideal is contained in the original one. Every
nonempty face sum of the new \(d\) is regular by the ordered extreme
term test. Also every matrix over \(\operatorname{Frac}T_L\) can be
cleared on the right by an integral regular element: clear a diagonal
\(T_L\)-denominator into \(S_L\), then scalar denominators of both
the diagonal matrix and the resulting numerator. Thus for a given
offset \(f\) there exists regular \(v\in R_L\) with \(fv\in dR_L\).
Replacing the input by \((d,0,tv)\) suffices, since \(tv\ne0\) and
\((f+Ht)v=fv+Htv\). All subgroup rings are right Noetherian by the
successive strong integer-gradings argument.

For a subgroup \(D\) a coefficient ideal \(J\) contains a nonzero
\(D\)-invariant ideal if and only if no prime minimal over \(J\) has
dense \(D\)-orbit in \(\operatorname{Spec}C\). Indeed the closure of
the orbit of \(P\) is the vanishing set of \(\bigcap_{g\in D}\sigma_gP\).
If each minimal prime contains such a nonzero invariant ideal, their
finite product lies in \(\sqrt J\) and a power lies in \(J\), by
Noetherianity. The product is nonzero since \(C\) is a domain.

If \(P\) has dense \(D\)-orbit, its visits to any proper closed subset
have density zero along every sequence of translated lattice boxes
in \(D\) whose side lengths tend to infinity. In the
[translated-box proof](lane-W59-A-uniform-directions.md), positive
upper density would give an invariant mean and a minimal closed set
of positive measure inside that proper set. Its distinct translates
have intersections of measure zero by minimality, so it has a finite
orbit. Their union is proper since the spectrum is irreducible.
The orbit of \(P\) never enters this invariant union, contradicting
positive measure. Thus a finite list of such primes and nonzero
coefficients can be avoided simultaneously, even in boxes whose last
coordinate tends uniformly to minus infinity.

**Induction and the compact set of directions.** Induct
lexicographically on \((\max_i\operatorname{rank}L_i,j)\).
At \(j=0\) choose a common integral coefficient as follows. Take a
nonzero scalar \(c_*\) with every \(c_*E_{ab}\in B\).
[Matrix coefficient selection](lane-W62-M-matrix-coefficient-selection.md)
over the generic subgroups gives \(P\in M_m(C)\) simultaneously for
the anchors \(d_i\), offsets \(f_i\) and tails \(c_*t_i\).
Then \(H=P c_*\in B\). Clearing right scalar denominators puts a
nonzero element of \(C\) in each integral right ideal. A rank-zero
subgroup needs no selection, since its regular anchor is already
invertible in its generic neutral ring.

Let \(j>0\), put \(D=D_j\), and make the reductions to zero offset
and to regular face sums. Normalize directions \(\lambda\) on each
\(L_i\) by \(\lambda|D_{j-1}=0,\ \lambda(w_j)=1\).
Call a direction sufficient for a finite list of expressions from
the current right ideal if the right ideal generated by their
highest \(\lambda\)-parts contains a nonzero \(D\)-invariant coefficient
ideal. For any coefficient \(b\) in this ideal, take a right-linear
expression for \(b\) in the highest parts, keeping precisely the
cofactor terms producing degree zero. The corresponding expression
in the original right ideal has highest part \(b\) if \(b\ne0\).

On any compact set of normalized directions, the
[ascending-chain construction](lane-W62-P-one-simple-direction.md)
makes all directions sufficient, starting at any \(H_0\in R_D\)
and using corrections of arbitrarily low last coordinate in \(D\).
Here are the changes needed for the relative conclusion. For any
one deficient highest-part ideal \(J\) and nonzero highest part \(x\)
of the Ore syzygy tail, \(BxR_L\) contains a nonzero \(b\in C\).
Indeed a least-support element of \(B_KxS_L\) yields a nonzero
neutral term by shifting and commuting with \(K\). Simplicity of
\(B_K\), followed by left and right scalar clearing, gives \(b\).
Choose a minimal prime \(P\) over \(J\cap C\) with dense \(D\)-orbit.
For the finitely many deficient pairs from the compact construction,
the box argument gives one \(g\in D\) with arbitrarily low last
coordinate and \(\sigma_g b\notin P\) in each pair. The domain \(C/P\)
is infinite: otherwise all \(c^q-c\), where \(q=|C/P|\), would vanish
on the dense orbit. They do not vanish identically on the infinite
domain \(C\). Faithfulness makes \(C\) infinite for positive rank.
Hence \(C\sigma_g(b)\) has infinite image modulo \(J\).
Writing \(1=\sum p_n q_n\) in \(R_gR_{-g}\) and
\(b=\sum a_l x r_l\) as above shows that
\(h\mapsto h x+J\), \(h\in R_g\), has infinite additive image:
a finite image would make the images of
\(c\sigma_g(b)=\sum_{n,l}(c p_na_l)x r_lq_n\) finite as \(c\) varies.
Avoiding finitely many infinite-index kernels yields a single
homogeneous correction outside every deficient ideal.

In detail, the current ideal has generators \(d,Ht\); in each input
choose \(dU_0+HtV_0=0\) with \(V_0\) regular by right denominator
clearing. There are finitely many pairs consisting of the leading
right ideal of the retained expressions and
\(x=\operatorname{in}_\lambda(tV_0)\ne0\). The chosen \(h\) makes
\(hx\) the nonzero highest part of the new expression \(htV_0\)
outside each deficient ideal. All retained highest parts survive
because \(\lambda(g)\) is just the last coordinate of \(g\), uniformly
on the compact sets. Finitely branching histories of strictly
growing right ideals terminate by right Noetherianity. A further
correction supported sufficiently low in this last coordinate,
with arbitrary support along \(D_{j-1}\), preserves all the retained
highest parts on these compact sets.

**The two exposed faces.** We next choose the starting \(H_0\) and
the compact sets just used. For each pair \(d,t\), independently
translate each support on the right to contain zero. Use homogeneous
integral elements invertible generically to do this; identities for
the two right multiples give the required containments for the
original pair. Shrink \(L\) to the subgroup generated by \(D\)
and the within-support differences for both supports. The projected
supports then span \((L/D)\otimes\mathbb R\) together. Fix a splitting
of this free quotient. Normalized directions take the form
\(\lambda_0+\alpha\), with \(\lambda_0\) the last coordinate on \(D\)
and \(\alpha\) a real linear functional on the quotient.

List the pairs of projected faces \((F,E)\) of the supports of
\(d,t\) exposed simultaneously by a nonzero functional on the
quotient. Write \(d_F,t_E\) for their full inverse images in the
respective polynomials. Independently translate both to put their
supports in the subgroup generated by \(D\) and their within-face
differences. This subgroup has smaller rank, since the exposing
functional kills all these differences. Face divisors remain regular,
and face tails remain nonzero. The induction hypothesis for all
pairs at once, at the same \(j\), gives one \(H_0\in R_D\) below
the specified cutoff, and in each pair a nonzero \(D\)-invariant
coefficient ideal. Select finite nonzero generators \(b\) of that
ideal. Undo the translations on their right cofactors to obtain
\[
                     b=d_F U_b+H_0 t_E V_b .                             \tag{3}
\]
The projected degrees of \(U_b\) are in \(-a_F+W\), those of \(V_b\)
in \(-a_E+W\), where \(a_F,a_E\) are projected support points on the
respective faces and \(W\) is the real span of both sets of within-face
differences. If no pair occurs for any input, take \(H_0=0\).

Outside a fixed ball in each space of \(\alpha\)'s, at least one such
pair gives highest part \(b\) in \(dU_b+(H_0+h)tV_b\) for all
its chosen generators and all \(h\in R_D\) with last coordinate
sufficiently low. For completeness, if no uniform radii and cutoff
worked, take a sequence in one input with \(\|\alpha_n\|\ge n\) and
permitted correction degrees at most \(-n\) witnessing failure.
Pass to a subsequence along which all within-support differences of
evaluations converge in the extended real line. For each support
take the class at bounded distance from its greatest evaluation.
The restrictions of \(\alpha_n\) to the combined difference span
\(W\) of the two top classes are bounded. Since the projected
supports span together, \(W\) is proper. Subtract uniformly bounded
extensions of these restrictions. For large \(n\) the resulting
functional is constant on each top class and strictly lower on
the other points of that same support. It is nonzero since
\(\|\alpha_n\|\to\infty\). Thus the pair is on the list.
In \((d-d_F)U_b\) and \(H_0(t-t_E)V_b\) every degree tends to minus
infinity. The degrees in \(t_E V_b\) stay bounded. Every term of
\(h t V_b\) therefore has strictly negative degree, irrespective of
the \(D_{j-1}\)-coordinates of \(h\). Equation (3) protects this
pair and contradicts the supposed failure. Zero-dimensional
direction spaces are covered by a ball. Perform the preceding
compact construction inside the balls, respecting this cutoff.
For the resulting \(H_1\), sufficiency in all directions persists
under arbitrary sufficiently low corrections supported in \(D\).

**The preceding subgroup.** Choose an integral homogeneous \(y\)
of degree \(-Nw_j\), invertible generically, with \(N\) large enough
to preserve that sufficiency and the original cutoff. Apply (2) at
\(j-1\) to the same rings, with divisors \(d_i\), offsets \(H_1t_i\)
and nonzero tails \(y t_i\). This is a smaller induction pair.
It gives a common \(H'\in R_{D_{j-1}}\).
At \(H=H_1+H'y\) every \(I=dR_L+HtR_L\) now contains a nonzero
\(D_{j-1}\)-invariant coefficient ideal. All level-\(j\) directions
remain sufficient. We show that \(I\cap C\) must contain a nonzero
\(D_j\)-invariant ideal.

Otherwise take a minimal prime \(P\) over \(I\cap C\) with dense
\(D_j\)-orbit. Its \(D_{j-1}\)-orbit is contained in the proper
closed set given by the nonzero invariant ideal just found. Let
\(L_P\) be its stabilizer in \(L\). Then
\[
                 w_j\notin\operatorname{span}_{\mathbb Q}
                                  (D_{j-1}+L_P).                         \tag{4}
\]
Indeed if a positive multiple belonged to this subgroup, the
\(D_j\)-orbit of \(P\) would be in finitely many translates of the
proper closed set, contrary to density in an irreducible spectrum.
Choose a rational functional killing \(D_{j-1}+L_P\) and normalize
it at \(w_j\). For \(m=1+I\) the support of \(mC\) on this prime
orbit is finite and nonempty. Every orbit prime has the same finite
height as \(P\); to justify minimality at that height, choose
\(P\) of least height among the minimal primes with dense
\(D_j\)-orbit. If an orbit prime containing \(I\cap C\) contained a
smaller minimal prime, the latter would also have dense \(D_j\)-orbit
since the larger one does, giving a contradiction. Thus each supported
orbit prime is minimal over \(I\cap C\).

Give \(\sigma_g P\) height \(-\lambda(g)\) in the orbit and take a
support point \(Q\) of greatest such height. The level-\(j\) highest
parts produce a nonzero \(D_j\)-invariant coefficient ideal. It
cannot be contained in \(Q\), which has dense \(D_j\)-orbit since
the lattice is abelian. Choose \(b\) in the ideal outside \(Q\).
There is an expression in \(I\) with sole highest part \(b\),
as proved above. Localizing its relation on \(m\) at \(Q\) leaves
\(mb\ne0\); every lower term vanishes by right support transport
through its degree. This contradiction proves (2).

Finally in a simple \(R\), (1) in particular gives the zero-offset
test at every regular divisor and one fixed integral rank-one tail,
which exists by right clearing. The
[fixed-tail theorem](lane-W38-T-fixed-tail.md) supplies the stated
rank bounds in the full finite-list conclusion.
