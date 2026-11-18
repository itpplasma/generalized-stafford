# Two Laurent shifts over coefficient surfaces

Let \(C\) be a commutative Noetherian domain of Krull dimension at most
two. Let \(R=C*G\) be a simple crossed product by \(G=\mathbb Z^2\),
with basis units \(u_g\), coefficient automorphisms \(\sigma_g\) and
unit cocycle. For every finite list of nonzero \(d_i,a_i\in R\) and
arbitrary \(B_i\in R\) there are a common \(H\in R\) and \(U_i,V_i\in R\)
such that
\[
                        1=d_iU_i+(B_i+Ha_i)d_iV_i.                       \tag{1}
\]
In the [compact family](lane-W59-K-compact-witnesses.md), each fixed
polynomial anchor therefore has a finite menu of witnesses covering
the entire parameter space.

*Proof.* We choose three extreme exponents of a multiplier one at a
time. The first two leave only finitely many possible prime orbits.
The last exponent avoids returns on all these orbits. A tie at the
edge joining the first two exponents gives a recurrence on a finite
set of primes, which again leaves only finitely many orbits.

If the coefficient action has a kernel, the
[finite-order proof](lane-W58-D-two-shifts.md) applies in any
dimension. Otherwise it suffices, by the [fixed-tail
theorem](lane-W38-T-fixed-tail.md), to prove \(dR+HdR=R\) for every
\(d\ne0\). Write \(d=\sum_{h\in F}b_h u_h\) with nonzero coefficients.
For a nonzero prime \(P\) let \(G_P\) be its stabilizer. Its orbit
is infinite by simplicity, so the stabilizer has rank zero or one.
In rank one write \(D_P=\mathbb R G_P\).

**Finite intersections.** For each coefficient \(b=b_h\), the
height-one primes containing \(b\) form a finite set \(\mathcal P_b\):
they are minimal over the nonzero principal ideal. List all lines
\(D_P\) for rank-one stabilizers of these primes, and the lines
parallel to the nonzero differences in \(F-F\). Call this list
\(\mathcal D\). Include one arbitrary rational line to handle trivial
stabilizers by a monic. For a nonzero lattice vector \(r\) outside
these lines and any fixed \(x\in G\), all sufficiently large \(N\) give
\[
   V(b,\sigma_{x+Nr} b)\text{ finite},\qquad
   V\big((\sigma_{jr}b:j\in\mathbb Z)\big)\text{ finite}.               \tag{2}
\]
Here \(V\) denotes the set of coefficient primes containing the
specified generators. Indeed the orbit of each member of
\(\mathcal P_b\) under \(r\) is infinite without repetitions. Only
finitely many \(N\) take one listed prime over \(b\) to another
after the fixed shift \(x\). No height-one prime can contain every
\(\sigma_{jr}b\) either. Each ideal in (2) contains a nonzero element
and has only finitely many minimal primes. With no height-one prime
above it, every remaining prime is maximal of height two.

If \(P\) has a rank-one stabilizer with line outside \(\mathcal D\),
only finitely many primes in its orbit contain any one \(b_h\). In
fact they are all fixed by a single \(0\ne r\in G_P\) and hence
belong to the second set in (2). Consequently the shifts \(s\) with
\[
          b_h,\sigma_s(b_h)\in Q\quad\text{for some } Q\in G P            \tag{3}
\]
lie in finitely many cosets of \(G_P\), since both \(Q\) and
\(\sigma_{-s}Q\) are in that finite set.

**The three exponents.** Choose an integral \(w\) outside the listed
lines, and set \(x_0=Lw\) for a positive \(L\) large enough that
all sets \(V(b_h,\sigma_{x_0}b_h)\) are finite by (2). Adjoin to the
list the stabilizer lines of primes in these sets, omitting
\(\mathbb R w\). For every listed line take a normal integral character,
oriented positive on \(w\). The finite list permits a narrow open
cone about \(-w\) strictly negative in every character.

Choose two distinct rational rays on opposite sides of \(-w\)
inside that cone, neither lying on any line of \(\mathcal D\).
Let \(r_1\) be an integral vector along the first. Around the second
choose a small closed interval of rays strictly inside the cone and
strictly on its side of \(-w\). The sectors between \(r_1\) and these
rays have a common open subsector containing \(-w\). At apex \(x_0\)
this subsector contains the origin in its interior.

Start \(H\) at \(u_{x_0}\). Use the
[monic construction, equation (2)](lane-W58-G-prime-stabilizers.md)
for all listed characters. The corrections are finite supports translated
arbitrarily far along \(-w\), so place them strictly inside the common
subsector. Reserve a point \(x_*=-Nw\) there, low enough that any term
\(cu_{x_*}\), \(c\in C\), preserves all obtained monics.

