# Right factors on a critical quotient

Can a finite space of right factors continue to certify generation as
the left multiplier varies near a successful choice? Even keeping a
prescribed quotient image fixed, one direction through that choice
destroys every certificate in the space.

Let \(R\) be a simple non-Artinian ring with centre \(k\), \(M\) a
right \(R\)-module, \(0\ne L\subset M\) a submodule, and \(t\in R\).
Let \(V\subset R\) and \(W\subset M\) be finite-dimensional
\(k\)-subspaces. Assume left multiplication by \(t\) is injective on
\(V\). For \(y\in M\), write \(yV=\{yv:v\in V\}\).

**Proposition 1.** For every \(y\in M\) there is \(h\in L\) such that
for every \(\lambda\in k^\times\) the map
\[
                     V\longrightarrow M/W,\qquad
                   v\longmapsto (y+\lambda ht)v+W                     \tag{1}
\]
is injective. All the sources \(y+\lambda ht\) have the same image
in \(M/L\). In particular if \(W\) contains a nonzero generator \(e\)
of \(M\), none of these sources recovers \(e\) with a right factor
in \(V\). The point \(y\) may itself admit such a certificate.

*Proof.* For \(0\ne c\in R\), the space \(Lc\) has infinite dimension
over \(k\). Indeed \(L\) is faithful. If \(L\) had finite dimension,
its action would embed \(R^{\mathrm{op}}\) in a finite-dimensional
\(k\)-algebra, contrary to the non-Artinian hypothesis. Write
\(1=\sum a_j c b_j\) by simplicity. Then \(L=\sum (Lc)b_j\), giving
the assertion. Apply the additive rank lemma to the additive family
of maps \(v\mapsto htv,\ h\in L\), protecting \(W+yV\). For each
\(v\ne0\) the images span \(Ltv\), of infinite dimension since
\(tv\ne0\). Thus one \(h\) gives an injection modulo \(W+yV\).
If \((y+\lambda ht)v\in W\), then \(htv\in W+yV\), hence \(v=0\).
[Additive rank lemma, §1](additive-rank-source-selection-2026-10-31.md)

**Proposition 2.** Suppose \(R\) is also right Noetherian and has the
affine Stafford identity for every regular anchor, nonzero tail and
offset. Let \(M=R/I\ne0\) with \(I\) containing a regular element,
and let \(e=1+I\). For \(x\in M\), \(0\ne t\in R\) and
finite-dimensional \(V\subset R\), put \(V_0=\{v\in V:tv=0\}\).
There is \(h\in M\) with
\[
                       (x+ht)R=M,\qquad e\notin(x+ht)V .               \tag{2}
\]
if and only if \(e\notin xV_0\). This condition always holds at
zero offset or when \(t\) is left regular.
One can keep the image of \(h\) fixed in any given finite semisimple
quotient \(Q\) for which \(\ker(M\to Q)\) maps onto a further simple
quotient \(S\) of \(M\), provided the prescribed source generates \(Q\).

*Proof.* Pass to a nonzero simple quotient \(S\) of \(M\), jointly
with \(Q\) when specified. The joint map onto \(Q\oplus S\) is
surjective under the stated kernel condition. Write \(q:M\to S\).
Take a \(k\)-vector-space complement \(V'\) of \(V_0\) in \(V\).
Choose \(s=q(h)\in S\) so that no nonzero \(v'\in V'\) has
\((q(x)+st)v'\in kq(e)+q(x)V\), by Proposition 1. Require at the
same time that \(q(x)+st\) lie outside the span over
\(E=\operatorname{End}_R(S)\) of the existing \(S\)-coordinates
of the prescribed source in \(Q\). The simultaneous additive rank
lemma gives both requirements with parameter \(s\). For the second
use the additive family \(E\to S,\ c\mapsto cst\), protecting that
span and \(Eq(x)\). The \(E\)-space \(St\) is infinite-dimensional:
finite-dimensionality of \(S\) over \(E\) would make \(R\) simple
Artinian by density, and \(1=\sum a_j t b_j\) gives \(S=\sum(St)b_j\).
The resulting new component is independent of the old ones, so the
joint source generates \(Q\oplus S\).
[Simultaneous rank lemma, §1](additive-rank-source-selection-2026-10-31.md) ·
[Semisimple generator criterion](lane-W28-F-fixed-multipliers.md)

For any lift \(h\) of these images, \((x+ht)(v_0+v')=e\) would
give \((q(x)+st)v'=q(e)-q(x)v_0\), forcing \(v'=0\). It would
therefore require \(xv_0=e\) in \(M\). Conversely \(xv_0=e\)
for some \(v_0\in V_0\) precludes (2) for every \(h\).

Lift the images to \(h_0\in M\) and put \(y=x+h_0t\).
Denote the joint kernel by \(J\).
The module \(M\) is Goldie-torsion by right Ore, so some regular \(b\)
kills \(y\). The submodule \(J\) is finitely generated and
Goldie-torsion. The module form of the assumed affine identity gives
\(J=(jtb)R\) for some \(j\in J\), since \(tb\ne0\). Now
\((y+jt)b=jtb\). Thus \(y+jt\) generates \(M\) and retains every
chosen quotient image. [Module form, Theorem S](cyclic-critical-reduction-2026-10-31.md)

## Exact order at a limit-dimensional quotient

In the rational Nagata differential operator ring
\(T=C[b;\eta][x;\epsilon]\), let \(z=z_1\) be the variable of the
first block. We have \(\epsilon(z)=1,\ \eta(z)=0,\ [x,b]=0\).
The quotient \(M=T/xT\), with generator \(e=1+xT\), is
\(\omega\)-critical. The symbol \(\omega\) denotes the first infinite
ordinal. The identity holds in this ring for all its inputs.
[Quotient and dimension](lane-W5-T-transfinite-testbed.md) · [All-operator theorem](lane-W25-T-differential-jets.md)

**Proposition 3.** Fix \(d=t=x,\ f=0\). For each integer \(m\ge1\)
the left multiplier \(H=z^m\) succeeds. The least order in \(x\) of
a right factor \(V\) in \(1=xU+z^mxV\) is exactly \(m-1\).

*Proof.* Put \(A=C[b;\eta]\). Then \(z\) is central in \(A\) and
\(A/zA\ne0\) since the coefficient block ideal \(zC\) is proper and
\(\eta\)-stable. In the right quotient \(M\simeq A\), multiplication
by \(x\) acts by \(-\epsilon\), where \(\epsilon(b)=0\).
For \(0\le j\le m-1\),
\[
                   e z^m x^{j+1}
                      =(-1)^{j+1}\frac{m!}{(m-j-1)!}\,e z^{m-j-1}.     \tag{3}
\]
Write every \(V\) with powers of \(x\) on the left and coefficients
in \(A\) on the right. If its order is less than \(m-1\), every term
in \(e z^m xV\) belongs to \(zA\) and misses \(1\) in \(A\).
The choice \(V=(-1)^m x^{m-1}/m!\) gives \(e\) by (3). \(\square\)

The domain \(T\) itself admits no presentation as a crossed product
of a division ring by a group. In its filtration by total differential
order the associated graded ring is the domain \(C[\bar b,\bar x]\).
Orders add, so every unit lies in the commutative ring \(C\).
A division-coefficient crossed product is additively spanned by units,
whereas \(x\notin C\). At the same critical quotient, (3) shows
the right factors can have unbounded order even with \(d,t,f\) fixed
and all displayed multipliers successful.
