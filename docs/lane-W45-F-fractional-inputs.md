# Fractional inputs and integral witnesses

Let \(A\ne0\) be simple and right Noetherian. Its classical right quotient
ring is \(Q=M_n(D)\), with \(D\) a division ring. All subrings here have the
same identity. A regular element is a non-zero-divisor on both sides.
Write \(G(A)\) for the assertion that for every regular \(d\in A\),
nonzero \(a\in A\) and \(B\in A\) there are \(H,U,V\in A\) with
\(1=dU+(B+Ha)dV\).

**Fractional data.** The assertion \(G(A)\) is equivalent to the
following property. For every finite list \(d_i,f_i,t_i\in Q\) with
\(d_i\) invertible and \(t_i\ne0\), there are \(H,U_i,V_i\in A\)
such that
\[
               1=d_iU_i+(f_i+Ht_i)V_i .                                  \tag{1}
\]
One may require \(H\) and every \(V_i\) to have matrix rank at most one
over \(D\). If \(G(A)\) holds, every intermediate ring \(A\subseteq S\subseteq Q\)
satisfies the affine identity, even with all witnesses in \(A\).

*Proof.* Clear one common regular right denominator \(c\in A\) for
all inputs. Each \(d_i c\) is regular in \(A\), and each \(t_i c\) is
nonzero. The [finite-list theorem](lane-W34-S-simultaneous-inputs.md)
applied to \((d_i c,f_i c,t_i c)\) gives
\[
  1=(d_i c)U'_i+\big(f_i c+H(t_i c)\big)V'_i .
\]
Put \(U_i=cU'_i\), \(V_i=cV'_i\). Multiplication by the invertible
matrix \(c\) preserves rank. Conversely take \(f=Bd\), \(t=ad\) in a
one-member list. For the intermediate-ring assertion, a singular
\(d\in Q\) kills a nonzero matrix on its right. Clearing a regular
right denominator of that matrix gives a nonzero element of \(A\)
killed by \(d\). Thus every regular element of \(S\) is invertible in \(Q\).

**Two-sided multiplication of orders.** Let \(S\subseteq Q\) be a
simple right Noetherian ring. If \(G(A)\) holds and
\(pAq\subseteq S\) for some units \(p,q\in Q\), then \(G(S)\) holds.
In particular the property agrees for two such orders when each
contains a two-sided multiple of the other by units of their common
quotient ring.

*Proof.* Conjugate \(S\) by \(q\) to reduce to \(kA\subseteq S\)
with \(k=qp\). Use products of additive subgroups for finite sums
of products. Inside \(Q\) set
\[
  M=AS,\qquad N=\{x:xM\subseteq S\},\qquad
  E=\{x:xM\subseteq M\}.
\]
Then \(A\subseteq E\subseteq Q\), \(M\) is an \((E,S)\)-bimodule,
and \(N\) is an \((S,E)\)-bimodule. The products \(MN\subseteq E\)
and \(NM\subseteq S\) are two-sided ideals. We show both contain 1.

Since \(1\in M\) and \(kM\subseteq S\), we have \(k\in N\) and
\(k\in NM\). Simplicity gives \(NM=S\). Choose regular \(c\in A\)
with \(kc\in A\). Then \(kc\in N\) because \(cM\subseteq M\). Thus
\(0\ne kc\in A\cap MN\), a two-sided ideal of the simple ring
\(A\). This gives \(1\in MN\), hence \(MN=E\).

