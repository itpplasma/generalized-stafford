# Filtered localization and finite-length support tests

This proves the localization engine used in the [main theorem](proof.md).
The source-selection and dimension argument is in
[source descent](proof-source-descent.md). All products act on the displayed
side; modules and ideals are right modules and right ideals.

## 1. Exact hypotheses and conventions

Let U be a nonzero unital ring with an exhaustive increasing filtration F_n U, indexed by integers, such that F_n=0 for n<0, 1 belongs to F_0, and F_i F_j is contained in F_{i+j}. The pieces are additive subgroups; for the project they are k-subspaces of a k-algebra. Let G=gr_F U be the actual associated graded ring, assumed to be a commutative Noetherian domain. We use right ideals and right modules throughout.

Neither simplicity of U, infinitude of k, finite Krull dimension of G, nor finite-dimensionality of any F_n is needed for Lemmas 1–9. Simplicity enters only the localization-simplicity conclusion of Lemma 10. Finite Krull dimension is needed later for the global dimension induction. The field may therefore be arbitrary for this packet.

For nonzero u let deg(u) be the least n with u in F_n and let sigma(u) be its nonzero class in F_n/F_{n-1}. Put sigma(0)=0. Expressions saying u lies in F_m are interpreted literally even for negative m, so such an expression forces u=0 when m<0.

For a right ideal I put J(I)=gr I, embedded in G degree by degree through the induced filtration I intersect F_n. Because G is commutative, gr I is an ordinary homogeneous ideal of G.

The supplied graded algebra must be the actual associated graded ring. Surjective degree-n symbol maps with kernel F_{n-1}, injective degree-zero map and multiplicative compatibility give this identification. An unrelated auxiliary graded algebra does not suffice.

## 2. Leading symbols and good induced filtrations

### Lemma 1: degree arithmetic, commutators, and the unit

For u,v nonzero, sigma(u)sigma(v) is nonzero because G is a domain. The product formula for symbols implies uv is nonzero,

    deg(uv)=deg(u)+deg(v),  sigma(uv)=sigma(u)sigma(v).

Thus U is a domain. More generally [F_i,F_j] is contained in F_{i+j-1}: the degree i+j symbols of uv and vu agree by commutativity of G. The assertion includes i=0 or j=0 and is interpreted using F_{-1}=0.

The actual graded unit is the class of 1 in F_0/F_{-1}. For a symbol-map presentation, this follows without assuming unit compatibility separately: gr_0(1) is a nonzero idempotent, hence 1 in the domain G. Its nonzeroness follows from the injective degree-zero symbol map and nontriviality. Consequently sigma(1)=1 and deg(1)=0.


### Lemma 2: finite homogeneous lifting with exact degree bounds

For each right ideal I there are finitely many x_1,...,x_m in I, with x_i in F_{k_i}, such that for every integer n and u in I intersect F_n,

    u = sum_i x_i v_i,    v_i in F_{n-k_i}.                 (2.1)

Proof. Noetherianity of G supplies finitely many homogeneous generators g_i of J(I). Choose lifts x_i in I intersect F_{k_i} whose degree-k_i symbols are g_i. One may omit zero generators.

For u in I intersect F_n, express its degree-n symbol as sum_i g_i h_i, where h_i is homogeneous of degree n-k_i; it is zero when n-k_i<0. This follows by taking the degree-n component of an arbitrary generator expression in the direct-sum graded ring. Lift h_i to w_i in F_{n-k_i}. Then

    u' = u - sum_i x_i w_i

belongs to I intersect F_{n-1}. Induction on n gives the same form for u', and monotonicity places each of its coefficients in F_{n-k_i}. At n=0, the residual is in F_{-1}=0. At n<0, u=0 and zero coefficients suffice. This proves (2.1).

This is the good-filtration input used later. It is a bounded-below leading-term lifting argument. It does not invoke finite k-dimensionality of F_n or a Rees ring. It also proves U right Noetherian; applying the same argument to U^op proves left Noetherianity.


## 3. Symbol-denominator localization

Fix an arbitrary prime ideal p of G, not necessarily homogeneous, and set

    S_p = {s in U : s != 0 and sigma(s) notin p}.

Lemma 1 makes S_p multiplicative. It contains 1 and not 0.

### Lemma 3: the right Ore condition

For c in U and s in S_p, there are t in S_p and b in U such that ct=sb.

Proof. Write d=deg(s) and A=cU+sU. Repeatedly commuting s past a remainder gives, for each N>=0,

    c s^N = r_N + s beta_N,
    r_N in A intersect F_{deg(c)+N(d-1)}.                 (3.1)

