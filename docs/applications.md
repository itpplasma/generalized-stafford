# Structural applications and projective transport

The [filtered theorem](proof.md) gives the affine Stafford identity once the
structural hypotheses below are verified. These verifications use PBW,
simplicity and dimension independently of any Stafford conclusion. The
stronger prescribed Weyl source remains separate.

## 1. Smooth differential operators, including constants

Let k be any characteristic-zero field and A a smooth integral finitely generated k-algebra of dimension n. Then the differential-order filtration of D_k(A) is exhaustive, nonnegative, unital and multiplicative, with F_0=A. Its actual associated graded algebra is Sym_A(Der_k A).

Here is a precise structural PBW justification. Omega_{A/k} is finite projective of rank n; its dual L=Der_k(A) is likewise finite projective. The natural principal-symbol map Sym_A L -> gr D is an isomorphism locally on an etale-coordinate cover: there the commuting coordinate derivations give unique order-normal forms and hence polynomial symbols. Differential operators and each order piece commute with localization in A. A finite principal cover therefore detects the kernel and cokernel of this map and proves the global isomorphism. This uses differential-operator PBW, not a Stafford theorem.

For completeness, the domain and finiteness consequences need no geometric black box. Sym_A L is finite type over A because L is finitely generated. It is Noetherian and of finite Krull dimension because A is affine over k. Each Sym_A^j L is finite projective: local freeness gives local symmetric powers, and finite projectivity is local. Consequently it is A-torsion-free, so localization injects Sym_A L into Sym_{Frac A}(L tensor Frac A), a polynomial domain. Thus Sym_A L is a domain. Its dimension is 2n: locally it is a rank-n polynomial algebra over A.

A direct simplicity proof makes the independent premise transparent. First A has no nonzero proper ideal stable under all k-derivations. Indeed, suppose J is such an ideal, and localize at a maximal ideal m containing J. Its residue field is finite separable over k. The regular local ring A_m has gr_m(A_m) a polynomial algebra over that residue field. Derivations of A localize to all derivations of A_m, and their values span the dual of m/m^2, by smoothness and separability. Choose a nonzero f in J_m with least m-adic order r. This order is finite by Krull intersection and A_m being a domain. If r>0, some constant-direction derivative of its nonzero initial form is nonzero in characteristic zero; the corresponding derivation lowers the order to r-1 while retaining membership in J_m, a contradiction. If r=0, J_m contains a unit, also a contradiction. Hence J=A.

Now let I be a nonzero two-sided ideal of D. Choose nonzero P in I of smallest differential order. For every a in A, [P,a] lies in I and has smaller order. Therefore every [P,a]=0. An A-linear endomorphism of A is multiplication by P(1), so P belongs to A and is nonzero. The nonzero ideal I intersect A is stable under Der_k(A), hence contains 1 by the preceding paragraph. Thus I=D.

The field case n=0 must be stated separately: A is a finite separable field extension of k, L=0 and D_k(A)=A. Its order filtration is concentrated in degree zero and the certificate is trivial, using H=0, U=d^{-1}, V=0. This also addresses all otherwise excluded division cases at the application endpoint.

Primary checks: Bavula, arXiv:math/0504475v2 (19 April 2021), explicitly takes a characteristic-zero field not necessarily algebraically closed. Theorem 3.4 proves localized coordinate normal forms; Theorem 3.7 proves simple Noetherian D(A). His introduction assumes a nonmaximal prime and therefore does not cover n=0. Section 4 extends the structural statements to regular algebras essentially of finite type. https://arxiv.org/html/math/0504475v2

The same adapter works for a regular integral algebra essentially of finite type over k. Sym_A L is a localization of a finite-type algebra and retains finite dimension. Use Bavula Section 4 for the extension of structural simplicity and localization. Do not blindly reuse the finite-separable-residue sentence above: maximal residue fields of an essentially finite-type algebra can have positive transcendence degree over k, and dim A can differ from rank Omega_{A/k}. For example A=k(x) has Krull dimension zero and a rank-one differential module; D_k(k(x)) is not just A. The earlier field-case shortcut applies only to the finite-type zero-dimensional case. Affineness is therefore not the maximal supported geometric input, but the dimension bookkeeping changes after arbitrary localization.

## 2. Weyl and original Symplectic applications

