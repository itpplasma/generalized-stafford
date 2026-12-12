# Blind4 A1 and A2: a first-moment window count and the coset comaximal pair

Both packets of [idea-inbox.md](idea-inbox.md) answer the dimension-one G2
normal form of [Blind A1-A4](lane-RC13-D-blind-A1-A4.md): \(R\) simple right
Noetherian, not Artinian, \(N=xR\subsetneq M\) cyclic essential 1-critical,
\(I=\operatorname{ann}(x)\), \(y\in M\setminus N\), \(J=\{r:yr\in N\}\) with
\(R/J\) simple and \(I+J=R\), \(\theta(r)=yr\) for \(r\in J\), and
\(\lambda_n(r)=nr\). The target is some \(n\in N\) with
\((\theta+\lambda_n)(J)=N\), i.e. \(y+n\) generates \(M\).

## 1. Blind4 A1: rank counting on finite windows (WALL)

For finite-dimensional \(\mathbb F_p\)-subspaces \(V\subseteq N\),
\(W\subseteq J\) with \(Z=\theta(W)+VW\ni x\), dimensions \(v,w,z\),
\(r(j)=\dim Vj\) and \(B_n(j)=\theta(j)+nj\), the packet claims

\[
1+\sum_{0\ne j\in W,\ \theta(j)\in Vj}p^{-r(j)}<p^{w-z+1}
\;\Longrightarrow\;\exists n\in V:\ B_n(W)=Z . \tag{1}
\]

**Check.** Correct. If every \(B_n\) is singular,
\(\sum_n|\ker B_n|\ge p^{v+w-z+1}\). Counting pairs \((n,j)\) by \(j\) gives
\(p^v\) for \(j=0\) and \(p^{v-r(j)}\) or \(0\) for \(j\ne0\), according as
\(\theta(j)\in Vj\). The square \(\mathbb F_2\) count
\(1+2^{-d}(b-c-1)\), hence the condition \(b\le c\), is also correct.

**Corrections.**

1. The skew Laurent "failure" (\(a=u-1\), \(V=L=\mathbb F_{p^d}\),
   \(\theta(a)=n_0a\in Va\), sum \(p-p^{1-d}\)) is a loss of the criterion,
   not of the target: \(B_n(ab)=(n_0+n)ab\), so \(B_n\) is onto \(L\) for every
   \(n\notin-n_0+\mathbb F_p\). At \(p=d=2\) half of the \(n\) succeed while
   (1) fails. The first moment counts kernel sizes, so a few totally
   degenerate \(B_n\) defeat it.
2. The Weyl example only shows that the one window \(W=\mathbb Qt\),
   \(V=\mathbb Q\) has \(w<z\); larger windows were not tried.

**Overlap.** (1) is a first-moment window criterion of the `SJ-18` type,
counting kernel pairs of the affine pencil \(n\mapsto B_n\) instead of pairs
(element, maximal submodule). Its weights \(p^{-r(j)}\) come from
non-central multiplication ranks, and \(V\) need not consist of endomorphic
images. That differs from the central counts `UM-22` (central scalar tuples
against \(h(F)\)) and `CF-43` (trace count), but it is the same mechanism
family. The Casoratian width bound of `DI-86` supplies the rank side
(\(r(j)\ge d-h\)) and nothing on compatibility, exactly as in the packet.

**Remaining implication.** Existence of a window satisfying (1). In the binary
square case with all rank defects at most one this is \(b\le c\): there are no
more compatible rank-deficient operators than incompatible ones. No recorded
mechanism relates rank defect to incompatibility. This is not a route past the
wall.

## 2. Blind4 A2: coset division by non-central multipliers (DUPLICATE of UM-24)

Fix \(j\in J\) with \(xj=x\), put \(z=\theta(j)\) and
\(D(a)=N/(Na+\bigcup_m\ker a^m)\).

**Criterion (1)-(4).** Correct. Some \(n\) and \(P\in k[T]\) with
\(P(0)=0\), \(P(1)=1\) satisfy \((\theta+\lambda_n)(P(j))=x\) iff \([z]=0\) in
\(D(j)\). The converse uses \(xP(j)=x\), then
\(u=z+(n-x)j\) with \(uj^mG(j)=0\). Bézout splits \(u\) into a part killed by
\(j^m\) and a part killed by \(G(j)\), which lies in \(Nj\) since
\(G(0)\ne0\).

**Equivalence (6)-(9).** Correct: \((6)\Leftrightarrow(7)\) for fixed
\(j\). In the language of \(M\), with \(v=(y-w)j\),