Choose \(x_1=x_0+T r_1\) for a sufficiently large positive integer \(T\).
By (2) all sets \(V(b_h,\sigma_{x_1} b_h)\) are finite. Make a finite
list of prime orbits meeting these sets or
\[
                     V\big((\sigma_{jT r_1}b_h:j\in\mathbb Z)\big)
                            \qquad(h\in F).                              \tag{4}
\]
Finiteness in (4) follows from (2) with \(r=T r_1\).
Keep the orbits whose stabilizers have rank one and unlisted lines.
Choose an integral vector \(r_2\) along an interior ray of the reserved
interval avoiding all their stabilizer lines. By (3), for sufficiently
large \(N\) the point \(x_2=x_0+Nr_2\) gives no return (3) on any kept
orbit, for any \(b_h\).

The triangle with vertices \(x_0,x_1,x_2\) contains the origin, the
corrections and \(x_*\) strictly inside. To see the choices are in
the stated order, express these finitely many interior offsets from
\(x_0\) as positive linear combinations of the unit vectors along the
two rays. The coefficients are uniformly bounded on the closed interval
of possible second rays, by continuity and their positive angle from
the first. Choose \(T\) large enough for the first normalized barycentric
coordinate to be less than one half everywhere, then increase \(N\)
for the second. Add the units at \(x_1,x_2\), also taking their depths
large enough to preserve the monics. At \(x_*\) the
[field specialization, equation (3)](lane-W58-G-prime-stabilizers.md)
puts a nonzero coefficient in \(I=dR+HdR\). The three vertex
coefficients remain units.

**The extremal equations.** Suppose \(m=1+I\ne0\). Choose a
least-height prime over its coefficient annihilator. The primes of
its orbit supporting \(mC\) form a finite nonempty set \(E\) by
minimality. A listed monic excludes trivial or listed stabilizers
by [right support transport](lane-W58-G-prime-stabilizers.md).
Write \(D\) for the remaining stabilizer line. Each normal character
\(\phi\) to \(D\) exposes one exponent \(h\) of \(d\). Give the orbit
the height \(\ell(\sigma_gP)=-\phi(g)\). At every maximizing input
prime \(Q\in E\) the equation \(md=0\) implies \(b_h\in Q\).
If \(\phi\) also exposes one vertex \(x\) of the triangle, then
\(mHd=0\) gives \(\sigma_x(b_h)\in Q\) at the same input prime.
Indeed a unit basis element of degree \(k\) transports support by
\(\sigma_{-k}\), and lower-degree terms cannot reach that output
height. The cocycle contributes only a unit.

No orientation can expose \(x_0\) alone. Its possible return primes
were listed unless \(D=\mathbb Rw\), in which case \(\phi(x_0)=0\)
and the interior origin makes the maximum positive. A tie on the
edge \([x_1,x_2]\) is therefore excluded by the opposite orientation.
If \(x_1\) is exposed alone, the orbit is on the finite list from
\(x_1\). A tie on \([x_0,x_2]\) would give \(D=\mathbb Rr_2\),
excluded for every kept orbit. If the two extrema are the single
vertices \(x_1,x_2\), the return at \(x_2\) is excluded by (3).

It remains to treat a tie on \([x_0,x_1]\). Orient \(\phi\) so this
edge is highest. Its parallel line \(D=\mathbb Rr_1\) differs from
\(\mathbb Rw\). Let \(E_0\subseteq E\) be the nonempty set of maximizing
primes. Each contains \(b_h\) and none contains \(\sigma_{x_0}(b_h)\):
the lines of all primes containing both were listed, except \(\mathbb Rw\).
In the highest layer of \(mHd=0\), the term from \(x_0\) therefore has
support exactly \(\sigma_{-x_0-h}E_0\). Its only possible cancellation
is the term from \(x_1\), whose support there is contained in
\(\sigma_{-x_1-h}E_0\). These two translates of the finite \(E_0\)
have equal size. The forced inclusion gives equality and hence
\(\sigma_{T r_1}E_0=E_0\). Every member of \(E_0\) contains every
\(\sigma_{jT r_1}(b_h)\), putting its orbit on the finite list (4).
The opposite orientation exposes \(x_2\) alone, where (3) again
excludes a return. Every possible orientation has now led to a
contradiction. This proves (1). Compactness gives the finite menu
by the [witness-list theorem](lane-W59-K-compact-witnesses.md).
