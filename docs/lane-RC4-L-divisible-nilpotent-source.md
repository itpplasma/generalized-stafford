# Prescribed generators from divisible nilpotent actions

An additive source that has preimages under suitable annihilators contains
a generator of its right span. The proof uses a maximal cyclic submodule
generated from that source. This gives prescribed affine generation in
Noetherian modules locally killed by powers of an element, under the
intertwining hypothesis of [W64-F3, Theorem 2](lane-W64-F3-colength-sequence.md).
No bound on critical or Krull dimension is required.

All rings are unital and all modules are right modules. For an additive
subgroup \(A\subseteq M\), write \(Ab=\{ab:a\in A\}\) and let \(AR\)
denote its right submodule span, using finite sums. The set \(Ab\) need
not be an \(R\)-submodule. A module is *locally killed by powers of* \(s\)
if every element is annihilated on the right by some positive power of
\(s\).

## 1. Divisibility and ordinary generators

**Lemma 1.** Let \(s\in R\) satisfy
\[
                              Rs+sR=R                                  \tag{1}
\]
as an equality of additive subgroups. Then for every \(j,k\ge1\),
\[
                            R=Rs^k+s^jR.                               \tag{2}
\]
If \(M\) is locally killed by powers of \(s\), each of its right
submodules \(N\) satisfies \(Ns^k=N\) for every \(k\ge1\).
More precisely, every \(g\in M\) has an \(s^k\)-preimage in \(gR\).

*Proof.* Iterate the two summands in (1), keeping the left and right
factors in their original order. Since
\(s(Rs)\subseteq Rs\), induction gives \(R=Rs+s^jR\). Right
multiplication by \(s\) is therefore onto \(R/s^jR\), and its powers
are onto as well. This proves (2).

Given \(g s^j=0\), write \(1=a s^k+s^j b\) using (2). Then
\(g=(ga)s^k\), with \(ga\in gR\). Applied to each element of \(N\),
this proves \(Ns^k=N\). \(\square\)

**Proposition 2.** Under (1), every finitely generated module locally
killed by powers of \(s\) is cyclic. In fact, for any \(f,g\in M\)
there is \(a\in R\) such that
\[
                          fR+gR=(f+ga)R.                               \tag{3}
\]
Neither the ring nor the module needs to be Noetherian.

*Proof.* Recover the second vector by an annihilator of the first.
Choose \(k\ge1\) with \(fs^k=0\), and use Lemma 1 to choose
\(y=ga\in gR\) with \(ys^k=g\). For \(z=f+y\),
\[
                  zs^k=g,\qquad z(1-s^ka)=f.                          \tag{4}
\]
Thus \(zR=fR+gR\). Iterating (3) over a finite generating list proves
the assertion. \(\square\)

The full equality (1) matters. In \(R=M_2(k)\), the element
\(s=E_{12}\) satisfies
\(1=E_{21}s+sE_{21}\), but \(Rs+sR\) misses \(E_{21}\).
The module consisting of three copies of the simple row \(k^{1\times2}\)
is killed by \(s^2\) and is not cyclic: a cyclic module is a quotient
of the four-dimensional \(k\)-space \(R\), whereas this module has
dimension six. Thus membership of \(1\) in the sum cannot replace
the additive equality.

## 2. Preimages inside an additive source

**Theorem 3.** Let \(M\) be a Noetherian right \(R\)-module,
\(A\subseteq M\) an additive subgroup, and \(\mathcal B\subseteq R\)
a family with the following properties:

1. For every \(x\in M\), some \(b\in\mathcal B\) satisfies \(xb=0\).
2. For every \(b\in\mathcal B\), one has \(A\subseteq Ab\).

Then, for every \(c\in M\), there is \(a\in A\) such that
\[
                         (c+a)R=cR+AR.                                \tag{5}
\]
In particular, the affine source \(c+A\) contains a generator of
\(M\) exactly when \(cR+AR=M\).

*Proof.* Preimages give a strict enlargement whenever a source has
not yet generated its right span. Start with \(g\in A\), allowing
\(g=0\). If \(gR\ne AR\), choose \(f\in A\setminus gR\), then
\(b\in\mathcal B\) with \(fb=0\), and \(y\in A\) with \(yb=g\).
There are two possibilities:
\[
 gR\subsetneq
 \begin{cases}
       yR,&y\notin gR,\\
       (f+y)R,&y\in gR.
 \end{cases}                                                         \tag{6}
\]
In the first case the inclusion follows from \(yb=g\). In the second,
\((f+y)b=g\), while \(f+y\notin gR\). Both new generators belong
to \(A\). ACC prevents an infinite sequence of these strict
enlargements, so eventually \(AR=gR\).

Now choose \(b\in\mathcal B\) killing the prescribed \(c\), and
\(a\in A\) with \(ab=g\). The identity \((c+a)b=g\) puts \(AR\)
inside \((c+a)R\). Since \(a\in AR\), it also recovers \(c\),
proving (5). The reverse containment is immediate. \(\square\)

Only the existence of a maximal member of \(\{aR:a\in A\}\) is used
from Noetherianity. No divisibility of an intersection such as
\(gR\cap A\) is assumed: maximality proves the required retention for
the selected \(g\).

## 3. Intertwining powers and a prescribed tail

