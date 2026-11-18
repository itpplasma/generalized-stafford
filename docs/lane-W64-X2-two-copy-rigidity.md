# Krull dimension, automorphisms and rigidity in the two-copy ring

Task W64-X2. Mode: DISCOVER.

Result. \(R^{(2)}\) has Krull dimension two, by a Bernstein inequality with
bound two (Theorem 4, Corollary 5). Every automorphism of \(R^{(2)}\) sends
each generator to a unit multiple of a generator, so no normal form exists
for an operator without a pure top-degree power (Proposition 6, Corollary 7).
Rigidity \(R=dR+X_1^NdR\) is proved at \(N=1\) when the linear part of \(d\)
is \(\sigma_1\)-invariant (Proposition 9). At \(N=2\) with the degree bound it
is not proved. All 567 operators tested at \(N=2\) generate, and the witness
of DI-96 cannot exist in \(R^{(2)}\) (Proposition 10).

## Notation

Rings are unital, modules are right modules, products keep their order.

- \(K=\mathbb F_p(s_i,r_i:i\in\mathbb Z)\). \(\sigma_1\) shifts the \(s_i\)
  and fixes the \(r_i\), \(\sigma_2\) shifts the \(r_i\) and fixes the
  \(s_i\). \(\tau_g=\sigma_1^{g_1}\sigma_2^{g_2}\) for \(g\in\mathbb Z^2\).
  \(K_0=\mathbb F_p(r_i)\) and \(Z=\mathbb F_p(s_i)\).
- \(R=R^{(2)}\) is generated over \(K\) by \(X_1,Y_1,X_2,Y_2\) with
  \(X_ik=\sigma_i(k)X_i\), \(Y_ik=\sigma_i^{-1}(k)Y_i\),
  \(X_1Y_1-Y_1X_1=s_0\), \(X_2Y_2-Y_2X_2=r_0\), and \(X_1,Y_1\) commuting
  with \(X_2,Y_2\).
- \(t_i=Y_iX_i\), \(D=K[t_1,t_2]\). The \(\sigma_i\) extend to \(D\) by
  \(\sigma_1(t_1)=t_1+s_0\), \(\sigma_2(t_2)=t_2+r_0\), \(\sigma_i(t_j)=t_j\)
  for \(i\ne j\). Then \(X_if=\sigma_i(f)X_i\) and
  \(Y_if=\sigma_i^{-1}(f)Y_i\) for \(f\in D\).
- \(v_g=v^{(1)}_{g_1}v^{(2)}_{g_2}\) with \(v^{(i)}_n=X_i^n\) for \(n\ge0\)
  and \(Y_i^{-n}\) for \(n<0\). \(R=\bigoplus_gv_gD\) is
  \(\mathbb Z^2\)-graded, and \(fv_g=v_g\tau_g^{-1}(f)\).
- \(S=K\langle X_2,Y_2\rangle\), \(B=S[X_1;\sigma_1]\), where \(\sigma_1\)
  acts on the coefficients of \(S\).
- \(F_n\) is the right \(K\)-span of the monomials
  \(Y_1^aX_1^bY_2^cX_2^e\) with \(a+b+c+e\le n\). It is a \(K\)-bimodule.
  The degree of an element is the least such \(n\). \(G=\operatorname{gr}R\)
  is generated over \(K\) by commuting \(x_1,y_1,x_2,y_2\) with
  \(zk=\theta_z(k)z\), \(\theta_{x_i}=\sigma_i\), \(\theta_{y_i}=\sigma_i^{-1}\).
- \(\dim\) is the dimension of a right \(K\)-space.
- \(d\) is weakly monic of degree \(N\) over \(S\) if
  \(d=Y_1^N+\sum_{j<N}Y_1^ja_j\), \(a_j\in B\). The degree bound is
  \(\deg a_j\le N-j\). \(I=dR+X_1^NdR\), \(Q=R/I\), \(q=1+I\).

## 1. Structure of \(R^{(2)}\)

