# Orbit window: top multiplicities are bounded, the type count is the wall

Packet `Fable 1` of [idea-inbox.md](idea-inbox.md). Notation: \(R\) simple
right Noetherian with centre \(k=\mathbb F_q\); \(M'=gR+nR\); \(z\in R\);
\(f\in k[t]\) irreducible of degree \(d\), \(F=k[t]/(f)\cong\mathbb F_{q^d}\);
\(nf(z)=0\); for \(\lambda\in k[t]\) of degree \(<d\),
\(g_\lambda=g+n\lambda(z)\). For a simple \(S\), \(D_S=\operatorname{End}_R S\).

**Question.** Is there always a datum \((g,n,z,f)\) with fewer than \(q^d\)
maximal submodules of \(M'\) over \(gf(z)R\) not containing \(n\)?

## 1. Proposition A (confirmed)

(a) \(g_\lambda f(z)=gf(z)+nf(z)\lambda(z)=gf(z)\), since \(k[z]\) is commutative.
(b) For \(\lambda\not\equiv\lambda'\) pick \(\nu\) with \(\nu(\lambda-\lambda')\equiv1\bmod f\);
then \((g_\lambda-g_{\lambda'})\nu(z)=n\), so \(g_\lambda R+g_{\lambda'}R=M'\).
(c) A proper \(g_\lambda R\) lies in a maximal \(X\subset M'\) with
\(gf(z)\in X\) by (a) and \(n\notin X\) (else \(g\in X\)); by (b) \(X\)
contains at most one \(g_\lambda\).
(d) If \(gz=0\) and \(f(0)\ne0\), then \(gf(z)R=gR\subseteq g_\lambda R\), so
\(n\lambda(z)\in g_\lambda R\) and \(n\in g_\lambda R\) for \(\lambda\ne0\).

All four parts hold as stated. With \(Q=M'/gf(z)R\), \(\lambda\) is bad iff
\(\bar g_\lambda\) does not generate \(Q\), and both \(\bar g,\bar n\) are
killed by \(f(z)\).

## 2. Lemma B: multiplicities do not grow with \(d\)

**Lemma B.** For every simple \(S\),
\[
  m_S(\operatorname{top}Q)=\dim_{D_S}\operatorname{Hom}(Q,S)\le
  h_S(M'):=\dim_{D_S}\operatorname{Hom}(M',S),
\]
independent of \(z,f,d\). Hence
\[
  \#\{\lambda\text{ bad}\}\le\sum_{S\in\mathrm{types}(Q)}
  \frac{|D_S|^{h_S(M')}-1}{|D_S|-1}.
\]

*Proof.* \(\operatorname{Hom}(Q,S)\hookrightarrow\operatorname{Hom}(M',S)\)
because \(M'\to Q\) is onto; maximal submodules of type \(S\) are the
\(D_S\)-lines of \(\operatorname{Hom}(Q,S)\). \(\square\)

So "top multiplicity about \(d\)" is impossible once \(h_S(M')\) is bounded:
a counterexample must have, for every datum, at least
\(q^d/\max_S\#\mathbb P(\operatorname{Hom}(M',S))\) distinct simple types in
\(\operatorname{top}Q\). Growth must come from the number of types.

## 3. Test in the DI-86 domain

Ring and module of [DI-86](lane-RC2-A-adaptive-recovery.md#3-the-eligible-module-and-its-radical):
\(k_0=\mathbb F_p(\mu_1,\mu_2)\), \(C=k_0[u^{\pm1}]\),
\(T=C[z^{\pm1};\theta]\), \(R=T[w^{\pm1};\sigma]\), \(K=R/(w-1)R=T\) with
\(h\cdot w=\sigma^{-1}(h)\). Centre \(\mathbb F_p\), so \(q=p\).

**Data.** \(n=1\), \(g=u_1-1\in N\), \(\zeta=\sum_{i<d}a_iw^i\) with
\(a_i\in k_0\) solved from the Moore system so that the window
\(V=\mathbb F_p\langle v_0=1,\dots,v_{d-1}\rangle\subset k_0\) carries the
companion matrix of \(f\) (the packet's Vandermonde argument; the Moore
determinant is nonzero since \(k_0^\alpha=\mathbb F_p\)).

**Reduction to \(C\).** \(xR=I_xT\) for \(x\in C\), where \(I_x\) is the
\(\alpha\)-closure \(\sum_j\alpha^j(x)C\); thus \(K/xR=T/I_xT\). For every
maximal \(\mathfrak m\subset C\), \(T/\mathfrak mT\) is a simple
\(T\)-module (its \(z^i\)-components have distinct \(C\)-supports), so
\(\operatorname{length}_R(K/xR)\le\dim_{k_0}C/I_x\).
For \(c=\mu^A\), \(A\in\mathbb Z[P]\), evaluation at \(c\) is a map of
\(k_0[w^{\pm1};\alpha]\)-modules \(C\to k_0\), so with
\(V'=\ker(f(\zeta)\text{ on }k_0)\supseteq V\):
\[
  S_c=T/\mathfrak m_cT\in\mathrm{types}(K/xR)\iff g(c)\in V'
  \iff \mu^{m(c)}\in V',
\]
where \(c_1=\mu^{m(c)}\). Also \(\operatorname{Hom}(K,S_c)=S_c^w=\mathbb F_p\), so each \(S_c\)
has top multiplicity at most 1. Distinct monomials are
\(\mathbb F_p\)-independent and \(\dim_{\mathbb F_p}V'\le\) width of
\(f(\zeta)\le d(d-1)\), so at most \(d(d-1)<2^d\le p^d\) such types occur.

**Computation** (Sage/Singular, \(p=2\), \(f\) the first irreducible of degree
\(d\); exact Gröbner bases over \(\mathbb F_2(\mu_1,\mu_2)\); the closure is
certified by \(I_N=I_{N+1}\), which makes \(I_N\) \(\alpha\)-stable).

| \(d\) | window \(V\) | monomials in \(V'\) (\(|m_i|\le4\)) | \(I_x\) | \(\operatorname{top}(K/xR)\) | maximal submodules | \(p^d\) |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | \(\langle1,\,1+\mu_1+\mu_2^2+\mu_1\mu_2^2\rangle\) | \(1\) | \(\mathfrak m_1\) | \(S_1\) | 1 | 4 |
| 2 | \(\langle1,\mu_1\rangle\) (adversarial) | \(1,\mu_1\) | \(\mathfrak m_1\cap\mathfrak m_\mu\) | \(S_1\oplus S_\mu\) | 2 | 4 |

For \(d=2\), \(f(\zeta)\) has width 2, so \(V'=V\), and \(I_1=I_2\) certifies
the closure: \(K/xR\) is the whole top, of length 1 resp. 2, multiplicity
free. For \(d=3,4\) the exact Gröbner closure did not finish within a few
minutes (exponents of \(\alpha^{\pm j}\) grow like Fibonacci numbers); there
only the proved bound applies: at most \(d(d-1)=6,12\) rational-point types
against \(p^d\ge8,16\). Types from non-rational \(\alpha\)-periodic points
are not bounded for \(d\ge3\).

## 4. Conclusion

- Proposition A holds. Lemma B bounds every top multiplicity of
  \(M'/gf(z)R\) by that of \(M'\), uniformly in \(d\).
- In the DI-86 domain the tested data give 1 and 2 (\(d=2\)) maximal
  submodules against \(p^d\); the rational-point types are at most
  \(d(d-1)\) for every \(d\). The mechanism is effective there.
- The remaining statement is an aggregate bound on the number of distinct
  simple types in \(\operatorname{top}(M'/gf(z)R)\). It is the residual-head
  condition of [UM-22](lane-20261123-joint-eigenvalue-recovery.md)
  ("\(h(F)<q^r\)") with the field degree \(d\) in place of the tuple length
  \(r\), and the missing aggregate bound of SJ-26. The DI-86 bound used that
  all types \(S_c\) restrict to one common window module \(k_0\); no such
  common window is available in general.

## 5. First open implication

In the dimension-one normal form, given \(M'=gR+nR\): some \(z\) and
irreducible \(f\) of degree \(d\) with \(nf(z)=0\) satisfy
\[
  \sum_{S\in\mathrm{types}(\operatorname{top}(M'/gf(z)R))}
  \#\mathbb P_{D_S}\bigl(\operatorname{Hom}(M'/gf(z)R,S)\bigr)<q^d .
\]
By Lemma B it suffices that \(h(M')=\sup_Sh_S(M')\) and \(\sup_S|D_S|\) are
finite and that the number of types grows more slowly than \(q^d\) along a
sequence of data.
Neither the finiteness of \(h(M')\) nor the type count is proved in general.
Scripts were in `/tmp/rc13g/` and are not kept.