For c=0 the assertion is immediate; otherwise this follows by induction from r_0=c and

    r_{N+1}=r_N s-s r_N,
    beta_{N+1}=r_N+beta_N s.

Choose the generators x_i,k_i from Lemma 2 for A and write x_i=cW_i+sV_i. Set E=sum_i deg(W_i), assigning degree 0 to a zero W_i; put N=deg(c)+E+1. Decompose r_N=sum_i x_i v_i with

    v_i in F_{deg(c)+N(d-1)-k_i}.

Then r_N=cw+s beta', where w=sum_i W_i v_i. Every summand lies in F_{Nd-1}, because

    deg(W_i)+deg(c)+N(d-1)-k_i <= Nd-1.

Thus w lies in F_{Nd-1}. Set t=s^N-w. Its degree-Nd symbol is sigma(s)^N, so t is nonzero and sigma(t)=sigma(s)^N avoids p. Equation (3.1) gives ct=s(beta_N+beta').

Important edge case: if d=0, the bound on w is F_{-1}=0, hence w=0. The argument still works and requires no inversion of all F_0 elements.

If c also belongs to S_p then b can be taken in S_p: ct=sb is nonzero and its symbol avoids p, so primality and sigma(ct)=sigma(s)sigma(b) force sigma(b) notin p.


Since U is a domain, the right Ore localization T=US_p^{-1} exists injectively. Every x in T is a right fraction a s^{-1}, and denominators in S_p are two-sided units. Finite lists of fractions have a common right denominator. A right ideal extends to IT, and

    a in U and a in IT  iff  exists s in S_p with as in I. (3.2)

Here U is identified with its image in T. To prove (3.2), write a as a finite sum of terms i_j t_j, clear a common right denominator of all t_j, and use injectivity. Conversely as in I immediately gives a=(as)s^{-1} in IT.


## 4. Negative relative degree and finite Nakayama elimination

For m in Z let L_m be the set of fractions y for which ys=a with s in S_p and a in F_{deg(s)+m}. This definition does not require asserting a well-defined degree function on every fraction. It has the following sufficient properties:

    L_m+L_m subset L_m;   L_m L_n subset L_{m+n};
    L_m subset L_n if m<=n;  -L_m=L_m;  1 in L_0.

For addition, choose s_1 u=s_2 v with u,v in S_p, and write the numerator as a_1u+a_2v. Additivity of degree on nonzero products shows both terms satisfy the required bound relative to the common denominator.

For multiplication, write ys=a and zt=b. If b=0 it is immediate. Otherwise choose s' in S_p and b' with bs'=sb'. Then

    (yz)(ts')=ab',
    deg(b)+deg(s')=deg(s)+deg(b').

The required bound for ab' follows from the bounds for a and b. This checks multiplication order explicitly.

### Lemma 4: 1 minus a negative fraction has an inverse of nonpositive degree

If y in L_{-1}, write ys=a with deg(a)<deg(s), allowing a=0. Then s-a has the same nonzero principal symbol as s, so s-a belongs to S_p, and

    (1-y) s = s-a,
    (1-y)^{-1}=s(s-a)^{-1} in L_0.                       (4.1)

When deg(s)=0, a lies in F_{-1}=0, so y=0. There is therefore no missing degree-zero invertibility assertion.

### Lemma 5: finite Nakayama elimination

Suppose finitely many elements xi_1,...,xi_m of a right T-module satisfy

    xi_j = sum_i xi_i z_ij,     z_ij in L_{-1}.           (4.2)

Then all xi_i vanish. To prove this directly, solve the last relation as

    xi_m=sum_{i<m} xi_i z_im (1-z_mm)^{-1}.

Substitute this into the remaining relations. Their new coefficients are

    z_ij + z_im (1-z_mm)^{-1} z_mj,

which remain in L_{-1} by the closure properties. Induct on m. This proof avoids any completion and uses finitely many inversions of the explicit form (4.1).


## 5. Survival of saturated inclusions

### Lemma 6: survival

Let I_1 subset I_2 be right ideals. Assume I_1 is S_p-saturated, meaning as in I_1 and s in S_p imply a in I_1. If some s in S_p satisfies

    sigma(s) J(I_2) subset J(I_1),                       (5.1)

then I_1=I_2.

Proof. Put d=deg(s). For x in I_2 intersect F_m, the homogeneous symbol relation (5.1) provides y in I_1 intersect F_{m+d} such that

    xs-y in I_2 intersect F_{m+d-1}.

For m<0 use x=0. Iterating gives

    xs^N-y_N in I_2 intersect F_{m+N(d-1)}, y_N in I_1.  (5.2)

Choose x_i,k_i as in Lemma 2 for I_2, and take N>max_i k_i. Decompose the remainder in (5.2), with x=x_j and m=k_j, using (2.1). Thus

    x_j s^N = y_j + sum_i x_i v_ij,
    v_ij in F_{k_j+N(d-1)-k_i} subset F_{Nd-1}.          (5.3)

Pass to T/I_1T and multiply (5.3) on the right by s^{-N}. The images xi_j of x_j satisfy (4.2) with z_ij=v_ij s^{-N} in L_{-1}. Lemma 5 gives xi_j=0. By denominator clearing (3.2), some t in S_p has x_jt in I_1. Saturation gives x_j in I_1. Since the x_j generate I_2, equality follows.

All powers and multipliers are on the displayed right side. In particular no invalid inference from eh=0 to (eG)h=0 occurs.


## 6. Detection and finite length at minimal support primes

### Lemma 7: support detection

For every right ideal I,

    IT=T  iff  J(I) is not contained in p.               (6.1)

Indeed IT=T iff I meets S_p by common denominator clearing. Such an intersection implies J(I) is not contained in p. Conversely, if the homogeneous ideal J(I) is not contained in p, it has a homogeneous element g outside p: otherwise every homogeneous component of every element would belong to p. Lift g to u in I. Since g!=0, u has principal symbol g, so u belongs to S_p.

The argument works for nonhomogeneous p. It does not assume minimal primes are homogeneous.


### Lemma 8: strict pullback of local submodules

For a right T-submodule W of T/IT define

    I_W={a in U : the image of a in T/IT belongs to W}.

Then I is contained in I_W and I_W is S_p-saturated, since elements of S_p act invertibly on the right. The map W -> I_W is strictly order preserving: each fraction a s^{-1} has image in W iff the image of a lies in W. Consequently I_W determines W.


### Lemma 9: finite length at a minimal prime

Suppose p is minimal over J=J(I). Then the cyclic right T-module T/IT is both Artinian and Noetherian, hence has finite length.

Proof. The commutative ring A=(G/J)_p is Noetherian and zero-dimensional, hence Artinian. For W as in Lemma 8, map J(I_W) to an ideal Phi(W) of A. This is order preserving. We show that it is strictly order preserving.

Suppose W subset W' and Phi(W)=Phi(W'). Put L=J(I_W) and L'=J(I_W'). Equality after localization and finite generation of L' give a single c notin p such that cL' is contained in L. Explicitly, clear a denominator for each of finitely many generators of L', and multiply the finitely many denominators. Since J is contained in L, computations in G/J give the same containment in G.

