# A finite-centre simple Noetherian domain with four units

There exists a simple right Noetherian domain \(R\) with
\[
           Z(R)=\mathbb F_5,\qquad R^\times=\mathbb F_5^\times .       \tag{1}
\]
It is not finitely generated as an \(\mathbb F_5\)-algebra. It is
strongly graded by \(\mathbb Z\) over a commutative Dedekind domain,
so every finite list of affine Stafford identities admits a common
multiplier. In particular every finitely generated Goldie-torsion
module is cyclic and every right ideal has at most two generators.
No unit in this domain can implement a shift of infinite order.
[Strong grading theorem](lane-W35-Z-strong-grading.md)

The construction makes distinct primes comaximal without introducing
units. Independent sign changes then give invertible ideals whose
successive translates have nonprincipal products.

**A principal ideal domain with a shift.** Put \(k=\mathbb F_5\) and
start with \(B_0=k[s_j,t_j:j\in\mathbb Z]\). The automorphism
\(\sigma\) shifts both indices by one. The group
\(G=\prod_{j\in\mathbb Z}\{1,-1\}\) changes the signs of \(s_j,t_j\)
together, independently at each \(j\). The shift normalizes \(G\).

For a unique factorization domain \(A\) and nonzero coprime
nonunits \(a,b\in A\), form
\[
                     A'=A[X,Y]/(aX+bY-1).                              \tag{2}
\]
It is again a unique factorization domain, its units are those of
\(A\), and every prime element of \(A\) remains prime and noninvertible.
Indeed the localizations at \(a,b\) are polynomial rings in one
variable. They cover the spectrum and embed in the same polynomial
ring over \(\operatorname{Frac}A\), so \(A'\) embeds there. Reduction
modulo a prime of \(A\) gives a domain by the same two charts when
both coefficients survive. When only one survives it becomes
invertible, and the other variable is free. Thus each old prime
remains prime. The localization \(A'_a=A_a[Y]\) is factorial.
For every prime \(r\mid a\), division by \(r\) inside \(A'\) stops on
each nonzero element, since \(A'_b=A_b[X]\) and \(r\nmid b\).
Strip these prime factors from numerators of primes of \(A'_a\).
The stripped numerators are prime in \(A'\): cancel the powers of
the primes dividing \(a\) in a divisibility relation, using their
primality and coprimality with the numerator. Lifting a factorization
in \(A'_a\) now gives one in \(A'\). Units of \(A'_a\) are units of
\(A\) times integer powers of the primes dividing \(a\). At each such
prime the order of a unit of \(A'\) is zero. This proves the assertions.

At each round apply (2) to all ordered pairs of coprime nonunits of
the preceding ring, using separate variables \(X_{a,b},Y_{a,b}\).
Take the directed union over finite sets of pairs, then the union
\(B\) of all rounds. Old primes persist, and old nonassociate primes
stay nonassociate because units persist. Every element factors at
a finite stage. Hence \(B\) is factorial, \(B^\times=k^\times\),
and any two coprime elements of \(B\) generate the unit ideal:
their pair is present by the next round. It follows that \(B\) is a
principal ideal domain. In a nonzero ideal choose an element with
as few prime factors as possible. Its greatest common divisor with
each other element again belongs to the ideal and must be associate
to the element chosen.

All actions extend by permuting the labels of the variables in (2).
Each element has finite \(G\)-orbit. In fraction fields, every pair
contributes one independent variable \(X_{a,b}\), since \(Y_{a,b}\)
is determined by (2). At each round every new shift orbit of these
variables is infinite. Indeed the fixed field of every \(\sigma^m\),
\(m\ne0\), in the preceding fraction field is \(k\), and a periodic
pair would have scalar entries. The fixed-field assertion follows
inductively: a rational function in finitely many variables on
infinite shift orbits can be shifted to disjoint variables. The two
rational function fields intersect in \(k\). In particular
\[
          \operatorname{Frac}(B)^{\sigma^m}=k \qquad(m\ne0).           \tag{3}
\]

**The invariant coefficient ring.** Let \(C=B^G\), \(K=\operatorname{Frac}C\).
An element of \(B\) is integral over \(C\) by the monic polynomial of
its finite orbit. For a prime element \(b\) of \(B\) put
\[
                 N(b)=\prod_{h\in G b}h\in C.                          \tag{4}
\]
Its prime divisors in \(B\) form precisely the \(G\)-orbit of \(bB\).
Nonzero primes of \(C\) are maximal and are the contractions of those
of \(B\), by integrality and dimension one. Two primes of \(B\) have
the same contraction exactly when they belong to the same orbit, by
(4).

For \(\mathfrak p=bB\cap C\), its local ring \(C_{\mathfrak p}\) is
the valuation ring on \(K\) obtained by restricting the \(b\)-adic
valuation. Indeed \(x\in K^\times\) has equal orders on conjugate
primes. If its order at \(b\) is nonnegative, clear its finitely many
poles in \(B\) using powers of (4) from the other orbits. This gives
a denominator outside \(\mathfrak p\), and its product with \(x\) lies
in \(B\cap K=C\). The restricted value group is a nonzero subgroup
of \(\mathbb Z\), by (4), so the local ring is a discrete valuation
ring. Every nonzero \(f\in C\) lies in finitely many maximal ideals
because this holds in \(B\). Any ideal containing \(f\) is generated
by \(f\) and one element of minimal order at each of those ideals:
the generated ideal has the same localization everywhere. Thus
\(C\) is a Dedekind domain. Its units are \(k^\times\).

The divisor in \(C\) of (4) is a positive multiple of the single
prime \(\mathfrak p\). If \(\sigma^m(\mathfrak p)=\mathfrak p\) for
\(m>0\), then \(\sigma^m N(b)\) and \(N(b)\) differ by a unit in
\(k^\times\). A further fourth power of the automorphism fixes
\(N(b)\), contrary to (3). No nonzero proper ideal of \(C\) can be
\(\sigma\)-invariant, since its prime support is finite and nonempty.

**A graded domain.** Put \(\mathfrak p_j=s_jB\cap C\), an invertible
prime ideal, and set \(I_0=C,\ I_{n+1}=I_n\sigma^n(\mathfrak p_0)\)
for all \(n\in\mathbb Z\), using fractional ideals for negative \(n\).
In the skew Laurent ring over \(K\) define
\[
        R=\bigoplus_{n\in\mathbb Z} I_n z^n,\qquad zc=\sigma(c)z .
                                                                        \tag{5}
\]
Since \(I_n\sigma^n(I_m)=I_{n+m}\), the domain \(R\) is strongly
graded with degree zero ring \(C\).

For completeness it is right Noetherian. In \(R_{\ge0}\), for any
right ideal let \(L_n\subset R_n\) be the degree \(n\) components
of its elements supported in \([0,n]\). The right \(C\)-ideals
\(J_n=L_nR_{-n}\) increase since \(L_nR_1\subseteq L_{n+1}\).
After stabilization at \(N\), \(L_n=J_NR_n=L_NR_{n-N}\) for
\(n\ge N\). The \(R_j\) are finitely generated over \(C\).
Choose finite lifts of generators of \(L_j\) through degree \(N\).
Removing successive highest terms shows they generate the ideal
in \(R_{\ge0}\). Any right ideal of \(R\) is generated by its
intersection with \(R_{\ge0}\): for \(f\) in the ideal choose
\(h\ge0\) with \(fR_h\subset R_{\ge0}\), and use \(R_hR_{-h}=C\).

In a nonzero two-sided ideal of \(R\) choose an element with the
fewest nonzero homogeneous terms. Right multiplication by a nonzero
element of the opposite degree puts a nonzero term in degree zero.
Commuting with elements of \(C\) now gives zero, by minimality.
Since \(\sigma^n(s_0^2)=s_n^2\ne s_0^2\) for \(n\ne0\), only the
degree zero term remains. The ideal therefore meets \(C\) in a
nonzero ideal stable under \(J\mapsto R_i J R_{-i}=\sigma^i(J)\).
It contains \(1\). The same commutation calculation puts any
central element in \(C\), where it must be \(\sigma\)-fixed.
Equation (3) gives \(Z(R)=k\).

Every unit of \(R\) is homogeneous because exponent widths add in the
ambient skew Laurent domain. A unit in degree \(n>0\) would make
\(I_n=\prod_{j=0}^{n-1}\mathfrak p_j\) principal. But
\(\mathfrak p_jB=s_jB\): it contains \(s_j^2,s_jt_j\) and the two
factors \(s_j,t_j\) are coprime in the principal ideal domain \(B\).
A generator in \(C\) of \(I_n\) would consequently be a scalar unit
times \(\prod_{j=0}^{n-1}s_j\), which changes sign at index zero.
This is impossible in \(C\). Inverse units exclude negative degrees,
proving (1).

Finally all the first-round variables \(X_{s_0^2,t_0^{2m}}\), \(m\ge1\),
are fixed by \(G\) and occur in distinct shift orbits. The coefficients
of any finite list of elements of \(R\) use finitely many orbits of
the independent fraction-field variables. Products and sums still
have coefficients in the rational function field on those orbits,
so they miss some \(X_{s_0^2,t_0^{2m}}\in C\). This proves the
finite-generation assertion.

**A multiplier in every nonzero degree.** Take \(d=s_0^2\), \(a=1\)
and \(B=0\) in the affine identity. Every \(H\in C\) fails since it
commutes with \(d\) and \(dR\) is proper. In particular every element
of every division subring of \(R\) fails: all its nonzero elements
are units of \(R\). For each \(n\ne0\) a homogeneous multiplier works.
Write \(H=h z^n\) and choose
\[
       h=1\quad(n<0), \qquad
       h=\prod_{j=0}^{n-1}s_jt_j\quad(n>0).                            \tag{6}
\]
For \(n<0\) put \(r=\prod_{j=n}^{-1}s_j^2\), and for \(n>0\) put
\(r=\prod_{j=0}^{n-1}(t_j/s_j)\). Then \(h\in I_n\) and
\(r\in I_n^{-1}\). In the positive case, \(\mathfrak p_j B=s_jB\)
implies \((t_j/s_j)\mathfrak p_j\subset B\cap K=C\). In the
negative case \(s_j^2\in\mathfrak p_j\). The polynomial
\(b=h s_n^2 r\) is invariant and coprime to \(d=s_0^2\) in \(B_0\):
for \(n>0\) it is \(s_n^2\prod_{j=0}^{n-1}t_j^2\), and for \(n<0\)
it uses only negative indices. Thus the variables \(X_{d,b},Y_{d,b}\)
from (2) belong to \(C\). Take
\[
            U=X_{d,b},\qquad V=\sigma^{-n}(rY_{d,b})z^{-n}\in R_{-n}.
\]
Right multiplication now gives the actual certificate
\[
                 dU+(Hd)V=dX_{d,b}+h s_n^2 rY_{d,b}=1.                \tag{7}
\]

Both restrictions on a possible simple subdomain in the prime-degree
width-three construction hold in this example: its units are central
and it has no finite presentation over the prime field. Its affine
identity holds by the strong grading theorem. Whether the width-three
element lies in any simple right Noetherian subdomain remains open.
[Width-three element and restrictions on subdomains](lane-W33-P-polynomial-fullness.md)
