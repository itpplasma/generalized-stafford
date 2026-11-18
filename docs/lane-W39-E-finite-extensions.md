# Singular tails in finite extensions

Let \(S\subseteq R\) be nonzero simple right Noetherian rings with the
same identity. Assume \(R_S\) is finitely generated and every two-sided
regular element of \(S\) is regular in \(R\). The quotient rings embed
as \(Q(S)\subseteq Q(R)=M_n(D)\), where \(D\) is a division ring.
Rows are left \(D\)-vectors. A right module is torsion if each of its
elements has a regular right annihilator.

**Theorem.** Suppose \(S\) satisfies the unrestricted affine identity.
Choose a nonzero left \(D\)-subspace \(W\) of the rows, invariant under
right multiplication by \(S\), and any nonzero \(b\in S\). Put \(r=\dim_D Wb\). Every finite list of regular anchors,
arbitrary offsets and tails of rank at least \(r\) in \(R\) admits a common
multiplier and individual second cofactors of rank at most \(r\).
In particular, an invariant row line gives the full affine identity
in \(R\) by taking \(b=1\).

If \(Q(S)=M_m(E)\) for a division ring \(E\), one can attain
\(r=\dim_D(W)/m\). Indeed \(W\) is stable under \(Q(S)\), since each
regular denominator acts bijectively on \(W\). The diagonal matrix
units split \(W\) into \(m\) left spaces of equal dimension, by the
off-diagonal matrix units. Take \(b\) to be a diagonal matrix unit
multiplied on the right by a regular denominator placing it in \(S\).
More generally \(Wb\ne0\) for every nonzero \(b\in S\), since the
annihilator in \(S\) of the right module \(W\) is a proper two-sided ideal.

For \(b=1\) it suffices that \(1=vU+XvV\) hold in \(S\) for every
regular \(v\in S\). Independently, if every finitely generated torsion
right \(S\)-module is cyclic, the same is true over \(R\).

*Proof.* We use matrices whose rows lie in \(W\) as a left ideal over
\(R\) and a right module over \(S\). Choose an idempotent
\(e\in Q(R)\) whose row space is \(W\). Then
\[
                 J=R\cap Q(R)e=\{h\in R:he=h\}.                        \tag{1}
\]
The right \(S\)-stability of \(W\) gives \(JS\subseteq J\). The regular
elements of \(S\) meet every regular principal right ideal of \(R\).
Indeed, for regular \(d\in R\), left multiplication by \(d\) on the
finite-length module \(R\otimes_S Q(S)\) is injective and hence
surjective. Clear an \(S\)-denominator in a preimage of \(1\) to get a
regular element of \(S\) in \(dR\).
[Injectivity and cofinality](lane-W38-T-fixed-tail.md)

In particular choose a regular \(c\in S\) clearing \(e\) and \(eb\)
on the right. Since \(Wc=W\) (the restriction is an injective map of
a finite-dimensional left space into itself), \(ec\in J\) is nonzero.
Hence \(JR=R\) by simplicity. Fix the integral element
\[
                            z=ebc\in R,\qquad
                          \operatorname{rank}(z)=r.                   \tag{2}
\]

For a regular \(v\in S\), let \(N=R/vR\) and \(M=(J+vR)/vR\).
The module \(N\) is finitely generated over \(S\) and torsion there:
for any element first take an annihilating regular element of \(R\)
and then a regular right multiple in \(S\). Since \(S\) is right
Noetherian, the submodule \(M_S\) is finitely generated. Moreover
\(MR=N\) by \(JR=R\). Prescribed generation over \(S\) gives some
\(h\in J\) such that
\[
                 M=(h+vR)\,bcvS=(hzv+vR)S.                            \tag{3}
\]
Here \(bcv\ne0\), and \(he=h\) gives the second equality. The
prescribed-generation theorem for torsion modules uses only the
regular-tail version when \(b=1\), as \(cv\) is then regular.
[Prescribed generation, Theorem S](cyclic-critical-reduction-2026-10-31.md) ·
[Regular-tail equivalence, Proposition B2](unmarked-cyclicity-2026-11-01.md)

Right multiplication by \(R\) in (3) gives \(N=(hzv+vR)R\), or
\(1=vU+hzvV\) in \(R\). The [fixed-tail theorem](lane-W38-T-fixed-tail.md)
now applies at the fixed \(z\) of (2). For the last assertion, every
finitely generated torsion right \(R\)-module is finitely generated and
torsion over \(S\) by the same cofinality argument. Its generator over
\(S\) also generates over \(R\). \(\square\)
