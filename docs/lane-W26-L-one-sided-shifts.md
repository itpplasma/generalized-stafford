# Prescribed generators from forward shifts in a finite coefficient module

Let \(T\) be a ring with a central field \(K\). Let \(\alpha\) be an
automorphism of \(T\) preserving \(K\), write \(\sigma=\alpha|_K\), and set
\(R=T[w^{\pm1};\alpha]\), with \(wa=\alpha(a)w\). Assume \(R\) is simple.
Modules are right modules. For each positive integer \(r\) put
\[
 L=K(X_{ij}:1\le i\le r,\ j\in\mathbb Z),\qquad T_L=T\otimes_K L .
\]
The variables are algebraically independent. Extend \(\alpha\) by sending
\(X_{ij}\) to \(X_{i,j+1}\). Assume \(T_L\) is right Noetherian and the
following specialization property holds. For every nonzero polynomial
in finitely many \(X_{ij}\) over \(K\), some \(c_1,\ldots,c_r\in K\)
make its value at \(X_{ij}=\sigma^j(c_i)\) nonzero.

**Theorem 1.** Let \(M\) be a finitely generated right \(R\)-module.
Suppose every finite list \(v_1,\ldots,v_s\in M\) admits a finitely
generated right \(T\)-submodule \(V\subseteq M\) and arbitrarily large
positive integers \(q\) such that \(v_i w^q\in V\) for every \(i\).
For all \(x\in M\) and \(0\ne t\in R\), there is \(h\in M\) with
\[
                         M=(x+ht)R.                                  \tag{1}
\]
The same assertion holds with \(w^{-q}\) in the hypothesis.

*Proof.* In the finite module \(V\otimes_K L\), the intersection with a
cyclic submodule is determined by finitely many variables. Shifting the
source far enough puts its coefficients in \(V\) and its variables
outside that finite set.

Write \(R_L=T_L[w^{\pm1};\alpha]\) and \(M_L=M\otimes_K L\). On the
right, \(w\) acts by \((m\otimes b)w=mw\otimes\alpha^{-1}(b)\).
Since \(RtR=R\) and \(M\) is finitely generated, choose \(m_1,\ldots,m_r\)
with \(M=\sum_i (m_i t)R\). The zero module satisfies (1) directly.
Write \(t=\sum_n w^n t_n\) with \(t_n\in T\), summing over its finite
support. In \(M_L\) put \(v_{in}=m_i w^n t_n\) and
\[
 y=x+\Big(\sum_i m_i X_{i0}\Big)t
   =x+\sum_{i,n} v_{in}X_{i,-n},\qquad Y=yR_L.                     \tag{2}
\]
Choose \(V\) for the finite list consisting of \(x\) and all the
\(v_{in}\). Since \(K\) is a field, \(V_L=V\otimes_K L\) embeds in
\(M_L\). The right \(T_L\)-module \(V_L\) is Noetherian. Hence
\(W=Y\cap V_L\) has a finite set of \(T_L\)-generators. Their
coefficients involve only a finite set \(F\) of parameter variables.
With \(E=K(F)\) and \(V_E=V\otimes_K E\), the \(T\otimes_K E\)-span
\(W_E\) of these generators satisfies \(W=W_E\otimes_E L\).

Choose one of the admissible \(q\) so large that \(X_{i,-n-q}\notin F\)
for all \(i,n\). Then
\[
 yw^q=xw^q+\sum_{i,n}(v_{in}w^q)X_{i,-n-q}\ \in W.                 \tag{3}
\]
The vectors in (3) belong to \(V\). The displayed variables and \(1\)
are linearly independent over \(E\). In \((V_E/W_E)\otimes_E L\),
equation (3) therefore gives \(v_{in}w^q\in W\) for every \(i,n\).
Multiplying on the right by \(w^{-q}\) gives \(v_{in}\in Y\), hence
\(m_i t=\sum_n v_{in}\in Y\). Thus \(Y=M_L\).

