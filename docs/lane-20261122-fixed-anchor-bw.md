# Fixed Stafford certificates and unbounded Berest–Wilson invariant

Research note, 22 November 2026. Phase 1. Independent model proof-audits
passed at the frozen revision recorded in the [review](review-20261122-fixed-anchor-bw.md).
No conjecture is claimed proved.

## 1. Exact question and scope

The question is whether bounded Stafford cofactors can supply the missing
bound on the complexity of rank-one projective Weyl modules. This note
refutes the following implication, even with two generators and stable
freeness added:

> A rank-one projective left ideal containing a bounded-degree nonzero
> element, for which a fixed coordinate power gives a bounded-degree
> Stafford certificate, has bounded Berest–Wilson invariant.

The counterexample has fixed certificate degrees in characteristic zero.
Along a sequence of prime characteristics, the anchor and all certificate
coefficients can themselves be fixed. The large quantity is the module
invariant, not the length of the Stafford certificate.

For orientation, Kanel-Belov–Fedorov, [arXiv:2610.33919](https://arxiv.org/abs/2610.33919),
Proposition 2.2, associate rank-one projective left Weyl modules to graph
splittings when the characteristic exceeds twice the map degree.
Their Conjecture 1.9 asks for a degree-dependent bound on the Berest–Wilson
invariant of those particular modules. Their Theorem 1.8 relates boundedness
to arithmetic realization. Corollary 1.10 concerns the implication from
the endomorphism conjecture for \(\operatorname{Mat}_2(A_1)\) to JC2; that
matrix conjecture is distinct from DC2 for \(A_2\).

**First gap.** A bound on ambient scalar cofactors does not yet bound a
presentation of the module, or the complexity of its specified commuting
right action. The examples below do not carry the graph action and center
constraints of Proposition 2.2. They do not refute Conjecture 1.9.

## 2. Conventions and statement

Let \(k\) be a field and

\[
 A=A_1(k)=k\langle x,y\rangle/(yx-xy-1).
\]

All ideals and modules in the construction are **left** ideals and left
modules. We use the Bernstein filtration, \(\deg x=\deg y=1\), and write
\(S=\operatorname{gr}A=k[\xi,\eta]\).

For a nonzero left ideal \(I\), set \(g_I=\gcd(\operatorname{gr}I)\) and
\(J_I=g_I^{-1}\operatorname{gr}I\). The invariant used here is

\[
 \nu(I)=\dim_k(S/J_I).
\]

This is the ideal description of the Berest–Wilson invariant in
Kanel-Belov–Fedorov, Sections 1.4 and 7.1, including positive characteristic.

**Theorem.** Suppose \(m\ge1\) and \(m!\ne0\) in \(k\). Define

\[
 a_m=y^{m+1},\qquad d_m=xy-m,\qquad
 I_m=Aa_m+Ad_m.
 \tag{1}
\]

Then:

1. \(I_m\) is a two-generated, stably free rank-one projective left ideal:
   \(I_m\oplus A\simeq A^2\). It is also a generator: \(A\) is a
   direct summand of \(I_m\oplus I_m\).
2. \(\operatorname{gr}I_m=(\eta^{m+1},\xi\eta)\), and \(\nu(I_m)=m\).
3. For each integer \(1\le N\le m\), there are explicit cofactors
   \(U_{m,N},V_{m,N}\in A\) with
   \(\deg U_{m,N}\le2N\), \(\deg V_{m,N}\le N\), such that
   \[
    1=d_mU_{m,N}+x^Nd_mV_{m,N}.
    \tag{2}
   \]
   The same anchor also has the left certificate
   \[
    1=U_{m,N}d_m+W_{m,N}d_my^N,
    \qquad \deg W_{m,N}\le N.
    \tag{3}
   \]
4. With \(F_jA=0\) for \(j<0\), every integer \(D<m+1\) satisfies
   \[
    I_m\cap F_DA=(F_{D-2}A)d_m.
   \]
   The least possible maximum Bernstein degree of a finite set of
   elements generating this embedded left ideal is exactly \(m+1\).

Consequently, fixing \(N\) and letting \(m\ge N\) vary over a field of
characteristic zero gives unbounded \(\nu\) with fixed certificate degree
bounds, fixed anchor degree two, and two module generators.

**Arithmetic refinement.** Fix \(N\ge1\). For every prime \(p>N\), take
\(k=\mathbb F_p\), \(m=p-1\), and write

\[
 I_p=A_1(\mathbb F_p)y^p+A_1(\mathbb F_p)d,
 \qquad d=yx=xy+1.
 \tag{4}
\]

Then \(I_p\) is a projective generator,
\(I_p\oplus A\simeq A^2\), and \(\nu(I_p)=p-1\). The cofactors in
(2) and (3) are reductions of fixed elements of
\(A_1(\mathbb Z[1/N!])\), independent of \(p\). In particular, taking
\(N=1\) gives the integral identity

\[
 1=d(1-xy)+xdy=(1-xy)d+xdy
 \tag{5}
\]

in every characteristic.

## 3. Filtered presentation and projectivity

We first prove the exact presentation and its associated graded statement
by removing leading-term cancellations. An explicit retraction then proves
stable freeness.

The commutator formula \(y^m x=xy^m+my^{m-1}\) gives

\[
 -xa_m+y^md_m=0.
 \tag{6}
\]

Consider the left \(A\)-linear maps

\[
 \begin{split}
 \alpha:A&\longrightarrow A^2,&
 \alpha(w)&=(-wx,wy^m),\\
 \beta:A^2&\longrightarrow I_m,&
 \beta(u,v)&=ua_m+vd_m.
 \end{split}
 \tag{7}
\]

Place the two basis vectors of \(A^2\) in filtration degrees \(m+1\)
and \(2\). If leading terms cancel in \(ua_m+vd_m\), their common
shifted degree \(D\) gives the homogeneous relation

\[
 \sigma(u)\eta^{m+1}+\sigma(v)\xi\eta=0.
\]

Since \(S\) is a domain, \(\xi\) and \(\eta^m\) are relatively prime,
and both displayed terms are homogeneous of degree \(D\), there is a
homogeneous \(w_0\in S\) of degree \(D-m-2\) with

\[
 \sigma(u)=-\xi w_0,\qquad \sigma(v)=\eta^m w_0.
\]

Choose a PBW lift \(w\in A\) of \(w_0\). Subtracting \(\alpha(w)\)
from \((u,v)\) does not change its image under \(\beta\), by (6),
and strictly lowers the maximal shifted degree. Iteration terminates.
If the image is nonzero, the terminal pair has no top cancellation, so
its leading symbol belongs to \((\eta^{m+1},\xi\eta)\). If the image
is zero, the terminal pair is zero. This proves respectively

\[
 \operatorname{gr}I_m=(\eta^{m+1},\xi\eta),\qquad
 \ker\beta=\operatorname{im}\alpha.
 \tag{8}
\]

The reverse inclusion of graded ideals in (8) follows from the symbols
of the two generators. The map \(\alpha\) is injective because \(A\)
is a domain, as follows from its polynomial associated graded ring.
Thus (7) gives a short exact sequence

\[
 0\longrightarrow A\xrightarrow{\alpha}A^2
 \xrightarrow{\beta}I_m\longrightarrow0.
 \tag{9}
\]

Normal ordering gives

\[
 y^mx^m=\sum_{j=0}^m\binom mj\frac{m!}{j!}x^jy^j.
 \tag{10}
\]

All denominators used next are invertible because \(m!\ne0\). Put

\[
 c_m=\sum_{j=1}^m\frac{\binom mj}{j!}x^{j-1}y^j,
 \qquad e_m=\frac{x^m}{m!}.
\]

Equation (10) says

\[
 -xc_m+y^me_m=1.
\]

Hence the left \(A\)-linear map
\(s:A^2\to A\), \(s(u,v)=uc_m+ve_m\), satisfies
\(s\alpha=\operatorname{id}_A\). Splitting (9) proves
\(A^2\simeq A\oplus I_m\). In particular \(I_m\) is projective and
stably free of rank one.

Finally, (8) has gcd \(\eta\). Consequently

\[
 J_{I_m}=(\eta^m,\xi),\qquad
 S/J_{I_m}\simeq k[\eta]/(\eta^m),
\]

which has dimension \(m\). This proves stable freeness and the invariant
formula. The generator assertion follows from the certificates below.

The cancellation procedure also proves the strictness assertion needed
for the fourth claim. An element of \(I_m\cap F_DA\) has a representation
\(ua_m+vd_m\) with
\(\deg u+m+1\le D\) and \(\deg v+2\le D\), omitting zero terms.
For \(D<m+1\), the coefficient \(u\) must be zero. Conversely every
element of \((F_{D-2}A)d_m\) lies in \(I_m\cap F_DA\). Thus

\[
 I_m\cap F_DA=(F_{D-2}A)d_m\quad(D<m+1).
 \tag{15}
\]

The displayed generators in (1) have maximum degree \(m+1\). Every
element of degree at most \(m\) lies in \(Ad_m\), by (15), whereas
\(a_m\notin Ad_m\): its symbol \(\eta^{m+1}\) is not a multiple
of \(\xi\eta\), the symbol of \(d_m\). Consequently no set of
elements all of degree at most \(m\) generates \(I_m\). The minimum
is therefore exactly \(m+1\). This statement concerns degrees of
elements in the specified embedding \(I_m\subset A\), not a claimed
minimum over every abstract presentation or ideal realization.

## 4. Explicit certificates for fixed coordinate powers

We express \(x^Ny^N\) as a polynomial in \(d_m\); its nonzero constant
term supplies a scalar Bezout identity, and one commutator gives the
required multiplication order.

Let \(E=xy=d_m+m\). Induction from \([y,x]=1\) gives

\[
 x^Ny^N=\prod_{j=0}^{N-1}(E-j)=P_{m,N}(d_m),
 \qquad P_{m,N}(z)=\prod_{j=0}^{N-1}(z+m-j).
 \tag{11}
\]

Define

\[
 c_{m,N}=P_{m,N}(0)=\prod_{j=0}^{N-1}(m-j),\qquad
 Q_{m,N}(z)=\frac{P_{m,N}(z)-c_{m,N}}{z}.
\]

Here \(N\) and \(c_{m,N}\) are nonzero in \(k\), since
\(1\le N\le m\) and \(m!\ne0\). Set

\[
 \begin{split}
 U_{m,N}&=
 \frac{x^Ny^N/N-Q_{m,N}(d_m)}{c_{m,N}},\\
 V_{m,N}&=-\frac{y^N}{N c_{m,N}},\qquad
 W_{m,N}=-\frac{x^N}{N c_{m,N}}.
 \end{split}
 \tag{12}
\]

Since \([d_m,x]=x\),

\[
 x^Nd_m=d_mx^N-Nx^N.
 \tag{13}
\]

Substituting (12), using (13), and then (11), gives

\[
 \begin{split}
 d_mU_{m,N}+x^Nd_mV_{m,N}
 &=\frac{d_mx^Ny^N/N-d_mQ_{m,N}(d_m)
       -x^Nd_my^N/N}{c_{m,N}}\\
 &=\frac{P_{m,N}(d_m)-d_mQ_{m,N}(d_m)}{c_{m,N}}=1.
 \end{split}
\]

The degree bounds in the theorem follow directly from (12), since
\(\deg d_m=2\) and \(\deg Q_{m,N}\le N-1\).

For completeness, the \(k\)-linear anti-involution \(\rho\) of \(A\)
given by \(\rho(x)=y\), \(\rho(y)=x\) preserves the defining relation.
It fixes \(d_m\) and \(U_{m,N}\), and sends \(V_{m,N}\) to
\(W_{m,N}\). Applying \(\rho\) to (2) proves (3), with no change
in the anchor or the degree bounds.

The certificates also prove the generator assertion without any simplicity
assumption on \(A\). Use \(N=1\), for which
\(U_{m,1}=(xy-1)/m\) and \(V_{m,1}=-y/m\). Define left
\(A\)-linear maps

\[
 \begin{split}
 \Phi:I_m\oplus I_m&\longrightarrow A,&
 \Phi(i,j)&=iU_{m,1}+jV_{m,1},\\
 \Psi:A&\longrightarrow I_m\oplus I_m,&
 \Psi(a)&=(ad_m,axd_m).
 \end{split}
\]

The entries of \(\Psi\) lie in the left ideal \(I_m\), and (2) gives
\(\Phi\Psi=\operatorname{id}_A\). Thus \(A\) is a direct summand
of \(I_m\oplus I_m\), so \(I_m\) is a projective generator. In
the arithmetic specialization, both maps use fixed coefficients and
bounded-degree ambient elements. They do not bound the degree of elements
needed to generate the whole ideal.

## 5. Prime-characteristic specialization and the failed bridge

For \(m=p-1\) in characteristic \(p\), the anchor becomes
\(d=xy+1=yx\). For a fixed \(N<p\), formulas (11) and (12) reduce to

\[
 \begin{split}
 P_N(z)&=\prod_{j=1}^N(z-j),& c_N&=(-1)^N N!,\\
 Q_N(z)&=(P_N(z)-c_N)/z,&
 U_N&=(x^Ny^N/N-Q_N(d))/c_N,\\
 V_N&=-y^N/(N c_N),& W_N&=-x^N/(N c_N).
 \end{split}
 \tag{14}
\]

These expressions belong to \(A_1(\mathbb Z[1/N!])\). They have fixed
coefficients, fixed degrees, and the same identities for every \(p>N\),
whereas \(\nu(I_p)=p-1\) tends to infinity. For \(N=1\), (14) gives
\(U_1=1-xy\), \(V_1=y\), \(W_1=x\), proving (5).

To match a use of the bounded arithmetic Stafford result with input
degree bound two and a prescribed large power, one may simply fix any
\(N\ge16\), use \(d=t=d\), \(f=0\), and take \(p>N\). Formula
(14) supplies bounded cofactors explicitly, without relying on an
unspecified exceptional set. The obstruction persists for every such
fixed \(N\).

The sidedness is essential to the scope. Both \(d\) and \(x^Nd\)
belong to the left ideal \(I_p\), but multiplying them on the **right**
by the cofactors in (2) need not stay in \(I_p\). Thus (2) asserts an
ambient right-ideal generation property, not \(1\in I_p\). In (3),
the second generator \(dy^N\) is not asserted to lie in \(I_p\).
No statement identifies a left ideal with its two-sided saturation.

Kanel-Belov–Fedorov already exhibit unbounded invariants of stably free
rank-one modules in Example 7.8. The refinement proved here is the fixed
quadratic anchor and fixed bounded certificates across primes.

**Surviving route.** A bound using additional structure of the actual graph
modules remains possible. It must use information absent from this example,
such as the full marked right action and its central relations. Bounded
Stafford cofactors alone do not construct a degree-bounded module
presentation. No Keller map, graph realization, or Weyl endomorphism is
claimed for \(I_p\).

## 6. The restricted ultraproduct loses the high-degree generator

The finite-window statement gives an exact obstruction to reconstructing
these fibers from bounded Bernstein degree. It is not necessary to use
any theorem about transfer of modules through ultraproducts.

Let \(\mathcal U\) be a nonprincipal ultrafilter on the prime numbers,
and let \(K=\prod_{p,\mathcal U}\mathbb F_p\). This is a field of
characteristic zero: each nonzero integer stays nonzero at all but finitely
many primes. The PBW basis identifies

\[
 A_1(K)\simeq
 \bigcup_{D\ge0}\prod_{p,\mathcal U}F_DA_1(\mathbb F_p),
\]

where the right-hand side is the part of the ring ultraproduct with a
degree bound holding on a set in \(\mathcal U\). For each fixed \(D\),
the identification follows by taking the ultraproduct of the finitely many
coefficients of PBW monomials of degree at most \(D\). These identifications
respect multiplication.

Define the bounded-degree part of the ideal ultraproduct by

\[
 I_{\mathrm{bd}}=
 \bigcup_{D\ge0}\prod_{p,\mathcal U}(I_p\cap F_DA_1(\mathbb F_p))
 \subset A_1(K).
\]

For fixed \(D\), primes with \(p>D\) form a set in \(\mathcal U\).
Equation (15) then identifies the displayed degree-\(D\) part with
\((F_{D-2}A_1(K))d\). Coefficients of the multipliers have the same
fixed degree bound and therefore also pass to \(K\). Taking the union
over \(D\) proves

\[
 I_{\mathrm{bd}}=A_1(K)d.
 \tag{16}
\]

Multiplication \(a\mapsto ad\) identifies this principal left ideal
with the free left module \(A_1(K)\). Its associated graded ideal is
\((\xi\eta)\), so its normalized graded ideal is \(S\) and its
Berest–Wilson invariant is zero. Thus

\[
 \nu(I_{\mathrm{bd}})=0,
 \qquad \nu(I_p)=p-1\longrightarrow\infty.
\]

In each finite-characteristic fiber the additional initial generator
\(\eta^p\) makes the gcd of \(\operatorname{gr}I_p\) equal to
\(\eta\). It disappears from every fixed degree window; the gcd of
the limiting principal graded ideal is \(\xi\eta\). Gcd normalization
and extraction of bounded-degree pieces therefore do not commute here.
The fixed Stafford certificates survive the same restriction, while the
generator of degree \(p\) does not. This refutes the proposed shortcut
from those certificates or fixed windows to bounded module complexity.
It does not refute a transfer result that assumes bounded presentations.

## 7. Verification boundary

The universal argument is the written proof above. The companion
`check_fixed_anchor_bw.py` performs exact PBW arithmetic to check (6),
the splitting identity, (11), (2), (3), and the prime specialization on
specified finite ranges. Those computations check signs and indices;
they are not a replacement for the filtered cancellation proof or the
unbounded-family quantifier.
