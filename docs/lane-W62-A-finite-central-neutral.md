# Finitely generated abelian gradings over finite central algebras

Let \(R=\bigoplus_{g\in G}R_g\) be a nonzero unital simple ring
strongly graded by a finitely generated abelian group \(G\).
Suppose the neutral ring \(B=R_0\) is module-finite over its
commutative Noetherian centre \(C\). For every finite nonempty list
of two-sided regular \(d_i\), offsets \(f_i\), and nonzero \(t_i\),
one \(H\in R\) gives
\[
                    1=d_iU_i+(f_i+Ht_i)V_i\quad(i=1,\ldots,n).       \tag{1}
\]
The matrix ranks of \(H,V_i\) in the classical quotient ring may
be taken at most one. The ring is right Noetherian, all its finitely
generated Goldie-torsion right modules are cyclic, and every right
ideal has at most two generators.
[Module deductions](proof-ledger-generators-2026-11-01.md)

*Proof.* First absorb degrees that commute generically into the
coefficient ring. Then absorb the remaining finite torsion group
by descent to its fixed field. The free quotient acts faithfully
on the new coefficients, as required by the
[faithful lattice theorem](lane-W62-F-lattice-flag.md).

**Coefficients and components.** Each homogeneous component is an
invertible bimodule. Degrees in a free basis give successive strong
integer gradings over right Noetherian rings, and finitely many further
components form a finite module. This proves right Noetherianity for
\(R\) and for every subgroup ring. [Integer step](lane-W58-Z-two-strong-gradings.md)

For each \(g\) fix a finite sum \(1=\sum p_k q_k\) with
\(p_k\in R_g,q_k\in R_{-g}\). For any \(z\) commuting with \(B\),
\[
       \theta_g(z)=\sum p_k z q_k,\qquad
                xz=\theta_g(z)x\quad(x\in R_g).                      \tag{2}
\]
Indeed \(q_kx\in B\); the commutation rule determines the sum
uniquely. It also shows that \(\theta_g(z)\) commutes with \(B\)
by testing against every \(x\in R_g\), and that these maps give a
group action by ring automorphisms of the centralizer. The action
preserves each degree since \(G\) is abelian. Its restriction to
\(C\) is the action on central coefficients.

A nonzero proper invariant ideal \(I\) of \(C\) would extend to such
an ideal in \(R\): its neutral part \(IB\) is proper by localization
at a maximal ideal over \(I\) and Nakayama's lemma for the finite,
faithful \(C\)-module \(B\). Thus \(C\) is reduced and splits as a
finite product of transitively permuted domains, by the minimal-prime
argument of the [commutative reduction](lane-W62-K-commutative-neutral.md).
Pass to the full corner at one component. Its group is the finite-index
stabilizer, its neutral ring is the corresponding factor of \(B\),
and its centre is the component domain. The single-input identity
transfers back by [full-corner transfer](corner-transfer-torsion-absorption-2026-10-31.md);
the [fixed-tail theorem](lane-W38-T-fixed-tail.md) recovers (1) and
its rank bounds. We may assume \(C\) a domain.

Writing \(K=\operatorname{Frac}C\), the \(C\)-torsion of \(B\) is a
two-sided ideal stable under the bimodule action
\(I\mapsto R_gIR_{-g}\), by (2) and finite sums. Its extension would
be a proper ideal of \(R\), since one is torsion-free. Thus all nonzero
coefficients are regular on \(B\) and on its projective components.
Localizing them gives a simple strongly graded ring \(S\): a nonzero
ideal of the localization contains a nonzero integral numerator by
right denominator clearing. The scalar commutation rule gives the
two-sided Ore conditions. The finite dimensional neutral algebra
\(B_K\) has centre \(K\) by scalar clearing. Its Jacobson radical is
invariant under the graded bimodule equivalences: these permute the
maximal proper two-sided ideals, whose intersection in an Artinian
ring is the radical. Its extension would be proper, hence the radical
is zero. Thus \(B_K\) is central simple. Each generic degree contains
a unit, by the [simple Artinian component argument](lane-W62-S-strong-lattice-orders.md).