\[
(7)\iff \exists\,w\in N,\ s\in jR:\ (y-w)s=0,\ xs=x . \tag{2}
\]

Taking the union over all admissible \(j\) (put \(j=s\)) gives exactly

\[
\exists\,g\in y+N:\ \operatorname{ann}(g)+\operatorname{ann}(x)=R , \tag{3}
\]

the comaximal pair `UM-24` / `EQ-10` restricted to the coset \(y+N\). The
object \((z+Nj)\cap\bigcup_{b\in1+I}\ker b\) of A2's Section 7 is the
connecting-map kernel of `DI-107` Packet 7, already identified with `UM-24` in
`DI-108` (Blind A2). By `UM-24`, (3) is cyclicity at the next critical length
and not a reduction.

**Statement (10).** Correct. Every \(U\ne0\) admits \(v\in z+Nj\) with
\(vI+U=N\). The density step (\(Lji\) infinite-dimensional over
\(\operatorname{End}L\)) and the successive choice of independent coordinates
are the finite-length interpolation lemma of `DI-110`, i.e. Stafford's
finite-length theorem (`PR-16`). Not new.

**Remaining implication (11).** From "\(vI+U=N\) for every \(U\ne0\)" to
"\(vI=vR\) for one \(v\)". This is the per-vector gap of `DI-110` and
`UM-23`: each finite menu of quotients is beaten, while the obstruction
\(N/vI\) moves with \(v\). It reduces to the recorded `UM-24` wall.

**Test ring of Section 6.** All claims check.
\(K=\mathbb F_p(t_i,s_i:i\in\mathbb Z)\), \(\sigma\) shifts the \(t_i\),
\(\tau\) the \(s_i\), and \(R=K[u^{\pm1},v^{\pm1};\sigma,\tau]\).

- Simple: \(\sigma^a\tau^b\ne\mathrm{id}\) for \((a,b)\ne0\), so minimal
  support plus commutation with \(K\) gives a monomial.
- Noetherian domain: iterated skew Laurent ring over a field.
- Centre \(K^{\langle\sigma,\tau\rangle}=\mathbb F_p\).
- \(N=A=K[v^{\pm1};\tau]\cong R/(u-1)R\) is cyclic torsion. Its nonzero
  submodules are right ideals \(gA\) of finite \(K\)-codimension, and
  \((v-1)^mA\) is an infinite chain, so \(N\) is 1-critical.
- \(\theta\) is \(R\)-linear because \(\sigma\) fixes \(v\), and it is nonsplit
  since \(\theta(v-1)=1\) has no \(n\) with \(n(v-1)=1\).
- \(a=(u-1)\,t_0/(t_1-t_0)\) gives \(t_0a=t_0\) and \(1\cdot a=0\).
- \(j=1-(1-a)v\) gives \(xj=x\) and \(\theta(j)=-1\).
- \(f\mapsto f\cdot j\) is injective on lowest coefficients, and \(-1\notin Nj\)
  (the recurrence forces all coefficients of degree \(\ge0\) to be \(-1\)).
- \(\theta(ja)=-1\cdot a=0\), so \((\theta+\lambda_x)(ja)=x\), and \(y+x\)
  generates \(M\).

The ring is not new. `DI-109` (Blind2 A3) uses the same construction over
\(\mathbb F_p(t_{i,j}:(i,j)\in\mathbb Z^2)\) with
\(N=R/(X-1)R\cong k[Y^{\pm1};\tau]\). Further 1-critical test modules with
centre \(\mathbb F_p\) are \(R_P/(w-1)R_P\) (`FA-12`) and the `DI-86` module.
The example is therefore not the first dimension-one finite-centre test
module. What it adds is a clean instance in which the fixed-multiplier
obstruction \([z]\ne0\) in \(D(j)\) holds and one step \(j\mapsto ja\)
removes it. This shows that \(D(j)\) is not an invariant of \((M,N)\). The
pair (3) holds there with \(g=y\), as `RC9-P` found in the `DI-86` domain.

## 3. Effort comparison

A2 was more useful. Its criterion and equivalences are exact and correct, its
proof of (10) is complete, and its test ring checks out under the full
dimension-one hypotheses where A1's tests are only finite-length. A1's lemma is
correct but lossy, and it misread a criterion failure as an obstruction. Only
A2 found the exact fixed-multiplier obstruction \(D(j)\) and showed that a
non-central multiplier removes it, but its target collapses to `UM-24` and its
ring repeats `DI-109`. Neither passes the wall.
