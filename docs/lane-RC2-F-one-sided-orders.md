# An obstruction to simple extensions of one-sided idealizer orders

## Scope and notation

All rings have an identity unless explicitly described as nonunital, and
endomorphisms preserve the identity. Products of additive subgroups mean
finite sums of products. A regular element is a
non-zero-divisor on both sides. For a right ideal \(I\) of a ring \(A\), its
left idealizer is

\[
                 T=\{a\in A:aI\subseteq I\}.
\]

This note excludes a construction of a terminal counterexample: start with
a right Noetherian idealizer which is not left Noetherian, and try to make it
simple by adjoining differential or automorphism variables. The obstruction
is a proper idempotent ideal which these operations cannot remove. It does
not assert that every simple right Noetherian ring is left Noetherian.

## 1. The ideal which every extension preserves

**Theorem 1.** Let \(A\) be simple, and let \(I\ne A\) be a right ideal
containing a regular element \(c\). Let \(T\) be its left idealizer.

1. The nonunital ring \(I\) is simple and noncommutative, and \(I^2=I\).
   It is the unique minimal nonzero two-sided ideal of \(T\).
2. Every automorphism of \(T\) preserves \(I\). If \(T/I\) is commutative,
   every endomorphism of \(T\) sends \(I\) into \(I\).
3. If an endomorphism \(\sigma:T\to T\) sends \(I\) into \(I\), every
   \(\sigma\)-derivation \(\delta:T\to T\) sends \(I\) into \(I\).
   Here the convention is
   \[
       \delta(ab)=\sigma(a)\delta(b)+\delta(a)b.
   \]

*Proof.* We use fullness in \(A\) to show that \(I\), although proper in
\(T\), has no smaller nonzero ideal.

The subgroup \(AI\) is a nonzero two-sided ideal of \(A\), so \(AI=A\).
Since \(IA=I\), associativity gives

\[
                         I^2=(IA)I=I(AI)=I.                         \tag{1}
\]

For any \(0\ne z\in I\), regularity of \(c\) gives \(zc\ne0\), hence
\(A(zc)A=A\). Multiplication on the left by \(I\) gives

\[
               I=IAzcA=IzcA\subseteq IzI\subseteq I.               \tag{2}
\]

Thus \(IzI=I\), proving simplicity of \(I\) as a nonunital ring.
If \(J\ne0\) is a two-sided ideal of \(T\), take \(0\ne j\in J\).
Then \(0\ne jc\in J\cap I\), and (2) implies \(I\subseteq J\).
The ideal \(I\) is proper in \(T\), since \(1\notin I\).

If \(I\) were commutative, its elements \(c\) and \(ca\), for arbitrary
\(a\in A\), would give \(c^2a=cac\). Cancellation on the left gives
\(ca=ac\). Thus \(c\) would be a nonzero central element of a simple ring,
and hence a unit. This contradicts \(c\in I\ne A\).

Automorphisms preserve the unique minimal nonzero ideal. Suppose now that
\(T/I\) is commutative and \(\sigma\) is any endomorphism. The composite

\[
                  I\longrightarrow T\xrightarrow{\sigma}T
                    \longrightarrow T/I
\]

has a two-sided ideal of the simple nonunital ring \(I\) as its kernel.
An injective composite would embed the noncommutative ring \(I\) in a
commutative ring. Therefore this composite is zero, proving
\(\sigma(I)\subseteq I\).

Finally write \(i\in I\) as \(i=\sum u_jv_j\), with \(u_j,v_j\in I\),
using (1). Then

\[
       \delta(i)=\sum_j\bigl(\sigma(u_j)\delta(v_j)
                                  +\delta(u_j)v_j\bigr)\in I.       \tag{3}
\]

This proves the last assertion. \(\square\)

The same proof works for any unital intermediate subring between \(I\)
and its left idealizer. No Noetherian hypothesis occurs in Theorem 1.

**Corollary 2.** Under the hypotheses of Theorem 1, let \(\sigma\) be an
automorphism of \(T\), and let \(\delta\) be a \(\sigma\)-derivation.
The Ore extension

\[
                   E=T[x;\sigma,\delta],\qquad
                   xt=\sigma(t)x+\delta(t),                         \tag{4}
\]

is not simple. Neither is \(T[x,x^{-1};\sigma]\). If \(T/I\) is
commutative, the assertion for (4) holds for every endomorphism
\(\sigma\), including nonsurjective endomorphisms.

*Proof.* Theorem 1 makes the coefficient subspace

\[
                           J=\bigoplus_{n\ge0}Ix^n                 \tag{5}
\]

a two-sided ideal of \(E\). Its quotient is the nonzero Ore polynomial
ring over \(T/I\), so \(J\ne E\); its constant coefficients contain
\(I\ne0\). In the Laurent case use \(\bigoplus_{n\in\mathbb Z}Ix^n\),
with \(\sigma(I)=I\). Both ideals are idempotent: express each coefficient
as a sum of products in \(I^2=I\). \(\square\)

**Corollary 3.** No finite tower of differential polynomial extensions
starting at \(T\) is simple, even when later derivations do not preserve
the original coefficient subring \(T\).

