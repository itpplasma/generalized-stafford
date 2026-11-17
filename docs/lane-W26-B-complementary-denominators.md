# Prescribed generators with two nonunit end coefficients

Use the hypotheses and notation \(K,T,\alpha,R,M_L,T_L\) of
[the one-sided shift theorem](lane-W26-L-one-sided-shifts.md).
Write \(\operatorname{ann}_T(v)=\{a\in T:va=0\}\) for the right
annihilator of a vector. Consider two multiplicatively closed right
Ore denominator sets \(S_1,S_2\) of regular elements of \(T\), both
preserved by \(\alpha\) and \(\alpha^{-1}\). Suppose
\[
                    s_1T+s_2T=T \quad(s_i\in S_i).                 \tag{1}
\]
Let \(T_i=TS_i^{-1}\) and \(R_i=T_i[w^{\pm1};\alpha]\). These are also
the right localizations of \(T\) and \(R\), respectively, at \(S_i\).
Indeed a right denominator commutes across \(w\) up to \(\alpha\),
and finitely many coefficient fractions have a common right denominator.

**Theorem 1.** Let \(d=\sum_{j=l}^u w^j d_j\ne0\). If in each \(T_i\)
at least one of \(d_l,d_u\) is a unit, then for every \(x\in R/dR\)
and every nonzero \(t\in R\) there exists \(h\in R/dR\) with
\[
                          R/dR=(x+ht)R.                              \tag{2}
\]
The choice of end may differ between the two localizations.

*Proof.* Carry the same source through both shifts, extract its
coefficients after clearing denominators, and combine the two right
ideals in (1). In \(M=R/dR\) put \(e=1+dR\).
Normalize \(l=0\) by right multiplication by \(w^{-l}\) and put
\(D=u-l\) for the original width. Write \(x\) and the finitely many
\(v_{an}\) of the one-sided proof (2) as a list \(v\). In \(M_L\) use
its source \(y=x+\sum_{a,n}v_{an}X_{a,-n}\), with \(Y=yR_L\).
It suffices to recover every \(v_{an}\in Y\).

In chart \(i\), choose a sign \(\epsilon_i\in\{1,-1\}\) corresponding
to a unit high or low coefficient. After right multiplication by
\(w^{\epsilon_i q}\), for every sufficiently large \(q\) all vectors
of the list map into the \(T_i\)-span of a fixed finite list of powers
of \(w\) applied to \(e\). This is equation (5) of the one-sided
proof over \(T_i\), including its negative-shift version. The list
can be empty when the localized quotient is zero. Lift the finitely
many powers from both charts and let \(V\) be their right \(T\)-span
in \(M\). Localization of \(M/V\) as a right \(T\)-module now gives,
for every sufficiently large \(q\), a common \(s_i\in S_i\) with
\[
             v w^{\epsilon_i q}s_i\in V
             \quad\hbox{for every vector of the list}.              \tag{3}
\]
This uses the right-Ore common denominator for finitely many vectors.
The equality \(M\otimes_T T_i=R_i/dR_i\) follows from the skew normal
form and right localization. No \(R\)-module structure on \(M/V\)
is required.

As in the one-sided theorem, \(Y\cap V_L\) is defined over a rational
field involving only finitely many parameter variables. For each sign
choose \(q_i\) in (3) putting all \(X_{a,-n-\epsilon_i q_i}\) outside
that finite set. Multiplication of the source on the right gives
\[
 yw^{\epsilon_i q_i}s_i=xw^{\epsilon_i q_i}s_i+
 \sum_{a,n}(v_{an}w^{\epsilon_i q_i}s_i)X_{a,-n-\epsilon_i q_i}
 \ \in Y\cap V_L.                                                   \tag{4}
\]
Every \(s_i\) lies in the original \(T\) and commutes with all
variables. Independence over the field of definition extracts each
coefficient. Multiply on the right by \(w^{-\epsilon_i q_i}\) to
obtain \(v_{an}\alpha^{\epsilon_i q_i}(s_i)\in Y\). The two new
denominators still belong to their respective sets. Equation (1)
gives \(v_{an}\in Y\). The generator identities and specialization
in the one-sided proof now give (2). \(\square\)

