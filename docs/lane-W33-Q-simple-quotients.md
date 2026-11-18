# Simple right Noetherian quotients of nonprincipal ultraproducts are Artinian

Let \(S=\prod_{\mathcal U} S_n\) be a nonprincipal ultraproduct of
unital associative rings indexed by the positive integers.

**Theorem.** Every nonzero simple right Noetherian unital quotient of
\(S\) is simple Artinian. Every unital quotient that is a right
Noetherian domain is local.

The finite geometric sums of length \(n\) define an element of \(S\).
Their remainders admit arbitrarily many successive divisions by the
same factor. The ascending chain condition detects those remainders
in a domain and, more generally, on a rank-one right ideal.

*Proof.* Let \(R\) be a quotient and \(x\in R\). Choose a lift
\((x_n)\). In \(R\) denote the images of the following sequences by
\(y,z_m\), respectively:
\[
  \left(\sum_{j=0}^{n-1}x_n^j\right)_n,\qquad
  \left(x_n^{\max(n-m,0)}\right)_n,\qquad m=0,1,\ldots .
\]
Coordinatewise telescoping and the cofinite sets \(n>m\) give
\[
    y(1-x)=(1-x)y=1-z_0,\qquad
    z_m=xz_{m+1}=z_{m+1}x .                                           \tag{1}
\]
Thus \(z_mR\subseteq z_{m+1}R\). If \(R\) is right Noetherian and
\(z_0\ne0\), all \(z_m\) are nonzero and equality occurs at some
\(m\). For some \(h\in R\) we get
\[
                  z_{m+1}=z_m h=z_{m+1}x h .                          \tag{2}
\]

If \(R\) is a domain, (2) gives \(xh=1\), so \(x\) is a unit.
Consequently every nonunit \(x\) has \(z_0=0\), and \(1-x\) is
invertible by (1). For every \(r\in R\), \(rx\) is also a nonunit,
so \(1-rx\) is a unit. The Jacobson radical criterion puts every
nonunit in the radical, proving locality.

Now suppose \(R\) is simple and right Noetherian, with classical
quotient ring \(M_k(D)\) for a division ring \(D\). A rank-one
element \(c=uv\in R\) is written as a nonzero column times a
nonzero row. Such elements exist by clearing a regular right
denominator. An **inner inverse** of \(c\) is \(b\in R\) with
\(cbc=c\). We show that every rank-one \(c\) has an inner inverse.

Assume that \(c\) has none. For arbitrary \(r\in R\) apply (1) to
\(x=rc\). If \(z_0\ne0\), take \(m\) as in (2). The nonzero
matrix \(z_{m+1}=z_{m+2}rc\) is a nonzero column times the fixed
row \(v\). Equation (2) then gives
\[
                 v=vrc h=(vru)vh .                                   \tag{3}
\]
The scalar \(\alpha=vru\in D\) is nonzero. Multiplying (3) on
the right by \(ru\) and cancelling \(\alpha\) gives \(vhru=1\).
Thus \(c(hr)c=c\), a contradiction. We have \(z_0=0\) for every
\(r\). By (1), \(1-rc\) is a unit for every \(r\), placing \(c\)
in the Jacobson radical. That radical vanishes in a simple unital
ring. This contradicts \(c\ne0\) and proves the assertion.

Choose an inner inverse \(b\) of a rank-one \(c\) and set \(e=cb\).
This is a full rank-one idempotent. Its corner \(eRe\) is a domain
inside \(eM_k(D)e\). Every nonzero \(a\in eRe\) has rank one and
admits an inner inverse in \(R\). Compressing that inverse by \(e\)
gives an inverse in the domain \(eRe\). Thus \(eRe\) is a division
ring, and the full idempotent equivalence makes \(R\) simple
Artinian. \(\square\)

In particular, no simple right Noetherian quotient of the Ore domain
with \(w_d(1)=3\) can preserve a regular nonunit image of \(d\).
Every regular element in a simple Artinian ring is a unit. Its
geometry still obstructs two terms in a unital subring containing
\(d\). Such a subring need not contain the sums and powers in (1).
[Ore domain with all scalar polynomials full](lane-W33-P-polynomial-fullness.md)
