# Finite coefficient spaces for the affine identity

Let \(R\) be a nonzero simple unital ring with centre \(k\), a field.
All modules are right modules. Products of \(k\)-subspaces denote the
span of the indicated products.

**Proposition 1.** Let \(I\) be a proper right ideal, \(N=R/I\),
\(e=1+I\), \(f,t\in R\), and suppose \(k\) is infinite. Choose
finite-dimensional subspaces \(D,V\subset R\), with \(V\ne0\) and
left multiplication by \(t\) injective on \(V\). Suppose
\[
 \begin{split}
 &\sum_{h\in D}(h b)R_L=R_L
       \quad(0\ne b\in (tV)_L),                                      \tag{1}\\
 &\dim_k\big(k e+efV+eDtV\big)\le\dim_k V,                            \tag{2}
 \end{split}
\]
where \(L=k(X_1,\ldots,X_r)\), \(r=\dim_k D\), and the subscript means
central scalar extension to \(L\). Then some \(H\in D\) satisfies
\(I+(f+Ht)R=R\).

*Proof.* Work in the quotient and differentiate a linear dependence
if the generic columns fail to span the target. For a basis
\(h_1,\ldots,h_r\) of \(D\), write \(y=e(f+\sum_i X_i h_i t)\) in
\(N_L\). The map \(V_L\to (ke+efV+eDtV)_L\), \(v\mapsto yv\),
either surjects or has a nonzero kernel by (2). Surjectivity gives
\(e\in yR_L\). Otherwise take \(0\ne v\in V_L\) with \(yv=0\).
Coefficient differentiation gives, for every \(i\),
\[
                 e h_i t v=-y\,\partial_{X_i}v\in yR_L.               \tag{3}
\]
Here \(tv\ne0\) by injectivity after scalar extension. Equation (1)
gives \(e\in yR_L\) again. Clear the finitely many central denominators
in a certificate and evaluate where their product is nonzero in the
infinite field \(k\). The specialized \(H\) belongs to \(D\). \(\square\)

For each fixed \(tV\), a finite \(D\) satisfying (1) always exists.
Indeed, for a basis \(b_1,\ldots,b_n\) of \(tV\), the tuple
\((b_1,\ldots,b_n)\) generates \(R^n\) as an \(R\)-bimodule. Otherwise
its semisimple quotient would map nontrivially to the simple bimodule
\(R\), giving a nontrivial \(k\)-linear relation on that basis since
every bimodule endomorphism of \(R\) multiplies by a central scalar.
Express each coordinate unit as a finite sum of left and right
multiples of this tuple. The span \(D\) of all left multipliers works:
if \(b=\sum b_j\lambda_j\ne0\) over an extension field, the same sums
applied to \(b\) recover every \(\lambda_j1\). The dimension bound (2)
must hold for the same choice of \(D,V\).

**Example.** In the first Weyl algebra over a characteristic-zero field
\(k\), take generators \(x,y\) with \(yx-xy=1\), \(I=xR\),
and \(t=x^a\), \(a\ge0\). Here \(N=k[y]\), with \(x\) acting by
differentiation on the right. For any \(f\) take \(n\ge0\) with
\(ef\in k[y]_{\le n}\) and put
\[
                   V=k[x]_{\le n},\qquad D=k[y]_{\le n+a}.           \tag{4}
\]
For \(0\ne b\in (x^a V)_L\) of degree \(s\), the \(s\)-fold commutator
with \(y\) is the nonzero scalar \(s!\operatorname{lc}(b)\), a sum of
terms in \(D b R_L\). The actions of \(x^a V\) take
\(k[y]_{\le n+a}\) into \(k[y]_{\le n}\), and \(efV\) lies there as
well. Thus (1) and (2) both hold.

**Theorem 2.** Let \(d\in R\) be two-sided regular and a nonunit, and
fix \(a\in R\). For every pair of finite-dimensional \(k\)-subspaces
\(D,V\subset R\) there is a \(B\in R\) such that
\[
       1\ne dU+(B+Ha)d v
              \qquad(U\in R,\ H\in D,\ v\in V).                       \tag{5}
\]
The field \(k\) may be finite or infinite.

*Proof.* Choose the offset so its action on \(V\) is injective modulo
all contributions available from \(D\). Put \(N=R/dR\) and
\(e=1+dR\ne0\). Indeed a right inverse of a regular element is a
two-sided inverse. The action on \(N\) is faithful by simplicity.
If \(N\) had finite dimension over \(k\), so would \(R\), and a
regular element of a finite-dimensional algebra is invertible.
Moreover, right multiplication by any \(0\ne s\in R\) on \(N\) has
infinite \(k\)-rank: write \(1=\sum_j r_j s b_j\). Finite rank would
place all of \(N\) in the finite-dimensional sum \(\sum_j(Ns)b_j\).

Set \(W=ke+eD a dV\) and, for \(v\in V\), define
\[
              T_v:N\longrightarrow N/W,\qquad n\longmapsto ndv+W.    \tag{6}
\]
For every \(v\ne0\), regularity gives \(dv\ne0\), so \(T_v\) still
has infinite rank. There exists \(n\in N\) such that
\(v\mapsto T_v(n)\) is injective. For \(\dim V\ge2\) this follows
from the theorem of Meshulam and Šemrl: a finite-dimensional space of
linear maps that has a nonzero map killing each input contains a
nonzero finite-rank map. Apply it to the space \(\{T_v:v\in V\}\),
of dimension \(\dim V\). Dimension one follows by choosing an input
where its basis map is nonzero, and dimension zero is immediate.
[Meshulam and Šemrl, Theorem 2.2, p. 444](https://msp.org/pjm/2002/203-2/pjm-v203-n2-p10-s.pdf)

Lift \(n=eB\). If equality held in (5), passing to \(N\) would give
\(eBdv=e-eHadv\in W\). Injectivity forces \(v=0\), contradicting
\(e\ne0\). \(\square\)

For the Weyl example with \(d=x,a=1,B=y^j\), \(j\ge1\), the two choices
\((H,v)=(y-y^j,1)\) and \((0,x^{j-1}/j!)\) each work. A finite search
may enlarge either multiplier space with the data. The unresolved step
for the general critical quotient is to construct spaces satisfying
(1)–(2) or a different generator with data-dependent witnesses.
