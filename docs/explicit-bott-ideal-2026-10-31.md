# An explicit rank-one operator ideal carrying the Bott class

Research derivation, 31 October 2026. This note gives a finite algebraic certificate independent of the universal Stafford, finite-coefficient, and torsion-absorption proof candidates. Its only external input for the K-theoretic nontriviality statement is the classical filtered K0 comparison. The starting Bott projector and its Chern class are classical. No historical novelty, new instanton solution, Lean verification, or independent human review is asserted.

An exact checker is [research/verify_bott_stabilization.py](../research/verify_bott_stabilization.py). It verifies the universal scalar identity, the polynomial matrix identities used in the splitting, and every coefficient of the Chern four-form. The proof below derives the final idempotent and ideal identities from those primitives; the checker does not expand the final order-six idempotent square.

## 1. A universal quadratic same-divisor certificate

Let b,c be central indeterminates and work in A_1(Z[1/6,b,c]), with auxiliary coordinate t and derivative partial satisfying partial*t-t*partial=1. Set

    d = 1-b+c*t+b*t^2,    w=1+t^2,    d'=c+2*b*t.

Coefficients in the following normal forms are on the LEFT:

    U = sum_(j=0)^4 u_j partial^j,
    V = sum_(j=0)^2 v_j partial^j,