*Proof.* A derivation of any ring preserves every idempotent two-sided
ideal, by (3) with \(\sigma=1\). At each stage the extension of the
preceding ideal is nonzero, proper and idempotent by (5). Induction gives
the assertion. The same induction permits an Ore automorphism at a stage
whenever it preserves the inherited ideal. \(\square\)

The assertion about arbitrary automorphisms is only at the original
idealizer, where the ideal is the unique minimal nonzero ideal. No such
uniqueness is claimed after adjoining a polynomial variable.

## 2. The right Noetherian idealizer in the second Weyl algebra

Let \(k\) be a field of characteristic zero. Set

\[
 A=A_2(k)=k\langle p_1,p_2,q_1,q_2\rangle,
 \qquad [p_i,q_j]=\delta_{ij},\quad [p_i,p_j]=[q_i,q_j]=0,
 \qquad I=q_1A+q_2A.                                                 \tag{6}
\]

Resco's Theorem 2, printed p. 593, states that the idealizer \(T\) of \(I\)
is an affine domain which is right Noetherian and not left Noetherian.
This source is used only for the one-sided Noetherianity of the example;
the extension obstruction is proved above.
[Resco, *Affine domains of finite Gelfand--Kirillov dimension which are
right, but not left, noetherian*, Bull. London Math. Soc. 16 (1984),
590--594, Theorem 2](https://doi.org/10.1112/blms/16.6.590).
[Original article text](https://citeseerx.ist.psu.edu/document?doi=0e351d118e86bbc122dc26790fdae18eb62881c4&repid=rep1&type=pdf).

In this example \(T=k+I\), so the endomorphism version of Corollary 2
applies. To see the equality directly, give \(F=k[z_1,z_2]\) a right
\(A\)-action by letting \(p_i\) multiply by \(z_i\), and letting \(q_i\)
differentiate with respect to \(z_i\). These operators obey exactly the
displayed right-module commutator convention. The map \(a\mapsto1\cdot a\)
identifies \(A/I\) with \(F\), by normal ordering with the \(q_i\) on the
left. An element \(a\in A\) belongs to \(T\) precisely when its image
\(1\cdot a\) is killed by \(q_1,q_2\). In characteristic zero these common
constants are exactly \(k\), giving \(T=k+I\).

The ideal \(I\) is nonzero and proper, and contains the regular element
\(q_1\), since \(A_2(k)\) is a simple domain. Consequently no choice of
endomorphism and skew derivation makes \(T[x;\sigma,\delta]\) a simple
ring. No choice of finitely many successive ordinary derivations makes a
simple differential tower. These conclusions precede any test of the
affine identity or of critical quotients.

## 3. Integral and fractional enlargements

Adjoining elements of the original simple order does not yield a new
simple intermediate order.

**Proposition 4.** Let \(A\) be any unital ring and \(S\subseteq A\) a
unital simple subring containing a nonzero right ideal \(I\) of \(A\).
Then \(S=A\).

*Proof.* Use the conductor to force \(1A\subseteq S\). The right conductor

\[
                        C=\{s\in S:sA\subseteq S\}
\]

is a two-sided ideal of \(S\): for \(s\in S,c\in C\), both
\((sc)A\subseteq S\) and \((cs)A\subseteq cA\subseteq S\).
It contains \(I\), hence \(C=S\) by simplicity. Thus \(1\in C\), which
says \(A\subseteq S\). \(\square\)

For fractional enlargements the existing order transfer theorem gives a
different exclusion. Write \(G(A)\) for the full affine identity

\[
     \forall\ d\text{ regular},\ a\ne0,\ B\quad
       \exists\ H,U,V\qquad 1=dU+(B+Ha)dV.                           \tag{7}
\]

**Corollary 5.** Let \(A\) be a simple right Noetherian domain satisfying
\(G(A)\). Suppose a unital simple right Noetherian subring
\(S\subseteq Q(A)\) contains a nonzero right ideal \(I\) of \(A\).
Then \(G(S)\) holds. In particular, any simple right Noetherian
localization of an idealizer of such an \(I\), embedded in \(Q(A)\),
satisfies (7).

*Proof.* Use \(cA\subseteq S\) as the input to the rectangular transfer
theorem. Choose \(0\ne c\in I\). Then \(0\ne cA\subseteq I\subseteq S\).
Apply the [rectangular order transfer theorem](lane-W45-F-fractional-inputs.md)
with \(p=c\), \(q=1\) and the common fraction division ring \(Q(A)\).
The reverse inclusion required there is simply \(Sc\subseteq Q(A)\).
Thus \(G(A)\) implies \(G(S)\). \(\square\)

For (6), \(G(A_2(k))\) is the established Weyl case. Hence localizing the
one-sided idealizer inside the Weyl division ring cannot produce the
required counterexample if the resulting ring is simple and right
Noetherian. This conclusion uses the proved transfer theorem; simplicity
of an arbitrary localization is not assumed or claimed.

The precise repair still available is to leave these operations: a proposed
simple extension must destroy the inherited ideal through a construction
not covered by Corollaries 2--3, and a proposed simple fractional order
must avoid the positive-order inclusion in Corollary 5. Neither exclusion
rules out arbitrary simple right Noetherian orders with one-sided
asymmetry.