For A_n(k), char k=0, the Bernstein filtration has PBW basis x^alpha partial^beta and polynomial graded ring k[x_1,...,x_n,xi_1,...,xi_n]. The defining relations allow sorting and reduce commutator degree. Independence follows, for example, from the usual differential-operator representation in characteristic zero. Simplicity also follows from Section 1 with A polynomial. Thus every structural assumption of the filtered theorem is independently supplied. For n=0 use k directly. The fixed-source certificate with a prescribed power of a symplectic linear form is stronger than this adapter and is not recovered by matching the qualitative affine endpoint.

The old actual Lean data in SymplecticStafford/Paper/Setting.lean contain exactly the same symbol maps and multiplication conditions, plus F_0=k and finite-dimensional pieces. Dropping those two fields and deriving 1 in F_0 from the scalar image gives the new interface. A commutative affine graded domain is Noetherian and finite dimensional; characteristic zero supplies an infinite base field. Thus the old released structural hypotheses imply the new structural hypotheses directly. This is an interface implication, not a certification of correspondence for all manuscript consequences.

## 3. Laurent–Euler family: complete admissibility and separation

Let k be a characteristic-zero field containing Q-linearly independent scalars lambda_1,...,lambda_r, with r>=1. Set A=k[x_1^{+-1},...,x_r^{+-1}], delta(x_i)=lambda_i x_i and R=A[D;delta].

Every Laurent monomial x^m is an eigenvector of delta with eigenvalue lambda dot m, distinct for distinct m in Z^r. A nonzero delta-stable ideal J of A contains f=sum c_m x^m. Polynomial interpolation in delta on this finite support isolates one nonzero c_m x^m. That element is a unit, so J=A.

Let I be a nonzero two-sided ideal of R and choose f=sum_{j=0}^s a_j D^j in I with s minimal and a_s nonzero. If s>0 then [f,x_1] has leading coefficient s lambda_1 x_1 a_s and D-degree s-1; this is nonzero, contradicting minimality. Thus I intersects A nontrivially. The intersection is delta-stable because [D,a]=delta(a), hence I=R. This proves simplicity.

PBW for the Ore extension gives gr_D R=A[xi], a commutative Noetherian domain of dimension r+1. The order filtration has F_0=A and infinite k-dimensional pieces. It is therefore an independent application of the generalized filtered theorem.

R has no connected nonnegative filtration with domain symbols: every nonzero product has additive degree under any such filtration; an invertible element has degree zero. The x_i and their inverses would all lie in F_0=k, impossible because they are nonscalar. This argument is invariant under a k-algebra isomorphism.

For k=C, choose r=2 and (lambda_1,lambda_2)=(1,sqrt(2)). PBW words x^m D^j of |m|_1+j<=N give both upper and lower growth bounds proportional to N^3: rewriting D past x_i^{+-1} does not increase total word length. Thus GKdim R=3. A smooth affine complex differential-operator ring has GK dimension 2 dim X, so this R is not any such D(X). The graded Poisson brackets are {xi,x}=x, {xi,y}=sqrt(2)y and {x,y}=0. The generic rank is 2 in a three-dimensional symbol variety; nondegenerate symplectic geometry is not required.

Source comparison: Gupta–Sarkar, arXiv:1612.05303v2 (25 December 2016), introduction defines this family, credits McConnell's simplicity and GK dimension r+1, and studies dimensions of its simple modules. No assertion here that our application is previously unknown. https://arxiv.org/html/1612.05303v2

## 4. Projective marked-source transport: a complete algebraic suffix

This lemma works beyond a ring's having commutative symbols. It requires a proved S1 identity in its base ring, so it does not solve the intrinsic conjecture.

Assume R is a right Ore domain satisfying S1: for every e nonzero there are H,u,v with 1=e u+H e v. Then for torsion elements x,y of any right R-module and any t nonzero, there exists h with

    xR+yR=(x+y h t)R.

Choose b nonzero simultaneously satisfying xb=0 and ytb=0; the Ore condition supplies a nonzero common element of their right annihilators. Set e=tb and choose 1=e u+h e v. For z=x+yht, calculate z b v=y and z(1-bvht)=x. The opposite inclusion is immediate. Induction on a finite generating family proves every finitely generated torsion module cyclic.

THEOREM. Let P be a nonzero finite projective right R-module. Write composition as multiplication in E=End_R(P). Let d,a in E be injective and B arbitrary. Then there exist H,U,V in E such that

    id_P=d U+(B+H a)d V.

