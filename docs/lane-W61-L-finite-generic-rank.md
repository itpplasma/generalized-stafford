# Prescribed generators for modules of finite generic coefficient rank

Let \(C\) be a normal commutative Noetherian domain of finite Krull
dimension, with fraction field \(K\). Suppose a lattice \(G=\mathbb Z^r\),
\(r\ge1\), acts faithfully on \(C\) and the crossed product \(R=C*G\)
is simple. Write \(u_g\) for its basis units. Let \(M\) be a finitely
generated right \(R\)-module of finite generic coefficient rank,
meaning \(\dim_K(M\otimes_C K)<\infty\). For every \(y\in M\) and
\(0\ne t\in R\), there is \(v\in M\) such that
\[
                                M=(y+vt)R.                               \tag{1}
\]
In particular a critical quotient failing the prescribed-generator test
over these rings must have infinite dimension after extending the
coefficients to \(K\).

*Proof.* On height-one prime orbits with one end, transport integral
lattices away from the finitely many poles of the action matrices.
The remaining exceptional orbits have a stabilizer of corank one.
One leading-term relation per such orbit will remove all residual
support above it.

**Division into prime orbits.** On a right \(K*G\)-module
\(V\) of finite dimension over \(K\), choose a \(K\)-basis, and for each height-one
prime \(p\subset C\) let \(L_p\) be the standard lattice on this
basis over the discrete valuation ring \(C_p\). Right multiplication
by \(u_g\) transports \(C_p\)-lattices to lattices over
\(C_{\sigma_{-g}p}\). On lattices these transports define a group
action: the discrepancy in a product of basis units is a coefficient
unit. For each of the finitely many signed basis generators of \(G\),
transport carries \(L_p\) to the standard lattice at the other end
except on finitely many edges. This follows by clearing denominators
of its matrix and inverse and using finite height-one support of
a nonzero element of a Noetherian normal domain.

Draw each orbit as the Cayley graph of \(G/G_p\) in these generators,
where \(G_p\) denotes the stabilizer. A nonzero prime cannot have
finite orbit: the product of its finitely many translates would be
a nonzero proper invariant ideal. An orbit whose quotient has free
rank at least two has one end: deleting finitely many edges leaves
one infinite component and finitely many finite components. Indeed
the quotient is a product of a finite abelian group and a lattice;
in the usual lattice generators the exterior of a sufficiently large
box is connected in rank at least two. To use the given generators,
express each usual generator by a fixed word in the given ones.
Paths outside a larger box then miss the deleted edges. A finite
number of removed edges can give only finitely many components.

On such an orbit the \(L_p\) can be modified at finitely many vertices
to be transported exactly along every edge. Take a point in the
infinite component of the graph with its exceptional edges removed.
Its stabilizer preserves the standard lattice there: for each member
of a finite generating set of \(G_p\), choose a vertex in that
component so far from the exceptional edges that the fixed word for
the member traverses only good edges. It is a loop since \(G\) is
abelian. Connect it to the base point by a good path. The resulting
loop acts on lattices as the same stabilizer element by commutativity.
Now transport the base lattice to every vertex. This is independent
of path by the stabilizer property and agrees with the standard
lattice on the infinite component.
[Free-orbit instance of the lattice argument](lane-W22-B-w-plus-t-anchors.md)

Discard the orbits of free quotient rank one that have an exceptional
edge. They form a finite list of orbits, each with stabilizer of corank
one. On every retained orbit use the transported lattices just
constructed, or the original lattices if there were no exceptional
edges. Write them as \(\Lambda_p\). They differ from the original
family at just finitely many retained primes. Define
\[
 W=\bigcap_{p\ {\rm retained}}\Lambda_p\subset V,\qquad
 U=\{Q\in\operatorname{Spec}C: Q\text{ contains no discarded }p\}.       \tag{2}
\]
Here discarding an orbit discards all its primes. Both sets are
invariant, and \(W\) is an \(R\)-submodule. For one \(0\ne s\in C\),
\[
                  s C^l\subset W,\qquad W\subseteq s^{-1}C_Q^l
                         \quad(Q\in U),\qquad l=\dim_K V.               \tag{3}
\]
Choose \(s\) with sufficiently high orders at the finitely many
modified primes, by taking powers of a product of nonzero elements
in them. At every height-one prime under \(Q\in U\) the local bounds
are then valid. Their intersection gives the second inclusion in (3)
since the normal Noetherian local domain \(C_Q\) is the intersection
of its height-one discrete valuation rings in \(K\); at \(Q=0\) the
inclusion is immediate. The first inclusion follows at every retained
prime directly.

