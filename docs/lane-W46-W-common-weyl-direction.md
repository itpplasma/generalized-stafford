# One Weyl coordinate for bounded affine inputs

Let \(A=A_n(k)\) be the Weyl algebra over a characteristic-zero field
\(k\), with \(n\ge1\) pairs of generators. Write \(F_jA\) for the span
of the normally ordered monomials of total degree at most \(j\).
The Bernstein degree of a nonzero element is the least such \(j\).
A linear Weyl coordinate is the image of the first position generator
under a linear symplectic change of generators.

**Theorem.** Fix an integer \(D\ge1\). For every finite list of
\(d_i,f_i,t_i\in F_DA\) with \(d_i,t_i\ne0\), and every integer
\(N\ge8nD\), one linear Weyl coordinate \(\ell\) gives
\[
                 1=d_i U_i+(f_i+\ell^N t_i)V_i
                 \quad(U_i,V_i\in A)                                     \tag{1}
\]
for all indices. In the original affine identity take \(f_i=B_i d_i\)
and \(t_i=a_i d_i\). If \(d_i,a_i,B_i\) have degrees at most \(D\),
the exponent \(16nD\) suffices. The exponent estimates concern the
multiplier. The cofactor degrees are unrestricted.

*Proof.* For each input find an element of degree exactly \(N\)
that clears three denominators on the right. Normalize the top
symbols of these elements in the same symplectic coordinates.

Put \(m=2n\) and \(h(j)=\dim_k F_j A=\binom{j+m}{m}\) for \(j\ge0\),
with \(h(j)=0\) for smaller \(j\). The associated graded algebra
is polynomial, so degrees of nonzero products add. For one input
\(d,f,t\) let \(\delta=\deg d\), \(\tau=\deg t\). In \(F_N A\)
impose the linear conditions
\[
                e\in dA,\qquad e\in tA,\qquad f(t^{-1}e)\in dA.          \tag{2}
\]
The inverse is in the fraction division ring. On the second subspace
\(t^{-1}e\) already belongs to \(F_{N-\tau}A\). Thus the codimension
of the common subspace is at most
\[
 \begin{aligned}
  &[h(N)-h(N-\delta)]+[h(N)-h(N-\tau)]\phantom{.}\\
  &\quad +h(N-\tau+D)-h(N-\tau+D-\delta).                               \tag{3}
 \end{aligned}
\]
Indeed \(dA\cap F_j A=d F_{j-\delta}A\), and the last condition
takes values in the corresponding filtered quotient.

Since \(h(j)-h(j-1)=mh(j)/(j+m)\) is nondecreasing, (3) is at most
\[
 \frac{mD}{N}\big(2h(N)+h(N+D)\big),\qquad
 \frac{h(N+D)}{h(N)}
    =\prod_{r=1}^m\left(1+\frac{D}{N+r}\right)
    \le \exp(mD/N).                                                      \tag{4}
\]
For \(N\ge4mD\) this is strictly less than \(h(N)\), since
\((2+\exp(1/4))/4<1\). Choose nonzero \(e\) satisfying (2).
All three conditions persist on right multiplication. Multiplying
by a power of the first position generator gives degree exactly \(N\).
For each input this supplies elements in \(A\) with
\[
                     e_i=d_i r_i=t_i w_i,\qquad f_i w_i=d_i s_i.         \tag{5}
\]

Use the Stafford38 normalization on the product \(\prod_i e_i\)
in any fixed order, for a nonempty list. Its top symbol is the
product of the individual top symbols. A symplectic change for
which that product is nonzero on the first momentum axis therefore
has the same property for every factor. After scaling each transformed
factor by its own nonzero leading scalar, it is monic in the first
momentum, of Bernstein degree \(N\). The normalized Stafford38
identity then applies to each factor with the first position
generator to the power \(N\). Undoing the *same* coordinate change
and absorbing the scalars in the cofactors gives
\[
                    1=e_i u_i+\ell^N e_i v_i .
\]
Substitution from (5) gives (1) with \(U_i=r_i u_i-s_i v_i\),
\(V_i=w_i v_i\). For an empty list any coordinate works.
[Stafford38, monic normalization and normalized identity](https://github.com/itpplasma/stafford38-formal/blob/4c982e2e1d8dafa0269d0ad31879340c4239bb60/Stafford38/FixedSourceAssembly.lean#L59-L96)

**Lower bound.** Take \(d=t=x_1^D\) and \(f=0\). Commuting a linear
coordinate past \(x_1^j\) gives a term divisible on the left by
\(x_1^{j-1}\), since its commutator with \(x_1\) is scalar.
Consequently \(\ell^r x_1^D\in x_1^{D-r}A\) for every \(0\le r<D\).
Both summands in (1) would lie in the proper right ideal \(x_1A\).
Thus a degree bound sublinear in \(D\) cannot suffice even for one
input at fixed rank.

**Fractional and geometric inputs.** For any right Ore domain \(A\)
with fraction division ring \(Q\), fix a set of multipliers
\(\mathcal H\subseteq A\). Suppose every nonzero \(e\in A\) admits
\(1=eu+Hev\) with \(u,v\in A\) and \(H\in\mathcal H\).
Then every finite list of fractional inputs \(d_i,f_i,t_i\in Q\),
\(d_i,t_i\ne0\), admits (1) with a single \(H\in\mathcal H\) in
place of \(\ell^N\) and all cofactors in \(A\). Indeed choose a
common nonzero right denominator \(e\in A\) for
\(d_i^{-1},t_i^{-1},d_i^{-1}f_i t_i^{-1}\) for all \(i\). Its cleared
entries give (5) with this same \(e\). The converse follows on taking
\(d=t=e\) and \(f=0\).

For Weyl algebras this preserves the family of pure coordinate powers
even on fractional inputs. For \(A=D_k(X)\) on a smooth integral
affine variety over a characteristic-zero field, Global Stafford
supplies the same-divisor premise. Its proof uses a central parameter
to bound the differential order of a source correction while increasing
the power of a chart denominator. For the simple infinite-dimensional
characteristic-zero filtered algebras of Symplectic Stafford, Target A
supplies the premise by taking \(B=0,a=1\). There the filtration starts
at \(k\), its pieces are finite dimensional, and its associated graded
ring is a commutative affine domain of finite Krull dimension. These
two applications give integral witnesses for fractional data in their
respective rings. The numerical exponent in (1) uses the Weyl
normalization and the Weyl Hilbert function.
[Global Stafford, descent §§4–6](https://github.com/itpplasma/global-stafford/blob/d559ad4/notes/source-changing-descent-2026-09-07.md) · [Global formal theorem](https://github.com/itpplasma/global-stafford-formal/blob/b9fe86341ddf72b90f520c2e0aa11e8213fc4110/Solution.lean#L17-L19) · [Symplectic Target A](https://github.com/itpplasma/symplectic-stafford-formal/blob/0e55a8059cc923ef39d6ddb66c5b6f6a2682b46b/SymplecticStafford/Paper/Induction.lean#L443-L447)