**Corollary 4.** Let \(M\) be a Noetherian module locally killed by
powers of \(s\), and suppose \(Ms=M\). The latter condition follows
from (1) by Lemma 1. Fix \(t\in R\). Assume that for an
unbounded set of positive integers \(k\), there are \(k'\ge0\) and
\(r\in R\) with
\[
                         s^{k'}t=rts^k.                               \tag{7}
\]
Then for every \(c\in M\) there is \(h\in M\) such that
\[
                         (c+ht)R=cR+(Mt)R.                            \tag{8}
\]
The same conclusion holds with \(t\) replaced by \(ts^l\) for every
\(l\ge0\). Moreover \((Mts^l)R=(Mt)R\).

*Proof.* The intertwining equation supplies preimages in the actual
source. Iterating \(Ms=M\), including the trivial case \(k'=0\), gives
\[
                    Mt=Ms^{k'}t=Mrt s^k\subseteq(Mt)s^k.               \tag{9}
\]
Take \(A=Mt\) and \(\mathcal B=\{s^k:k\text{ satisfies (7)}\}\)
in Theorem 3. Unboundedness of these \(k\) makes \(\mathcal B\)
annihilate each element of \(M\), proving (8).

Multiplying (7) on the right by \(s^l\) gives the same intertwining
condition for \(ts^l\). Also choose a permitted \(k\ge l\) in (9).
It yields
\(Mt\subseteq(Mts^l)s^{k-l}\subseteq(Mts^l)R\); the opposite
inclusion after taking right spans is immediate. \(\square\)

In particular, arbitrarily large powers of \(s\) commuting with \(t\)
give (7) with \(k'=k\) and \(r=1\). If \(RtR=R\), then
\((Mt)R=M\), and every prescribed affine source in (8) contains a
generator. Thus simplicity of \(R\) and \(t\ne0\) are sufficient for
this last step, but are not needed in Theorem 3 or Corollary 4.

## 4. Locally ad-nilpotent elements in characteristic \(p\)

**Corollary 5.** Let \(pR=0\) for a prime \(p\), let
\(\operatorname{ad}_s(r)=sr-rs\) be locally nilpotent on \(R\), and
assume (1). Let \(M\) be a Noetherian right module generated by elements
each killed by a power of \(s\). Then (8) holds for every \(c\in M\)
and every \(t\in R\).

*Proof.* Powers of \(s\) commute with each fixed finite collection of
coefficients. Left and right multiplication by \(s\) commute as
additive operators, so in characteristic \(p\),
\[
                 \operatorname{ad}_s^{p^e}(r)
                           =s^{p^e}r-rs^{p^e}.                        \tag{10}
\]
Local nilpotence therefore makes some \(s^{p^e}\) commute with any
given \(r\). All positive multiples of that exponent commute as well.
If \(m_i s^{j_i}=0\), choose such a common commuting power larger
than all \(j_i\) for the finitely many coefficients in
\(\sum_i m_i r_i\). It kills this sum. Thus \(M\) is locally killed
by powers of \(s\). Applying (10) to \(t\) supplies (7) for an
unbounded set of powers, and Corollary 4 applies. \(\square\)

**Corollary 6 (principal quotients).** Let \(R\) be simple and right
Noetherian of characteristic \(p\), and let \(s\) satisfy the hypotheses
of Corollary 5. If a two-sided regular \(d\in R\) has
\(s^j\in dR\) for some \(j\ge1\), then for every \(B\in R\) and
\(a\ne0\) there are \(H,U,V\in R\) with
\[
                         1=dU+(B+Ha)dV.                               \tag{11}
\]

*Proof.* Apply Corollary 5 to \(M=R/dR\), whose indicated generator is
killed by \(s^j\), with offset \(Bd+dR\) and tail \(ad\ne0\).
Simplicity gives \((M(ad))R=M\). Lift the resulting \(h\in M\) to
\(H\in R\); the generator is \((B+Ha)d+dR\). Expressing \(1+dR\)
in its right span gives (11), in the displayed order. \(\square\)

Corollary 4 replaces the colength argument in W64-F3, Theorem 2, and
also applies at arbitrary critical dimension. It needs no finite
length of a proper quotient, coefficient field, divided powers or
normal form. The previously proved
[coordinate-torsion theorem](coordinate-compression-boundaries.md#1-the-entire-coordinate-torsion-category)
has additional coordinate structure and remains valid at its own scope.

Corollary 4 retains divisibility of the chosen module; Corollaries 5
and 6 obtain it from the additive condition (1). The stated local
torsion hypotheses are also retained. In particular this does not
assert that every regular
principal quotient is locally killed by powers of such an \(s\), or
that (1) follows from simplicity and local ad-nilpotence for regular
nonunits. The
[Euler-module boundary](coordinate-compression-boundaries.md#2-exactly-which-anchors-have-a-coordinate-parent)
prevents automatic use of a locally nilpotent coordinate at arbitrary
anchors.

## Exact checks

[`research/lane_RC4_L_source.py`](../research/lane_RC4_L_source.py)
checks ordered power-Bézout identities, the two recovery equations (4),
a prescribed affine certificate with a commuting tail in two rational
Weyl variables, the characteristic-\(p\) commutator identity (10), and
the matrix-unit distinction between (1) and membership of \(1\).
The checks concern these finite identities; the maximal-submodule
argument and the ring-wide hypotheses are proved above.