**Commuting degrees.** Let \(J\) be the kernel of the action on \(C\).
For \(j\in J\) the conjugation of a generic homogeneous unit on
\(B_K\) is \(K\)-linear. By Skolem–Noether it is inner, so we can choose
a unit \(u_j\) of that degree commuting with \(B_K\).
[Skolem–Noether, Lemma 11.6.2](https://stacks.math.columbia.edu/tag/074R)
Any two differ
by a factor in \(K^\times\). As in the
[alternating pairing construction](lane-W62-K-commutative-neutral.md),
the commutators of these units give an alternating bicharacter
\(\beta:J\times J\to K^\times\). Take a maximal isotropic subgroup
\(L\le J\). Its perpendicular in \(J\) is \(L\).

Put \(P_h=\{x\in R_h:xb=bx\ (b\in B)\}\) for \(h\in L\).
After coefficient localization it is the whole line \(Ku_h\), since
a scalar denominator clears \(u_h\) and commutes with \(B\).
The ideal \(P_hP_{-h}\) of \(C\) is nonzero, by taking integral
scalar multiples of the two generic units. It is invariant by (2).
Hence \(P_hP_{-h}=C\). In particular
\[
   A=\bigoplus_{h\in L}P_h \text{ is commutative and strongly graded},
       \qquad B'=\bigoplus_{h\in L}R_h=BA.                              \tag{3}
\]
Commutativity follows inside the generic lines from isotropy.
For strength insert \(1\in P_h P_{-h}\) in each element of
\(P_{h+k}\); the same argument gives \(R_h=B P_h\).
Consequently \(A\) is Noetherian by the subgroup argument, and \(B'\)
is finite over \(A\). Its centre is exactly \(A\): any central element
commutes with \(B\) degree by degree and every \(P_h\) commutes with
\(BA\).

The induced action of \(\Gamma=G/L\) on \(A\) is faithful.
Fixing \(A\) implies fixing \(C\), hence the degree lies in \(J\).
Its generic unit commuting with \(B_K\) must commute with the lines
\(Ku_h\) by (2), since it fixes \(K\). It therefore lies in a degree
in the perpendicular of \(L\), proving faithfulness. In (2) the fine
and coarsened commutation rules on \(A\) agree because the degrees in
\(L\) act trivially there. Reduce once more to a component of the
centre, using (3) and the preceding corner argument for \(B'\).
Faithfulness on the chosen component persists: a stabilizer element
fixing it pointwise fixes every translate pointwise since the group
is abelian. Thus we now have a strong grading by a finitely generated
abelian group \(\Gamma\), with neutral ring \(E\) finite over its
centre \(A\), a Noetherian domain, and faithful action on \(A\).
The preceding generic argument gives \(E_{\operatorname{Frac}A}\)
central simple.

**Finite subgroup and fixed coefficients.** Let \(T\) be the finite
torsion subgroup of \(\Gamma\), let \(D=A^T\), and write
\(K'=\operatorname{Frac}A\). For \(s\ne t\) in \(T\) the differences
\(s(a)-t(a)\), \(a\in A\), generate \(A\): their ideal is nonzero
by faithfulness, invariant under \(\Gamma\) by commutativity, and
\(A\) has no proper nonzero invariant ideal. Thus the homomorphisms
\(\mu_t:A\otimes_D A\to A,\ x\otimes y\mapsto xt(y)\), have
pairwise comaximal kernels: the image of \(\ker\mu_s\) under \(\mu_t\)
contains all these differences. The Chinese remainder theorem gives
\(\sum x_k\otimes y_k\) with images one at the identity and zero
elsewhere. For \(a\in A\) it follows that
\[
                  a=\sum_k x_k\sum_{t\in T} t(y_k a).                  \tag{4}
\]
This is a finite projective dual basis over \(D\). The extension is
faithfully flat: it is projective and integral (use each orbit
polynomial), hence has a nonzero fibre at every maximal ideal.
Extension and contraction of ideals now show that \(D\) is
Noetherian. Orbit products give
\(\operatorname{Frac}D=(K')^T\) and invert every nonzero element
of \(A\) after localizing by \(D\setminus\{0\}\).

Regroup by the free lattice \(\Gamma/T\). Its neutral ring \(N\)
is finite over \(D\), since \(N\) is a finite sum of components
finite over \(E\). The subring \(D\subset Z(N)\) consists of regular
denominators away from zero. Over \(\operatorname{Frac}D\), the ring
\(N\) is strongly \(T\)-graded with central simple neutral algebra
over \(K'\) and a unit in each degree. It is simple: in any nonzero
ideal, shift an element of least support to have nonzero neutral
part. Commuting with \(K'\) and using faithfulness of \(T\) removes
all nonneutral degrees by minimality. Its neutral intersection is
then the whole simple neutral ring. This algebra is finite dimensional
over \((K')^T\) by (4), hence simple Artinian. Finally, by the fixed
field theorem for the finite group of field automorphisms \(T\),
the automorphisms of \(K'\) fixing \((K')^T\) are exactly \(T\).
[Fixed field theorem, Lemma 9.21.6](https://stacks.math.columbia.edu/tag/09I3)
Faithfulness on \(A\) therefore gives faithfulness of \(\Gamma/T\)
on \(D\). All hypotheses of the faithful lattice theorem hold for
this regrouping. When the lattice is zero the simple ring is already
simple Artinian: any proper maximal ideal of \(D\) extends to a proper ideal by
finiteness and Nakayama, hence is zero by simplicity. Thus \(D\) is a
field and the ring is finite dimensional over it. This proves (1).