Proof. Let Q be the classical right division ring of R. Tensoring an injective d with Q remains injective, and hence bijective on the finite-dimensional Q-space P_Q. Therefore T=P/dP is a finitely generated torsion module. If T=0, d is bijective and use U=d^{-1}, V=0. Otherwise T is cyclic; choose t in P whose image generates it.

Choose p_0 nonzero. Since a and d are injective, adp_0 is nonzero. A finite projective module is separated by its dual (use a dual basis), so choose phi:P->R with c=phi(adp_0) nonzero. Put x=pi(Bdp_0), y=pi(t). Prescribed-tail compression provides h such that z=x+yhc generates T. Set H(q)=t h phi(q). Then pi((B+Ha)d p_0)=z, so pi((B+Ha)dP)=T. Consequently dP+(B+Ha)dP=P. The surjection P directsum P ->P, (p,q) ->dp+(B+Ha)dq splits by projectivity of P. Write its section as (U,V). This gives the displayed identity. QED.

For P=R^s this proves the regular-matrix identity over M_s(R), with d,a invertible over Q. More generally, in End_R(P), injectivity is equivalent to two-sided regularity: injectivity implies invertibility over Q, which forbids either annihilator in End(P). Conversely, a nonzero q in the kernel of d and a nonzero psi in P* give the nonzero map q psi annihilated by d. This is a genuine repair of the false arbitrary-nonzero matrix statement and needs no commutative filtration on M_s(R).

For a finite projective generator P, E is Morita equivalent to R. If E is a domain, P_Q has dimension one: otherwise choose a nonzero phi in P*, a nonzero q in ker(phi), a nonzero p in P, and a nonzero psi in P*. The nonzero endomorphisms p phi and q psi multiply to zero. Existence of q follows by choosing a nonzero element in the Q-kernel and clearing its finitely many right denominators. Nonvanishing of these rank-one maps follows because P is torsion-free. In dimension one, every nonzero endomorphism of P is injective. Thus the theorem implies the full affine identity in every domain Morita equivalent to R.

This also explains exactly what is categorical: the projective theorem retains the distinguished P and its injective maps; it does not pretend that ordinary cyclicity is Morita invariant. Over non-domain endpoints only the injective/regular-input conclusion is asserted.

This proof is constructive relative to: an S1 witness algorithm; common annihilator computation; dual-basis and quotient-generator computations; and a projective splitting procedure. Neither abstract projectivity nor fraction localization alone provides effective bounds.

## 5. Quantum admissibility and first unsupported implication

Let k=Q(q), q transcendental, and T the algebra on x_1^{+-1},x_2^{+-1},y_1^{+-1},y_2^{+-1}, with y_i x_i=q x_i y_i and all other pairs commuting. Ordered Laurent monomials form a basis; iterated skew-Laurent construction proves T a bilateral Noetherian domain. Conjugation by the four generators has distinct joint characters on its Laurent monomials. In any nonzero two-sided ideal choose a finite-support element; repeated interpolation in those commuting conjugations isolates one Laurent monomial, which is a unit. Thus T is simple. This proves all its intrinsic structural premises directly.

The trivial nonnegative filtration gives gr T=T, a cocycle twist of the commutative Laurent algebra on Z^4, and hence satisfies the proposed twisted-symbol data. It cannot satisfy commutative-domain-symbol data under any other nonnegative filtration, because its unit generators force F_0=T and hence gr T=T noncommutative.

These structural facts alone prove no Stafford certificate. Gupta's arXiv:1505.00363v1 introduction lists a cyclicity clause for modules finite over specified virtually commutative subgroup algebras, but the body's Theorem 4.1 states and proves only its dimension, torsion-freeness and finite-length clauses. This is not a theorem for all torsion modules. Full module categories do not become equivalent merely by twisting graded multiplication. The exact absent bridge is a support/localization argument retaining ungraded source data and giving integral generation. https://arxiv.org/html/1505.00363v1

## 6. Counterexamples and surviving scope

Dropping simplicity fails even in k[x]: d=x and a=1,B=0 make both certificate terms divisible by x.

Dropping the domain constraint on unrestricted d fails in M_3(k): rank-one d makes each of du and Hdv rank at most one, so their sum cannot be I_3. A commutative-symbol counterexample is obtained with F_0=kI, F_n=M_3(k) for n>=1. Its positive symbols square to zero and its graded ring is commutative Noetherian of dimension zero. Thus commutative Noetherian finite-dimensional symbols alone do not suffice; controlling nilpotents is substantive.

