# Stafford identities with centrally finite domain symbols

This strengthens the commutative-symbol [Theorem 1](proof.md). Its proof
constructs the localizations and finite-length tests, then uses the same
ring-theoretic source selection and two-call descent. It introduces no
cyclicity, generation or source-selection assumption. The formal library
currently represents the commutative-symbol case only.

## Exact theorem

Let k be an infinite central field in a nonzero simple unital k-algebra U. Give U an exhaustive increasing nonnegative multiplicative filtration by k-subspaces with 1 in F_0. Suppose the actual associated graded ring G is a domain, possibly noncommutative, and is a finite module over a graded central commutative Noetherian subring Z_0 of finite Krull dimension. Then for every d,a nonzero and B in U there are H,R,S with

    1=dR+(B+Ha)dS.

The opposite conclusion follows by the opposite filtration. No finite-dimensional pieces, connectedness or characteristic-zero assumption is needed in this abstract theorem.

The proof below verifies every localization/support input of the descent producer in the noncommutative-symbol situation. It does not assume S1, cyclic torsion, two-generation or a finite-test solution in its premises.

## 1. Replace the supplied central algebra by the full center

Put Z=Z(G). Since Z_0 is central and G is finite over Noetherian Z_0, the Z_0-submodule Z of G is finite. Hence Z is a commutative Noetherian ring, integral and finite over Z_0, and has the same finite Krull dimension. G is still finite over Z: the original Z_0-generators suffice. The center is graded, since commuting a sum of homogeneous components with a homogeneous element forces each homogeneous commutator to vanish separately. Thus Z is a graded commutative domain.

Using the full center is a precise repair, not an integral-closedness assumption. If a,b are in G, a is nonzero central, and ab is central, then a[b,g]=0 for every g, and the domain condition makes b central. This cancellation fact is used below. It can fail to put b in a smaller chosen Z_0.

## 2. Good filtrations and central-symbol Ore denominators

The domain condition on G gives U a domain, additive degrees and multiplicative principal symbols, with no commutativity needed. Every right ideal of G is finite over Z and hence finitely generated as a right G-module. Choosing homogeneous right-G generators and lifting them proves exactly the good-filtration formula

    u=sum_i x_i v_i,  v_i in F_{n-deg x_i}, for u in I intersect F_n.

The same proof in the opposite ring gives bilateral Noetherianity of U. Importantly, the lifted generators need not have central symbols.

We also need the full right Ore condition on U, separately from the central-symbol denominator sets below. Here is the elementary Noetherian-domain proof. If a,b are nonzero and aU intersect bU=0, the right ideals b^i aU, i>=0, form an independent family. Indeed, in any relation sum_{i=0}^m b^i a r_i=0, the first summand a r_0 lies in aU intersect bU, so it vanishes and r_0=0. Cancel the nonzero b from the remaining relation and iterate. Every r_i is zero. The strictly increasing finite direct sums of these nonzero right ideals contradict right Noetherianity. Thus aU intersect bU is nonzero. A nonzero element of the intersection supplies a t=b c with t,c nonzero, proving the right Ore condition for all nonzero denominators. Applying the same proof to U^op gives the left Ore condition. In particular the descent input FdL=dC with L nonzero is available. Unlike the commutative-symbol case, it cannot be obtained simply by taking p=0 below, because S_0 need not contain every nonzero element.

For p in Spec Z set

    S_p={s in U: s!=0 and sigma(s) belongs to Z minus p}.

This set is multiplicative. If s belongs to S_p then [s,F_m] is contained in F_{deg s+m-1}, because sigma(s) is central in G. The Ore construction from [the commutative-symbol engine](proof-filtered.md), Lemma 3, therefore applies verbatim: for arbitrary c and s in S_p use A=cU+sU, its good generators and repeated commutation with this s to obtain

    c t=s b,  t=s^N-w, w in F_{N deg s-1}.