## Complementary denominators in a skew Laurent ring

Let \(A\) be a commutative Noetherian domain with automorphism \(\theta\)
and no nonzero proper \(\theta\)-stable ideal. Put
\(T=A[z^{\pm1};\theta]\). Take \(S_1=A\setminus\{0\}\). Let \(S_2\)
consist of the nonzero Laurent operators in \(z\) whose highest and
lowest coefficients are units of \(A\). A one-term operator is included
when its coefficient is a unit. The two sets are multiplicative and
consist of regular elements.

**Lemma 2.** These sets are right Ore in \(T\) and satisfy (1).

*Proof.* The right localization at \(S_1\) is the Laurent ring with
coefficient field \(\operatorname{Frac}A\), since \(\theta\) preserves
\(S_1\). For \(b\in S_2\), both end recurrences give \(T/bT\) finite
over \(A\). For \(a\in T\), write \(m=a+bT\). The ascending spans of
\(m,mz,\ldots\) over \(A\) stabilize, giving a polynomial killing \(m\)
with unit highest coefficient. Using \(z^{-1}\) gives one with unit
lowest coefficient. Shift the first sufficiently far to the right
in degree, by multiplying it on the right by a positive power of \(z\),
and add the second. Both extreme coefficients of the sum are units.
Thus \(m\) has a right annihilator \(c\in S_2\) and \(ac\in bT\), the
right Ore relation. When \(m=0\) take \(c=1\).

For \(a\in S_1,b\in S_2\), \(Q=T/(aT+bT)\) is finite over \(A\).
It is generated over \(A\) by finitely many shifts of \(1+aT+bT\).
Each shift is killed by a \(\theta\)-translate of \(a\). Their product
is nonzero and annihilates \(Q\) over the commutative ring \(A\).
The ideal \(\operatorname{ann}_A(Q)\) is \(\theta\)-stable since \(z\)
is invertible. It contains 1, and hence \(Q=0\). \(\square\)

**Corollary 3.** In the finite-centre test ring \(R_P\), put
\(A=K[u_1^{\pm1},u_2^{\pm1}]\), with \(K=\mathbb F_p(\mu_1,\mu_2)\)
and \(\theta(u_i)=\mu_i u_i\). If some end coefficient of \(d\) is
a \(z\)-monomial with nonzero coefficient in \(A\), and some end
coefficient of \(d\) has unit highest and lowest \(z\)-coefficients
in \(A\), equation (2) holds. In particular, for
\[
                      d=(1+u_1 z)+w(1+u_2)                          \tag{5}
\]
and all \(a\ne0,B\in R_P\), there are \(H,U,V'\in R_P\) with
\(1=dU+(B+Ha)dV'\).

*Proof.* The distinct Laurent monomials \(u^v\) are eigenvectors
of \(\theta\) with distinct eigenvalues \(\mu^v\in K\). From any
nonzero element of a \(\theta\)-stable ideal a finite Vandermonde
system extracts one monomial, a unit. Thus Lemma 2 applies.
The automorphism \(\alpha\) preserves \(A\), \(z\), and both sets
\(S_i\). The two end hypotheses give units in \(T_1,T_2\),
respectively. In (5) the high coefficient \(1+u_2\) works in
\(T_1\), and the low coefficient \(1+u_1z\) works in \(T_2\).
The domain property gives \(ad\ne0\), so (2) with \(x=Bd+dR_P\)
has the stated order. \(\square\)
[Ring and specialization, §6](lane-L4c-difference-generic-source.md)
[Previous obstruction at (5), Proposition V](lane-W10-R2-residues.md)

The two denominators in (3) can depend on the shift and on all source
coefficients. Their right comaximality is needed only after conjugation
in (4). Operators with neither end invertible in one of these two
localizations are outside the criterion.