**Lemma 1.** Let \(g\in\mathbb Z^2\) and \(f\in D\) with \(\tau_g(f)=f\).

1. If \(g_1\ne0\), then \(f\in K_0[t_2]\). If \(g_2\ne0\), then
   \(f\in Z[t_1]\).
2. \(D^{\mathbb Z^2}=\mathbb F_p\), and \(D\) has no proper nonzero
   \(\mathbb Z^2\)-stable ideal.
3. A proper nonzero principal ideal of \(D\) is not stable under both a
   \(\tau_g\) with \(g_1\ne0\) and a \(\tau_h\) with \(h_2\ne0\).
4. A maximal ideal of \(D\) has trivial stabilizer in \(\mathbb Z^2\).
5. \(s_0\notin(\psi-1)\mathbb F\) for every field \(\mathbb F=F(s_i:i\in\mathbb Z)\)
   of rational functions over a field \(F\) and every automorphism \(\psi\)
   with \(\psi(F)=F\) and \(\psi(s_i)=s_{i+1}\).

*Proof.* An element of \(\mathbb F=F(s_i)\) lies in the subfield without
\(s_j\) exactly if \(s_j\) does not occur in its reduced fraction.

1. Let \(g_1=i>0\) (otherwise use \(-g\)) and suppose some \(s_j\) occurs in
   a coefficient of \(f\). \(\tau_g(f)(t_1,t_2)=f^{\tau_g}(t_1+S,t_2+T)\),
   where \(f^{\tau_g}\) has the shifted coefficients, \(S=s_0+\dots+s_{i-1}\)
   and \(T\in K_0\). Let \(v\) be the largest index. If \(v\ge0\), let \(K'\)
   be the subfield without \(s_{v+i}\). Then \(f\), \(S\), \(T\) are over
   \(K'\), so \(f^{\tau_g}=f(t_1-S,t_2-T)\) is over \(K'\). But
   \(f^{\tau_g}\) has a coefficient involving \(s_{v+i}\). If \(v<0\), the
   same argument with \(\tau_g^{-1}\), the smallest index \(u\) and
   \(s_{u-i}\) applies, since \(\tau_g^{-1}(t_1)=t_1-(s_{-i}+\dots+s_{-1})\).
   So \(f\in K_0[t_1,t_2]\) and \(f^{\tau_g}(t_1+S,t_2+T)=f\). As \(S\) is
   transcendental over \(K_0(t_1,t_2)\), \(f\) has degree zero in \(t_1\).
2. The first claim is part 1 for \((1,0)\) and \((0,1)\). In a nonzero
   stable ideal take \(f\) with least leading monomial in the degree-lexicographic
   order, with leading coefficient 1. \(\sigma_i\) preserves the leading
   term, so \(\sigma_i(f)-f\) has a smaller leading monomial and is zero.
   Then \(f\in\mathbb F_p\).
3. The generator with leading coefficient 1 is fixed by \(\tau_g\) and
   \(\tau_h\), so it lies in \(K_0[t_2]\cap Z[t_1]=\mathbb F_p\).
4. Let \(\tau_g\mathfrak m=\mathfrak m\), \(g_1\ne0\).
   \(\mathfrak m\cap K[t_1]=(\pi)\) with \(\pi\) monic and nonconstant, and
   \(\tau_g(\pi)=\pi\). Part 1 gives \(\pi\in K_0[t_2]\cap K[t_1]=K_0\), a
   contradiction. The case \(g_2\ne0\) is symmetric.
5. Let \(\psi(\omega)-\omega=s_0\). If no \(s_j\) occurs in \(\omega\), the
   left side lies in \(F\). Otherwise let \(v\) and \(u\) be the largest and
   smallest index. \(s_{v+1}\) occurs in \(\psi(\omega)\) and not in
   \(\omega\), so \(v+1=0\). \(s_u\) occurs in \(\omega\) and not in
   \(\psi(\omega)\), so \(u=0\). Then \(u>v\). \(\square\)

**Proposition 2.** \(R\) is a simple Noetherian domain with centre
\(\mathbb F_p\) and unit group \(K^\times\).

*Proof.*

1. \(R=K[X_1;\sigma_1][Y_1;\sigma_1^{-1},\delta_1][X_2;\sigma_2][Y_2;\sigma_2^{-1},\delta_2]\),
   where \(\sigma_2\) fixes \(X_1,Y_1\). So \(R\) is a Noetherian domain,
   the monomials are a right \(K\)-basis, and \(G\) is a domain. Degrees add,
   so units have degree zero.
2. Let \(J\ne0\) be an ideal and \(a=\sum v_gd_g\in J\) with the least
   number of nonzero \(d_g\). For \(k\in K\) and \(g_0\) in the support,
   \(\tau_{g_0}(k)a-ak=\sum_gv_gd_g(\tau_g^{-1}\tau_{g_0}(k)-k)\) has smaller
   support. It is zero for all \(k\), so \(a=v_{g_0}d\), and
   \(av_{-g_0}\in J\cap D\) is nonzero.
3. \(I_0=J\cap D\) satisfies \(X_ifY_i=\sigma_i(f)\sigma_i(t_i)\in I_0\) and
   \(Y_ifX_i=\sigma_i^{-1}(f)t_i\in I_0\). So
   \(\{f:f\omega\in I_0\text{ for a product }\omega\text{ of translates of }t_1,t_2\}\)
   is a nonzero stable ideal, equal to \(D\) by Lemma 1.2. Hence
   \(\omega=\omega_1\omega_2\in I_0\) with \(\omega_i\) a product of
   \(\sigma_i^l(t_i)\).
4. For large \(m\), \(X_1^m\omega Y_1^m\) and \(Y_1^m\omega X_1^m\) are
   \(\omega_2\) times products of \(\sigma_1^l(t_1)\) with all \(l\ge1\),
   respectively all \(l\le0\). Distinct translates differ by a unit of \(K\),
   so \(\omega_2\in I_0\). The same step for the second index gives
   \(1\in I_0\).
5. A central \(z=\sum v_gd_g\) commutes with \(K\), so \(z\in D\). It
   commutes with \(X_i\), so \(z\in D^{\mathbb Z^2}=\mathbb F_p\). \(\square\)

## 2. Bernstein inequality and Krull dimension

**Lemma 3.** Let \(M\) be a finitely generated \(R\)-module, \(M_0\) a
finite-dimensional generating \(K\)-subspace and \(\Gamma_n=M_0F_n\).

1. \(\dim\Gamma_n\) is a polynomial \(\chi_M(n)\) for large \(n\), of degree
   \(d(M)\le4\) and leading coefficient \(e(M)/d(M)!\) with
   \(e(M)\in\mathbb Z_{>0}\) if \(M\ne0\). Both are independent of \(M_0\).
2. For \(0\to M'\to M\to M''\to0\): \(d(M)=\max(d(M'),d(M''))\), and the
   multiplicities of the terms of dimension \(d(M)\) add up to \(e(M)\).