**Quotients supported over the discarded primes.** Suppose
\(N_2\subseteq N_1\subseteq W\) are right \(R\)-submodules having the
same span over \(K\). Put \(E_i=N_i\cap s^{-1}C^l\); these are finite
\(C\)-modules by Noetherianity. For each \(Q\in U\),
\((E_i)_Q=(N_i)_Q\): by (3) the coordinates of any vector of \(N_i\)
can be put in \(s^{-1}C^l\) using one denominator outside \(Q\).
Consequently the support of \(N_1/N_2\) on \(U\) lies in the closed
support of the finite torsion module \(E_1/E_2\), which is proper by
the equality at the generic point. The support on \(U\) is invariant
because the submodules are stable under the basis units. Its closure
in \(\operatorname{Spec} C\) is therefore both invariant and proper.
Simplicity of the action forces that closure to be empty. We have shown
\[
                       (N_1/N_2)_Q=0\qquad(Q\in U).                     \tag{4}
\]

If \(Q\supseteq p\) for a discarded prime, then \(G_Q\) lies in the
rational hyperplane spanned by \(G_p\). Otherwise \(G_Q+G_p\) has
finite index in \(G\), and all its translates of \(p\) lie in \(Q\).
Their sum would be a nonzero proper ideal invariant under this
finite-index subgroup. Intersecting its finitely many conjugates
would give a proper nonzero \(G\)-invariant ideal in the domain.
Thus finitely many integral characters, one killing each discarded
stabilizer, suffice for every prime outside \(U\).

**One generator.** The rank-zero case of (1) is the
[coefficient-torsion theorem](lane-W61-B-coefficient-divisors.md).
All modules in (1) are Goldie-torsion: in finite generic rank,
right multiples of any vector by sufficiently many distinct basis
units are \(K\)-dependent; clear a common coefficient denominator
and then any remaining coefficient torsion. The nonzero relation
is in the crossed-product domain. That domain is right Noetherian
by its iterated skew Laurent presentation. The
[extension calculation](cyclic-critical-reduction-2026-10-31.md)
allows us to remove the coefficient-torsion submodule and argue by
induction on generic rank. View the resulting \(M\) inside
\(M\otimes_C K\) with its extended \(K*G\)-action.

Choose a simple \(K*G\)-submodule \(V\ne0\) there, which exists by
finite \(K\)-dimension. Use (2) on \(V\). There is
\(0\ne m\in M\cap V\cap W\): clear a coefficient denominator to put
a nonzero vector of \(V\) in \(M\), then use the first inclusion in
(3) after clearing its basis coordinates. Write \(N=mR\). Its generic
span is \(V\) by simplicity, so \(M/N\) has smaller rank. By extension
closure it remains to prove (1) for \(N\). Write its offset as \(mf\)
and take \(0\ne d\in\operatorname{ann}_R(m)\) by Goldie torsion.

Apply the [leading-term construction](lane-W58-G-prime-stabilizers.md)
to \(dR+(f+Ht)R\) for the finitely many characters found above,
oriented positive on a common lattice vector \(w\). Retain a monic
in each direction (its unique highest term is one). We can also
require \(z=m(f+Ht)\ne0\). If it vanishes, take a finite fullness
expression \(1=\sum_i a_itb_i\). For any \(k\), some
\(m u_{-kw}a_it\ne0\), since the sum after multiplication by
\(m u_{-kw}\) is nonzero. For large \(k\) adding
\(u_{-kw}a_i\) to \(H\) preserves every monic. For an empty
character list any \(w\ne0\) works.

The submodule \(zR\) has generic span \(V\) and lies in \(N\subseteq W\).
By (4) the support of \(N/zR\) is disjoint from \(U\). If the image of
\(m\) survives, choose a least-height prime over its coefficient
annihilator; the support on its orbit is finite and nonempty since
all its primes of that height are minimal over the annihilator.
The prime contains a discarded \(p\) by (4), so a listed character
kills its stabilizer. The associated monic annihilates the image
of \(m\). Localizing at a maximum of the character height on the
finite support contradicts this by the
[right support calculation](lane-W58-G-prime-stabilizers.md).
Thus \(N=zR\), completing the induction.