Here sigma(t)=sigma(s)^N lies in Z minus p, so t belongs to S_p. This proves the right Ore condition without claiming that arbitrary symbols commute. In degree zero the error w vanishes exactly as before.

If c is also in S_p, then b is nonzero and sigma(s)sigma(b)=sigma(c)sigma(t). The right-hand side is central, so full-center cancellation from Section 1 makes sigma(b) central. Primality of p then makes sigma(b) avoid p. Consequently b belongs to S_p. This proves the stronger common-denominator property used by the relative-degree addition argument.

Thus T_p=U S_p^{-1} is an actual injective right fraction domain. Because U is simple, T_p is simple by contraction of a nonzero numerator. Common denominators and the right-ideal extension/contraction criterion remain valid.

## 3. Negative-degree elimination and survival

Define L_m in T_p by y s in F_{deg s+m} for some s in S_p. The addition and multiplication proofs in [the commutative-symbol engine](proof-filtered.md) use only common right denominators, additive degrees and the Ore equation, all supplied above. Hence L_m L_n is contained in L_{m+n}, and the remaining additive/monotone properties hold.

For y=a s^{-1} in L_{-1}, s-a has the same principal symbol as s, so it belongs to S_p, and

    (1-y)^{-1}=s(s-a)^{-1} belongs to L_0.

The finite Gaussian/Nakayama elimination proof therefore remains valid exactly as written.

For right ideals I_1 subset I_2, with I_1 S_p-saturated, suppose a homogeneous z in Z minus p satisfies z gr(I_2) subset gr(I_1). Lift z to s in S_p. Since z is central, the principal symbol of xs equals sigma(x)z=z sigma(x), and the survival iteration xs^N-y_N has the same decreasing-order bound as in the commutative proof. Good-filtration generators and the preceding finite elimination yield I_1=I_2. This is the only position where the symbol containment is converted to multiplication by a lift, and centrality supplies exactly the required equality.

## 4. Concrete central support and exact detection

For a right ideal I of U define

    M_I=G/gr(I),  X(I)=Supp_Z M_I=V(ann_Z M_I).

The quotient is a finite Z-module, so this is a genuine closed subset of the Noetherian finite-dimensional space Spec Z. If I subset I', then X(I') is contained in X(I). No two-sided ideal structure on gr(I) is asserted.

For every p one has

    I T_p=T_p iff p is not in X(I).                       (D)

If the left side holds, I meets S_p. Its central symbol z lies in gr(I) and is a unit in Z_p. Since gr(I) is a right ideal and z is central, zG is contained in gr(I), hence M_I localizes to zero.

Conversely if (M_I)_p=0, finite Z-generation supplies c in Z minus p annihilating M_I. The annihilator is homogeneous: test c on homogeneous classes, then separate degrees. Some homogeneous component z of c still avoids p and annihilates M_I. In particular z belongs to gr(I). Lift z to s in I with principal symbol z; then s belongs to S_p and makes I T_p=T_p. This proves (D) with arbitrary, not necessarily homogeneous, p.

Also X(I) empty implies M_I=0, since a nonzero finite module has a maximal ideal in its support. Hence gr(I)=G and degree-zero lifting gives 1 in I. This replaces the terminal extraction input.

## 5. Minimal central support gives finite length: producer proof

Let p be minimal in X(I). The Z_p-module A=(M_I)_p is finite and supported only at the maximal ideal pZ_p. Its annihilator quotient is zero-dimensional Noetherian and therefore Artinian; consequently A has finite length over Z_p.

For a T_p-submodule W of T_p/I T_p let K_W be its pullback to U. These are S_p-saturated right ideals, and strict inclusions of W give strict inclusions of K_W by numerator clearing. Assign

    Phi(W)=(gr(K_W)/gr(I))_p subset A.

