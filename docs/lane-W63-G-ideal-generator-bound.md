# Right ideal generators in the auxiliary Ore domains

Let \(R\) be nonzero, simple and right Noetherian, with centre \(k\)
and quotient ring \(M_n(D)\). Factor any integral rank-one element
as a column times a row, \(z=u\ell\). Put
\[
    P=Ru,\qquad L=\ell R,\qquad J=LP,\qquad T=k+J\subseteq D.
                                                                         \tag{1}
\]
Then \(PL=R\), \(J^2=J\), and \(T\) is a right Ore domain. If
\(J\ne T\) then \(T/J=k\) and \(J\) is the unique nonzero proper
two-sided ideal. [Rank-one construction](lane-W32-R-rank-one-domain.md)

Suppose \(R\) satisfies the affine Stafford identity. For every right
ideal \(K\subseteq T\), let \(q=\dim_k K/KJ\), with \(q=0\) when
\(J=T\). The least number \(\mu_T(K)\) of right generators satisfies
\[
                  q\ \le\ \mu_T(K)\ \le\ \max(2,q).                    \tag{2}
\]
If \(q\ge2\), choose any lifts of a basis. The first lift may be
kept fixed, and changing only the second by an element of \(KJ\)
gives a generating set. If \(q=1\), any lift of a basis element
can serve as the first of two generators. If \(K=KJ\ne0\), any
nonzero element of \(K\) can serve as the first. In particular,
when \(J\ne T\), its exact generator number is two.

Conversely, for this fixed \(R\), it suffices that the last
prescribed-pair assertion holds for the trace ideals in (1) as
the integral rank-one element varies: for each such \(J\) and
each \(0\ne f\in J\), some \(c\in J\) has \(J=fT+cT\).
This implies the full affine identity in \(R\), in every Goldie rank.

*Proof.* Multiplying an ideal by the row module gives a submodule
of one cyclic right \(R\)-module. Modulo a nonzero row multiple,
the quotient is torsion, where the affine identity supplies the
second generator in its prescribed residue class.

For \(K\ne0\) choose lifts of a residue basis as stated. Denote the
fixed first element by \(f\ne0\), choosing any such element if
\(q=0\). Write \(g\) for the second lift if it exists and put
\(g=0\) otherwise. The right \(R\)-module
\[
                              KL/fL                                    \tag{3}
\]
is finitely generated, because \(KL\subseteq L=\ell R\) and
\(R\) is right Noetherian. It is Goldie-torsion: \(fL\) and
\(L\) span the same simple row module over \(M_n(D)\), since
\(0\ne f\in D\). Equivalently, express a given row as \(f\ell a\)
over the quotient ring and clear a regular right denominator of
\(a\). Apply the [prescribed torsion generator theorem](cyclic-critical-reduction-2026-10-31.md)
to (3), with offset \(g\ell+fL\) and tail \(u\ell\ne0\).
For some \(\lambda\in KL\) it gives
\[
   KL=fL+(g+\lambda u)L,\qquad
   KJ=fJ+(g+c)J,\qquad c=\lambda u\in (KL)P=KJ .                       \tag{4}
\]
The second equality follows by right multiplication by \(P\).
Thus the indicated generators contain \(KJ\) in their span and
give the chosen basis modulo it. The lower bound follows by passing
to the quotient. A nonzero proper idempotent ideal in a domain
cannot be principal on the right: \(J=bT\) would give \(J=J^2=bJ\),
and cancellation in \(b=bj\) would put one in \(J\). This proves
the exact value in the proper trace case.

For the converse fix one choice (1). At each nonzero \(s\in J\),
the element \(u s\ell\) lies in \(R\), since
\(s\in LP=\ell Ru\); it has rank one. Its row \(s\ell\) gives
the new trace ideal \(J_s=sJ\) and the new domain \(T_s=k+sJ\).
The prescribed-pair hypothesis at \(f=s^2\in J_s\) gives
\(sJ=s^2T_s+cT_s\) with \(c=s h\), \(h\in J\).
Multiply on the right by the idempotent ideal \(sJ\) and cancel
the first \(s\) on the left. This yields
\[
                             J=s^2J+h sJ=sJ+h sJ,                       \tag{5}
\]
where the second equality uses the two inclusions in \(J\).
The [one-element criterion, equation (9)](lane-W32-R-rank-one-domain.md)
gives the full affine identity. In fact the converse only uses
these particular first generators \(s^2\).

**A cyclic quotient with no principal relation.** Let
\(W=\mathbb Q\langle x,\partial\rangle/(\partial x-x\partial-1)\).
Take \(R=W\), \(z=x^j\), \(u=1\), \(\ell=x^j\), with \(j\ge1\).
Here \(T=\mathbb Q+x^jW\) and \(J=x^j W\). The cyclic torsion
module \(N=(W/x^jW)_T\) has no presentation \(T/bT\).
In every presentation by one generator the relation ideal \(K\)
is stably free of rank one, with \(\dim_{\mathbb Q}K/KJ=1\) and
\(\mu_T(K)=2\). Thus both small finite residue bounds in (2)
are sharp already in the Weyl example.

Indeed put \(E=x\partial\). The polynomials
\(x^j\partial^j=\prod_{i=0}^{j-1}(E-i)\) and
\(\partial^j x^j=\prod_{i=1}^j(E+i)\) are coprime. Their Bézout
identity gives \(W=x^j W+\partial^j x^j W\). Thus
\(\partial^j+x^jW\) generates \(N\) over \(T\). For an arbitrary
generator \(m\in N\), multiplying \(N=mT\) by \(J\) gives
\(N=m x^j W\), since \(WJ=W\). Choose \(r\in W\) with
\(m=m x^j r\). Write \(I=\operatorname{ann}_W(m x^j)\).
The kernel of the presentation is
\[
     K=\mathbb Q(1-x^j r)+x^j I,\qquad KJ=K\cap J=x^j I.               \tag{6}
\]
For the second equality use \(IJ=I\), since \(WJ=W\); the
opposite inclusion follows from \(KJ\subseteq K\cap J\).
Comparison with \(0\to W_T\xrightarrow{x^j}W_T\to N\to0\)
by Schanuel's lemma gives \(K\oplus W_T\cong T\oplus W_T\).
The module \(W_T\) is finitely generated projective by (1) and
the [projective dual basis](lane-W63-C-unmarked-ore-domain-test.md);
adding a finite projective complement proves stable freeness.

If \(K=bT\), (6) permits normalization to \(b=1+x^j h\).
From \(bJ=x^j I\) we obtain \(I=(1+h x^j)W\). The nonzero
vector \(m x^j\) is killed by some positive power of \(x\).
Indeed in normal order \(x^a\partial^b\) modulo \(x^jW\),
right multiplication by \(x\) either increases the left exponent
or decreases the derivative exponent. Hence \(1+h x^j\) left
divides a power of \(x\). Degrees in \(\partial\) add in nonzero
products, so both factors must be polynomials in \(x\). Every
nonunit divisor of a power of \(x\) belongs to the proper left
ideal \(Wx\), whereas \(1+h x^j\) is one modulo \(Wx\).
It cannot be a unit, since \(I\) annihilates a nonzero vector.
This proves the nonprincipality and (2) gives the exact relation
number.