The filtered theorem applies for smooth integral differential operators (including essentially finite type and field cases), old Symplectic/Weyl classes and the Laurent–Euler family; thereafter actual right-fraction overrings and projective endomorphism rings with injective inputs. The quantum and fully intrinsic structural assertions remain unproved. The [finite-top note](intrinsic-finite-top.md) gives a different local projective theorem. Neither projective argument supplies the missing quantum or intrinsic structural producer.

## 7. Faithful Lie–Rinehart application mechanism

There is a structural application broader than full tangent bundles and the one-derivation Laurent example. Let A be a commutative Noetherian domain over a characteristic-zero field k, of finite Krull dimension. Let L be a finite projective Lie–Rinehart A-module, with anchor rho:L->Der_k(A). Use the standard PBW theorem gr U(A,L)=Sym_A L. Then

    U(A,L) is simple iff rho is injective and A has no nonzero proper L-stable ideal.

Here is an independent proof of the simplicity implication needed by our adapter. Let K=Frac A. Faithfulness of the anchor implies the r-dimensional K-space L_K embeds in Der_k(K). Choose a basis delta_1,...,delta_r. Their evaluation vectors (delta_1(b),...,delta_r(b)), b in A, span K^r. Otherwise a nonzero linear functional on K^r gives a nontrivial K-linear relation among these derivations on A, hence on K. If P in U has positive order n and nonzero homogeneous symbol f in Sym_K L_K, then

    symbol_{n-1}([P,b])=sum_i delta_i(b) (partial f / partial xi_i).

If all [P,b] vanish, spanning gives all partial derivatives of f zero; characteristic zero implies f constant, contradicting n>0. A nonzero two-sided ideal has a nonzero element P of minimum order; its commutators with A must vanish, so P has order zero and the ideal meets A. The intersection is L-stable. L-simplicity of A forces it to contain 1.

For the converse, a nonzero anchor kernel element l is nonzero in U by PBW, but lies in the kernel of the action U->End_k(A). That kernel is proper because 1 acts nontrivially, contradicting simplicity. A nonzero proper L-stable ideal J in A makes JU a nonzero proper two-sided ideal: it is two-sided by the L-stability relations and proper because it annihilates the nonzero module A/J. Thus simplicity forces both conditions.

The symmetric algebra injects into Sym_K L_K because each symmetric power is A-torsion-free. It is a Noetherian domain of finite dimension by the finite-projective argument in Section 1 (finite Krull dimension follows from a finite polynomial algebra surjecting onto it). Consequently the filtered Stafford theorem applies to every such faithful differentially simple Lie–Rinehart algebra. This does not assume simplicity of U as an unexplained input; it reduces it to the explicit invariant-ideal condition on A and generic independence of the vector fields.

This includes many lower-rank distributions rather than only full cotangent quantizations. For A[D;delta], L=A delta with delta nonzero and delta-simple A gives precisely the same criterion. A locally free foliation with no invariant algebraic closed subset is another formulation where applicable; no claim is made that arbitrary foliations satisfy that condition.

PBW source boundary: Muller, arXiv:0908.3662, Section 2, explicitly states the PBW identification for locally free Lie algebroids, providing a checked primary input at least in his smooth complex setting. The full algebraic projective PBW statement is Rinehart, *Differential forms on general commutative algebras*, Theorem 3.1, DOI 10.1090/S0002-9947-1963-0154906-3. Its original AMS PDF fetch was refused; its exact general-ring hypotheses still need primary-PDF inspection before that broader citation is promoted. The simplicity argument above is self-contained given PBW and is not an originality claim.

## 8. Ascent to intermediate fraction rings

Let R be a right Ore domain with (S1), Q its classical right division ring,
and R subset T subset Q an intermediate unital ring. Then T is a right Ore
domain with (S1), and hence has the full affine identity by Corollary 4 of
the [main proof](proof.md).

For e nonzero in T, choose s nonzero in R with d=e s in R. A base-ring
certificate 1=d u+H d v becomes

    1=e(su)+H e(sv).

For nonzero a,b in T, write a^(-1)b=r s^(-1) with nonzero r,s in R.
Then a r=b s is a nonzero common right multiple in T. This proves the Ore
assertion, while T is a domain as a subring of Q. Thus actual localizations
and all intermediate fraction overrings inherit the affine identity.
Effectivity requires computing s and the base-ring certificate; the argument
gives no denominator bound by itself.