This is a submodule assignment, not an ideal assignment, since G need not be commutative. It is monotone. Suppose W subset W' and Phi(W)=Phi(W'). Finite Z-generation of gr(K_W') gives c in Z minus p with c gr(K_W') subset gr(K_W). The central colon ideal of such c is homogeneous by the same degree-component argument, so choose a homogeneous z outside p with this property. Section 3 survival gives K_W=K_W', hence W=W'. Thus Phi preserves strictness of chains.

Both ascending and descending chains of T_p-submodules yield strict chains of submodules of the finite-length Z_p-module A. It follows that T_p/I T_p has finite length. This is derived from an explicit finite central module; it is not a premise that all desired local tests are finite.

If d nonzero belongs to I and p belongs to X(I), d is a nonunit in T_p: otherwise I T_p=T_p contrary to (D). Thus every support test used in source descent has a simple nondivision domain as its actual fraction ring.

## 6. The descent induction uses only these supports

Let N=dim Z and delta(I)=dim X(I), with delta(U)=-infinity. Every support is closed and has finitely many minimal primes. All local finite-length/source-selection lemmas are ring-theoretic and therefore apply to the T_p just produced.

For FdL=dC, d_1=dL, and the colon right ideal J in [source descent](proof-source-descent.md), Section 6,, its exact local certificate calculation proves

    X(J) subset X(I_d(F)) union X(I_{d_1}(G_0)).

Indeed at a prime outside both right-hand supports, (D) gives the two local unit certificates. Their explicitly computed coefficients yield, after common-denominator clearing, s in J intersect S_p, contradicting p in X(J). This uses no commutative multiplication in G.

In the two-call induction, eliminating all minimal primes of X(J) makes X(I_d(F')) a closed subset of X(J) avoiding its generic points. Appending a smaller minimal prime to any remaining chain proves delta(I_d(F'))+1<=delta(J). The carried finite tests and activated pencils are unchanged. N+1 rounds force empty support and terminal extraction from Section 4. Thus every input of the existing affine-source descent has been constructed.

## 7. Concrete strictness and limitations

Let D be a division algebra finite-dimensional over its infinite center k, and take U=A_n(D) in characteristic zero, with the Weyl variables commuting with D. Its Bernstein symbols are G=D[x_1,...,x_n,xi_1,...,xi_n], a domain finite over the central polynomial ring. Simplicity follows directly: repeated commutators with Weyl coordinates reduce a minimum-degree nonzero ideal element to D, whose nonzero elements are units. If D is noncommutative, U contains noncommuting units. In any nonnegative filtration with domain symbols all units have degree zero, so F_0 contains those noncommuting units. A commutative associated graded domain would force F_0 itself commutative, impossible. Thus this central-finite theorem genuinely crosses beyond all commutative-symbol filtrations. Example: D the real Hamilton quaternions.

This result does not reach generic quantum tori: their full center is k and they are infinite-dimensional over it. It does not remove domain symbols. Its relation to prior PI-symbol filtered-ring and module-generation theorems remains a literature comparison obligation.

## 8. Exact obstruction to naive quantum prime localization

In T=k[x^{+-1}][y^{+-1};sigma], sigma(x)=qx, q of infinite order, let p=(x-1) in C=k[x^{+-1}] and S=C minus p. This S is NOT a right Ore set in T.

Choose s=x-q^{-1} in S. If y t=s b for t in S and b in T, normal forms force b=c y with c in C and sigma(t)=s c. Hence t=sigma^{-1}(s)sigma^{-1}(c)=q^{-1}(x-1)sigma^{-1}(c), contradicting t notin p. Therefore the ordinary coefficient point p has no fraction localization of the required kind.

This obstruction is already present in one quantum pair. Replacing commutative symbol support by ordinary coefficient prime support cannot work verbatim: the multiplicative action moves the support points, and their complements are not Ore. Orbit-saturating denominators changes the support geometry and needs a separate detection/survival theorem. Merely invoking atom spectra or exact-category dimensions does not construct those actual source-preserving localizations.