For each original \(R\)-generator \(e\) of \(M\), choose \(b_e\in R_L\)
with \(e=y b_e\). In the right-coefficient normal forms of all \(b_e\),
clear the finitely many rational denominators on the right by one
nonzero polynomial \(D\). The identities \(eD=y(b_eD)\) now have
polynomial coefficients. Specialize the variables to \(\sigma^j(c_i)\)
with \(D(c)\ne0\). This specialization commutes with the shift. Right
multiplication by \(D(c)^{-1}\in K\) gives (1) for \(h=\sum_i m_i c_i\).
For negative shifts use (3) with \(-q\), and choose the variables
\(X_{i,-n+q}\) outside \(F\). \(\square\)
[Scalar extension and specialization, §§2 and 5](lane-L4c-difference-generic-source.md)

**Corollary 2.** Write \(d=\sum_{j=l}^u w^j d_j\ne0\) in \(R\). If
\(d_l\) or \(d_u\) is a unit in \(T\), then (1) holds for \(M=R/dR\).
For every \(a\ne0\) and \(B\in R\), if \(d\) is regular there are
\(H,U,V'\in R\) satisfying
\[
                       1=dU+(B+Ha)dV'.                              \tag{4}
\]

*Proof.* Right multiplication of \(d\) by \(w^{-l}\) preserves \(dR\)
and replaces \(d_j\) by \(\alpha^l(d_j)\) in degree \(j-l\). Take
\(l=0\) and write \(D=u-l\) for the original width. If \(D=0\) the
quotient is zero. Suppose \(d_D\) is a unit and put \(e=1+dR\). Then
\[
 ew^D=-\sum_{j<D} ew^j d_j d_D^{-1},\qquad
 V_0=\sum_{0\le j<D} ew^jT,\qquad V_0 w\subseteq V_0.               \tag{5}
\]
The inclusion uses \(bw=w\alpha^{-1}(b)\). Every vector is a finite
sum of terms \(ew^j b\) with \(j\in\mathbb Z\) and \(b\in T\).
After right multiplication by \(w^q\) for all sufficiently large
\(q\), all exponents are nonnegative, so every term lies in \(V_0\).
Theorem 1 applies. If \(d_0\) is a unit, use \(w^{-1}\) as shift.
Taking \(x=Bd+dR\) and \(t=ad\ne0\) in (1) gives (4). \(\square\)

For the project's finite-centre ring \(R_P\), the coefficient algebra
is \(T=K[u_1^{\pm1},u_2^{\pm1}][z^{\pm1};\theta]\) with
\(K=\mathbb F_p(\mu_1,\mu_2)\), \(\theta(u_i)=\mu_i u_i\), and
\(\theta|_K=1\). The automorphism \(\alpha\) acts on the exponent
vectors of both \(\mu\) and \(u\) by the specified hyperbolic integer
matrix \(P\) and fixes \(z\). The hypotheses on \(T_L\) and
specialization hold for this ring. Equation (4) thus holds at every
anchor of arbitrary \(w\)-width having at least one unit end in the
original coefficient algebra \(T\). In particular it covers every
\(d=w+s\) with \(s\in T\), including all resonant instances.
[Ring hypotheses, §6](lane-L4c-difference-generic-source.md)
[One-unit-end and resonant anchors](lane-W16-RP-w-plus-t.md)

For a nonzero nonunit \(s\in T\) in this domain, \(R_P/(w+s)R_P\)
is not finitely generated over \(T\). The finite module used in (3)
is the intersection inside \(V_L\), which for this anchor can be
taken with \(V=eT\). For an operator with two nonunit end coefficients,
(5) need not hold. The unrestricted ring problem also includes rings
with no such skew Laurent presentation.
[Coefficient module obstruction, Lemma 1 and Corollary 1.1](lane-W16-RP-w-plus-t.md)
