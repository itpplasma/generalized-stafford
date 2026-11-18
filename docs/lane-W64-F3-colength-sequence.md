# The colength sequence along powers of a locally ad-nilpotent element

Task W64-F3. Mode: FALSIFY. Cell: P-C1 and the critical source C (EQ-1) at
a 1-critical module, finite centre, Krull dimension two. Inputs:
[W64-F](lane-W64-F-fable-attack.md),
[W64-F2](lane-W64-F2-bounded-colength.md), ledger rows EQ-19, SJ-27, FA-38.

Result. No ring with an unbounded sequence \(c(ts^k)\) is found.

- A simple Noetherian domain \(R\) with centre \(\mathbb F_q\) and Krull
  dimension two, a regular nonunit \(s\) with Ore powers and the 1-critical
  module \(N=R/sR\) of infinite length are constructed (Proposition 1). The
  ring is covered by PR-139 and PR-68 and is a control.
- In that ring \(c(ts^k)=c(t)=0\) for every \(t\ne0\) and \(k\ge0\). The
  proof (Theorem 2) uses no producer: local ad-nilpotence of \(s\) and
  \(Rs+sR=R\) make the sequence constant, and Corollary 6 of W64-F2 turns a
  constant sequence into zero. The computation agrees for six tails and
  \(k\le8\).
- Every other natural candidate of Krull dimension two examined here is
  covered, not simple, or has infinite centre (Proposition 4). One new
  transfer is needed for this: the affine identity passes to finite
  extension domains (Lemma 3).

## 1. Notation

Section 1 of W64-F2 is in force: \(R\) is simple right Noetherian and not
Artinian, modules are right modules, \(N\) is cyclic, Goldie-torsion and
1-critical, \(\ell(m)=\operatorname{length}(N/mR)\) for \(0\ne m\in N\),
\(c(a)=\min\{\ell(m):0\ne m\in Na\}\) and \(C(N,a)\) means \(c(a)=0\).
\(\operatorname{ad}_s(r)=sr-rs\).

The candidate ring. Fix a prime \(p\), a power \(q\) of \(p\) and

\[
   L=\bigcup_{e\ge0}L_e,\qquad L_e=\mathbb F_{q^{p^e}},\qquad
   \sigma(c)=c^q,\qquad \tau=\sigma^{a},\quad
   a\in\mathbb Z_p^\times\setminus\mathbb Q .                          \tag{1}
\]

\(\operatorname{Gal}(L/\mathbb F_q)\cong\mathbb Z_p\) with topological
generator \(\sigma\), so \(\tau\) is defined, restricts to
\(\sigma^{a\bmod p^e}\) on \(L_e\), and generates
\(\operatorname{Gal}(L_e/\mathbb F_q)\) because \(a\) is a unit. Put

\[
   S=L[x^{\pm1};\sigma],\qquad R=S[y^{\pm1};\tau],\qquad
   xc=\sigma(c)x,\quad yc=\tau(c)y,\quad xy=yx,                       \tag{2}
\]

\[
   s=y-1,\qquad N=R/sR,\qquad
   \Delta=\tau^{-1}-1\ \text{on } L \text{ and coefficientwise on } S. \tag{3}
\]

\(R=L*\mathbb Z^2\) is the rank-two version of the ring of FA-38.

## 2. Statements

**Proposition 1 (the candidate).** For \(R,s,N\) as in (1)--(3):

1. \(R\) is a simple Noetherian domain with centre \(\mathbb F_q\).
2. \(s\) is a regular nonunit, \(\operatorname{ad}_s^{p^e}(r)=0\) for every
   \(r\) with coefficients in \(L_e\), and \(\{s^k\}\) is a right and left
   Ore set.
3. \(N\cong S\) as a right \(S\)-module, with

\[
   n\cdot\Bigl(\sum_j t_jy^j\Bigr)=\sum_j\tau^{-j}(nt_j)\quad(t_j\in S),
   \qquad n\cdot s^k=\Delta^k(n).                                      \tag{4}
\]