*Proof.* A finitely generated graded \(G\)-module \(N\) has a Hilbert
polynomial, by induction on the number of variables. Each variable \(z\) is
normal, so right multiplication by \(z\) is a \(\theta_z^{-1}\)-semilinear
map \(N_{n-1}\to N_n\) whose kernel and cokernel are graded modules over the
ring with one variable less. Semilinear maps satisfy the rank formula. The
remaining steps are those for almost commutative algebras. They use only
that \(G\) is Noetherian, that two filtrations of the form \(M_0F_n\) are
contained in shifts of each other, and that the filtrations induced on
\(M'\) and \(M''\) have finitely generated associated graded modules.
\(\square\)

**Theorem 4 (Bernstein inequality).** Every nonzero finitely generated
\(R\)-module \(M\) has \(d(M)\ge2\).

*Proof.* The proof finds \(m\in M\) with \(\dim mF_{3k}\ge(k+1)^2/2\) for
all \(k\). Choose \(m\ne0\) with \(\mathfrak p=\operatorname{ann}_D(m)\)
maximal among annihilators of nonzero elements. Then \(\mathfrak p\) is
prime. Let \(D_{\le k}\subseteq F_{2k}\) be
the polynomials of total degree at most \(k\).

1. \(\mathfrak p=0\). Then \(\dim mD_{\le k}=\binom{k+2}{2}\).
2. A step used twice. Let \(m'\ne0\) have prime annihilator
   \(\mathfrak p'\) in \(D\), and let \(i\in\{1,2\}\).
   \(X_i^lY_i^l=\prod_{j=1}^l\sigma_i^j(t_i)\) and
   \(Y_i^lX_i^l=\prod_{j=0}^{l-1}\sigma_i^{-j}(t_i)\). Two distinct
   translates of \(t_i\) differ by a unit, so at most one lies in
   \(\mathfrak p'\). Choose \((w,w')=(X_i,Y_i)\) if no \(\sigma_i^j(t_i)\),
   \(j\ge1\), lies in \(\mathfrak p'\), and \((Y_i,X_i)\) otherwise. Then
   \(w^lw'^l\notin\mathfrak p'\), so \(m'w^lw'^l\ne0\) and \(m'w^l\ne0\)
   for all \(l\ge0\). If \(m'w^lf=0\), then with \(w^lf=\tau(f)w^l\),
   \(m'\tau(f)w^lw'^l=0\) and \(\tau(f)\in\mathfrak p'\). So
   \(\operatorname{ann}_D(m'w^l)=\tau^{-1}(\mathfrak p')\) with
   \(\tau=\sigma_i^{\pm l}\), again a prime.
3. \(\mathfrak p=\pi D\) of height one. By Lemma 1.3 choose \(i\) with
   \(\sigma_i^l(\pi)D\ne\pi D\) for \(l\ne0\). Step 2 gives \(m_l=mw^l\ne0\)
   with annihilators \(\pi_lD\), pairwise distinct primes. The sum
   \(\sum_lm_lD\) is direct: multiply a relation \(\sum m_lf_l=0\) by
   \(\prod_{l\ne l_0}\pi_l\). As \(\deg\pi_l=\deg\pi=\delta\ge1\),
   \(\dim m_lD_{\le k}=\binom{k+2}{2}-\binom{k-\delta+2}{2}\ge k+1\). With
   \(m_lD_{\le k}\subseteq mF_{l+2k}\), \(\dim mF_{3k}\ge(k+1)^2\).
4. \(\mathfrak p=\mathfrak m\) maximal. Step 2 for \(i=1\) and then for
   \(i=2\) gives nonzero \(mw_1^lw_2^{l'}\in mF_{l+l'}\), \(l,l'\ge0\), with
   annihilators \(\tau_g^{-1}(\mathfrak m)\) for pairwise distinct \(g\).
   These maximal ideals are distinct by Lemma 1.4, so the elements are
   linearly independent over \(K\), and \(\dim mF_{2k}\ge(k+1)^2\).
   \(\square\)

**Corollary 5.**

1. \(\operatorname{Kdim}M\le d(M)-2\) for every nonzero finitely generated
   \(M\), and \(\operatorname{Kdim}R^{(2)}=2\).
2. A module with \(d(M)=2\) has length at most \(e(M)\).
3. With one copy in place of two, every nonzero finitely generated
   \(S\)-module has \(d\ge1\), \(\operatorname{Kdim}S=1\), and \(S/\zeta S\)
   is simple for \(\zeta\in S\) of degree one, \(\zeta\notin K\).

*Proof.*

1. In a descending chain of submodules of \(M\) at most \(e(M)\) factors
   have dimension \(d(M)\), by Lemma 3.2. The others have smaller dimension.
   For \(d(M)=2\) they are zero by Theorem 4, which is part 2. For
   \(d(M)\ge3\) induction gives them Krull dimension at most \(d(M)-3\). So
   \(\operatorname{Kdim}R\le2\).
2. \(X_1R+X_2^mR\) is graded, and its part of degree \((0,m)\) is
   \(X_2^m(\sigma_1(t_1)D+\sigma_2(t_2)D)\ne X_2^mD\). So
   \(X_2^m\notin X_1R+X_2^{m+1}R\), and \(R/X_1R\) is not Artinian. The
   factors of \(R\supset X_1R\supset X_1^2R\supset\dots\) are isomorphic to
   \(R/X_1R\), so \(\operatorname{Kdim}R\ge2\).
3. The proof of Theorem 4 with \(D=K[t_2]\) and one index gives
   \(\dim mF_{2k}\ge k+1\). \(\operatorname{gr}(S/\zeta S)\) has Hilbert
   function \(1\), so \(d=e=1\). \(\square\)

## 3. Automorphisms and the normal form

**Proposition 6.** Let \(\varphi\) be a ring automorphism of \(R^{(2)}\).
Then \(\varphi(K)=K\), and \(\varphi\) maps each of \(X_1,Y_1,X_2,Y_2\) to
\(w\kappa\) with \(w\in\{X_1,Y_1,X_2,Y_2\}\) and \(\kappa\in K^\times\).

*Proof.*

1. \(\varphi\) preserves the unit group, so \(\varphi(K)=K\), and it
   preserves the centralizer \(D\) of \(K\).
2. If \(ak=\theta(k)a\) for all \(k\in K\), with \(a=\sum v_gd_g\ne0\) and
   \(\theta\in\operatorname{Aut}K\), then \(\theta=\tau_g\) for every \(g\) in
   the support. The \(\tau_g\) are distinct, so \(a\in v_gD\). Hence
   \(\varphi(v_hD)=v_{Ah}D\) for an automorphism \(A\) of \(\mathbb Z^2\).
3. \(\varphi(X_1)=v_gf\) with \(g=Ae_1\). As
   \(\varphi(X_1D)=v_gf\varphi(D)=v_gfD\) equals \(v_gD\), \(f\in K^\times\).
   In the same way \(\varphi(Y_1)=v_{-g}\kappa'\).
4. \(\varphi(X_1)\varphi(Y_1)-\varphi(Y_1)\varphi(X_1)=\varphi(s_0)\in K^\times\).
   The left side is \(v_gv_{-g}c'-v_{-g}v_gc\) with \(c,c'\in K^\times\), and
   \(v_gv_{-g}\), \(v_{-g}v_g\) are products of \(n=|g_1|+|g_2|\) translates
   of \(t_1,t_2\) with leading coefficient 1. So \(c=c'\) and
   \(v_gv_{-g}-v_{-g}v_g\in K^\times\).
5. If \(g_1g_2\ne0\), the difference is \(PP'-\tilde P\tilde P'\) with
   \(P,\tilde P\in K[t_1]\), \(P',\tilde P'\in K[t_2]\) monic and
   \(P\ne\tilde P\). It is constant in \(t_1\) only if \(P'=\tilde P'\),
   which is false. If \(g=(i,0)\), \(i\ge2\), the coefficient of
   \(t_1^{i-1}\) is \(\sum_{l=1}^iS_l+\sum_{l=1}^{i-1}S^-_l\) with
   \(S_l=s_0+\dots+s_{l-1}\), \(S^-_l=s_{-1}+\dots+s_{-l}\). It contains
   \(s_{i-1}\) once. The other cases are symmetric. So \(n=1\). \(\square\)

**Corollary 7.** Let \(0\ne d\in R^{(2)}\) have degree \(N\ge1\).

1. \(d\) is a unit multiple of a weakly monic element with the degree
   bound exactly if the monomial \(Y_1^N\) occurs in \(d\).
2. Some automorphism brings \(d\) into this form exactly if \(d\) contains
   \(w^N\) for some \(w\in\{X_1,Y_1,X_2,Y_2\}\).
3. \(d=X_1X_2+1\) and \(d=Y_1X_1+1\) have no such normal form.

*Proof.* A monomial \(Y_1^aX_1^bY_2^cX_2^e\) of degree at most \(N\) with
\(a\ge N\) is \(Y_1^N\), which gives part 1. By Proposition 6 an automorphism
permutes the generators up to units and preserves the degree, and each of
the four choices of \(w\) is realized by exchanging the two copies or
\(X_i\) and \(Y_i\) with a suitable automorphism of \(K\). \(\square\)

\(K\) is infinite, but a substitution \(Y_1\mapsto Y_1+\lambda X_2\) with
\(\lambda\in K\) is not an automorphism: \(Y_1\) and \(X_2\) twist \(K\) by
\(\sigma_1^{-1}\) and \(\sigma_2\). The normal form of Stafford38 uses such
shears, with a point of \(k^{2n}\) off the symbol hypersurface. In
\(R^{(2)}\) the available group is finite modulo \(K^\times\) and
\(\operatorname{Aut}K\).

## 4. Rigidity

By PR-143, \(Q=QX_1\), \(X_1\) is bijective on \(Q\), and \(Q\) is finitely
generated over \(B\). Theorem 4 adds:

**Corollary 8.** \(Q=0\) exactly if \(d(Q)\le1\). If \(Q\ne0\), then \(Q\)
has a simple quotient \(W\) with \(d(W)\ge2\) on which \(X_1\) is bijective
and which is finitely generated over \(B\).

**Proposition 9 (\(N=1\), invariant linear part).** Let
\(d=Y_1-k_0-X_1k_1-X_2k_2-Y_2k_3\) with \(k_0\in K\) and
\(k_1,k_2,k_3\in K_0\). Then \(R=dR+X_1dR\).

*Proof.* The proof finds \(X_1-u\) and \(Y_1-\beta\) in \(I\) with
\(u\in K^\times\), \(\beta\in S\), and shows that \(I\cap S\) contains two
independent elements of degree at most one.

1. \(k_1,k_2,k_3\) commute with \(X_1\), so
   \(e=X_1d-dX_1=s_0+X_1c\) with \(c=\sigma_1^{-1}(k_0)-k_0\). If \(c=0\),
   \(e\) is a unit. Otherwise \(X_1-u\in I\) with \(u=-s_0c^{-1}\).
2. \(Y_1-\beta\in I\) with \(\beta=b_0+X_2k_2+Y_2k_3\), \(b_0=k_0+uk_1\),
   because \(d-(Y_1-\beta)=-(X_1-u)k_1\).
3. For every \(\beta'\in S\) with \(Y_1-\beta'\in I\),
   \[
    \zeta(\beta')=s_0-\beta'\sigma_1(u)+u\sigma_1^{-1}(\beta')\in I\cap S .
   \]
   Indeed \((X_1-u)Y_1-(Y_1-\beta')X_1=s_0-Y_1\sigma_1(u)+X_1\sigma_1^{-1}(\beta')\),
   and \(Y_1\sigma_1(u)\equiv\beta'\sigma_1(u)\),
   \(X_1\sigma_1^{-1}(\beta')\equiv u\sigma_1^{-1}(\beta')\) modulo \(I\).
4. If \(\beta'=a+X_2b+Y_2b'\) with \(a,b,b'\in K\), the constant term of
   \(\zeta(\beta')\) is \(s_0-(\sigma_1-1)(u\sigma_1^{-1}(a))\), nonzero by
   Lemma 1.5. Its coefficient at \(X_2\) is
   \(\sigma_2^{-1}(u)\sigma_1^{-1}(b)-b\sigma_1(u)\), which vanishes for
   \(b=0\).
5. \(\zeta=\zeta(\beta)=X_2A+Y_2A'+C\) with \(C\ne0\). If \(A=A'=0\), it is
   a unit. Let \(A\ne0\). Then \(X_2k_2\in\zeta K+Y_2K+K\), so
   \(Y_1-\beta'\in I\) for some \(\beta'=a+Y_2b'\). By step 4,
   \(\zeta(\beta')\) is nonzero and has no term at \(X_2\), so
   \(\zeta(\beta')\notin\zeta K\). The elements of \(\zeta S\) of degree at
   most one are \(\zeta K\). Hence \(I\cap S\) properly contains
   \(\zeta S\), which is maximal by Corollary 5.3, and \(1\in I\). The case
   \(A=0\ne A'\) is the same with \(X_2\) and \(Y_2\) exchanged. \(\square\)

The proof uses the index argument of Lemma 1.5 in the place where Stafford38
uses involutivity. It does not extend as written: for \(k_2\notin K_0\) the
element \(e\) has degree two and \(I\) contains no \(X_1-u\).

**Proposition 10 (no witness on a graded localization).** Let
\(S'=K(t_2)[X_2^{\pm1};\sigma_2]\) and \(S\subseteq S''\subseteq S'\) a right
localization of \(S\). No right \(R^{(2)}\)-module structure on \(S''\)
extends right multiplication by \(S\) and has \(X_1\) bijective.

*Proof.* \(X_1\) and \(Y_1\) act by \(m\mapsto\lambda\sigma_1^{-1}(m)\) and
\(m\mapsto\mu\sigma_1(m)\) with \(\lambda,\mu\in S''\): this holds on \(S\)
by semilinearity and extends to the localization. Bijectivity makes
\(\lambda\) a unit of \(S'\), so \(\lambda=X_2^na\) with \(a\in K(t_2)\). The
relation \(X_1Y_1-Y_1X_1=s_0\) reads
\(\mu\sigma_1(\lambda)-\lambda\sigma_1^{-1}(\mu)=s_0\). With the component
\(bX_2^{-n}\) of \(\mu\) and \(h=\sigma_2^n(a\sigma_1^{-1}(b))\), its part of
degree zero is \(\psi(h)-h=s_0\) in \(K(t_2)\), \(\psi=\sigma_1\sigma_2^{-n}\).
Lemma 1.5 with \(F=K_0(t_2)\) excludes this. \(\square\)

The module \(A_1[x_2^{-1}]\) of DI-96 is the case \(S''=S[X_2^{-1}]\),
\(\lambda=X_2^{-1}\). So DI-96 has no direct analogue in \(R^{(2)}\), with or
without the degree bound.

### Computation

[`research/lane_W64_X2_two_copy.py`](../research/lane_W64_X2_two_copy.py)
evaluates \(K\) along a \(\mathbb Z^2\)-orbit at a random point, for
\(p=2^{31}-1\), and solves \(1\in dR+X_1^NdR\) with the cofactor of
\(X_1^Nd\) of degree at most \(D\). A solution at a random point is evidence
for the same \(d\) over \(K\), not a proof. Small \(p\) was not run, because
the evaluation needs a large field.

| \(d\) | cases | solved | least \(D\) |
| --- | --- | --- | --- |
| \(N=1\), coefficients in \(\mathbb F_p[s_i,r_i]\) | 3 | 3 | 2 to 5 |
| \(N=1\), family of Proposition 9 | 1 | 1 | 2 |
| \(N=2\), degree bound, coefficients in \(\mathbb F_p[s_i,r_i]\) | 3 | 3 | 11 |
| \(N=2\), degree bound, coefficients in \(\mathbb F_p[r_i]\) or \(\mathbb F_p\) | 4 | 4 | 8 |
| \(N=2\), degree bound, \(a_1\) with at most one and \(a_0\) with at most two monomials, coefficients \(1\) | 280 | 280 | 2 to 8 |
| the same with coefficients \(s_0\) | 280 | 280 | 2 to 10 |
| \(N=2\), \(d=(Y_1-\pi)(Y_1-\pi+X_2)\), \(\pi=Y_2X_2^2\), no degree bound | 1 | 1 | 12 |

For generic coefficients the system becomes solvable at the first \(D\)
where the columns outnumber the rows (\(D=11\) at \(N=2\)). The last row is
the analogue of the operator of DI-96.

## Cycle record

```text
TASK / MODE / RESULT: W64-X2 / DISCOVER / partial. Kdim R^(2) = 2 proved by
  a Bernstein inequality. Aut R^(2) is monomial, so the normal form of
  Stafford38 has no analogue. Rigidity proved at N = 1 for sigma_1-invariant
  linear part. Rigidity at N = 2 with the degree bound not proved and not
  refuted: 567 of 567 tested operators generate, and the DI-96 witness is
  excluded.
CLAIM AND SCOPE: Lemma 1 to Corollary 5: R^(2), every nonzero finitely
  generated module has d >= 2, Kdim R^(2) = 2, Kdim S = 1. Proposition 6,
  Corollary 7: automorphisms of R^(2). Proposition 9: d = Y_1 - k_0 -
  X_1 k_1 - X_2 k_2 - Y_2 k_3, k_1, k_2, k_3 in F_p(r_i). Proposition 10:
  module structures on right localizations of S inside
  K(t_2)[X_2^{±1};sigma_2].
EVIDENCE: written proofs above, no independent audit. Exact arithmetic at
  p = 2^31 - 1, one random specialization per operator, script
  research/lane_W64_X2_two_copy.py (default run and --sparse).
FIRST GAP: from "Q finitely generated over B, X_1 bijective, d(Q) >= 2 or
  Q = 0, d = Y_1^2 + Y_1 a_1 + a_0 with deg a_1 <= 1, deg a_0 <= 2" to
  "Q = 0". Already open at N = 1 when k_1, k_2 or k_3 is not
  sigma_1-invariant. For general d: an operator without a pure top-degree
  power of a generator has no weakly monic form under Aut R^(2).
SURVIVING CONDITIONAL SUFFIX: for weakly monic d over S, R = dR + X_1^N dR
  holds if I contains elements whose symbols cut gr R down to Hilbert
  degree at most one (Corollary 8).
NON-CLAIMS: no proof of rigidity at N = 2. No instance of G3 for R^(2)
  beyond the operators of Proposition 9. No claim for p = 3 or 5 from the
  computation. No claim that every R^(2)-module with X_1 bijective and
  finitely generated over B vanishes: Proposition 10 excludes one class of
  witnesses. No literature result on Krull dimension was used or checked.
LEDGER (proposed):
  PR-new  Bernstein inequality in R^(2): d(M) >= 2 by maximal annihilators
          in K[t_1,t_2] and trivial stabilizers. Kdim R^(2) = 2, modules
          with d = 2 have finite length. PROVED-POSITIVE, SA.
  FA-39   update: Krull dimension two proved. Simplicity, centre, units
          rechecked with full proofs. Rigidity at N = 2 supported by 567
          computed cases, not proved. Stays OPEN-ACTIVE.
  CF-59   update: PROVED-OBSTRUCTION in R^(2) for normal forms by
          automorphisms. Aut R^(2) permutes the generators up to K^x.
          Reopen with a multiplier F outside the powers of a generator, or
          a reduction of d to an operator containing a pure power.
  PR-new  Rigidity at N = 1 with sigma_1-invariant linear part, by two
          independent degree-one elements of I in S and the additive
          non-coboundary s_0. PROVED-POSITIVE, narrow, SA.
  DI-new  Witness modules on graded localizations of S (the DI-96
          mechanism) in R^(2). PROVED-OBSTRUCTION of the falsifier. The
          degree-zero part of the relation is psi(h) - h = s_0. Reopen
          with a module that is not a localization of S inside
          K(t_2)[X_2^{±1}].
NEXT DISTINCT ACTION: prove rigidity at N = 1 for all d of degree one. I
  contains e = s_0 + X_1 l with l = X_1^{-1} alpha X_1 - alpha and
  e_1 = eY_1 reduced modulo d. Compute the reduced syzygy of e and e_1 and
  show that the three symbols leave Hilbert degree at most one, then apply
  Corollary 8. The degenerate symbols (l proportional to its sigma_1-shift)
  are the cases to treat by the method of Proposition 9.
```
