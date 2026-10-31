# Two explicit generators for the Bott operator ideal

31 October 2026. This closes the four-displayed-generators limitation in [the Bott construction](explicit-bott-ideal-2026-10-31.md). The argument uses the standalone [primitive polynomial cyclic-column theorem](primitive-polynomial-compression-2026-10-31.md), NOT a universal Stafford theorem or the arbitrary-coefficient generator theorem. Both generators are explicit; large reconstruction cofactors are not printed or claimed to have a small order bound.

## 1. Retained notation and the ideal row

Let C be the complex affine quadric coordinate ring

    C = complex[x0,x1,x2,x3,z]/(x0^2+x1^2+x2^2+x3^2+z^2-1),
    R=A_1(C),        pt-tp=1.

Use the Bott projector e, the columns p_1,p_2, and rows phi_1,phi_2 in the original note. These p_i are columns, while p alone denotes the auxiliary derivative. Put

    d=(1+z)/2+x0*t+(1-z)*t^2/2,
    b=(1-z)/2,       d'=x0+2bt,       d''=2b,
    w=1+t^2.

The exact frame identities are

    phi_i p_j=delta_ij d,       p_1 phi_1+p_2 phi_2=d e.       (1)

The original scalar certificate is 1=dU+p^2 dV. We only need its displayed V:

    V=v_0+v_1 p+v_2 p^2,
    v_0=((7t^2+2)d-2tw d'+b w^2)/2,
    v_1=w(10td-wd')/6,
    v_2=w^2 d/6.

As before set

    s=p_1U+p_2V,        psi=phi_1+p^2 phi_2,
    f=e-s psi.

The ideal I=image(phi_2 f) is isomorphic to fR^4 and carries the transported Bott class. Define its four-entry generating row

    (w_1,w_2,w_3,w_4)=phi_2 f=phi_2-dV psi.                 (2)

Every entry has differential order at most FOUR, sharper than the original note's uniform order-six bound on the full projector. All expressions retain the noncommutative product order. In particular dV psi does not mean Vd psi.

## 2. A polynomial lying in the ideal, with its explicit cofactor

Define

    B_0=-(d^2 p^2+6dd' p+6(d')^2+3dd''),
    Y=p_1 B_0+p_2 d^2.                                     (3)

The product rule and d'''=0 give

    p^2 d^3=d^3p^2+6d^2d'p+6d(d')^2+3d^2d'',
    dB_0+p^2d^3=0.

Consequently, by (1),

    psi Y=0,       eY=Y,       fY=Y,
    (w_1,w_2,w_3,w_4)Y=phi_2Y=d^3.                         (4)

Thus q=d^3 is an explicit order-zero member of I. The column Y is an explicit four-entry cofactor, so membership in I is not merely inferred from localization.

## 3. A common polynomial annihilator

Since ord(w_j)<=4, the product rule shows

    w_j d^7 in d^3 R             (1<=j<=4).                  (5)

For complete finite verification, the five quotients of the kth derivative of d^7 by d^3, 0<=k<=4, are

    d^4,
    7d^3d',
    42d^2(d')^2+7d^3d'',
    210d(d')^3+126d^2d'd'',
    840(d')^4+1260d(d')^2d''+126d^2(d'')^2.

The coefficients of d generate C because (1+z)/2+(1-z)/2=1. Hence d^7 is primitive and has degree at most 14. The images of w_j in I/d^3R have common right annihilator d^7.

## 4. The two generators

Set

    q=d^3,
    g=w_1+w_2 p^14+w_3 p^28+w_4 p^42.                      (6)

The primitive-polynomial cyclic-column theorem says that

    (1,p^14,p^28,p^42)^T

generates (R/d^7R)^4. Mapping its four coordinate generators to the classes of w_1,...,w_4 and using (5) therefore proves

    I=qR+gR.                                               (7)

This is the missing two-EXPLICIT-generator result. Both q and g have been specified by finite polynomial and differential formulas. The verified differential orders are

    ord(q)=0,       ord(g)=46.

The order 46 is a transparent bound from coefficient packing, not an optimality claim. The characteristic-zero hypothesis is used in the cyclic-column theorem. The coefficients in (2)-(6) require only the existing rational constants.

Equation (7) does not display the potentially large cofactors expressing all four w_j in qR+gR. Existence follows from the proved cyclic-column theorem. It is therefore an explicit generator formula with a mathematical spanning proof, not a claim that an entire noncommutative Groebner certificate of minimal degree has been computed.

## 5. Topological meaning, unchanged by the new generators

The ideal is the SAME I as in the original construction. Thus

    E_R ~= R direct_sum I,
    iota^(-1)[I]=[E]-[1] in K0(C),

where iota is the classical filtered K0 comparison. Its transported second Chern number on the real S^4 is one. It is nonprincipal and is not the class of an ordinary line bundle. Those statements use the original Chern computation and the classical K-theory comparison, not a nonexistent evaluation map t=p=0.

The construction does not produce a new instanton or self-dual connection. It supplies two finite differential generators of a rank-one noncommutative projective ideal carrying a higher topological class.

## 6. Exact tests and evidence boundary

Run:

    python3 research/verify_bott_two_generators.py

The checker uses exact Gaussian rational polynomials modulo the quadric relation. It verifies (1), the order-four bound for (2), the kernel and membership identities (3)-(4), every derivative quotient in Section 3, and the packed generator's order 46. A deliberately corrupted cofactor is rejected. It also checks the exponent separation underlying the degree-14 cyclic column and rejects stride 13 in the worst repeated-root case.

The finite checker verifies inputs to the general cyclic-column theorem. It does NOT prove that theorem by sampling and does not claim that exponent separation alone certifies arbitrary-ring ideal membership. The theorem has its separate complete written proof.

The existing full order-six projector checker remains an independent certificate for f^2=f. No new Lean build, independent human review or historical priority is asserted. The classical Bott projector and charge retain their attribution to Bott/ADHM and the projective-module literature cited in the original note.