4. The nonzero submodules of \(N\) are the right ideals \(gS\) with
   \(g\in\mathbb F_q[x]\), \(g(0)=1\), and \(\operatorname{length}(N/gS)\)
   is the number of irreducible factors of \(g\) in \(\mathbb F_q[x]\),
   counted with multiplicity. \(N\) is 1-critical and Goldie-torsion and
   has infinite length.
5. \(\Delta(L)=L\). Hence \(Ns=N\), that is \(Rs+sR=R\).
6. The Krull dimension of \(R\) is two.
7. \(R\) is strongly \(\mathbb Z^2\)-graded with neutral component the
   field \(L\), and \(\mathbb Z^2\) acts faithfully on \(L\). PR-139 and
   PR-68 cover \(R\).

**Theorem 2 (constant sequence).** Let \(R\), \(N=n_0R\) be as in Section 1
of W64-F2. Let \(s\) be regular with \(n_0s^j=0\) for some \(j\ge1\), and
let \(t\ne0\). Suppose

- (a) every two elements of \(N\) are killed by a common power of \(s\),
- (b) \(Rs+sR=R\),
- (c) for unboundedly many \(k\) there are \(k'\ge0\) and \(r\in R\) with
  \(s^{k'}t=r\,ts^k\).

Then

\[
   Nts^k\supseteq Nt\ \text{for the } k \text{ of (c)},\qquad
   c(ts^k)=c(t)=0\ \text{for all } k\ge0 .                             \tag{5}
\]

If \(pR=0\) and \(s\) is locally ad-nilpotent, then (a) holds, (c) holds for
every \(t\) with \(r=1\), \(k'=k=p^eJ\), and \(\{s^k\}\) is a right Ore
set. So (b) and local ad-nilpotence give \(C(N,ts^k)\) for all \(t\ne0\),
\(k\ge0\) and every cyclic 1-critical \(s\)-torsion \(N\).

In the ring (2), for \(n_1\in S\), \(t\in R\) with all \(n_1t_j\) over
\(L_e\), \(k=p^eJ\) and \(c\in L\) with \(\Delta^k(c)=1\),

\[
   (cn_1)\cdot(ts^k)=n_1\cdot t .                                      \tag{6}
\]

A generator \(n_1\cdot t\) of \(N\) is therefore reached from \(Nts^k\) by
the explicit witness \(cn_1\). If \(n\) and \(t\) have coefficients in
\(L_e\), then \(n\cdot(ts^k)=0\) for \(k\ge p^e\), so a witness for
\(c(ts^k)=0\) needs coefficients outside \(L_e\) for every
\(e\le\log_pk\) at which \(t\) is defined.

**Lemma 3 (finite extension).** Let \(R'\subseteq R\) be domains, \(R\)
finitely generated as a left and as a right \(R'\)-module, \(R'\) right and
left Noetherian. Suppose every finitely generated torsion right
\(R'\)-module is cyclic and \(R'\) has the affine identity: for
\(d',t'\in R'\setminus0\) and \(f'\in R'\) some \(H'\in R'\) gives
\(d'R'+(f'+H't')R'=R'\). Then for \(d,t\in R\setminus0\) and \(f\in R\)
some \(H\in R\) gives

\[
   dR+(f+Ht)R=R .                                                      \tag{7}
\]

If \(R=R'*\Gamma\) is a simple crossed product with a finite group
\(\Gamma\), then \(R'\) is simple.

**Proposition 4 (coverage in Krull dimension two).**

1. Let \(A\) be a commutative domain, \(\sigma\ne\mathrm{id}\) an injective
   endomorphism and \(\delta\) a \(\sigma\)-derivation. Then
   \(A[x;\sigma,\delta]\) is not simple.
2. Let \(A\) be a commutative domain with \(pA=0\) and \(R\) a domain
   generated by \(A\) and elements \(x_i\) with
   \(x_ia-ax_i\in A\) for \(a\in A\), or an Ore localization of such a
   ring. Then \(A^p\subseteq Z(R)\). The centre is infinite, or \(A\) is a
   finite field and commutes with every \(x_i\).
3. Let \(K\) be a field, \(S=K[x^{\pm1};\sigma]\) and
   \(\tau\in\operatorname{Aut}(S)\). Then \(\tau(K)=K\) and
   \(\tau(x)=cx^{\pm1}\) with \(c\in K^\times\). If \(S[y^{\pm1};\tau]\) is
   simple, it has the affine identity (7): by PR-139 for the sign \(+\),
   by PR-139 and Lemma 3 for the sign \(-\).
4. Let \(K\) be a field and \(G\) a group with a normal free abelian
   subgroup of finite index such that \(K*G\) is a simple domain. Then
   \(K*G\) has (7). This contains every torsion-free polycyclic-by-finite
   \(G\) of Hirsch length two with \(K*G\) a domain.
5. \(A[x^{\pm1};\sigma]\) and \(A*\mathbb Z^n\), simple with \(A\)
   commutative Noetherian, are covered by PR-139.

## 3. Proofs

*Proposition 1.* (1) \(R\) is an iterated skew Laurent ring over a field,
hence a Noetherian domain. \(\sigma^i\tau^j=\sigma^{i+aj}\) is the identity
only for \(i+aj=0\) in \(\mathbb Z_p\), that is \(i=j=0\) because
\(a\notin\mathbb Q\). Let \(I\ne0\) be an ideal and \(u\in I\) of minimal
support with coefficient 1 at \(x^0y^0\). For \(c\in L\) the element
\(cu-uc\in I\) has smaller support, so it is zero and every monomial of
\(u\) acts trivially on \(L\). So \(u=1\). The same computation puts a
central element into \(L^{\sigma}=\mathbb F_q\).

(2) \(s\) is nonzero in a domain and \(R/sR\ne0\) by (3).
\(\operatorname{ad}_s=\operatorname{ad}_y\), left and right multiplication
commute and \(pR=0\), so
\(\operatorname{ad}_s^{p^e}=\operatorname{ad}_{y^{p^e}}\). The element
\(y^{p^e}\) commutes with \(x\), \(y\) and \(L_e\), since \(\tau^{p^e}\)
fixes \(L_e\). The Ore property follows as in Theorem 2.

(3) \(R=\bigoplus_jy^jS\) and \((y-1)y^jS\subseteq sR\). The map
\(\pi(\sum_jy^jn_j)=\sum_jn_j\) is right \(S\)-linear, kills \(sR\), and
\(\ker\pi=sR\) by induction on the number of terms. For \(n\in S\),
\(ny=y\tau^{-1}(n)\) and \(\pi(ny)=\tau^{-1}(n)\). This gives (4).

(4) By (4) a submodule is a right ideal \(I\) of the principal right ideal
domain \(S\) with \(\tau(I)=I\). Write \(I=gS\) with
\(g=\sum_{i=0}^dg_ix^i\), \(g_0=1\), which fixes \(g\). Then
\(\tau(g)S=gS\) and \(\tau(g)\) has the same normalization, so
\(\tau(g)=g\) and \(g\in L^\tau[x]=\mathbb F_q[x]\). Let
\(g,h\in\mathbb F_q[x]\) and \(g=hu\) with \(u\in S\). \(S\) is a free left
\(\mathbb F_q[x^{\pm1}]\)-module on an \(\mathbb F_q\)-basis
\(b_0=1,b_1,\dots\) of \(L\). Writing \(u=\sum_iu_ib_i\) gives
\(hu_0=g\) and \(u_i=0\) for \(i>0\). So the submodule lattice is the
divisor lattice of \(\mathbb F_q[x^{\pm1}]\). Proper quotients have finite
length, the chain \((x-1)^iS\) is infinite, and \(n_0s=0\) with \(s\)
regular.

(5) Let \(c\in L_e\). On \(L_{e+1}\) the automorphism \(\tau\) generates the
Galois group over \(\mathbb F_q\), so
\(\Delta(L_{e+1})=\ker\operatorname{Tr}_{L_{e+1}/\mathbb F_q}\) by the
additive Hilbert 90. And
\(\operatorname{Tr}_{L_{e+1}/\mathbb F_q}(c)
  =p\operatorname{Tr}_{L_e/\mathbb F_q}(c)=0\). By (4), \(Ns=\Delta(S)=S\).

(6) Skew Laurent extension raises the Krull dimension by at most one, so
it is at most two. The chain \(R\supset sR\supset s^2R\supset\cdots\) has
all factors isomorphic to \(N\) of Krull dimension one, so the dimension
of \(R\) exceeds one.

(7) The monomials \(x^iy^j\) are units, and faithfulness is in (1).

*Theorem 2.* (b) gives \(R=Rs+s(Rs+sR)=Rs+s^2R\) and inductively
\(R=Rs+s^jR\). With \(s^jR\subseteq\operatorname{ann}(n_0)\) this is
\(Ns=N\), hence \(Ns^{k'}=N\). For \(k,k',r\) as in (c),

\[
   Nts^k\supseteq N\,r\,ts^k=Ns^{k'}t=Nt .                             \tag{8}
\]

Every nonzero element of \(Nt\) then lies in \(Nts^k\), so
\(c(ts^k)\le c(t)\). Proposition 1 of
W64-F gives \(c(ts^k)\ge c(t)\) and monotonicity in \(k\), so
\(c(ts^k)=c(t)\) for all \(k\). The family \(\{s^k\}\) satisfies (B1)
because \(s\) is regular and (B2) by (a). Theorem 5 of W64-F2 turns the
bound \(c(t)\) into \(c(ts^k)=0\).

Let \(pR=0\) and \(s\) be locally ad-nilpotent. For \(r\in R\) choose \(e\)
with \(\operatorname{ad}_s^{p^e}(r)=0\). Then \(s^{p^eJ}r=rs^{p^eJ}\) for
all \(J\). This is (c) for \(r=t\). It gives
\(rs^{m}=s^k(s^{m-k}r)\) for \(m=p^eJ\ge k\), the right Ore condition. And
\(n_0rs^{m}=n_0s^{m}r=0\) for \(m\ge j\), and for two elements the larger
exponent serves, which is (a).

(6): \(\Delta^k\) is a polynomial in \(\tau^{-p^e}\), which fixes \(L_e\)
and commutes with \(\tau\). So
\(\Delta^k\tau^{-j}(c\,n_1t_j)=\tau^{-j}(\Delta^k(c))\,\tau^{-j}(n_1t_j)\),
and (4) gives (6). Such \(c\) exists because \(\Delta^k(L)=L\). The last
claim is \(\Delta^{p^e}=\tau^{-p^e}-1=0\) on \(L_e\).

*Lemma 3.* Strategy: move the tail into \(R'\) by a left multiplier and
generate \(R/dR\) over \(R'\).

1. \(Rt\cong R\) has the same rank as \(R\) over the left Ore domain \(R'\),
   so \(R/Rt\) is a torsion left \(R'\)-module. Hence \(zt=t'\) for some
   \(z\in R\) and \(0\ne t'\in R'\).
2. In the same way \(R/dR\) is a torsion right \(R'\)-module. It is
   finitely generated, hence cyclic: \(R/dR\cong R'/I\) with a right ideal
   \(I\ni d'\ne0\).
3. Let \(f'\in R'\) represent the image of \(f+dR\) under this
   isomorphism. The affine identity in \(R'\) gives \(H'\) with
   \(d'R'+(f'+H't')R'=R'\). So \(f'+H't'\) generates \(R'/I\). Let
   \(H_0\in R\) represent the image of \(H'\). Then \(f+H_0t'\) generates
   \(R/dR\) over \(R'\), hence over \(R\).
4. \(H=H_0z\) gives \(f+Ht=f+H_0t'\) and (7).

For the last claim let \(J\ne0\) be an ideal of \(R'\). The intersection
\(J_0\) of its finitely many \(\Gamma\)-conjugates contains their product,
which is nonzero in a domain. \(J_0R=\bigoplus_\gamma J_0\gamma\) is a
nonzero ideal of \(R\), so \(J_0=R'\) and \(J=R'\).

*Proposition 4.* (1) Extend \(\sigma,\delta\) to \(Q=\operatorname{Frac}A\),
with \(xa=\sigma(a)x+\delta(a)\). Commutativity of \(Q\) in
\(\delta(ab)=\delta(ba)\) gives
\(\delta(b)(\sigma(a)-a)=\delta(a)(\sigma(b)-b)\). Fix \(a_0\) with
\(\sigma(a_0)\ne a_0\) and put
\(\kappa=\delta(a_0)/(\sigma(a_0)-a_0)\). Then
\(\delta(b)=\kappa(\sigma(b)-b)\) and \(x'=x+\kappa\) satisfies
\(x'b=\sigma(b)x'\). The left ideal \(Q[x;\sigma,\delta]x'\) is two-sided
and proper. Its intersection with \(A[x;\sigma,\delta]\) contains
\(dx'\ne0\) for \(0\ne d\in A\) with \(d\kappa\in A\).

(2) \(a\mapsto x_ia-ax_i\) is a derivation of \(A\) and kills \(a^p\). An
infinite domain has infinitely many \(p\)-th powers, and they stay distinct
and central in an Ore localization of a domain. A finite domain is a
perfect field, on which every derivation vanishes.

(3) \(S\) is a \(\mathbb Z\)-graded domain, so its units are
\(K^\times x^{\mathbb Z}\). For \(k\in K\setminus\{0,-1\}\) both
\(\tau(k)\) and \(\tau(k)+1\) are units, so \(\tau(k)\) has degree zero.
The same holds for \(\tau^{-1}\). \(\tau(x)\) is a unit and
\(\tau\) is onto, which gives \(cx^{\pm1}\). For the sign \(+\) the ring is
strongly \(\mathbb Z^2\)-graded over \(K\). For the sign \(-\) it is
\(K*G\) with \(G=\langle x\rangle\rtimes\langle y\rangle\), and
\(R'=K*\langle x,y^2\rangle\) is strongly \(\mathbb Z^2\)-graded over
\(K\), simple by Lemma 3, and \(R=R'\oplus R'y\).

(4) \(R'=K*A_0\) for the free abelian subgroup \(A_0\). It is simple by
Lemma 3, so PR-139 gives its hypotheses in Lemma 3. A torsion-free
polycyclic-by-finite group of Hirsch length two has a subgroup of finite
index isomorphic to \(\mathbb Z^2\) or to
\(\langle x,y: yxy^{-1}=x^{-1}\rangle\), and the latter contains
\(\langle x,y^2\rangle\cong\mathbb Z^2\). The normal core has finite index.

(5) is the statement of PR-139.

## 4. Computation

[`research/lane_W64_F3_colength_sequence.py`](../research/lane_W64_F3_colength_sequence.py)
implements (2)--(4) for \(p=q=2\), \(a=1+2+2^3+2^6+\cdots\), inside
\(L_4=\mathbb F_{2^{16}}\), where \(\tau=\sigma^{11}\). It checks
associativity of \(R\), the module axioms for (4), \(n\cdot s=\Delta(n)\),
\(\operatorname{ad}_s^{2^e}=0\) on level \(e\) and
\(\Delta^{2^e}(L_{e+1})=L_e\) on random and exhaustive inputs, and
identity (6) in 2380 cases. \(\ell(m)\) is computed exactly: the greatest
common left divisor of the sixteen \(\tau\)-conjugates of \(m\) is
normalized to \(g\in\mathbb F_2[x]\) and factored.

Tails: \(x+1\), \(x^2+x+1\), \(x+y\), \((x+1)(y+1)+x^2y^2\),
\(1+\omega xy+x^2y^3\) with \(\omega\in\mathbb F_4\), and
\(x+\theta y+\theta^2xy^2\) with \(\theta\in\mathbb F_{16}\).

| Quantity | \(k=0,\dots,8\) |
| --- | --- |
| \(c(ts^k)\), all six tails | 0 at every \(k\), with an explicit witness \(n=c_0+c_1x\) |
| Least level \(e\) of a witness found, \(t=x+1\) | 1, 2, 2, 3, 3, 3, 3, 4, 4 |
| Same, \(t=x+y\) | 2, 2, 3, 3, 3, 3, 4, 4, 4 |
| Same, \(t=x+\theta y+\theta^2xy^2\) | 0, 0, 2, 2, 3, 3, 3, 3, 4 |
| \(\ell(\theta\cdot ts^k)\), fixed \(n=\theta\), \(t=x+y\) | 0, 1, 1, then \(\theta\cdot ts^k=0\) |

Levels \(e\le2\) are searched exhaustively over \(n=c_0+c_1x\), levels 3
and 4 by 400 samples. The level of the witness rises with \(\log_2k\), as
the last statement of Theorem 2 requires, and the colength of a fixed
element rises until the element vanishes. The minimum over \(N\) stays
zero because \(L\) supplies new elements at every level.

## 5. Mechanism and limits

- The bound is the pair (b), (c) of Theorem 2. (c) lets the multiplier
  \(s^k\) pass to the left of the tail, and (b) absorbs it into \(N\).
  Neither uses the grading, the field \(L\) or a producer.
- In the control \(k[x,y]\), \(s=y\), (c) holds and (b) fails:
  \(Rs+sR=yR\).
- At \(R_P\) and \(s=w-1\) (FA-20, PR-49), (c) with \(r=1\) fails:
  \(w^{p^e}\) acts on \(K\) with infinite order. Theorem 2 gives nothing
  there.
- By CF-57 a finitely generated simple domain of characteristic \(p\) with
  finite centre has no locally ad-nilpotent nonunit. The route through
  Theorem 2 with \(r=1\) is confined to rings that are not finitely
  generated.
- In \(\mathbb F_2(\mu_1,\mu_2)[y^{\pm1}][x^{\pm1};\sigma]\) with
  \(\sigma(\mu)=\mu^P\), \(P\) hyperbolic and \(\sigma(y)=(1+\mu_1)y\),
  the module \(R/(y-1)R\) is simple: it is \(K[x^{\pm1};\sigma]\) with
  \(y\) acting by \(kx^j\mapsto k\lambda_jx^j\),
  \(\lambda_j=\prod_{0\le i<j}\sigma^i(1+\mu_1)\ne1\) for \(j\ne0\), and a
  stable right ideal has a generator supported in degree zero. A
  1-critical \(R/sR\) of infinite length over a rank-two field crossed
  product needs a large fixed ring of \(s\), which (1) supplies.

## 6. Open

- A finite-centre ring of Section 1 outside every producer with a pair
  \(s,N\) as in Corollary 6 of W64-F2. Proposition 4 leaves field crossed
  products \(K*G\) with \(G\) not virtually abelian (Hirsch length at least
  three, class N of FA-21) and division-coefficient crossed products
  outside the controls of the candidate filter.
- Condition (c) with \(r\ne1\): \(s^{k'}t\in R\,ts^k\). No ring is known
  here in which it holds without local ad-nilpotence.
- Derivations of \(L[u^{\pm1};\mathrm{Frob}_q]\) and the Ore extensions
  they define were not analysed.

## Cycle record

```text
TASK / MODE / RESULT: W64-F3 / FALSIFY / no counterexample. The best
  finite-centre candidate of Krull dimension two is a control with
  c(t s^k) = 0 for all t, k, proved without a producer. Natural
  dimension-two classes are covered.
CLAIM AND SCOPE: Proposition 1: R = L[x^+-;Frob_q][y^+-;Frob_q^a],
  L = union of F_(q^(p^e)), a in Z_p^x \ Q, is a simple Noetherian domain
  with centre F_q and Kdim 2; s = y-1 is regular, locally ad-nilpotent,
  Rs+sR = R; N = R/sR is 1-critical of infinite length. Theorem 2: for
  R, N as in W64-F2, (a) common s-power torsion, (b) Rs+sR = R,
  (c) s^k' t in R t s^k for unboundedly many k give N t s^k = N t and
  c(t s^k) = c(t) = 0. Lemma 3: affine identity for finite extension
  domains. Proposition 4: coverage or exclusion of A[x;sigma,delta],
  differential rings in characteristic p, two-step skew Laurent rings
  over a field, and K*G with G virtually free abelian.
EVIDENCE: written proofs in Section 3. Exact computation over F_(2^16)
  (research/lane_W64_F3_colength_sequence.py): ring and module axioms,
  identity (6) in 2380 cases, c(t s^k) = 0 with witnesses for six tails
  and k = 0..8, witness level rising with log_2 k. No independent audit.
FIRST GAP: none for the stated claims. For the falsification target:
  existence of a finite-centre simple right Noetherian ring outside all
  producers with s, N as in Corollary 6 of W64-F2.
SURVIVING CONDITIONAL SUFFIX: unbounded c(t s^k) in such a ring ==> C
  fails ==> G3 fails. (b) and (c) at s ==> C(N, t s^k) for every
  1-critical cyclic s-torsion N.
NON-CLAIMS: no new cell of G3, the ring of Proposition 1 is covered by
  PR-139 and PR-68. No claim that R_P or any ring of class N has bounded
  or unbounded c. Krull dimension of the ring in Section 5, last item, is
  not computed. Lemma 3 does not transfer the rank bounds of PR-139.
  Levels 3 and 4 in the table are sampled, so "least level" is exact only
  through the lower bound e > log_2 k. Proposition 4.4 assumes K*G is a
  domain. No novelty or priority claim.
LEDGER: proposed rows.
  FA (new), PROVED-POSITIVE, SA+CC: "Finite-centre Krull-dimension-two
    testbed for EQ-19": L*Z^2 with Frobenius powers 1 and a, s = y-1,
    N = R/sR 1-critical of infinite length; covered by PR-139, PR-68.
  PR (new), PROVED-POSITIVE, SA: "Constant colength sequence": (a), (b),
    (c) of Theorem 2 give N t s^k >= N t and C(N, t s^k); in
    characteristic p, local ad-nilpotence and Rs+sR = R suffice. Limited
    by CF-57 to rings that are not finitely generated.
  PR (new), PROVED-POSITIVE, SA: "Finite extension transfer of the
    affine identity" (Lemma 3); with PR-139 it covers simple domains K*G,
    G virtually free abelian, in particular Hirsch length two.
  FA-13 (amend): A[x;sigma,delta] over a commutative domain with
    sigma != id is never simple; two-step skew Laurent rings over a field
    are K*Z^2 or K*Klein and covered.
  EQ-19, SJ-27 (amend): first computed sequence c(t s^k), constant zero;
    the reopen input "computed unbounded c(t s^k)" stays open.
  Touches FA-38, CF-57, CF-58, FA-21, PR-68.
NEXT DISTINCT ACTION: FALSIFY at R_P with a 1-critical module other than
  R_P/(w-1)R_P (a residue of the Optional lane) and a right Ore set S of
  regular elements with N tensor R S^-1 = 0: compute c(t b) from formula
  (4) of W64-F2 along a cofinal sequence in S, where neither (b) nor (c)
  is available.
```