The annihilator ideal (L:L')={c : cL' subset L} is homogeneous. To check this without citing a graded theorem, write c=sum_n c_n. For homogeneous g in L', every component c_ng of cg belongs to homogeneous L, and then sum over the homogeneous components of an arbitrary g. Thus each c_n also belongs to (L:L'). Some c_n lies outside p, since c notin p. Lift this nonzero homogeneous c_n to an s in U; then s belongs to S_p and sigma(s)L' is contained in L.

Lemma 6 applied to the saturated inclusion I_W subset I_W' forces equality. Lemma 8 forces W=W'. Therefore Phi is strictly order preserving. Any strictly ascending or descending chain of submodules gives a strict chain of ideals in Artinian Noetherian A, so both chain conditions hold for T/IT.

No finite-dimensionality of A over k is required: an Artinian ring can be infinite-dimensional over k. No identification of gr(T) with G_p is needed.


## 7. Domain, simplicity and nondivision

### Lemma 10: local ring properties

T is a domain because it is a localization of the domain U at nonzero Ore denominators. If U is simple, so is T: a nonzero two-sided ideal K of T contains a nonzero fraction as^{-1}, hence contains its nonzero numerator a; its contraction to U is a nonzero two-sided ideal, hence contains 1.

If d!=0 belongs to I and J(I) is contained in p, then d is not a unit of T. Otherwise write d^{-1}=as^{-1}; then s=da belongs to I intersect S_p, contradicting (6.1). Thus the local rings used at support primes containing such a d are simple domains which are not division rings. This is the exact nondivision condition available to later source selection.


## 8. Terminal extraction without connectedness

If J(I)=G, its degree-zero piece contains the graded unit. Lift that unit to x in I intersect F_0. Since the degree-zero symbol map is injective and takes 1 to 1, x=1. Thus I=U.

This uses F_{-1}=0, not F_0=k. The proof does not try to invert a nonscalar degree-zero element. In fact the stronger fact follows by the same descending-symbol argument: for right ideals I subset J, equality J(I)=J(J) implies I=J.
