# Subtracting a centralizer element from a generic divisor

Fix a prime \(p\), put \(k=\mathbb F_p\), and let the matrix sizes \(n>p\)
run through odd primes tending to infinity. Let \(S\) be either the
[one-kernel domain](lane-W33-P-polynomial-fullness.md) or the
[two-projector domain](lane-W42-F-three-powers.md), with distinguished
element \(d\) requiring three two-sided multiples to obtain 1.
Suppose \(T\subseteq S\) is a unital simple right Ore domain containing
\(d\), and write \(F\) for its division ring of right fractions. For
\(b\in F\), write \(C_F(b)=\{c:bc=cb\}\) and \([b,c]=bc-cb\).

**Theorem.** Let \(s=f(d)\) for any nonconstant rational function
\(f\in k(X)\). For every \(b\in F\) with \([b,s]\ne0\), and every
\(c\in C_F(b)\), the element \(w=s-c\) satisfies
\[
                         [b,wbw^{-1}]\ne0.                              \tag{1}
\]
In particular \(s\) cannot be a sum of an element of a commutative
subfield and an element inducing a nonidentity automorphism of that
subfield by conjugation. This excludes any presentation of a conjugate
of \(s\) as \(c_0+c_m z^m\) over a commutative coefficient field on
which \(z^m\) acts nontrivially. The coefficients belong to the field,
\(c_m\ne0\), and \(m\) may be negative.

*Proof.* Specialize \(s\) first to a central translate of an element
with a binomial characteristic polynomial. A cyclic matrix determinant
forces the coefficient \(c\) to be central. A second specialization
then rules out the remaining term.

**Specializations.** Put \(K=k((x))\) and use the stage division algebra
\(D_n=\mathbb F_{p^n}((u;\alpha))\), with \(u^n=x\) and
\(u a=\alpha(a)u=a^p u\) for constant \(a\).
Its centre is \(K\) and its degree is \(n\). In either construction
one may send \(d_n\) to *any* element \(v\in D_n\) of separable
degree \(n\) over \(K\). The first construction allows this because
the split matrix of \(v\) has \(n\) distinct eigenvalues.
[Division algebra and one-kernel specialization](lane-W36-Q-division-specializations.md)

For the second construction let \(P(X,Y)\) be a nonzero word polynomial
of total degree \(<n\) from its finite list. Group the words with a
fixed number \(j\) of occurrences of \(Y\) by writing them as
\(X^{i_0}Y X^{i_1}\cdots Y X^{i_j}\). For some \(j\) their
commutative coefficient polynomial in \(j+1\) variables is nonzero
and has degree \(<n-j\). It is nonzero on some ordered tuple of
distinct eigenvalues of \(v\). Indeed a polynomial of degree
\(<n-j\) vanishing on all such tuples must vanish identically:
hold \(j\) coordinates fixed and use the remaining \(n-j\) choices
for the last. Induct on the other coordinates for each coefficient.
In a split eigenbasis take \(Y\) to be a directed path through the
chosen \(j+1\) indices. The matrix entry between its endpoints is
that coefficient polynomial. For \(j=0\) take \(Y=0\). Thus
\(P(v,Y)\ne0\) is a nonempty open condition. The \(K\)-points in a
basis of \(D_n\) are Zariski dense, since \(K\) is infinite. Choose
one companion in \(D_n\) satisfying all finitely many conditions.
All the nonzero values are invertible, and \(v\) is invertible, so
the required rank bounds hold. A nonzero chart coefficient supplies
the auxiliary coordinates. In either case the stage maps give a
homomorphism \(S\to\prod_{\mathcal U}D_n\), where \(\mathcal U\) is the
defining ultrafilter. Its restriction to \(T\) is injective by
simplicity and extends to \(F\) by the right Ore property.
These substitutions also show that \(d\) is transcendental over \(k\).

