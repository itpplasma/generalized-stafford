# Prescribed generators over commutative degree zero

Let \(R=\bigoplus_{g\in G}R_g\) be a nonzero simple ring strongly graded
by a finite-rank free abelian group \(G\). Strong grading means
\(R_gR_h=R_{g+h}\), where a product denotes finite sums of products.
Suppose \(R_0\) is Morita equivalent to a commutative Noetherian ring.
Then \(R\) is right Noetherian. For every finite nonempty list of
two-sided regular \(d_i\), nonzero \(t_i\), and arbitrary \(f_i\)
there exist \(H,U_i,V_i\in R\) with
\[
                   1=d_iU_i+(f_i+Ht_i)V_i.                         \tag{1}
\]
The ranks of \(H\) and each \(V_i\) in the classical quotient matrix ring
can be taken at most one. In particular, taking \(f_i=B_id_i\) and
\(t_i=a_id_i\) gives the prescribed Stafford identity for every
nonzero \(a_i\) and arbitrary \(B_i\). Every finitely generated
Goldie-torsion right module is cyclic and each right ideal has at most
two generators. [Module deductions](proof-ledger-generators-2026-11-01.md)

*Proof.* Enlarge the commutative coefficient ring by a maximal family
of commuting degrees. The remaining degrees act faithfully. A free
subgroup of finite index suffices because the original domain is a
finite module over the restricted ring.

First reduce to a degree-zero domain \(C\). A commutative Noetherian
neutral ring has no proper nonzero invariant ideal, since its extension
by all components would be such an ideal of \(R\). Its nilradical is
therefore zero. The intersections of all but one of its minimal primes
are pairwise orthogonal and sum to one as ideals, since their sum is
nonzero and invariant. The component domains are transitively permuted.
The corner at one component is full and strongly graded by its
finite-index stabilizer. For a neutral ring Morita equivalent to a
commutative ring, first take the full idempotent in a matrix ring of
the neutral ring realizing this equivalence. Fullness in degree zero
preserves strong grading. These corner reductions and right
Noetherianity by successive integer gradings are proved in the
[component reduction](lane-W58-Z-two-strong-gradings.md).
[Full-corner transfer](corner-transfer-torsion-absorption-2026-10-31.md)
returns the single-input identity to the original simple ring.
The [fixed-tail theorem](lane-W38-T-fixed-tail.md) then gives (1) and
its rank bounds. It remains to prove the identity in the domain case.

Put \(K=\operatorname{Frac} C\). The action \(\sigma_g\) on \(C\) is
determined by \(xc=\sigma_g(c)x\) for \(x\in R_g\).
Inverting nonzero coefficients embeds \(R\) in the crossed product
\(K*G\), a domain by an ordering of \(G\).
Write \(u_g\) for its homogeneous units and \(J=\ker\sigma\).
In \(K*J\) the field \(K\) is central, so
\[
           \beta(j,k)=u_ju_ku_j^{-1}u_k^{-1}\in K^\times
                   \qquad (j,k\in J)                                 \tag{2}
\]
is independent of the chosen units. Centrality and the commutator
product identities make it alternating and multiplicative in each
variable. Choose a subgroup \(H_0\le J\) maximal among those on
which \(\beta\) is identically one. Then
\[
         \{j\in J:\ \beta(j,H_0)=1\}=H_0,                            \tag{3}
\]
since adjoining one element on the left preserves the condition.
Consequently \(A=\bigoplus_{h\in H_0}R_h\) lies in the commutative
domain \(K*H_0\); it is Noetherian by successive integer gradings.

Regroup the components of \(R\) by \(\Gamma=G/H_0\). The resulting
strong grading induces an action of \(\Gamma\) on its commutative
neutral ring \(A\). On \(A\) its value at \(g+H_0\) agrees with
conjugation by \(u_g\): cancel a nonzero element of \(R_g\) in
the scalar commutation rule after localizing. Indeed such an element
is a nonzero scalar times \(u_g\), and every element of \(A\) commutes
with \(K\). If this conjugation fixes \(A\) pointwise it fixes \(C\),
hence \(g\in J\). For each \(h\in H_0\), choose a nonzero element
of \(R_h\). Since \(g\) fixes \(K\), commuting with that element forces
\(\beta(g,h)=1\). Equation (3) gives \(g\in H_0\). Thus the action
of \(\Gamma\) on \(A\) is faithful.

Take a free direct summand \(F\) complementary to the torsion subgroup
of \(\Gamma\), and let \(S\) be the sum of its coarsened components.
The ring \(A\) has no nonzero proper \(\Gamma\)-invariant ideal by
simplicity of \(R\). It has none invariant under \(F\) either: the
product of the finitely many translates of such an ideal would be
nonzero in the domain \(A\), proper, and \(\Gamma\)-invariant.
Every nonzero ideal of \(S\) meets \(A\): take an element of least
support, multiply by a nonzero opposite-degree element so that its
constant term is nonzero, and commute it with \(A\). Each commutator
has smaller support. Faithfulness and the domain property force every
surviving degree to be zero. The intersection with \(A\) is
\(F\)-invariant by strong grading. Hence \(S\) is simple.

The [faithful lattice theorem](lane-W62-F-lattice-flag.md) gives
\[
                         1=vU+XvV                                    \tag{4}
\]
in \(S\) for every nonzero \(v\in S\). At rank zero \(S=A\) is a
field, so (4) holds there as well. Regrouping once more by the finite
group \(\Gamma/F\) makes \(R\) a finite right \(S\)-module: each
component is an invertible bimodule and is finitely generated.
Both rings are domains. For nonzero \(d\in R\), left multiplication
by \(d\) on this module stays injective after tensoring on the right
with the quotient division ring of \(S\). The localized module is
finite dimensional, so this map is onto. Clearing a preimage of one
gives \(dx=v\) for \(x\in R\), \(0\ne v\in S\). Thus the elements
tested in (4) meet every nonzero principal right ideal of \(R\).
The [fixed-tail theorem, finite extension](lane-W38-T-fixed-tail.md)
with prescribed tail one proves (1).
