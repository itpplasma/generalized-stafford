# An explicit source in a coefficient-torsion module of R_P

Task RC4-C, mode DISCOVER. This note tests the bounded-colength mechanism
at a different 1-critical module of the canonical ring R_P. The construction
does not use PR-49 or the constant-sequence theorem PR-145. The ambient ring
is already covered by PR-139, so no new positive class or universal theorem
is claimed.

## 1. Ring, module, and statements

Fix a prime p and the matrix

    P = [[2,1],[1,1]].

Use the canonical presentation from
[L4b, Section 1](lane-L4b-rp-critical-anchor.md#1-statement-and-conventions):

    K = F_p(mu_1,mu_2),       C = K[u_1^+-1,u_2^+-1],
    theta(mu_i)=mu_i,        theta(u_i)=mu_i u_i,
    alpha(mu^v)=mu^(Pv),     alpha(u^v)=u^(Pv),
    R = C[z^+-1;theta][w^+-1;alpha],     alpha(z)=z.

Exponents v are integer columns. Thus theta and alpha commute. The
canonical ring result supplies that R is a simple two-sided Noetherian
domain with centre F_p. Put sigma=alpha|_K and reorder the commuting
Laurent directions as

    B = K[w^+-1;sigma],       A = C[w^+-1;alpha],
    R = A[z^+-1;theta],       theta(w)=w.

Let I=(u_1-1,u_2-1)C and define the right R-module

    N = R/IR.

The symbol N[a] means the additive kernel of right multiplication by a;
it is not assumed to be a right submodule. For a nonzero element y of a
1-critical module N put ell(y)=length_R(N/yR), and for a nonzero a in R
put c(a)=min{ell(y):0 != y in Na}.

**Theorem 1.** The following hold.

1. N is nonzero, cyclic, Goldie-torsion and 1-critical. It is not finite
   over T=C[z^+-1;theta], and it is not isomorphic to R/(w-1)R.
2. For every x in N and every nonzero a in R, there are explicitly
   constructed h in N and V in R with

       (x+ha)V = 1+IR.                                      (1)

   In particular c(a)=0 for all nonzero a. The construction uses finite
   interpolation and a finite two-sided fullness certificate in B.
3. There is an explicit right and left Ore set S of regular elements
   with N tensor_R R_S=0, and a sequence b_m in S cofinal under
   divisibility, for which

       c(t b_m)=0          (t != 0, m >= 0).                 (2)

   Every b_m is a nonunit of C. For t=z+1 and s=b_m, both

       Rs+sR != R

   and

       s^(k')t notin R t s^k      (k >= 1, k' >= 0)          (3)

   hold. Thus neither of the two constant-sequence hypotheses (b), (c)
   of PR-145 supplies (2).

The powers of a fixed b_m are not asserted to form an Ore set or to kill
pairs of arbitrary elements of N. The cofinal family in part 3 is S,
not the powers of one fixed element. Part 2 independently also gives
c(t s^k)=0 for every nonzero s,t and every k>=0.

## 2. A component model and its submodules

The strategy is to use evaluations of C at distinct K-rational points.
They separate components, while the remaining coefficient ring B controls
the entire submodule lattice.

For n in Z define pi_n:A -> B by

    pi_n|_B = id,          pi_n(u_i)=mu_i^n.

These are ring homomorphisms: evaluation on C intertwines alpha with
sigma. Moreover

    pi_n theta = pi_(n+1).

On the direct sum of right B-modules

    M = direct_sum_(n in Z) e_n B

define

    (e_n b)a=e_n b pi_n(a)       (a in A),
    (e_n b)z=e_(n+1)b.
                                                               (4)

The preceding identity verifies z a=theta(a)z, including the inverse
z-action. Hence (4) defines a right R-module. The cyclic vector e_0 has
annihilator IR. Indeed, for the left normal form sum_n a_n z^n its
image is sum_n e_n pi_0(a_n), and ker(pi_0)=IA. Thus N=M and e_0=1+IR.

For a finite set F of distinct integers and l in F, put

    E_(l,F) = product_(n in F, n != l)
                 (u_1-mu_1^n)/(mu_1^l-mu_1^n) in C.          (5)

All denominators are nonzero elements of K. Evaluation gives
pi_n(E_(l,F))=1 if n=l and 0 for n in F\{l}. Consequently, if
y=sum_(n in F)e_n b_n, then

    y E_(l,F) z^(-l)=e_0 b_l.                               (6)

No commutation between b_l and K is needed: the evaluated multipliers
are exactly 0 or 1.

For a right R-submodule Y of N let J={b in B:e_0 b in Y}. Equation (6)
and the z-action give

    Y = direct_sum_n e_n J,

where J is a right ideal of B. Conversely every such direct sum is
R-stable by (4). This is an isomorphism of the full submodule lattices,
and of their intervals. In particular

    (sum_n e_n b_n)R = direct_sum_n e_n (sum_j b_j B).        (7)

The skew Laurent ring B over the field K is a left and right principal
ideal domain by skew division, since sigma is an automorphism. It is
simple: normalize a nonzero element of a nonzero two-sided ideal to
have constant coefficient 1 and choose one with the least number of
w-terms. Commuting it with mu_1 removes its constant term; every other
term has nonzero coefficient because sigma^j(mu_1) != mu_1 for j!=0.
Minimality forces the normalized element to be 1. The orbit assertion
follows from P^j e_1 != e_1 for j!=0.

Every quotient B/J with J nonzero has finite dimension over K: a
nonzero skew Laurent polynomial in J bounds the remainder width by
division. Therefore it has finite B-length. The chain
B>(w-1)B>(w-1)^2B>... is strict, since Laurent widths of nonzero products
add. Thus B_B is 1-critical, and the lattice correspondence proves that
N_R is 1-critical.

Every element of N with support F is killed by the nonzero element

    product_(n in F)(u_1-mu_1^n) in C.                       (8)

The ring is a domain, so these are regular annihilators. This proves
Goldie torsion directly. Finally right multiplication by T does not
introduce any new w-exponent. Finitely many T-generators
therefore cannot produce e_0 w^j for all j, proving that N is not finite
over T. The module R/(w-1)R is T_T and is C-torsion-free, whereas (8)
makes N C-torsion. They cannot be isomorphic as R-modules.

## 3. Constructing the affine source and recovery coefficient

The strategy is to put finitely many inputs into disjoint z-degree
intervals. Vandermonde interpolation recovers one nonzero coefficient in
B, and simplicity of B turns finitely many of its left multiples into 1.
Equation (6) recovers each required coefficient by an actual element of R.

Write the nonzero tail in right A-normal form

    a = sum_(m in H) z^m a_m,       a_m in A,

and choose m_0 with a_(m_0)!=0. There is a unique finite expansion

    a_(m_0)=sum_(v in V) u^v p_v,       0 != p_v in B.

Write r=|V| and choose v_0 in V. Simplicity of B supplies a finite
certificate

    sum_(j=1)^q beta_j p_(v_0) gamma_j = 1,       beta_j,gamma_j in B.   (9)

This certificate can be constructed by the support-reduction proof of
simplicity just given: normalize one term to 1, commute with mu_1, and
repeat until a unit remains, keeping the two-sided expression at every
step. No cyclicity theorem is used to obtain (9).

Choose a positive integer D>max(H)-min(H). Choose qr input indices
l_(j,i), 1<=j<=q, 0<=i<r, in one arithmetic progression with step D,
partitioned into q consecutive blocks. Start the progression far enough
to the right that the intervals l_(j,i)+[min(H),max(H)] avoid the support
of x. These intervals are pairwise disjoint.

For each j solve, over the commutative field K, the equations

    sum_(i=0)^(r-1) eta_(j,i) mu^((l_(j,i)+m_0)v)
        = 1 if v=v_0, and 0 otherwise       (v in V).         (10)

This is an invertible Vandermonde system after scaling its columns:
its evaluation points are (mu^v)^D. They are distinct because the
mu_i are algebraically independent and v is different in different
columns. This works in every characteristic p.

Set, with the displayed coefficient order,

    h = sum_(j,i) e_(l_(j,i)) beta_j eta_(j,i),
    y = x+ha.                                               (11)

By (4), the coefficient of y at l_(j,i)+m_0 is exactly

    beta_j eta_(j,i) pi_(l_(j,i)+m_0)(a_(m_0)).              (12)

The disjoint intervals prevent all other inputs from contributing there,
and x has no component there. For each fixed j, summing (12) over i and
using (10) gives beta_j p_(v_0), in that order. Multiplying these sums
on the right by gamma_j and using (9) gives 1.

More explicitly, take F to contain the support of y and every selected
index l_(j,i)+m_0, and put

    V_recovery = sum_(j,i)
        E_(l_(j,i)+m_0,F) z^(-l_(j,i)-m_0) gamma_j in R.     (13)

Equations (6), (9)--(12) prove y V_recovery=e_0. This is (1).
In particular the minimum colength is zero for every tail, rather than
being assumed bounded as an input.

## 4. A cofinal Ore family outside the constant-sequence hypotheses

Put v_j=P^j e_1 for j in Z and

    f_(j,n)=u^(v_j)-mu^(n v_j) in C       (j,n in Z).

Let S be the multiplicative set generated by K^times and all f_(j,n).
All its elements are nonzero. It is invariant under alpha and theta,
including their inverses, because

    alpha(f_(j,n))=f_(j+1,n),
    theta(f_(j,n))=mu^(v_j) f_(j,n-1).                     (14)

The commutative localization C_S therefore extends both automorphisms;
the resulting iterated skew Laurent ring is the right and left Ore
localization R_S. Equivalently, common denominators for a finite Laurent
support are products of the finitely many transformed denominators in
(14). This verifies the Ore property inside R.

For m>=0 define

    b_m = product_(|j|<=m, |n|<=m) f_(j,n)^(m+1).           (15)

The factors commute in C. The sequence is cofinal under divisibility
in S: any element of S has finitely many such factors with finite
exponents, all present to sufficient exponent in a large b_m; its
K-unit is harmless. Also b_m divides b_(m+1). If an element of N is
supported in [-m,m], the factors f_(0,n)=u_1-mu_1^n show that it is
killed by b_m. Thus S kills N and the b_m kill every fixed pair of
elements eventually. Part 2 proves (2) along this actual Ore family.

For the particular nonunit tail t=z+1 there is a shorter certificate.
Let l=m+1 and d_n=pi_n(b_m) in K. The algebraic independence of mu_1,
mu_2 gives d_l,d_(l+1)!=0. Indeed every evaluated factor is

    mu^(n v_j)-mu^(n' v_j),        |n'|<=m,

and n=l or l+1 is outside that interval. Therefore

    e_l (z+1)b_m=e_l d_l+e_(l+1)d_(l+1),
    e_l (z+1)b_m E_(l,{l,l+1}) d_l^(-1) z^(-l)=e_0.        (16)

This is a generator with an explicit recovery for every m.

We now verify that PR-145 does not supply this bound. For any nonunit
s in C, the degree-(z,w)=(0,0) coefficient of Rs+sR is contained in sC.
Since sC is proper, Rs+sR!=R. Each b_m is a nonunit, so this applies.

Suppose s is a nonzero nonunit of C and
s^(k')(z+1)=r(z+1)s^k with r in R, k>=1 and k'>=0.
Comparison of w-degrees first puts r in C[z^+-1;theta]. Additivity of
the lowest and highest z-degrees then puts r in C. Comparing the two
z-coefficients yields

    s^(k')=r s^k=r theta(s)^k,

so theta(s^k)=s^k. But C^theta=K: its distinct u-monomials have
distinct theta eigenvalues mu^v, with eigenvalue 1 only at v=0.
Thus s^k is a nonzero element of K and s is a unit, a contradiction.
This proves (3), for every nonzero nonunit s in C, in particular all b_m and
s=u_1-1.

For clarity, the powers of u_1-1 do not kill e_1 and are not an Ore set
in R. A right Ore equation z s^a=s r with a>=1 would require s to
divide theta(s)^a in C, but u_1-1 and mu_1 u_1-1 are relatively prime.
No power-Ore hypothesis is silently used in (16).

## 5. Mechanism, evidence and scope

The reusable construction has three separate inputs: finitely many
components can be isolated by actual ring elements; evaluations of a
nonzero coefficient interpolate to a fixed nonzero element of B on
arbitrarily separated input indices; and B is simple. Disjoint support
then turns a finite two-sided fullness certificate into one source and
its recovery. There is no appeal to bounded c, recovery in a preassigned
fibre, or Noetherianity of an additive kernel.

These inputs are established here for the stated induced module. They
are not consequences of simplicity and right Noetherianity for an
arbitrary cyclic critical module. In particular the argument does not
exhaust finite-centre domains and does not produce the universal
critical-source selector.

The checker `research/lane_RC4_C_colength.py` is an exact multiplication-
order and recovery oracle for this module model. The universal ring,
module and interpolation assertions rest on the written argument, not
on a finite computation. It passes 108 checks over each of the exact
rational-function fields F_2(mu_1,mu_2) and F_3(mu_1,mu_2): the ring and
module actions, the Ore-family transforms, component projectors, a full
affine interpolation certificate with noncommuting B-coefficients, and
fixed-power certificates through k=8. Reversing either the interpolation
coefficient order or the displayed tail order makes its corresponding
negative control fail, as required. No specialization of mu_1,mu_2 is
used.

## Cycle record

TASK / MODE / RESULT: RC4-C / DISCOVER / explicit affine source and
recovery at a different cyclic 1-critical R_P-module; uniform zero
colength along a cofinal Ore family without PR-145.

CLAIM AND SCOPE: For N=R_P/((u_1-1)R_P+(u_2-1)R_P), every affine
source x+Na with a!=0 contains a generator, by (9)--(13). N is
C-torsion and not finite over T. The sequence (15) is cofinal in the
stated Ore set and c(t b_m)=0. Neither Rs+sR=R nor condition (c) of
PR-145 holds for s=b_m and t=z+1.

EVIDENCE: the component model (4), exact projectors (5)--(6),
Vandermonde construction (9)--(13), and explicit sequence certificate
(16); canonical R_P ring hypotheses at L4b. Independent audit pending.

FIRST GAP: none for the stated construction. For the universal goal,
produce replacements for component separation and coefficient
interpolation in an arbitrary cyclic critical Goldie-torsion module.

SURVIVING CONDITIONAL SUFFIX: such independent separation and
interpolation data, together with coefficient fullness, produce an
actual source and its recovery by the same finite construction.

NON-CLAIMS: no new positive ring class, universal G1--G3 theorem or
counterexample; no Ore or cofinality claim for powers of a fixed b_m;
no assertion that the tested candidates exhaust finite-centre domains;
no Lean or authoritative state edits.

LEDGER: candidate independent calibration of EQ-19 and W64-F4, with
a direct source construction beyond the PR-145 hypotheses. No row edited.

NEXT DISTINCT ACTION: independent audit of the module lattice, action
orders, Vandermonde recovery and Ore family; only then consider transfer
of the separation mechanism to an arbitrary critical-source packet.