Writing \(1=\sum m_i n_i\) in \(E\) splits \(M_S\) off a finite
free module by the coordinate maps \(m\mapsto n_i m\). It also
identifies \(E\) with \(\operatorname{End}_S(M)\), since every
endomorphism \(F\) is multiplication on the left by
\(\sum F(m_i)n_i\). Writing \(1=\sum n'_j m'_j\) in \(S\)
makes the map \((v_j)\mapsto\sum n'_j v_j\) from finitely many
copies of \(M\) onto \(S\) surjective. Thus \(M_S\) is a finitely
generated projective generator, and \(E,S\) are Morita equivalent.
In particular \(E\) is simple and right Noetherian. Fractional data
give \(G(E)\) from \(G(A)\). The [corner transfer theorem, part 4](corner-transfer-torsion-absorption-2026-10-31.md)
gives \(G(S)\).

**Detection of the fraction division ring.** Suppose now that \(A\) is
a domain in a division ring \(\Omega\), and identify \(Q\) with the
division subring of right fractions of \(A\) in \(\Omega\).
For \(z\in\Omega\) let \(w_z(j)\) be the least \(q\) for which
\[
           I_j=P(zI_q)T,\qquad P\in M_{j,q}(A),\quad T\in M_{q,j}(A),     \tag{2}
\]
or infinity if no such matrices exist. Then
\[
 Q^\times
   =\{z:\exists j\ge1,\ w_z(j)<2j\}
   =\{z:w_z(j)/j\longrightarrow1\}.                                    \tag{3}
\]
In particular (2) at this threshold detects precisely the nonzero
fractions, including those outside the original domain.

*Proof.* For \(z\in Q^\times\), choose nonzero \(b,c\in A\) with \(zb=c\).
Inserting \(bI_q\) to the right of \(zI_q\) in a factorization through
\(cI_q\) shows \(j\le w_z(j)\le w_c(j)\), using rank over \(\Omega\) for
the lower bound. The [amplified fullness theorem, Proposition 1](lane-W33-F-amplified-fullness.md)
gives \(w_c(j)/j\to1\). This limit implies the strict inequality for
some \(j\). Conversely the [division-ring extraction lemma](lane-W44-C-generic-anchor-witnesses.md)
with coefficient division ring \(Q\) recovers \(z\in Q^\times\) from
any factorization with \(q<2j\).

**Nested domains with four units.** Let \(C\) be the shifted principal
ideal domain called \(B\) in the [construction of the coefficient ring, (2)–(3)](lane-W35-U-central-units.md).
Its units are \(k^\times\) for \(k=\mathbb F_5\), its shift \(\sigma\)
has fixed field \(k\) at every nonzero power in \(\operatorname{Frac}C\),
and the elements \(s_j,t_j\) for \(j\in\mathbb Z\) are pairwise
nonassociate primes shifted by one. Inside the skew Laurent ring
\(C[X^{\pm1};\sigma]\), let \(R_u\) be generated by \(C,X,uX^{-1}\).
Then
\[
        R_{s_0t_0}\subsetneq R_{s_0},\qquad
        Q(R_{s_0t_0})=Q(R_{s_0}),\qquad
        R_{s_0t_0}^\times=R_{s_0}^\times=k^\times .                    \tag{4}
\]
Both rings are simple right Noetherian domains. Every fractional
input in their common division ring has witnesses (1) in the smaller
ring, although \(s_0X^{-1}\) lies only in the larger ring.

*Proof.* For \(u=s_0\) or \(s_0t_0\), set \(Y=uX^{-1}\). Ordering
words gives components \(CX^j\) and \(CY^j\) in degrees \(j\) and
\(-j\) for \(j\ge1\). They are independent in the Laurent ring since
\(C\) is a domain. These are exactly the defining relations and normal
forms of the [rank-one generalized Weyl algebra, (1)](lane-W45-G-generalized-weyl.md).
Filter by total degree in \(X,Y\). Its associated graded ring is a
quotient of \(C[x;\sigma][y;\tau]\), where \(\tau(c)=\sigma^{-1}(c)\)
and \(\tau(x)=x\), since both mixed products vanish in degree two.
The skew polynomial Hilbert basis theorem and lifting leading
terms give right Noetherianity.

Every nonzero shift-invariant ideal of \(C\) is principal, and its
generator is carried to a scalar multiple of itself. A positive
power of the shift fixes it since \(k^\times\) is finite. The fixed
field property makes the generator a unit. Each of the two Laurent
rings in \(X\) and \(Y\) is therefore simple. Indeed choose an element
of shortest support in a nonzero two-sided ideal and shift one term
to degree zero. Its commutators with \(C\) have shorter support and
vanish. Every nonzero power of the shift acts nontrivially on \(C\),
so the element belongs to \(C\). The contraction is shift-invariant,
hence contains 1.

A nonzero two-sided ideal of \(R_u\) generates the whole ring in
either Laurent ring. Clear the finitely many coefficients of a
two-sided expression for 1 on the left and on the right by powers
of its Laurent variable. The ideal thus contains \(X^n,Y^m\) for
some \(n,m\ge0\). Distinct shifts of \(u\) are coprime in the
principal ideal domain \(C\). Consequently the [height formula, (3)–(5)](lane-W45-G-generalized-weyl.md)
applies. A nonzero residue of 1 killed by \(X^n\) has its height
raised by \(m\) under \(Y^m\), contradicting its annihilation.
This proves simplicity and hence the affine identity by the
[generalized Weyl algebra theorem](lane-W45-G-generalized-weyl.md).

Both fraction rings are generated as division rings by \(C\) and \(X\).
The degree minus one components are \(s_0t_0CX^{-1}\) and
\(s_0CX^{-1}\), and \(s_0t_0X^{-1}=t_0(s_0X^{-1})\). This gives
strict inclusion. Extreme degrees add in the Laurent domain, so a
unit must be homogeneous. A homogeneous element of negative degree
has Laurent coefficient divisible by a shift of \(u\). It cannot be
a Laurent unit, and a positive-degree unit would have such an
inverse in \(R_u\). Only \(C^\times\) remains. Formula (1) now
applies to the smaller domain.
