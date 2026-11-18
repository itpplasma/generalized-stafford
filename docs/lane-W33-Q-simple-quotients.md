# Right Noetherian quotients of nonprincipal ultraproducts are semiperfect

Let \(S=\prod_{\mathcal U} S_n\) be a nonprincipal ultraproduct of unital
associative rings indexed by the positive integers. A ring \(R\) is
**semiperfect** if its quotient by the Jacobson radical \(J(R)\) is
semisimple Artinian and every idempotent in that quotient lifts to \(R\).

**Theorem.** Every right Noetherian unital quotient of \(S\) is
semiperfect. In particular, its nonzero simple right Noetherian quotients
are simple Artinian, and its right Noetherian domain quotients are local.

Finite geometric sums of length \(n\) give elements of \(S\) whose
remainders admit arbitrarily many divisions by the same factor. The
ascending chain condition detects such a remainder on a rank-one
right ideal and makes it vanish at every element of the radical.

*Proof.* Let \(R\) be a right Noetherian quotient and \(x\in R\).
For a lift \((x_n)\), denote by \(y,z_m\) the respective images of
\[
  \left(\sum_{j=0}^{n-1}x_n^j\right)_n,\qquad
  \left(x_n^{\max(n-m,0)}\right)_n,\qquad m=0,1,\ldots .
\]
Telescoping and the cofinite sets \(n>m\) give
\[
    y(1-x)=(1-x)y=1-z_0,\qquad z_m=xz_{m+1}=z_{m+1}x .                \tag{1}
\]
The right ideals \(z_mR\) increase. If \(z_0\ne0\), all \(z_m\)
are nonzero and equality occurs at some \(m\). Thus for some \(h\in R\)
\[
                  z_{m+1}=z_m h=z_{m+1}x h .                           \tag{2}
\]
In particular \(x\in J(R)\) forces \(z_0=0\), since \(1-xh\) is a unit.

**The quotient by the radical.** Work first in \(R/J(R)\), writing
it as \(T\). It is again a right Noetherian quotient of \(S\), and
\(J(T)=0\). It is semiprime, so its classical right quotient ring
\(Q\) is a finite product of matrix rings over division rings by
Goldie's theorem. We call an element of \(Q\) rank one if it has
rank one in one matrix factor and is zero in the others.

Every rank-one \(c\in T\) has an inner inverse, that is, a \(b\in T\)
with \(cbc=c\). To see this, suppose otherwise and write its nonzero
component as \(uv\) for a nonzero column \(u\) and row \(v\).
For arbitrary \(r\in T\), apply (1) to \(x=rc\) in \(T\).
If \(z_0\ne0\), take \(m\) as in (2). Since \(z_{m+1}=z_{m+2}rc\)
is nonzero, it has a single nonzero component of the form \(wv\)
with \(w\ne0\). In that component (2) gives
\[
                  v=vrc h=(vru)vh .                                   \tag{3}
\]
Here \(r,h\) denote their matrix components. The scalar
\(\alpha=vru\) is nonzero. Multiplying (3) on the right by \(ru\)
and cancelling \(\alpha\) gives \(vhru=1\). Thus \(c(hr)c=c\),
a contradiction. Hence \(z_0=0\) for each \(r\), and (1) makes
\(1-rc\) a unit for every \(r\). The Jacobson radical criterion
would put \(c\) in \(J(T)=0\). This proves the assertion.

Now let \(f\in T\) be a nonzero idempotent. Choose a rank-one matrix
in \(fQ\) and clear a regular right denominator to obtain a rank-one
\(c\in fT\). For an inner inverse \(b\) of \(c\), \(g=cb\) is a
rank-one idempotent with \(fg=g\). Then \(e=gf\) is a rank-one
idempotent with \(ef=fe=e\), since \(gfg=g\). The module \(eT\) is
simple. Indeed every nonzero \(a\in eT\) has rank one. For an inner
inverse \(b'\), the idempotent \(ab'\) has the same column space as
\(e\), so \(ab'e=e\) and \(aT=eT\). Starting at \(f=1\), split
off \(eT\) and repeat with \(f-e\). At each step the sum of the
matrix ranks in \(Q\) decreases by one. Hence \(T_T\) is a finite
direct sum of simple modules.

**Lifting idempotents.** Let \(a\in R\) satisfy \(x=a^2-a\in J(R)\),
and choose a lift \((a_n)\) in \(S\). In (1) use \(x_n=a_n^2-a_n\),
so the image of \((x_n^n)\) is zero. For \(p(t)=3t^2-2t^3\),
\[
  p(t)-t=-(2t-1)(t^2-t),\qquad
  p(t)^2-p(t)=(t^2-t)^2(4t^2-4t-3).                                  \tag{4}
\]
The \(n\)-fold iterate \(p_n(t)\) is congruent to \(t\) modulo
\(t^2-t\), and \(p_n(t)^2-p_n(t)\) is divisible by
\((t^2-t)^{2^n}\) over \(\mathbb Z\).
The image \(e\) of \((p_n(a_n))\) in \(R\) therefore satisfies
\(e-a\in xR\) and \(e^2-e=0\), since \(2^n\ge n\).
Together with the preceding decomposition this proves semiperfectness.
A simple unital ring has zero radical. A domain has no nontrivial
idempotents, so its semisimple quotient by the radical is a division
ring. This gives both stated consequences. \(\square\)

In particular no simple right Noetherian quotient of the Ore domain
with \(w_d(1)=3\) can preserve a regular nonunit image of \(d\):
every regular element of a simple Artinian ring is a unit. A unital
subring containing \(d\) inherits the obstruction even if it omits
the sequences used in (1).
[Ore domain with all scalar polynomials full](lane-W33-P-polynomial-fullness.md)
