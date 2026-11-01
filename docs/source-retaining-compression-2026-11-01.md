# Actual source recovery, asymptotic rank, and factor-preserving descent

1 November 2026. One reviewed execution wave for the unrestricted plan.
Coordination: [issue #3](https://github.com/itpplasma/generalized-stafford/issues/3).
Read baseline: `be5adc93f2f8b7c2509b06608d9cc2ff882840f9`; concurrent work through
`ab203e5b4a2d0596008f835a85dd01064001d455` was inspected and preserved.
`PLAN.md` remains the sole live frontier authority. This note adds mathematical
evidence and does not change the unrestricted verdict.

**The unrestricted prescribed-affine Stafford statement remains OPEN.**
The results here are complete written arguments at the scopes in this table,
with separate independent model audits. They are not a Lean or human review,
and historical novelty is not claimed.

| Result | Exact scope | What it establishes |
| --- | --- | --- |
| Actual tensor-source reconstruction | B simple non-Artinian with centre k, S simple right B; A any k-algebra, U finite right A | UI(t)=U iff every affine set c+(U tensor S)t contains an actual cyclic generator; no field-size, characteristic or dimension bound |
| Asymptotic generator rank | Every simple unital right Noetherian R and every finite right module M | lim mu(M^n)/n equals normalized Goldie rank; no centre or ordinal restriction |
| Numerical-state obstruction | Same R; all finite matrices | Every normalized monotone additive real-valued state on integral W(R) is Goldie rank; the exact order contains strictly more information |
| One-factor descent | Any scalar extension of any unital k-algebra | A certificate whose right cofactor has tensor rank at most one descends with the affine mark |
| Norm-fold obstruction | An explicit simple Noetherian ring with centre F_2 | A good source can have a bad conjugate-product norm even with commuting conjugates and unchanged tail shape |

All modules are right modules; 'finite' means finitely generated. All ring
products retain their displayed order. In different sections A and B have
explicitly reintroduced local meanings.

The positive mechanism in Section 1 addresses the plan's finite-fullness
experiment: it constructs the source and its recovery operators together.
Sections 3--5 show why numerical equality cannot replace this integral step.
Section 6 gives an exact discriminating control for one proposed descent.

## 1. Actual source reconstruction over an arbitrary centre

The density input is the right-module form of Jacobson's density theorem;
apply [Putman's direct proof, Theorem A](https://academicweb.nd.edu/~andyp/notes/JacobsonDensity.pdf)
to the opposite ring. Its hypotheses are a simple module and the full
endomorphism division ring, not finite dimension over the centre.

### Theorem T: exact source-content criterion

Let B be a non-Artinian simple unital ring with centre k. Let S be any simple right B-module, and let E=End_B(S), acting on S from the left. Let A be any unital k-algebra, U a finitely generated right A-module, and put

    R=A tensor_k B,     M=U tensor_k S.

Write t in R as t=sum_{i=1}^m a_i tensor b_i, choosing b_1,...,b_m linearly independent over k, and define

    I(t)=sum_i A a_i A.

For t=0 take I(t)=0. This is the coefficient ideal and is independent of the chosen independent expansion. The following are equivalent:

1. U I(t)=U.
2. For every c in M, there is h in M with M=(c+h t)R.
3. There is h in M with M=(h t)R.

The proof produces actual elements in R recovering a finite generating list from c+ht. In particular, if A is simple, every nonzero t and every offset c admit such a generator. Neither Noetherianity, Ore, finite Krull dimension, characteristic, cardinality of k, nor End_B(S)=k is assumed.

#### T1. Tensor simplicity and the absence of finite-rank operators

The natural k-embedding of k into E is central, since B-linearity commutes with multiplication by central elements of B. The ring E tensor_k B^op is simple. Here is a short proof that does not impose finite dimensionality on either factor.

In a nonzero two-sided ideal choose a nonzero tensor of minimal tensor length n, written sum_i e_i tensor b_i with the e_i independent over k. Fullness of b_1 permits a finite sum of left/right multiplications in the B^op factor replacing b_1 by 1. The resulting tensor is nonzero (its e_1 coefficient is 1) and still has minimal length n. Its commutator with 1 tensor b has tensor length at most n-1, so is zero. Independence of the e_i forces every remaining B^op coefficient to lie in its centre k. The tensor is therefore e tensor 1 with e!=0 in E. Multiplying by e^(-1) tensor 1 gives the unit. This proves simplicity.

The action

    (e tensor b^op)(s)=e(s b)

is a unital ring homomorphism into End_k(S), hence is injective. The elements of this acting ring whose image has finite-dimensional LEFT E-span form a two-sided ideal. Indeed right B-actions are E-linear; if W=sum_j E w_j and T=sum_r e_r tensor b_r^op, then T(W) is contained in sum_(j,r) E(w_j b_r), which is finite-dimensional. Thus sums and compositions preserve finite-dimensional output span; no E-linearity of left E-multiplication is being assumed. If a nonzero such operator existed, simplicity would make the identity have finite-dimensional E-span, so S would be finite-dimensional over E. Jacobson density would then identify B^op with End_E(S), since an arbitrary E-linear map is prescribed on a finite E-basis. That would make B Artinian, contrary to hypothesis.

Consequently, for every nonzero tuple (e_1,...,e_m) in E^m,

    span_E {sum_i e_i(s b_i):s in S}

is infinite-dimensional: the corresponding tensor sum_i e_i tensor b_i^op is nonzero by k-independence of the b_i, and injectivity plus the preceding ideal argument applies. This is the required independence mechanism even when E is larger than k.

#### T2. Simultaneous independent output blocks

We use the additive-rank lemma already proved in [additive-rank source selection](additive-rank-source-selection-2026-10-31.md), Section 1. For completeness its exact argument is repeated here.

Let V be finite-dimensional over a division ring E, W any left E-space, and L an additive subgroup of Hom_E(V,W), such that span_E{T(v):T in L} is infinite-dimensional for every nonzero v. Given a finite-dimensional protected subspace W_0, choose a FINITE-DIMENSIONAL W' containing W_0 minimizing the maximum rank r of a member of L modulo W'. Choose A_0 attaining r. For any C in L choose B_0 attaining r modulo W'+im(A_0)+im(C); the minimality of r guarantees this is possible. Modulo W', im(B_0) is disjoint from im(A_0)+im(C), and still has dimension r. The bounds rank(A_0+B_0)<=r and rank(B_0+C)<=r force

    ker(A_0 mod W')=ker(B_0 mod W') subset ker(C mod W').

If r<dim_E V, a nonzero vector in this common kernel has every L-image in W', contrary to hypothesis. Hence r=dim_E V. In particular some T in L is injective modulo W_0. No scalar-pencil or field-size argument is involved.

Apply this with V=E^m and

    T_s(e_1,...,e_m)=sum_i e_i(s b_i),     s in S.

The family is additive in s, each T_s is LEFT E-linear in its displayed argument, and T1 verifies its infinite-span hypothesis. Hence, for every finite-dimensional E-subspace W_0 of S, some s makes s b_1,...,s b_m independent modulo W_0.

Repeatedly enlarging W_0 by earlier outputs gives any finite number of mutually independent output blocks, all disjoint from the prescribed initial W_0.

#### T3. Recovering one source from finite fullness

Assume U I(t)=U, with U nonzero. There are finitely many u_1,...,u_l in U such that the vectors u_l a_i generate U as a right A-module. This follows by expanding a finite generating list of U through U I(t), absorbing left multipliers into u_l.

Write the offset c as a finite tensor sum and let W_0 be the E-span of its S-components. By T2 choose s_1,...,s_l so that all s_l b_i, together with an E-basis of W_0, are E-linearly independent. Set

    h=sum_l u_l tensor s_l,
    y=c+h t=c+sum_{l,i}u_l a_i tensor (s_l b_i).

Fix a nonzero s_* in S. Jacobson density gives, for each pair (l,i), an actual r_{li} in B sending its output vector s_l b_i to s_* and sending every other selected output vector and W_0 to zero. Therefore the exact ordered recovery identity is

    y(1 tensor r_{li})=u_l a_i tensor s_*.

The u_l a_i generate U, and s_*B=S because S is simple. These identities show yR=M. No quotient, limit, endomorphism lift, or change of the prescribed tail occurs.

Conversely every coefficient of h t belongs to U I(t), so (h t)R is contained in (U I(t)) tensor S. If this equals M, tensor-faithfulness over the field k gives U I(t)=U. Taking c=0 proves the remaining implication. The case U=0 is immediate. This proves Theorem T.

#### T4. Recovery coefficients when U=A

If a finite coefficient-fullness relation is displayed as

    1=sum_{l,i}u_l a_i v_{li},

the preceding proof gives an actual right recovery coefficient

    V=sum_{l,i}v_{li} tensor r_{li}

with yV=1 tensor s_*. All factor orders are retained: the coefficient in each surviving tensor is u_l a_i v_{li}. Thus the theorem gives the recovery coefficient as well as the source, although computing the density witnesses r_{li} may require additional effective information about B and S.

### Corollary: simple principal factors with arbitrary simple coefficient rings

Assume additionally that A is nonzero simple, and that delta is a two-sided regular element of B for which S=B/delta B is simple. Put d=1 tensor delta in R=A tensor B. Tensoring the two injective multiplication maps over the field shows d is regular in R.

For every a!=0 in R and every B_0 in R, apply Theorem T with U=A, tail t=a d, offset c=(1 tensor q)B_0d, and s_*=q=1+delta B. Since t!=0 and A is simple, I(t)=A. Lift the resulting h in M=R/dR to H in R and use T4. It gives

    1 tensor q=(1 tensor q)(B_0+Ha)dV,

so for an actual U_0 in R,

    1=dU_0+(B_0+Ha)dV.

The ring R is simple: the minimal tensor-length argument in T1, with simple A in place of E, reduces a nonzero ideal to a nonzero a tensor 1, and fullness in A then gives 1. There is no assumption on End_B(S), and the field k can be finite. If R is right Noetherian, this is a genuine family of the terminal problem's anchors; the proof itself needs no Noetherianity. It does not establish the identity for arbitrary regular anchors of A tensor B.

For B=A_1(Q), delta=x and S=Q[p], this recovers the polynomial-coordinate theorem. Section 2 below supplies explicit computable density/recovery operators in that case. The abstract theorem gives a mechanism beyond Weyl or crossed-product presentations of A.

### New prerequisite needed for unrestricted use

The actual tensor decomposition M=U tensor_k S is the structural input allowing finite fullness to be separated and recovered. Its existence for arbitrary cyclic critical Goldie-torsion modules is NOT asserted. A module in an abstract Gabriel quotient, an unmarked Morita equivalent object, or a scalar-extension module does not supply this decomposition with an integral bridge. The remaining unrestricted first gap is therefore unchanged.

This theorem is an actual finite-fullness/source-recovery construction at its exact scope. Jacobson density, tensor simplicity and the additive-rank lemma are classical ingredients. Historical priority of the assembled content criterion is not claimed. The independent model audit of this argument passed; no Lean or human verification is claimed.

## 2. Explicit polynomial coefficient construction

### Exact coefficient-content theorem

Let A be a unital Q-algebra, U a finitely generated right A-module, and R=A_1(A)=A tensor_Q A_1(Q), with p x-x p=1 and p,x commuting with A. Let M=U[p], finite polynomials with coefficients in U, acted on from the right by A, by multiplication by p, and by differentiation under x. Write

    t=sum_{i,j} p^j x^i a_{ji} in R,
    I(t)=sum_{i,j} A a_{ji} A.

Then the following are equivalent:

1. U I(t)=U.
2. For every c in M there exists h in M such that M=(c+h t)R.
3. There exists h in M such that M=(h t)R.

The zero module is allowed. No simplicity, Noetherianity, dimension, domain, or left/right Ore hypothesis is used. Characteristic zero is used through the central Q-action.

#### Coefficient extraction

For v=sum_{n=0}^D p^n u_n, its cyclic R-submodule is exactly

    vR=(sum_n u_n A)[p].                                  (P1)

Every operation preserves the coefficient A-submodule, giving one inclusion. For the other, v x^D=D! u_D, and hence u_D lies in vR. Subtract p^D u_D and continue downward. Equivalently, the finite operator

    E_{n,D}=(1/n!) sum_{r=0}^{D-n} (-1)^r/r! x^{n+r}p^r   (P2)

extracts the nth coefficient: v E_{n,D}=u_n. To verify this on p^s u, the coefficient is binom(s,n) sum_r (-1)^r binom(s-n,r), which is delta_{s,n}. All displayed products are in the stated right-action order.

#### Necessity

Every coefficient of h t lies in U I(t), and this coefficient submodule is preserved by the R-action. If (h t)R=M, equation (P1) forces U I(t)=U. Assertion 2 implies assertion 3 by setting c=0.

#### Construction proving sufficiency

If U=0, take h=0. Otherwise UI(t)=U forces t!=0, so the maxima and
shift bounds below exist. Use deg(0)=-1 for a zero affine offset.

Assume U I(t)=U. Since U is finitely generated, there is a finite list v_1,...,v_l in U such that the finite family

    {v_l a_{ji}: all listed l,i,j}

generates U as a right A-module. Indeed expand a finite A-generating list of U through U I(t), and absorb all left coefficient multipliers into the v_l.

Let m=max i among the nonzero coefficients of t; let s_min and s_max be the minimum and maximum of j-i. For each shift s put

    c_s(Z)=sum_{j-i=s}(Z+j)_i a_{ji},

where (Z+j)_i=(Z+j)(Z+j-1)...(Z+j-i+1). Each c_s is a polynomial of degree at most m with coefficients in A. For a nonnegative integer N>=m,

    (p^N v_l)t=sum_s p^{N+s} v_l c_s(N).                  (P3)

Choose, for each l, m+1 distinct nonnegative integers N_{l,0},...,N_{l,m}, so large and so widely separated across all pairs (l,r) that every interval

    [N_{l,r}+s_min, N_{l,r}+s_max]

lies above deg(c), and these intervals are pairwise disjoint. For example an initial integer greater than deg(c)+m followed by steps greater than s_max-s_min suffices. Set

    h=sum_{l,r} p^{N_{l,r}} v_l,
    y=c+h t.

By (P3), the coefficient of y at degree N_{l,r}+s is exactly v_l c_s(N_{l,r}); neither the offset nor another block contributes.

For each fixed l,s, interpolation at the m+1 distinct rational integers recovers every polynomial coefficient of v_l c_s(Z) as a Q-linear combination of these coefficients of y. For fixed s, the occurring polynomials (Z+i+s)_i have distinct degrees i and leading coefficient 1. Their triangular change of basis is invertible over Q. Consequently every v_l a_{ji} is a Q-linear combination of coefficients of y. These vectors generate U, so (P1) gives yR=M. This proves assertion 2 and hence the equivalence.

The construction contains only finite sums. No limiting operation, generic scalar outside an unspecified exceptional set, or quotient-section lift is used.

### Explicit recovery and the original scalar certificate

The proof reconstructs generators, including recovery coefficients. Suppose U=A and a displayed coefficient-fullness relation expresses 1 as a right A-linear combination of the vectors v_l a_{ji}. The interpolation matrices express each such vector as a rational linear combination of coefficients of y. Replacing each coefficient by y E_{n,D} from (P2), where D bounds deg(y), gives a specific V in R with

    1=y V in the polynomial module A[p].                  (P4)

Now suppose A is nonzero and simple, d=x, a!=0 and B arbitrary in R. Every nonzero coefficient of t=a x generates a full two-sided ideal of A, so I(t)=A. The normal PBW form shows x is two-sided regular in R, hence t!=0. Identify R/xR with A[p]. Apply the theorem with offset c=q Bx and tail t=ax; it produces h=qH and the recovery V in (P4). Thus

    q=q(B+Ha)x V,

so the actual ring element 1-(B+Ha)xV belongs to xR. Normal ordering with x first gives its explicit left quotient U_0, and

    1=x U_0+(B+Ha)x V.                                   (P5)

This proves the full prescribed-affine scalar identity at the coordinate anchor x for A_1(A), for EVERY simple Q-algebra A. No Noetherianity or finite dimension of A or of R/xR is required. It does not prove the assertion at arbitrary regular d in A_1(A).

### Locally nilpotent coordinate modules

The same mechanism is intrinsic to every finitely generated R-module M on which x acts locally nilpotently. Put U=ker(x:M->M). The finite Taylor operator

    pi(m)=sum_{r>=0} (-1)^r/r! (m x^r)p^r

is well-defined for each m and has image in U. Telescoping, using p^r x=x p^r+r p^{r-1}, proves pi(m)x=0. One has the finite identity

    m=sum_{n>=0}(1/n!) pi(m x^n)p^n.

Indeed, after expanding pi and putting k=n+r, the coefficient of m x^k p^k is sum_{n=0}^k (-1)^{k-n}/(n!(k-n)!), which is 1 for k=0 and zero otherwise. Uniqueness of this polynomial expansion follows by applying the largest necessary power of x. Hence M=U[p] as a right R-module. Finite R-generation of M implies finite A-generation of U: take all coefficients of a finite R-generating list, and use their polynomial R-submodule.

This is the familiar elementary Weyl/Kashiwara decomposition mechanism; the complete right-handed proof is supplied here to avoid importing conventions or extra geometric hypotheses. The content criterion above then applies. In particular, for simple A every nonzero tail and every affine offset admits an actual generator of M.

## 3. Asymptotic rank and all numerical states

### Setting and imported input

Let R be a nonzero simple unital right Noetherian ring. Let Q be its classical
right Goldie quotient ring. Write

    Q=M_s(D),           s>=1,

for a division ring D, and let L be a simple right Q-module. Then Q_Q is a
direct sum of s copies of L. For a finitely generated right R-module M write

    M_Q=M tensor_R Q ~= L^k,
    rank_Q(M)=k/s.

This is normalized so rank_Q(R)=1. The integer k is not assumed divisible by
s, and M_Q is not assumed free. All module maps act on columns from the left.

The external input is Stafford's cyclic dimension-drop lemma in its ordinal
form, stated and proved as Lemma 4.1 of Jaikin-Zapirain--Lopez-Alvarez,
*On the space of Sylvester matrix rank functions*, arXiv:2012.15844v1,
printed p.17, https://arxiv.org/pdf/2012.15844 . Applying it to R^op gives:
every nonzero finitely generated Goldie-torsion right module N has a cyclic
submodule P with Kdim(N/P)<Kdim(N). Simplicity supplies complete faithfulness;
a finite generating list has a common regular right annihilator c, so N is a quotient of a finite direct sum of R/cR. The regular self-embedding R -> R with image cR gives Kdim(R/cR)<r.Kdim(R), hence Kdim(N)<r.Kdim(R). This uses module dimension, not vector-space dimension. No finite ordinal
dimension or centre assumption is imposed.

Proposition 4.2 of that source proves uniqueness for Sylvester rank functions.
The argument below additionally treats positive additive states on the
matrix-factorization monoid without first assuming the Sylvester triangular
matrix axiom. It is an explicit deduction, not an originality assertion.

### 3.1. Preliminaries on asymptotic generator numbers

For every finitely generated M let mu(M) be its minimum number of generators
and put

    gamma(M)=lim_{n->infinity} mu(M^n)/n.

Finite direct sums are meant. Concatenating generating lists makes the
sequence subadditive, so the limit exists and is its infimum. To see this
directly, for fixed r write n=qr+j with 0<=j<r. The inequality
mu(M^n)<=q mu(M^r)+mu(M^j), divided by n, gives the required limsup bound.

For finite modules in 0 -> A -> B -> C -> 0, lifting generators of C^n and
adjoining generators of A^n gives

    gamma(B)<=gamma(A)+gamma(C).

Also gamma(M^r)=r gamma(M), and gamma(N)<=1 for cyclic N. These statements
hold for all finite modules; gamma is not assumed additive on direct sums of
different modules.

For Goldie-torsion M, gamma(M)=0. Here is the complete transfinite step:
for each fixed r, apply the imported lemma to M^r and get cyclic N_r with
lower-dimensional quotient T_r. Induction gives gamma(T_r)=0, whence

    r gamma(M)<=gamma(N_r)+gamma(T_r)<=1.

Letting r range through the positive integers proves the claim. The zero
module is the base case. At a limit ordinal no uniform bound on Kdim(T_r)
is asserted or needed.

### 3.2. All finite modules: asymptotic generation equals Goldie rank

**Theorem 1.** For every finitely generated right R-module M,

    gamma(M)=rank_Q(M).

**Proof.** Write M_Q~=L^k as above. Since Q_Q~=L^s, the localized module

    (M^s)_Q~=(M_Q)^s~=Q^k

is free, even when M_Q itself is not. Choose a right Q-basis v_1,...,v_k of
(M^s)_Q. Each v_i has a right-fraction expression

    v_i=m_i c_i^(-1),     m_i in M^s, c_i regular in R.

This is the usual module description for a right Ore localization. A finite
sum of fractions has a common right denominator by the right Ore property.
Thus no common annihilator of all of M is being assumed.

In the localized module, the image of m_i is v_i c_i. Since every c_i is a
unit in Q, the vectors v_i c_i still form a right Q-basis: the change of basis
is the invertible diagonal matrix diag(c_1,...,c_k). In particular the
original-ring map

    phi:R^k -> M^s,       phi(e_i)=m_i,

is injective. Indeed, a relation sum_i m_i r_i=0 localizes to
sum_i(v_i c_i)r_i=0; Q-linear independence gives r_i=0 in Q and hence in R,
because R embeds in Q.

The cokernel T is finitely generated. Tensoring the sequence with Q makes
phi an isomorphism, so T_Q=0. The kernel criterion for right Ore localization
identifies this with Goldie-torsion: every element of T is killed by some
regular right multiplier. Consequently

    0 -> R^k -> M^s -> T -> 0

has a finitely generated torsion quotient, and Section 3.1 yields

    s gamma(M)<=gamma(R^k)+gamma(T)=k.

Here gamma(R^k)=k: a generating set of R^{kn} localizes to a generating set
of Q^{kn}, whose finite Q-composition length gives the lower bound kn, and
the standard basis gives equality.

For the reverse inequality, any u generators of M^n yield a surjection
Q^u -> (M_Q)^n after localization. Comparing finite composition lengths gives

    su>=kn.

Thus mu(M^n)/n>=k/s for every n. Taking the limit and combining with the
upper bound proves gamma(M)=k/s. If k=0, M is torsion and the conclusion is
already Section 3.1; the same argument also permits the zero-rank empty basis.
QED.

The use of s copies is essential: one cannot choose a Q-basis of an arbitrary
nonfree semisimple M_Q. Right denominators are cleared by multiplying v_i
on the RIGHT by c_i, retaining the right-module order throughout.

### 3.3. Matrix-factorization states

For finite rectangular matrices over R write X<=_1 Y if X=UYV for compatible
matrices U,V. Pad by zero blocks when needed and identify matrices under
mutual factorization. The resulting ordered commutative monoid W(R) has
addition induced by block direct sum and unit of normalization [1]. This is
the monoid of Antoine--Ara--Bosa--Perera--Vilalta, *The Cuntz semigroup of a
ring*, Selecta Math. 31 (2025), article 6, Section 2,
https://doi.org/10.1007/s00029-024-01002-9 .

By a normalized state here we mean an order-preserving additive function

    f:W(R)->[0,infinity),       f([1])=1.

No triangular-matrix rank inequality is among the assumptions.

For A in M_{m,p}(R), let rk_Q(A) be rank_Q(im(A:R^p->R^m)); equivalently it
is the composition length of im(A_Q) divided by s. Goldie rank defines a
normalized state: it is invariant under mutual factorization, monotone under
factorization, and additive under block direct sum.

**Theorem 2.** Every normalized state on W(R) is this Goldie rank:

    f([A])=rk_Q(A)       for every finite rectangular matrix A.

**Proof, upper bound.** Let M=im(A). For the direct sum A_n=A^{oplus n},
the image is M^n. Choose k_n=mu(M^n) generators, lift them as actual columns
of R^{mn}, and assemble them as C_n in M_{mn,k_n}(R). Every column of A_n
is a right linear combination of those columns. Thus

    A_n=C_n B_n=C_n I_{k_n} B_n

for some B_n, so in W(R), n[A]<=k_n[1]. Applying f gives

    f([A])<=k_n/n.

Theorem 1 then gives f([A])<=gamma(M)=rk_Q(A).

**Proof, lower bound.** Let C=coker(A), and let l_n=mu(C^n). Choose lifts to
R^{mn} of l_n generators of C^n and form a matrix D_n. Then

    E_n=[A_n,D_n]:R^{pn+l_n}->R^{mn}

is onto. The free target is projective, so E_n has a right inverse T_n. With

    U_n=[I_{mn},D_n],       Z_n=diag(A_n,I_{l_n}),

the exact factorization is

    I_{mn}=E_n T_n=U_n Z_n T_n.

The dimensions are U_n:mn by (mn+l_n),
Z_n:(mn+l_n) by (pn+l_n), and T_n:(pn+l_n) by mn. Hence

    mn[1]<=n[A]+l_n[1],

and applying f and taking limits yields

    f([A])>=m-gamma(C).

Localizing the presentation gives
Q^p -> Q^m -> C_Q -> 0. Composition-length additivity in the semisimple
category of finite Q-modules gives

    rank_Q(C)=m-rk_Q(A).

Theorem 1 therefore turns the lower bound into f([A])>=rk_Q(A), proving
equality. Zero matrices and zero generator counts are covered by the zero
object/empty identity convention; they may instead be handled separately.
QED.

### 3.4. Consequence for the marked-generator falsifier

Every normalized additive monotone numerical invariant on W(R), evaluated
on ANY finite matrix, is already fixed by the Goldie quotient. There are no
additional such states that recover the integral marked obstruction lost
by Sylvester ranks. In particular a regular d has value 1, and

    [d I_2 | (1,B+Ha)^T]

has value 2 for every H, whether or not it has a right inverse in R.

This does not identify the ORDER on W(R) with numerical rank. In the Weyl
control in Section 5 below, A_0 has no right inverse while A_p does, and
[A_0]<[I_2] even though every state gives equality. Thus exact integral order,
marked orbits and nonadditive invariants remain possible tools. Theorem 2
rules out replacing those objects by their normalized additive monotone
real-valued states.

## 4. Prescribed affine sources have zero asymptotic width

Fix t!=0. By simplicity choose a finite fullness certificate

    1 = sum_{i=1}^ell u_i t v_i.

Let mu_t(N) be the smallest number of generators of N that can all be chosen
in Nt={ht:h in N}. If g_1,...,g_k generate N, then

    g_j = sum_i (g_j u_i t) v_i.

Thus the ell*k vectors g_j u_i t generate N, and

    mu_t(N) <= ell mu(N).

In particular, mu_t(M^n)/n -> 0 for every finite Goldie-torsion M. This bound
keeps the SAME t, which may be singular, for every n.

There is a uniform affine version. For any x in N, let mu_{x,t}(N) denote
the smallest size of a generating set drawn from x+Nt. The vectors x and
x+g_j u_i t all lie in that prescribed affine set, and their differences
recover every g_j u_i t. Hence

    mu_{x,t}(N) <= 1+ell mu(N).

Consequently, for an arbitrary sequence x_n in M^n,

    mu_{x_n,t}(M^n)/n -> 0,

uniformly over the offsets. This rules out a positive linear lower bound on
admissible-source width in direct powers. It does not count the proportion
of individual bad sources and does not give a single admissible generator.

For an affine scalar input at a fixed anchor d, take M=R/dR,
x=Bd+dR and t=ad. Since d is regular and a!=0, t!=0. The source set is then
exactly the desired set of classes (B+Ha)d+dR. The missing step remains width
ONE; Section 3 and this paragraph do not turn a sublinear bound into 1.

## 5. Exact integral order still detects the marked obstruction

Fix a two-sided regular d in a nonzero simple unital right Noetherian ring
R, put F=B+Ha, and define the two-by-three matrix

\[
A_F=\begin{pmatrix}d&0&1\\0&d&F\end{pmatrix}.
\]

The existing [principal-square calculation](principal-square-extension-route-2026-10-31.md)
identifies right invertibility with generation by the marked vector
(q,qF), where q=1+dR, and with R=dR+FdR. The last equivalence can be
checked directly. If that vector generates, represent (0,q) by a coefficient
r: r=ds and qFds=q. Conversely, if qFds=q, the marked vector times ds gives
(0,q); subtracting (0,q)F from the marked vector gives (q,0).

**Proposition 3.** In the stated right Noetherian setting,

    [I_2] <= [A_F] in W(R)
    iff A_F has a right inverse
    iff R=dR+FdR.

**Proof.** A right inverse gives the comparison immediately. Conversely,
comparison means I_2=U A_F V, where U is 2-by-2 and V is 3-by-2 (extract these
finite blocks after zero-padding). Thus U has a right inverse A_F V. The ring
M_2(R) is directly finite because it is right Noetherian. Indeed, an onto
endomorphism of a Noetherian module is injective: its ascending kernels
stabilize, and surjectivity then forces the first kernel to vanish. Apply this
to left multiplication by U on R^2. Thus (A_F V)U=I_2 as well, and VU is a
right inverse of A_F. The last equivalence is the existing marked-square
calculation. QED.

The same comparison remains the original mathematical question, rather than
a solved replacement for it. The state theorem in Section 3 shows why replacing this order by
all its numerical states loses exactly the information being sought.

### 5.1. Exact control in a genuine simple Noetherian ring

Take R=A_1(Q), with px-xp=1, d=x, a=1 and B=0. This is a simple Noetherian
domain, so the regular-anchor hypotheses hold.

For H=0, the row [x,0] has image xR, a proper right ideal by PBW. Equivalently
A_0 is not onto (its second-coordinate image is xR). Therefore

    [A_0] < [I_2]

in W(R): [A_0]<=[I_2] holds automatically, and reverse comparison is excluded
by Proposition 3. Nevertheless every normalized state takes both values to 2.

For H=p, the row [x,px] has the explicit right inverse (-p,1)^T, since

    x(-p)+(px)1 = -xp+px = 1.

An explicit right inverse of A_p is

    T = [ p    -1 ]
        [ p^2  -p ]
        [ 1-xp  x ].

Indeed A_p T=I_2, by px-xp=1. Thus [A_p]=[I_2], while every state again has
the same value 2. These two choices are successful/failed source controls in
the same admissible ring, not an all-H counterexample to Stafford.

The comparison failure also survives equal free stabilization: A_0 is
equivalent to diag(1,x) with a zero column; adding any finite identity block
does not make this rectangular matrix onto. Hence a stabilization-independent
numerical equality does not repair the missing right inverse.

## 6. Factor-preserving descent and a finite-centre norm obstruction

### 6.1. A sufficient descent lemma with an explicit factor condition

Let k be a field, R a unital k-algebra, and K/k any field extension. Regard
R as a subring of R_K=R tensor_k K. Fix d,a,B in R. Suppose

    1 = d U + (B+H a)d V                         (1)

holds in R_K. If V lies in R, choose a k-linear map phi:K->k with phi(1)=1
and let E=id_R tensor phi. This map is an R-bimodule retraction. Applying
E to (1) gives the original-ring certificate

    1 = d E(U) + (B+E(H)a)d V.

More generally, the same conclusion follows if V has tensor rank one:
V=v tensor alpha with v in R and alpha in K. If alpha=0, (1) already
descends to 1=dE(U). If alpha is a nonzero element of k, absorb it into v.
If alpha is not in k, choose phi with phi(1)=phi(alpha)=1; these values
are consistent because 1 and alpha are k-linearly independent. Then

    U_0=E(U), H_0=E(alpha H), V_0=v

give

    1=d U_0+(B+H_0 a)d V_0.

Only R-bilinearity of E is used, not multiplicativity. This lemma isolates
an actual sufficient property of a geometric certificate. It does not
prove that the generic certificates in the repository can be chosen with
rank-one right cofactor. Claiming that additional property would currently
be unsupported.

### 6.2. Multiplicative folding can destroy a good source even when its shape survives

The precise proposed inference refuted here is:

> If b=Hd generates R/dR, a product of Galois conjugates of b can be used
> to descend that generator while retaining source form R d.

The example is inside the simple Noetherian finite-centre target class.
It is a failure of this norm procedure, not failure of existence of H.

Let K_0 be an algebraic closure of F_2 and set

    R=K_0[t,t^(-1);sigma],  sigma(c)=c^2,  theta=sigma^(-1).

Write polynomials with coefficients on the RIGHT. Thus

    (t^i c)(t^j e)=t^(i+j) theta^j(c)e.

Skew Laurent division over the field makes R a bilateral principal ideal
domain, hence bilateral Noetherian. Leading terms show that it is a domain.
The standard least-support proof gives simplicity: in a nonzero two-sided
ideal normalize a least-width element to have lowest exponent zero and
constant coefficient one. Commuting with K_0 either lowers its width or
forces every supported positive power of sigma to be the identity on K_0.
The latter is impossible. Therefore the ideal contains 1.
Commutation with K_0 eliminates every nonzero Laurent exponent in the
centre; commutation with t then gives Z(R)=F_2.

Set d=t+1. It is regular and nonunit (its Laurent width is one). The right
module S=K_0, with usual coefficient action and z*t=theta(z), is simple,
since any nonzero vector generates under the coefficient field. Evaluation
at 1 gives R/dR isomorphic to S. Indeed the map is onto, d kills 1, and
division by d leaves a constant remainder. For a right-normal polynomial
p=sum t^i c_i, its residue acts on 1 as sum c_i.

Choose s in F_4 and u in F_16 such that

    s^2+s+1=0,       u^2+u=s^2.

Then theta(s)=s^2 and theta(u)=u+s. Define

    H = t(su)+s^2 u,
    U = t(su+s^2)+1+su,
    V = s^2,
    b = H d.

Right-normal multiplication gives

    b = t^2(s^2u+1)+t s^2+s^2u,
    dU = t^2(su+s^2)+t s+1+su,
    bV = t^2(su+s^2)+t s+su.

In characteristic two the last two equations prove the exact certificate

    1=dU+HdV.                                        (2)

On S the same b satisfies

    1*b=s,             s*b=0.

For the second equality, use theta^2(s)=s and theta(s)=s^2:

    s*b=s(s^2u+1)+s^2 s^2+s s^2u=(u+s)+s+u=0.

Consequently b gives a cyclic generator of S, but b^2 lies in dR.
The latter source still has exactly the admissible shape

    b^2=(H d H)d.

Nevertheless dR+b^2R=dR is proper. No choice of right cofactors restores
an identity 1=dU'+b^2V'.

Now extend the CENTRAL base field from F_2 to F_4, forming
R'=R tensor_(F_2) F_4. The element b tensor 1 is fixed by the two Galois
automorphisms, so its conjugate product is exactly b^2 tensor 1. Its
conjugates commute because they are identical. Formula (2) remains a
valid certificate after extension. Thus even in the most benign case,
where a conjugate-product norm is well-defined with no ordering ambiguity,
the norm of a good source can be a bad source. This directly defeats the
norm-generation inference; it does not concern whether some different
descent construction could work.

### 6.3. Exact computation performed

An inline standard-library Python calculation represented F_4 as
F_2[s]/(s^2+s+1) and F_16 as F_4[u]/(u^2+u+s^2). It used the ordered
skew multiplication displayed above and checked (2), the two actions,
and b^2 nonzero with residue zero. In the encoding a+b u -> a+4b,
where s=2 and s^2=3, the coefficient dictionaries were

    d={1:1,0:1}
    H={1:8,0:12}
    U={1:11,0:9}
    V={0:3}
    b={2:13,1:3,0:12}
    b^2={4:3,3:14,2:10,1:14,0:9}.

This verifies only these explicit arithmetic identities. The full-ring
simplicity and Noetherianity assertions use the written arguments above;
the finite coefficient subring by itself is not asserted simple.

### 6.4. Primary-source boundary for the unit theorem

Lenstra, *The unit theorem for finite-dimensional algebras*,
https://arxiv.org/pdf/1703.07273, Section 5 (printed pp.16-19), assumes
the modules are finite-dimensional over the scalar field. The algebra
itself may be replaced by its finite-dimensional image. His generator
and cyclicity-descent theorems do not apply just because a Gabriel-stratum
Hom-space has finite dimension over its endomorphism division ring.
Exercises 21-22 explicitly show why arbitrary injection/surjection
descent has additional restrictions.

## 7. Evidence, integration boundary, and remaining first gap

### Independent review

The following immutable candidate scopes received separate adversarial model
reviews using the pinned `proof-audit` workflow. The controller then checked
their composition and multiplication conventions. This integrated text
reorders those arguments and adds the explicit finite-E-span calculation
recommended by the tensor reviewer.

| Scope | Frozen candidate SHA-256 | Verdict |
| --- | --- | --- |
| Tensor source criterion and scalar reconstruction | `017c4b678e2f011500568649c33df031a4ab2b93f17bef8b73277c01d8d80edb` | PASS |
| Torsion asymptotic width and marked order | `9c797567352eff8b578478e748ec3d54b9162d3d580bae2b47f36db2cfa4af69` | PASS |
| All-module asymptotic rank and all W-state uniqueness | `ea0a416f3286a4d4634316f449aad3d794fe9141d1fb25b40ae587f207da807e` | PASS |
| One-factor retraction and finite-centre norm obstruction | `b1cee5767c88034080dfa3ee97794f915d729c86a3b68d465ce3891ca99c67b4` | PASS |

These reviews do not establish historical originality or formal verification.
The ordinal dimension-drop argument is explicitly derived from the published
Stafford/Jaikin-Zapirain--Lopez-Alvarez input. Density, additive rank selection,
and tensor simplicity are classical ingredients. The precise assembled
statements are proved here without a claim that they are historically new.

### Executed finite oracle

Run `python3 research/check_source_retaining_compression.py`.
The standard-library checker verifies two matrix-coefficient polynomial
instances over M_2(Q), each with 42 exact coefficient-extraction operators,
two ordered coefficient recoveries, an actual combined V with yV=I_2,
and a wrong-matrix-order negative control. It separately verifies the
finite-centre ordered certificate and source-square failure in F_16 arithmetic,
and the displayed Weyl right inverse in Section 5. There is no truncation or
floating-point arithmetic. Its scope is these explicit formulas, not the
universal theorem or the full-ring structural hypotheses.

One additional test returns all the way to the original scalar identity in
A_1(M_2(Q)): d=x, a=p^2 E_12+p E_21+I_2,
B=p times the matrix with rows (2,3),(5,7), and H=p^2 E_11+p^6 E_21.
Coefficient extraction constructs V with six PBW monomials; exact left
division of 1-(B+Ha)dV by x constructs U with 29 PBW monomials. The checker
then multiplies in the original ring and verifies 1=dU+(B+Ha)dV exactly.
This exercises noncommuting coefficients, the offset, the repeated divisor,
and integral reconstruction together; it is one finite certificate.

The finite-centre arithmetic was independently recomputed in a polynomial
basis F_2[g]/(g^4+g+1), distinct from the author's tower basis. The full ring
is the algebraic-closure skew Laurent ring, not its finite coefficient test
subring. No finite test ring is claimed simple.

### Relation to concurrent results

The fixed-ideal finite-dimension result, the ordinal-source minimum analysis,
the finite-centre activation controls, the integral marked-obstruction note,
and the centrally-finite division crossed-product theorem in concurrent main
are preserved. This note neither replaces those producers nor promotes their
scope. The tensor theorem uses an actual module decomposition and recovery
operators, not the division-ring eigenline construction. The state theorem
rules out numerical separation before localization and is stronger than a
K0-only control. The norm example kills one multiplicative descent inference;
it does not refute general scalar descent or the C1 target.

A further all-projective-pencil failure found in this wave was not retained:
the broad defeated implication already has a control in
[finite-data compression](finite-data-compression-2026-10-31.md), Section 6.
This preserves the sparse-persistence rule rather than duplicating a failed route.

### Exact remaining input

For a general critical Goldie-torsion module R/I there is no proved tensor
presentation with the prescribed action and no proved descent carrying the
source/recovery identities of Section 1 back to that module. Likewise, zero
asymptotic source width does not supply width one. The exact order comparison
in Section 5 remains an open integral problem; all of its normalized numerical
states already agree.

The next distinct repair is therefore to construct finite source-separation
and recovery operators directly inside the actual critical module, or prove
a source-preserving transfer that supplies them. For the scalar-extension
route, the required new input is a producer of the tensor-rank-one right
cofactor, not another application of a linear functional to a bilinear
certificate. Neither input is assumed or declared proved here.

No all-H counterexample, unrestricted terminal proof, new Lean build, human
review, publication, or change to another agent's proof/status files is claimed.