where

    u_0 = -6*(d+4*t*d'+b*t^2),
    u_1 = -2*(12*t*d+(13*t^2+4)*d'+2*b*t*w),
    u_2 = -((31*t^2+10)*d+14*t*w*d'+b*w^2)/2,
    u_3 = -w*(6*t*d+w*d')/2,
    u_4 = -w^2*d/6,

    v_0 = ((7*t^2+2)*d-2*t*w*d'+b*w^2)/2,
    v_1 = w*(10*t*d-w*d')/6,
    v_2 = w^2*d/6.

**Proposition 1.** These operators satisfy the ordered identity

    1 = d*U + partial^2*d*V.                                  (1)

It remains valid under every specialization of b,c to a commutative Z[1/6]-algebra. Thus it is uniform across this primitive quadratic family, including specializations of smaller polynomial degree.

**Proof.** Put a_j=d*v_j. The five coefficients of partial^k in partial^2*d*V, from k=0 to 4, are respectively

    a_0'',
    2*a_0'+a_1'',
    a_0+2*a_1'+a_2'',
    a_1+2*a_2',
    a_2.

Substitution of the displayed polynomials gives their sum with d*u_k equal to (1,0,0,0,0). This is a polynomial calculation using d'=c+2bt and d''=2b. It is independently replayed by normal-ordering in the checker. Multiplying by 6 makes all coefficient identities integral, so no division beyond 2 and 3 is used. QED.

The coefficients of d generate the unit ideal since (1-b)+b=1. The source here is exactly partial^2, not an arbitrary prescribed linear coordinate. This proposition is not an arbitrary-anchor theorem, nor a positive-characteristic assertion at p=2 or 3.

## 2. The classical Bott projector and a quadratic frame

Let

    C = C[x_0,x_1,x_2,x_3,z]/(x_0^2+x_1^2+x_2^2+x_3^2+z^2-1)

where the C on the right denotes the complex field. The affine quadric is smooth and integral of complex dimension four. Put R=A_1(C), with t,partial commuting with the coefficient algebra C.

Let sigma_1,sigma_2,sigma_3 be the usual two-by-two Pauli matrices and put

    q   = x_0 I_2 + i*(x_1 sigma_1+x_2 sigma_2+x_3 sigma_3),
    q^* = x_0 I_2 - i*(x_1 sigma_1+x_2 sigma_2+x_3 sigma_3),

    e = (1/2) [[(1+z)I_2, q], [q^*, (1-z)I_2]].

The star is defined by this polynomial formula; it is not a conjugation of formal variables. On the real sphere it becomes the usual Hermitian adjoint. The Clifford identities imply

    q q^*=q^* q=(1-z^2)I_2,    e^2=e,    trace(e)=2.

This is the classical Bott/charge-one projector, with the orientation convention fixed in Section 5.

Define the four-by-two and two-by-four matrices

    L = [[I_2], [t I_2]],       W=[I_2, t I_2].

Specialize the scalar certificate by

    b=(1-z)/2,    c=x_0,
    d=(1+z)/2+x_0*t+(1-z)*t^2/2.

Direct polynomial multiplication, using the sphere relation, gives

    W e L=d I_2,            e L W e=d e.                    (2)

Let p_1,p_2 be the columns of eL, and phi_1,phi_2 the rows of We. Thus

    phi_i p_j = delta_ij d,
    p_1 phi_1+p_2 phi_2=d e.                                (3)

All entries in (2)-(3) lie in the commutative subring C[t]. The ring R is a domain, by its polynomial associated graded ring. The element d is nonzero and hence regular.

## 3. Exact splitting by finite-order differential operators

Use U,V from Proposition 1 after the indicated specialization and set

    s=p_1 U+p_2 V,       psi=phi_1+partial^2 phi_2,
    f=e-s psi.                                               (4)

These are a column, a row, and a four-by-four matrix over R. Their products mean differential-operator composition in the written order. From (1) and (3),

    psi s=dU+partial^2 dV=1,
    es=s,    psi e=psi.

Consequently

    f^2=f,    ef=fe=f,    psi f=0,    fs=0.                  (5)

The mutually inverse maps

    eR^4 -> R direct_sum fR^4,     y -> (psi y, f y),
    R direct_sum fR^4 -> eR^4,     (a,z) -> s a+z

give the exact splitting

    eR^4 is isomorphic to R direct_sum fR^4.                  (6)

The differential orders satisfy ord(s)<=4, ord(psi)<=2 and ord(f)<=6. Thus (6) is completely explicit and involves only finite-order operators in ONE auxiliary variable. There are no inverse differential operators in (4)-(6).

## 4. An actual rank-one projective right ideal

The row phi_2 restricts to an injective R-linear map on fR^4. Indeed, for y in fR^4, psi y=0. If phi_2 y=0, then also phi_1 y=0. Equation (3) then gives

    d y=(p_1 phi_1+p_2 phi_2)y=0.

Regularity of d forces y=0. Therefore

    I = image(phi_2 f:R^4 -> R)
      = sum_(j=1)^4 (phi_2 f)_j R                            (7)

is isomorphic to fR^4. It is a finitely generated projective right ideal of Ore rank one. Four explicit generators, each of differential order at most six, are given by the factorized formula (7).

The rank assertion follows from rank(e)=2 over the coefficient fraction field and the split free summand in (6). In K0(R),

    [I]=[eR^4]-[R].                                         (8)

We have NOT supplied two explicit ideal generators. The programme's separate finite-coefficient generator bound would imply existence of two; it is not needed for (1)-(8). Nor is f self-adjoint in the operator involution or a rank-one projector in ordinary pointwise geometry.

## 5. The surviving topological charge

Let E denote the rank-two algebraic bundle defined by e on the complex affine quadric, and restrict it to the real unit sphere S^4. Write x=(x_0,x_1,x_2,x_3,z) and

    e=(I_4+sum_(a=0)^4 x_a Gamma_a)/2.

The constant matrices Gamma_a satisfy

    Gamma_a Gamma_b+Gamma_b Gamma_a=2 delta_ab I_4,
    Gamma_0 Gamma_1 Gamma_2 Gamma_3 Gamma_4=I_4.

With outward orientation

    omega = sum_a (-1)^a x_a dx_0 ... omit(dx_a) ... dx_4,

the Clifford trace calculation gives

    tr(e(de)^2)=0,       tr(e(de)^4)=3 omega.

The checker verifies every coefficient of these forms symbolically, rather than sampling points. Since vol(S^4)=8*pi^2/3,

    integral_(S^4) ch_2(E)
      = -1/(8*pi^2) integral tr(e(de)^4) = -1,
    integral_(S^4) c_2(E)=1.                                 (9)

The sign follows our explicit coordinate and orientation convention. Thus E is not stably trivial.

The classical filtered K-theory theorem gives an isomorphism

    K0(C) -> K0(A_1(C)).                                    (10)

Here C is regular Noetherian and the Bernstein associated graded ring is C[t,xi], with the required finite-Tor conditions supplied by freeness over C and a Koszul resolution in t,xi. Under the INVERSE of (10), (8) is the virtual rank-one class [E]-[1]. Its second Chern number on the real sphere is still one.

This cannot be the class of an ordinary line bundle: on S^4 every complex line bundle is topologically trivial because H^2(S^4,Z)=0, and a line bundle has no nonzero second Chern class. Nor can I be principal. A nonzero principal right ideal of the domain R is free of rank one; that would give [I]=[R], contradicting (8)-(10) and (9).

Therefore (7) is an explicit NONPRINCIPAL rank-one projective operator ideal whose transported K0 class carries the Bott second Chern number.

There is no ring map setting t and partial simultaneously to zero: their commutator is one. Accordingly the Chern statement is made through the inverse K0 isomorphism and then restriction to S^4, NOT by directly restricting I as an ordinary line bundle.

## 6. Significance and limitations

The example is a concrete bridge between operator compression, algebraic K-theory, and topology: a rank-two bundle with a nonzero second Chern class becomes one free operator summand plus a rank-one operator ideal, while its stable topological information remains nonzero. The construction is a finite polynomial/differential certificate, independent of any unproved universal Stafford producer.

It does not trivialize the Bott bundle, construct an ordinary rank-one bundle with c2 nonzero, or produce a new self-dual Yang-Mills connection. A Grassmann connection can be attached to a projective module, but positivity, Hermitian structure, self-duality, finite action, and an appropriate analytic completion are separate questions. The splitting may increase differential order and is not asserted unitary or equivariant.

Projective-module descriptions of monopoles and instantons are classical, as are noncommutative U(1) instantons. The candidate contribution to compare against that literature is the PARTICULAR finite-order splitting into an operator ideal over a CENTRAL classical quadric with one ADDED Weyl pair. It should not be conflated with deformation of all four coordinates of the base sphere or with the Moyal R^4 construction.

The higher-impact questions now have a concrete test object: can one classify the surviving rank-one ideal obstruction, compute useful differential connections compatible with this splitting, or obtain uniform low-order constructions for arbitrary K0 classes? No answer to those broader questions is asserted here.

## 7. Verification and provenance

Run from the repository root:

    python3 research/verify_bott_stabilization.py

Python 3.10+ and SymPy are required. The certificate was first found by an exact rational PBW ideal calculation, then verified using a separate normal-order coefficient implementation. Scratch search files are deliberately not part of the proof interface. All displayed identities are finite and have the direct derivations above. The exact checker is not a proof of a universal theorem outside these identities.

The existing order-three tangent-S^2 verifier was also rerun during this session and passed; it is a different example and is not used in this construction.

## Primary references and priority boundary

- G. Landi, *Deconstructing Monopoles and Instantons*, math-ph/9812004, https://arxiv.org/abs/math-ph/9812004. The global BPST/Bott projector, its charge, and the projective-module language are classical. Landi explicitly attributes the underlying projector construction to earlier ADHM/Bott work.
- D. Quillen, *Higher algebraic K-theory I* (1973), filtered-ring theorem; precise recalled form in D. Patel, *K-theory of algebraic microdifferential operators and epsilon factors*, Theorem 3.2.4, https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf.
- N. Nekrasov and A. Schwarz, *Instantons on noncommutative R^4, and (2,0) superconformal six dimensional theory*, https://arxiv.org/abs/hep-th/9802068; N. Nekrasov, *Noncommutative instantons revisited*, https://arxiv.org/abs/hep-th/0010017. These are precedents for noncommutative gauge constructions, not claims that the present ideal is already an instanton.

The exact formula and its abstract interpretation were derived in this session. Literature searching did not establish historical novelty, and no claim of first discovery or landmark-level impact is made.
