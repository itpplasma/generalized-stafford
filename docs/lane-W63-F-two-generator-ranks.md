# Two generator counts over a right Ore domain

Let \(T\) be a right Ore domain with quotient division ring \(D\).
Let \(P_T\ne0\) be finitely generated projective, let
\(R=\operatorname{End}_T(P)\) be simple right Noetherian, and put
\(J=\sum_{\ell\in P^*}\ell(P)\), where \(P^*=\operatorname{Hom}_T(P,T)\).
For a finitely generated right \(T\)-module \(M\), let \(\mu_T(M)\)
be its least number of generators. Put
\[
       r=\dim_D(M\otimes_T D),\qquad q=\mu_{T/J}(M/MJ).                \tag{1}
\]
Take \(q=0\) if \(J=T\).

**Exact formula.** If the prescribed affine Stafford identity holds in
\(R\), then
\[
   \mu_T(M)=
      \begin{cases}
          r,& M\cong T^r,\\
          \max(r+1,q),&\text{otherwise}.
      \end{cases}                                                       \tag{2}
\]
Conversely, validity of (2) for all such triples \(T,P,M\) implies the
unrestricted identity, even testing only the domains and square
projective presentations in the
[ordinary cyclicity criterion, assertion 3](lane-W63-C-unmarked-ore-domain-test.md).

**Unconditional limit.** Write \(\gamma_A(B)=\lim_{m\to\infty}
\mu_A(B^m)/m\) for direct sums of a finitely generated module.
This limit exists by subadditivity. Without assuming the affine
identity or right Noetherianity of \(T\),
\[
            \gamma_T(M)=\max\{r,\gamma_{T/J}(M/MJ)\}.                    \tag{3}
\]
Use zero for the second term when \(J=T\). If \(T/J\) is a field,
that term equals \(q\); when \(q>r\) in this case, \(\mu_T(M^m)=mq\)
at every sufficiently large \(m\).

*Proof.* Use the first generators to span after division and the
remaining ones to generate the quotient by the trace ideal. A map
from \(P\) selects the correction in the residual torsion module.
For (3), copies of the residual module require sublinearly many
such corrections over the endomorphism ring.

Both \(r\) and \(q\) are lower bounds on \(\mu_T(M)\). A surjection
\(T^r\to M\) must be an isomorphism: its kernel localizes to zero
by flatness and equal generic dimensions, whereas a submodule of
\(T^r\) is torsion-free. This gives the lower bound in (2).

Lift a generating set of \(M/MJ\) of size \(q\). Alter the first
\(\min(r,q)\) lifts by elements of \(MJ\) to make them independent
in \(M_D=M\otimes_T D\), then complete to a basis by elements of
\(MJ\) if needed. This is possible since the image of \(MJ\) spans
\(M_D\): multiply by any nonzero trace coefficient and invert it
in \(D\). A translate of this image cannot be contained in a proper
linear subspace. Divide out the \(T\)-span of the \(r\) chosen basis
vectors, giving a finitely generated torsion module \(C\). The
remaining \(h=\max(q-r,0)\) lifts have images \(g_1,\ldots,g_h\)
with \(C=\sum_i g_iT+CJ\).

Fix \(0\ne u\in P\), \(0\ne\ell\in P^*\) and put \(z=u\ell\in R\).
There is a finitely generated right \(R\)-module
\(N\subseteq\operatorname{Hom}_T(P,C)\) for which
\[
  C=\sum_i g_iT+N(P),\qquad
      f_i:p\longmapsto g_i\ell(p)\text{ belongs to }N.                 \tag{4}
\]
Here \(N(P)\) denotes finite sums of evaluations. Indeed all maps
evaluate onto \(CJ\) by a projective dual basis. Express a finite
generating set of \(C\) using the \(g_i\) and finitely many of these
evaluations, and include those maps and the \(f_i\) in the generators
of \(N\). Every member of \(N\) has a regular right annihilator by
the [basis and common right denominator argument, equation (1)](lane-W63-C-unmarked-ore-domain-test.md).
Thus \(N\) is Goldie-torsion over \(R\).