**A cyclic determinant.** Suppose (1) fails. The commutator
\([b,w]=[b,s]\) is nonzero. In every specialization above, denote
the components by the same letters. On a set in the ultrafilter,
\(b\) is noncentral, \(wbw^{-1}\) commutes with \(b\), and differs
from it. The field \(E=K(b)\) has degree \(n\) and is its own
centralizer. Indeed the degree divides \(n^2\) and is at most
\(n\) by reduced Cayley–Hamilton. A strictly larger commuting
field would have degree \(n^2\), making \(D_n\) commutative. Thus
\(c\in E\) and conjugation by \(w\) induces a nonidentity automorphism
\(\gamma\) of \(E/K\). Its order is \(n\), its fixed field is \(K\),
and \(w^n\in K\) since it centralizes \(E\) and is fixed by \(w\).

In a split matrix representation the \(n\) embeddings of \(E\)
give one-dimensional eigenspaces. The matrix of \(w\) permutes them
in one cycle. Write \(\operatorname{Nrd}\) for the determinant after splitting.
Only two terms contribute, giving for any
\(e\in E\), with \(t\) a central indeterminate,
\[
     \operatorname{Nrd}(t-e-w)
         =\prod_{i=0}^{n-1}(t-\gamma^i e)-w^n .                        \tag{2}
\]
No degree-\(n\) extension of \(K\) contains a nontrivial \(n\)-th
root of unity. A primitive such root generates a constant extension
of degree \(\operatorname{ord}_n(p)>1\) dividing \(n-1\), which
cannot divide \(n\). The degree of a constant extension of \(K\)
equals its finite-field degree by Laurent coefficient comparison.
Consequently \(e^n\in K\) in the cyclic field \(E\) forces
\(e\in K\), since \((\gamma(e)/e)^n=1\) for \(e\ne0\).

**Two choices of divisor.** Write \(f=g^{p^r}\) with \(r\ge0\)
and \(g'\ne0\), using perfection of \(k\). Choose \(a\in k[[x]]\)
where \(g\) is finite with \(g'(a)\ne0\). For sufficiently large
\(M\) there is \(v\in K(u)=k((u))\) with
\[
                 g(v)=g(a)+x^M u,\qquad
                 f(v)=g(a)^{p^r}+x^{Mp^r}u^{p^r}.                      \tag{3}
\]
Indeed for \(g=P/Q\) solve \(P(v)-(g(a)+x^M u)Q(v)=0\) near \(a\).
After a fixed central scaling the polynomial is integral. Increasing
\(M\) makes its value at \(a\) of order greater than twice the order
of its nonzero derivative there. Newton iteration then converges in
\(k((u))\): each correction has positive order, the derivative
retains its order, and the error order minus twice that order at
least doubles. Coprimality of \(P,Q\) ensures \(Q(v)\ne0\).
The noncentral value in (3) makes \(v\) a generator of the separable
prime-degree extension \(K(u)/K\). Put \(a_0=g(a)^{p^r}\).
Then \(s-a_0\) has characteristic polynomial \(t^n-\eta\)
for some \(\eta\in K^\times\), since \(n\nmid p^r\) and its
\(n\)-th power is central. Formula (2) at \(e=c-a_0\) gives
\(e^n=\eta-w^n\in K\), hence \(c\in K\) in these components. The embedding
of \(F\) now puts \(c\) in its centre \(Z(F)\).

For the second specialization take \(v\in\mathbb F_{p^n}\setminus k\).
For \(n\) larger than the numerator and denominator degrees of \(f\),
\(f(v)\) is defined and lies outside \(k\), by the degree of \(v\).
Here \(s=f(v)\) belongs to the cyclic unramified field
\(U=\mathbb F_{p^n}((x))\) and is noncentral. Since \(c\in Z(F)\)
commutes with \(b,w\), its components belong to \(E^\gamma=K\).
Now \(w=s-c\in U\) and \(w^n\in K\). Applying the same root of
unity argument in \(U/K\) gives \(w\in K\), a contradiction. This
proves (1). For the Laurent assertion use \(w=c_m z^m\) and any
coefficient moved by its conjugation. Inner conjugation transports
the statement to any conjugate of \(s\).
