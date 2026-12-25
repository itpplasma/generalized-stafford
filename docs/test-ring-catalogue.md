# Test-ring catalogue for dimension-one cyclicity

Scout note, 12 December 2026. No independent audit.

**Conclusion.** Among the recorded and standard rings, one is a genuine
open test ring for G2 (every finitely generated Goldie-torsion module over
a simple right Noetherian ring is cyclic): the Heisenberg ring
\(R_H\) of [RC7-F §4.1](lane-RC7-F-obstructions-and-testbeds.md#41-hirsch-length-4-with-non-abelian-kernel-h_3mathbb-z).
It has centre \(\mathbb F_p\) and Krull dimension \(2\), so G2 for
\(R_H\) is exactly the dimension-one case. With an infinite centre the
dimension-one case is closed in every ring (UM-9 below), so every
dimension-one test ring must have a finite centre.

## 1. Producers

\(\operatorname{Kdim}\) is right Gabriel--Rentschler dimension and
\(Z\) the centre. A producer proves G2 (most prove G3) for a whole ring
under the stated hypotheses.

| Id | Hypotheses (ring \(R\) simple right Noetherian throughout) |
| --- | --- |
| G0, PR-2 | \(Z\) infinite, \(\operatorname{Kdim}R\le\omega\) |
| UM-9 | \(Z\) infinite: every torsion \(M\) with \(\dim M<\omega\) is cyclic, any \(\operatorname{Kdim}R\) ([W3-D Thm 4(a)](lane-W3-D-two-slot-absorption.md#3-a-transfinite-two-generator-cell-with-infinite-centre), \(k=1\)) |
| UM-13, UM-10 | Goldie rank \(\ge\operatorname{Kdim}R<\infty\) (any \(Z\)), or Goldie rank \(\ge k\) with \(\operatorname{Kdim}R\le\omega k\) and \(Z\) infinite |
| PR-16, PR-9 | \(\operatorname{Kdim}R=1\) (any \(Z\)), or finite length of \(R/dR\) at the anchor |
| PR-7 | field crossed product \(K*G\), \(G\) acting faithfully on \(K\) |
| PR-68, FA-21 | crossed product of a centrally finite division ring with finite kernel on its centre (covers every Frobenius element) |
| PR-78 | amenable \(D*G\) acting faithfully on \(Z(D)\) |
| PR-81 | \(D*G\) with locally finite kernel group |
| PR-83 | skew Laurent \(B[w^{\pm1};\tau]\), \(B\) semiprime right Noetherian whose essential right ideals contain nonzero ideals |
| PR-84 | strongly \(\mathbb Z\)-graded, same essential-ideal hypothesis on degree zero |
| PR-85, PR-90 | crossed product over a locally finite group (degrees), coefficients module-finite over a preserved central commutative domain |
| PR-94 | rank-one generalized Weyl algebra over a coefficient ring with the essential-ideal hypothesis |
| PR-104 | simple differential Ore algebra over a commutative Noetherian domain (fixed divisors only) |
| PR-107, PR-108 | right Ore domain with a double derivation \(\delta\), \(\delta x=1\otimes1\) for some \(x\) |
| PR-115 | \(D*\mathbb Z^2\), \(D\) division, no nonzero finite-dimensional coefficient representation |
| PR-117, PR-124 | two-shift crossed products over commutative Noetherian domains of dimension \(\le1\), \(\le2\) |
| PR-118, PR-125 | strongly \(\mathbb Z^2\)-graded, degree zero Morita equivalent to commutative Noetherian of dimension \(\le1\), \(\le2\) |
| PR-138, PR-152 | strongly \(\mathbb Z^r\)-graded, \(C\subseteq Z(R_0)\) commutative Noetherian domain, \(R_0\otimes_C\operatorname{Frac}C\) simple Artinian, grading faithful on \(C\) |
| PR-139 | strongly \(\mathbb Z^r\)-graded, \(R_0\) Morita equivalent to a commutative Noetherian ring |
| PR-140 | strongly graded by a finitely generated abelian group, \(R_0\) module-finite over its Noetherian centre |
| PR-146 | domain finitely generated on both sides over a domain with the identity (with PR-139: \(K*G\), \(G\) virtually abelian) |
| PR-155 | domain \(K*G\), \(K\) a field, \(G\) polycyclic-by-finite, \(h(G)\le3\) |
| PR-95 | Morita equivalent to an overorder of a ring with G3 |
| PR-26 | two comaximal commutative charts (crossed-product presentations with faithful amenable action), modules filtered by chart-torsion only |
| PR-142, PR-145 | comaximal locally ad-nilpotent charts (conditional), or a locally ad-nilpotent regular \(s\) at a given 1-critical module |
| ring-specific | PR-64 (Nagata \(T\)), PR-71 (\(R_P\)), PR-153 (\(R^{(2)}\)), PR-156 (\(R_2\)), FA-24, FA-37, DI-82 |

## 2. Catalogue

| Ring | Simple, Noetherian, \(Z\), \(\operatorname{Kdim}\) | Covered by | Reason |
| --- | --- | --- | --- |
| \(A_n(k)\), \(\operatorname{char}k=0\) | yes, yes, \(k\), \(n\) | G0, Stafford38 | infinite centre |
| \(A_n(k)\), \(\operatorname{char}k=p\) | not simple (finite over centre) | -- | excluded |
| \(D[x^{\pm1};\sigma,\delta]\), \(D\) division | sometimes, yes, any, 1 | PR-16 | Kdim 1 ([L4 K1, K4](lane-L4-rp-candidate.md#1-catalogue-of-finite-centre--outside-producer-candidates)) |
| \(K[x;\delta]\), char \(p\), \(K\) field | iff \(\delta\) not algebraic, yes, \(\supseteq K^p\), 1 | PR-16, G0 | \(K^p\) central (L4 K3) |
| \(A[x;\delta]\), \(A\) commutative \(\delta\)-simple, char \(p\) | yes, yes, \(\supseteq A^p\) infinite, finite | G0 | \(\delta(a^p)=0\) puts \(A^p\) in the centre |
| \(K[u^{\pm1};\mathrm{Frob}]\), \(K=\overline{\mathbb F}_p\) | yes, yes, \(\mathbb F_p\), 1 | PR-16 | skew Laurent over a field |
| \(L[u^{\pm1};\mathrm{Frob}_q]\) (FA-38) | yes, yes, \(\mathbb F_q\), 1 | PR-9 | PID |
| \(\mathbb F_q*G\), \(G\) infinite polycyclic-by-finite | never simple | -- | L4 K5 |
| \(K*G\), finite image in \(\operatorname{Aut}K\) | possible, yes, infinite, \(\le h(G)\) | G0 | L4 K6 |
| \(K*G\), faithful | possible, yes, any, \(\le h(G)\) | PR-7 | |
| \(K*G\), Frobenius element | possible, yes, finite, \(\le h(G)\) | PR-68 via FA-21 | finite kernel |
| \(K*G\), \(G\) virtually abelian | possible, yes, any, \(\le h(G)\) | PR-146 + PR-139 | |
| \(K*G\), \(h(G)\le3\) | possible, yes, any, \(\le3\) | PR-155 | |
| double shift ring | yes, yes, \(\mathbb F_p\) | PR-7 | faithful field action |
| \(R_P\) (FA-12) | yes, yes, \(\mathbb F_p\), 3 or 4 (FA-47) | PR-71 | ring-specific |
| \(R'=T[w^{\pm1};\alpha']\) (FA-20) | yes, yes, \(\mathbb F_p\), 3 or 4 (FA-47) | PR-139 | strongly \(\mathbb Z^2\)-graded over \(K[u_1^{\pm1},u_2^{\pm1}]\) |
| DI-86 domain | yes, yes, \(\mathbb F_p\), 2 | PR-139 | strongly \(\mathbb Z^2\)-graded over commutative Noetherian \(C\) |
| FA-40 | yes, yes, \(\mathbb F_q\), 2 | PR-139, PR-68 | |
| \(R^{(2)}\), FA-24, FA-37 | yes, yes, finite | PR-153, own theorems | ring-specific |
| \(R_2\) (FA-43) | yes, yes, \(\mathbb F_p\), \(\ge2\) | PR-156 | ring-specific |
| \(D*\mathbb Z^n\), faithful on \(Z(D)\) | possible, yes, any, \(\le n\) | PR-78, PR-138 | |
| \(D*\mathbb Z^2\), no finite-dimensional coefficient representation | possible, yes, any, \(\le2\) | PR-115 | |
| simple localizations of quantum tori | yes, yes, \(\supseteq k\) | DI-82, G0 | |
| Nagata ring \(T\) (FA-15) | yes, yes, \(\mathbb Q\), \(\ge\omega+1\) | PR-64 | ring-specific |
| \(A_1(S_\lambda)\) (DI-37) | yes, yes, infinite, \(\ge\omega+1\) | PR-6 (sketch) | eligible stages |
| \(M_n(S)\), Goldie rank \(\ge\operatorname{Kdim}\) | yes, yes, any | UM-13 | rank room |
| \(S_H=K_H*H_3(\mathbb Z)\) | yes, yes, \(K_H\), 1 | PR-16, G0 | [RC12-H §5](lane-RC12-H-heisenberg-modules.md#5-dimension-of-the-coefficient-ring-roadmap-a1) |
| Lorenz non-Morita-domain orders (FA-8) | some, yes, ?, ? | G0 or UM-13 when they apply | no explicit uncovered member |
| width-three domain (FA-26), ultraproducts (FA-41) | no simple Noetherian member | -- | not test rings |
| **\(R_H\)** | **yes, yes, \(\mathbb F_p\), 2** | **OPEN** | §3 |
| \(R_3\) (§4) | yes, yes, \(\mathbb F_p\), 1 or 2 | PR-16 if Kdim 1 | Kdim unknown |
| \(T\otimes_{\mathbb Q}A_1(\mathbb Q)\) | yes, yes, \(\mathbb Q\), \(\ge\omega+1\) | UM-9 at \(\dim M<\omega\) | open only at \(\dim M\ge\omega\), PR-6 eligibility unchecked |

## 3. The open ring \(R_H\)

**Presentation.** \(K_H=\mathbb F_p(q_1,q_2)\),
\(S_H=K_H\langle x^{\pm1},y^{\pm1},z^{\pm1}\rangle\) with \(K_H\) central and
\[
 xz=q_1zx,\qquad yz=q_2zy,\qquad xy=zyx, \tag{1}
\]
\(R_H=S_H[w^{\pm1};\tau_H]\), \(ws=\tau_H(s)w\), with
\[
 \tau_H(x)=yx^2,\ \tau_H(y)=yx,\ \tau_H(z)=q_1q_2z,\
 \tau_H(q_1)=q_1^2q_2,\ \tau_H(q_2)=q_1q_2. \tag{2}
\]
So \(R_H=K_H*G\) with \(G=H_3(\mathbb Z)\rtimes_M\mathbb Z\),
\(M=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\), \(h(G)=4\).

**Properties.** Simple Noetherian domain with \(Z=\mathbb F_p\)
([RC7-F Thm 5](lane-RC7-F-obstructions-and-testbeds.md#4-explicit-uncovered-finite-centre-polycyclic-testbeds-hg45)).
\(\operatorname{Kdim}R_H\ge2\) ([RC12-H §2](lane-RC12-H-heisenberg-modules.md#2-the-cyclic-module-xr_hz-1r_h)).
\(\operatorname{Kdim}R_H=2\) (Codex round, outline-checked by the controller; recorded in
[RC14-G](lane-RC14-G-rh-avoidance.md)). Every \(C_z\)-torsion quotient of \(S_H/gS_H\)
has length at most \(\operatorname{length}_C(C/c_dC)\), with \(c_d\) the
lexicographically top coefficient of \(g\). With \(\operatorname{Kdim}E=1\), descending
chains in \(S_H/I\) stop, so \(\operatorname{Kdim}S_H=1\), and [MR] 6.5.4 gives
\(\operatorname{Kdim}R_H\le2\).

**Each producer fails.**

- G0, UM-9: finite centre. UM-13: domain, Goldie rank \(1<2\). PR-16, PR-9: Kdim 2, and \(R_H/(z-1)R_H\) has infinite length.
- PR-7, PR-68, PR-78, PR-81: \(G\) acts on \(K_H\) with infinite non-locally-finite kernel \(H_3(\mathbb Z)\), and no element acts by a Frobenius power (RC7-F Thm 5).
- PR-155: \(h(G)=4\). PR-146: \(G\) is not virtually abelian, and every finite-index subgroup still has \(h=4\).
- PR-83, PR-84, PR-94, PR-118, PR-125, PR-138, PR-139, PR-140: these need an abelian grading. Every homomorphism \(G\to\mathbb Z^r\) factors through \(G^{\mathrm{ab}}\cong\mathbb Z\) (\(\det(M-I)=-1\) kills the coinvariants of \(H_3^{\mathrm{ab}}\)), so the neutral ring of every group-induced abelian grading is \(S_H\). \(S_H\) is simple, non-Artinian, infinite-dimensional over its centre \(K_H\), hence not Morita equivalent to a commutative ring, not module-finite over its centre, and its proper essential right ideals contain no nonzero ideal. The one strong grading over a commutative ring, \(R_H=K_H[z^{\pm1}]*(\mathbb Z^2\rtimes_M\mathbb Z)\), has a non-abelian grading group. Gradings not induced by \(G\) are not excluded.
- PR-115, PR-117, PR-124: \(G\) has no \(\mathbb Z^2\) quotient.
- PR-85, PR-90: their rings are locally PI, while the subring generated by \(x,z,q_1\) is not PI (\(xz=q_1zx\), \(q_1\) transcendental).
- PR-142, PR-145 (characteristic-\(p\) route): a locally ad-nilpotent \(s\) has \(s^{p^e}\) commuting with \(x,y,z,w,q_1,q_2\) for large \(e\), hence \(s^{p^e}\in Z=\mathbb F_p\) and \(s\in\mathbb F_p\) (the argument of CF-57). So there is no noncentral locally ad-nilpotent element.
- PR-26: \(C_z=K_H[z^{\pm1}]\) is a chart (faithful action of \(\mathbb Z^2\rtimes_M\mathbb Z\) on \(K_H(z)\)). No second commutative chart is known: \(K_H[x^{\pm1}]\) and \(K_H[y^{\pm1}]\) are not normalized by the remaining monomials (\(yxy^{-1}=z^{-1}x\)).
- PR-107, PR-108: these need a double derivation with a slice. None is known on \(R_H\). Sketch: \(R_H\) is a crossed product of a field of transcendence degree 2 by a Poincaré duality group of dimension 4, so \(\operatorname{Ext}^1_{R_H^e}(R_H,R_H^e)\) should vanish, every double derivation is then inner, and inner ones have no slice (DI-69). Not checked.
- PR-95: no order in the quotient division ring of \(R_H\) with a recorded producer is known. PR-64, PR-71, PR-153, PR-156 are ring-specific.

**Known in \(R_H\).** The affine identity at the anchor \(z-1\)
(RC12-H §3). The simple module
\(M_H=R_H/((z-1)R_H+(w-y)R_H)\) is finitely generated over \(S_H\) and
blocks the last step of W34-L and PR-156 (DI-103).
Modules generated by \(z\)-torsion vectors are cyclic (UM-29). Every module containing
\(P=R_H/(w-1)R_H\) with cyclic torsion quotient is cyclic
([RC14-P](lane-RC14-P-extensions-by-P.md), UM-30).
\(R_H/(z-1-q_1)R_H\) is simple of infinite length over \(S_H\) (DI-127).
**G2 holds in \(R_H\)** as a whole-proof candidate, audited with one repair that passed an independent check
([RC14-G](lane-RC14-G-rh-avoidance.md), UM-34): every finitely generated Goldie-torsion
\(R_H\)-module is cyclic.

**Test modules.** Put \(L=(z-1)R_H+(w-y)R_H\) and
\(X=R_H/(z-1)R_H\), generated by \(e\).

1. \(X\) is cyclic, 1-critical, Goldie-torsion, of infinite length, and
   semisimple and isotypic over \(S_H\). Its submodule lattice is that of
   right ideals of \(T'=K_H[s^{\pm1};\theta]\) (RC12-H §2). On the
   subcategory of \(R_H\)-modules that are \(N\)-isotypic semisimple
   over \(S_H\) the problem reduces to \(T'\), which has Kdim 1. A
   discriminating test module is therefore not semisimple over \(S_H\).
2. From \(zy=q_2^{-1}yz\) and \(z(w-y)=(w-y)q_2^{-1}z\):
   \[
    (z-1)(w-y)=(w-y)(q_2^{-1}z-1). \tag{3}
   \]
   Every nonzero submodule of \(X\) is isomorphic to \(X\), and a surjection
   \(X\to X\) is injective because \(X\) is 1-critical of infinite length.
   With \(R_H/(q_2^{-1}z-1)R_H\cong X\) (left multiplication by \(y\)) this gives
   \(\{b:(w-y)b\in(z-1)R_H\}=(q_2^{-1}z-1)R_H\). The syzygies of the
   generators of \(L\) are therefore \((w-y,\,1-q_2^{-1}z)R_H\).
3. **Explicit two-generated test module.**
   \[
    M_1=L/(z-1)^2R_H,\qquad 0\to X\to M_1\to e(w-y)R_H\cong X\to0. \tag{4}
   \]
   \(M_1\) is Goldie-torsion of Kdim 1. It is not semisimple over
   \(S_H\): the class \(m\) of \(w-y\) satisfies
   \(m(q_2^{-1}z-1)=\overline{(z-1)(w-y)}\ne0\) and
   \(m(q_2^{-1}z-1)^2=0\) by (3), so \(z\) acts by a Jordan block. G2
   predicts some \(g\in L\) with
   \[
    gR_H+(z-1)^2R_H=L, \tag{5}
   \]
   for instance \(g=(w-y)+(z-1)H\), \(H\in R_H\). No producer gives (5).
4. **Extensions with simple top** (the normal form of PLAN §5 at
   \(\delta=1\)). For \(n_1,n_2\in R_H\) with
   \(n_1(w-y)-n_2(q_2^{-1}z-1)\in(z-1)R_H\), step 2 shows that
   \[
    M_{n_1,n_2}=R_H^2\big/\bigl[(z-1,0)R_H+(-n_1,z-1)R_H+(-n_2,w-y)R_H\bigr] \tag{6}
   \]
   is an extension \(0\to X\to M_{n_1,n_2}\to M_H\to0\). Every extension
   of \(M_H\) by \(X\) has this form. The choice \(n_1=0\), \(n_2=y\) is
   admissible by (3), but it is a quotient of \(X\oplus X\), so it is
   semisimple over \(S_H\) and does not discriminate. Every
   \(M_{n_1,n_2}\) is cyclic by the affine identity at \(z-1\)
   ([RC14-P Cor. 10](lane-RC14-P-extensions-by-P.md)), so none discriminates.

**Hardness for existing mechanisms.** No abelian grading has a commutative,
module-finite or Artinian neutral ring. The coefficient ring \(S_H\) is
simple, so no coefficient element kills a nonzero module, and the
support and annihilator endings of W34-L and PR-156 fail. The kernel
\(H_3(\mathbb Z)\) is non-abelian and acts trivially on \(K_H\), and the
finite centre removes every central pencil (E1).

## 4. Secondary candidates

- \(R_3=S_3[y^{\pm1};\tau]\) with \(S_3=K_{\mathbf q}[u_1^{\pm1},u_2^{\pm1},u_3^{\pm1}]\), \(K=\mathbb F_p(q_1,q_2,q_3)\), relations (9)--(11) of RC7-F without \(v\). It is a simple domain with centre \(\mathbb F_p\) by the RC7-F proof for \(R_2\), \(G=\mathbb Z^3\rtimes_{M_3}\mathbb Z\), \(h=4\), \(G^{\mathrm{ab}}\cong\mathbb Z\), and the same producers fail as for \(R_H\). Its Kdim is 1 or 2. The twisted summands of \(R_3/(u_1-1)R_3\) are expected to be pairwise non-isomorphic, which would make it simple. A 1-critical module of infinite length is needed before \(R_3\) can serve. \(R_2\) adds the central \(v\) to obtain one, and PR-156 then covers it.
- \(T\otimes_{\mathbb Q}A_1(\mathbb Q)\): simple (a simple ring tensored with a central simple algebra), Noetherian domain, centre \(\mathbb Q\), \(\operatorname{Kdim}\ge\omega+1\). UM-9 makes every torsion module of finite dimension cyclic. G2 is open there only for modules of dimension \(\ge\omega\), and PR-6 eligibility has not been checked.
- **Chart-free candidate \(R_\iota\)** (falsifier round, Codex gpt-6.3-astra, low; unchecked).
  - Construction:
    - \(K=\mathbb F_p(q_1,q_2,r_i:i\in\mathbb Z)\), \(p\) odd;
    - \(B=K[z_1^{\pm1},z_2^{\pm1}][y^{\pm1};\sigma]\), \(\sigma(z^a)=q^az^a\);
    - \(\tau\) acts by \(M\) on \(q\) and \(z\), shifts \(r_i\mapsto r_{i+1}\) and sends
      \(y\mapsto r_0y\);
    - the involution \(\iota\) inverts \(z_j\), \(y\) and \(r_i\);
    - \(R_\iota=B^\iota[w^{\pm1};\tau]\).
  - Claims:
    - simple Noetherian domain with centre \(\mathbb F_p\);
    - units \(k^\times\rtimes\langle w\rangle\) only, so no crossed-product
      presentation;
    - \(N=R_\iota/(w-1)R_\iota\) is 1-critical with \(\operatorname{rad}N=0\) and
      \(\operatorname{End}(N)=D_N=\mathbb F_p\), so it is twin-rigid;
    - its places come from torsion-point orbits.
  - Not yet shown: that no chart exists for an arbitrary normalised commutative
    \(\Lambda\), and the producer audit, in particular PR-26, PR-83/84, PR-95 and
    PR-107/108. PR-146 transfers cyclicity upward to finite extensions only,
    so it does not reach this fixed ring.
  - Verdict at \(N\) (FA-44): (G) holds. The \(r_i\) act as fresh coordinates: an
    invariant correction \(h=\sum_t(r_Ly^{n_t}+r_L^{-1}y^{-n_t})\) and Vandermonde
    inversion force the generated coefficient ideal to be \(C\). Rigidity bought
    with transcendentals supplies genericity. The affine identity at other
    anchors of \(R_\iota\) is open.
- Families without an explicit uncovered member: \(K*G\) with \(h(G)\ge4\), \(G\) not virtually abelian, infinite kernel and no Frobenius element (\(R_H\) is the smallest known member), and \(D*\mathbb Z^n\) with \(D\) infinite-dimensional over \(Z(D)\) and a non-faithful action on \(Z(D)\) (FA-40).

## 5. Open

- An audit of \(\operatorname{Kdim}R_H=2\) and of the exclusions in §3, in particular gradings not induced by \(G\) and the double-derivation sketch.
- A discriminating test module of \(R_H\) beyond §3. Equation (5) holds (DI-126), and every
  \(M_{n_1,n_2}\) in (6) is cyclic ([RC14-P Cor. 10](lane-RC14-P-extensions-by-P.md)).