Assume first that \(R\) satisfies the affine identity. If \(h=0\)
create one slot with \(g_1=0,\ f_1=0\). The prescribed torsion-module
theorem gives \(n\in N\) with \(N=(f_1+n z)R\).
Its evaluations lie in \((g_1+n(u))T\), so this single corrected
slot contains \(N(P)\). Since \(n(u)\in N(P)\), it recovers the
old \(g_1\) as well. Together with the other slots it generates
\(C\) by (4). Lifting back to \(M\) proves the upper bound
\(r+\max(1,h)\) and hence (2). For the converse a nonzero torsion
module \(M=MJ\) has \(r=q=0\) and is not free, so (2) makes it cyclic.
Apply the cited equivalence.

For (3) choose a common regular right annihilator \(b\in R\) of the
finitely many offset maps \(f_i\) in (4), using the right Ore
condition on regular elements in \(R\); use \(b=1\) when there are
no offsets. Since \(z b\ne0\) and \(R\) is simple, take a fixed
finite expression
\[
                         1=\sum_{j=1}^s a_j z b c_j.                    \tag{5}
\]
In \(C^m\) take all \(mh\) residue slots along the separate
coordinates. Their offset maps \(P\to C^m\) are killed by \(b\).
Adjoin zero slots up to a total of \(\max(mh,s\mu_R(N^m))\).
For each member \(y\) of a minimal generating set of \(N^m\),
choose \(s\) previously unused slots, with offset maps \(F_j\).
Correct those maps to \(F_j+(y a_j)z\). Their right span contains
\(y\), because multiplication on the right by \(b c_j\) and
summation uses (5). Thus the right span of all corrected maps
contains \(N^m\). The corresponding elements in \(C^m\) generate
all evaluations and recover every old slot exactly as after (4):
the corrections \((y a_j)(u)\) are themselves evaluations. We obtain
\[
     \mu_T(M^m)\le mr+\max\{mh,\ s\mu_R(N^m)\}.                        \tag{6}
\]
The [asymptotic generator theorem, Section 3](source-retaining-compression-2026-11-01.md)
gives \(\mu_R(N^m)=o(m)\) because \(N\) is finitely generated and
Goldie-torsion over the simple right Noetherian ring \(R\).
The lower bounds for the power are \(mr\) and
\(\mu_{T/J}((M/MJ)^m)\). By (6) we have
\(\gamma_T(M)\le\max(r,q)\). Apply this last inequality to
\(M^k\) for each positive integer \(k\) and divide by \(k\):
the left side becomes \(\gamma_T(M)\) by the subsequence of
multiples of \(k\). Letting \(k\) tend to infinity proves (3).
When the quotient is a field its lower bound is \(mq\).
If \(q>r\), the spare \(m(q-r)\) slots in (6) therefore give the
claimed eventual equality.

**The boundary at equal ranks.** For \(W=A_1(\mathbb Q)\) with
\(\partial x-x\partial=1\), take \(T=\mathbb Q+xW\), \(P=W_T\),
and \(Y=(W/xW)_T\). Then \(R=W\), \(J=xW\), and \(Y\ne0\) is
torsion with \(YJ=Y\), by the
[canonical construction](lane-W63-C-unmarked-ore-domain-test.md).
The module \(M=T\oplus Y\) has \(r=q=1\). Its powers have nonzero
torsion and cannot be free. The Weyl identity and (2) give
\(\mu_T(M^m)=m+1\) for every \(m\).

For a nonfield quotient, take \(d=x^2\), \(T=\{a\in W:adW\subseteq
dW\}\), and \(P=W_T\). This is a right Ore domain with quotient
\(Q(W)\): clear common multiples through \(dW\) on the right as
in the Ore-domain criterion. A fullness identity \(1=\sum p_i d r_i\)
gives a dual basis on \(P\). Its endomorphism ring is \(W\), and
its trace is \(J=dW\): a functional into \(T\) takes values in \(J\)
since \(PJ=P\), and left multiplication by \(d\) realizes \(J\).
The quotient \(T/J=\operatorname{End}_W(W/x^2W)\) is \(M_2(\mathbb Q)\).
Indeed \(x\) and \(1-x\partial\) modulo \(x^2W\) give a
\(\mathbb Q[\partial]\)-basis, and right multiplication by \(x\)
kills both. Each basis vector generates the simple polynomial
representation by differentiation and multiplication, whose only
endomorphisms are rational scalars. For the simple row over
\(T/J\), inflated to a module \(M\), one has \(r=0, q=1\) and
\(\mu_T(M^m)=\lceil m/2\rceil\). Thus (3) needs the asymptotic
quotient count at a general trace ideal.
