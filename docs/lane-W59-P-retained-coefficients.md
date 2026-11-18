# Prescribed generators at polynomial coefficient divisors

Let \(B\) be a commutative principal ideal domain with fraction field
\(K\), put \(C=B[X]\), and suppose a lattice \(G=\mathbb Z^r\),
\(r\ge1\), acts by automorphisms of \(C\) preserving \(B\). Let
\(R=C*G\) be a simple crossed product, with basis units \(u_h\),
\(u_h b=\sigma_h(b)u_h\), and unit cocycle. All right modules are
unital. A nonconstant \(p\in C\) is called aperiodic over \(K\) here
if it is irreducible in \(K[X]\) and no nonzero \(h\in G\) fixes the
ideal \(pK[X]\).

**Theorem.** Suppose \(d\ne0\) is a product of elements of \(B\setminus0\)
and polynomials aperiodic over \(K\), with a unit allowed. Then for
every \(f\in R\) and every \(0\ne t\in R\), there is \(H\in R\) with
\[
                            R=dR+(f+Ht)R.                               \tag{1}
\]
In the [surface order with all stabilizer lines](lane-W59-F-one-coefficient-all-slopes.md),
this holds for **every** nonzero polynomial coefficient \(d\in B[X]\),
including the exhibited prime \(X\).

*Proof.* Retain one coefficient at an isolated exponent while changing
the multiplier. It gives a common nonzero annihilator in \(B\) for all
the interpolated quotients. Its finitely many prime factors allow a
Chinese remainder choice between two multipliers.

A nonzero prime \(P\) of \(B\) has an infinite \(G\)-orbit. Otherwise
the nonzero product of its translates would extend to a proper nonzero
invariant ideal of \(B[X]\), contradicting simplicity. Thus the
stabilizer \(G_P\) has rank less than \(r\), and an integral nonzero
character kills it.

We use the following consequence of a monic relation. For finitely
many prime orbits of \(B\), choose one such character for each, oriented
positive on a common lattice vector \(w\). The
[highest-term construction, equation (2)](lane-W58-G-prime-stabilizers.md)
applies to the given simple ring, including when the coefficient action
has a kernel: the construction uses simplicity, the right Ore property
and the ascending chain condition. Starting at any \(H_0\), it yields
\(H_1\) such that \(dR+(f+H_1t)R\) contains a monic for each character.
The support of each correction can in addition be made arbitrarily low
in one auxiliary character positive on \(w\). Thus a specified coefficient
of \(f+H_0t\) can be kept. If a nonzero vector \(v\) in a right module
has finite nonempty support on one of these \(B\)-prime orbits and is killed by
this ideal, localize at a prime of maximum character height in its support.
The leading term \(v\) survives and every lower term vanishes by right
support transport. This works over \(B\) because homogeneous elements
normalize its scalars and \(B[X]\) commutes with \(B\).
[Prime support and sign](lane-W58-G-prime-stabilizers.md)

First take \(d\in B\setminus0\). The class of one modulo the corrected
ideal is killed by \(d\), so its nonempty support, if any, lies among
the finitely many primes dividing \(d\). The monic argument applied
on each such orbit forces the class to vanish.

Now let \(d=p\) be aperiodic over \(K\). Fix an initial \(H_0\) such
that \(g_0=f+H_0t\) has at least one coefficient \(c_j\) at exponent
\(j\) not divisible by \(p\) over \(K[X]\). Such a choice exists:
otherwise \(Rt\) would lie in the proper right ideal \(p(K[X]*G)\)
by subtraction, contradicting \(RtR=R\).

For any finite exponent set \(F\) containing the support of \(g_0\)
and any \(g\) supported in \(F\) with that same coefficient \(c_j\),
the ideal \(pR+gR\) contains one fixed nonzero \(b_F\in B\). Indeed
multiply \(g\) on the right by
\[
                      \left(\prod_{k\in F\setminus\{j\}}
                                    \sigma_{-k}(p)\right)u_j^{-1}.       \tag{2}
\]
Every off-diagonal term lies in \(pR\). The surviving coefficient
is \(c_j\prod_{k\ne j}\sigma_{j-k}(p)\). This is coprime to \(p\)
in \(K[X]\) by aperiodicity. Clearing denominators of a polynomial
Bézout identity gives the same \(b_F\ne0\) for all such \(g\).

Use (2) first with \(F=\operatorname{supp}(g_0)\), giving \(b_0\).
Take \(H_1\) as above for all prime orbits meeting the support of
\(B/b_0 B\), keeping \(c_j\) by requiring all new terms to lie strictly
below its auxiliary degree. For
\[
                      H=H_0+\lambda(H_1-H_0),\qquad \lambda\in B,        \tag{3}
\]
the possible supports of \(f+Ht\) lie in one finite set \(F\) and
the coefficient at \(j\) remains \(c_j\). Thus \(b_F\) from (2) is
independent of \(\lambda\). For each prime dividing \(b_F\), impose
\(\lambda=1\) modulo that prime if its orbit contains a prime dividing
\(b_0\), and \(\lambda=0\) otherwise. These finitely many conditions
have a simultaneous solution in \(B\).

If the ideal in (1) were proper, choose a simple quotient with
nonzero vector \(v\) the image of one. Then \(vb_F=0\).
The module is the direct sum of its subspaces killed by individual
primes on a single \(G\)-orbit: \(vB\) contains a nonzero vector
killed by a prime divisor of \(b_F\), and its \(R\)-span generates
the simple module. Coefficients preserve the weight and homogeneous
units translate it. Distinct primes are comaximal, giving a direct
sum. Thus \(v\) has finitely many weights on this orbit, each dividing
\(b_F\). If the orbit misses the primes of \(b_0\), then \(v\lambda=0\).
Equation (3) yields \(vg_0=0\), forcing \(vb_0=0\) though \(b_0\)
acts invertibly on all these weights. Otherwise \(v\lambda=v\),
giving \(v(f+H_1t)=0\). Its orbit monic gives the contradiction.
This proves (1) for the single factor.

For products, (1) at a divisor \(a\) says that in \(R/aR\) every
offset \(y\) and nonzero tail \(t\) admit a generator \(y+ut\).
This property is closed under extensions of finitely generated torsion
modules in a right Ore domain: lift a generator \(z=y+ut\) of the
quotient, choose \(b\ne0\) killing it as a vector in the whole module,
and generate the submodule by \(ktb\) there using the zero offset.
Then \((z+kt)b=ktb\) recovers the submodule and \(z+kt\) generates
the quotient. In \(R/abR\) the submodule \(aR/abR\) is isomorphic
to \(R/bR\) by left multiplication, with quotient \(R/aR\).
This proves the product assertion. [Extension calculation](cyclic-critical-reduction-2026-10-31.md)

In the specified surface, \(B[X]\) is factorial by Gauss's lemma.
A nonconstant primitive irreducible becomes irreducible over \(K\).
If its ideal there were fixed by \(h\ne0\), its monic normalization
would itself be fixed, since \(X\) is translated. The fixed field of
this shift in \(K(X)\) is \(\mathbb F_5\), excluding a nonconstant
fixed polynomial. All coefficient divisors therefore qualify.
