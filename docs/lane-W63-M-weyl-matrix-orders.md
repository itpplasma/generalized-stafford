# Matrix order transfer to the first Weyl algebra

Let \(W=\mathbb Q\langle x,\partial\rangle/(\partial x-x\partial-1)\).
Let \(A\) be a nonzero simple ring strongly graded by a finitely
generated abelian group, with neutral ring finite over its Noetherian
centre. Write \(Q(A)\) for its classical quotient ring. There is no
intermediate ring
\[
                 A\subseteq E\subseteq Q(A),\qquad
                        E\text{ Morita equivalent to }W.                \tag{1}
\]
All inclusions are unital. In particular no such \(A\), in any
matrix size or common division overring, supplies the rectangular
[order transfer, equation (2)](lane-W45-F-fractional-inputs.md)
to \(W\). The affine Stafford identity holds in both classes.
[Abelian grading theorem](lane-W62-A-finite-central-neutral.md) ·
[Weyl result and fixed-tail deduction](lane-W62-W-weyl-suborders.md)

*Proof.* A projective Weyl module in (1) supplies two integral
matrix coefficients at a rational primitive idempotent. They bound
the Bernstein degrees on the coefficient curve. Its translation
action splits the neutral order integrally and produces a graded
domain corner, to which the scalar obstruction applies.

**The module and the grading.** In (1), write
\(E=\operatorname{End}_W(P)\) for a finitely generated projective
generator \(P_W\). Put \(D=Q(W)\). Then
\[
            Q(A)=Q(E)=\operatorname{End}_D(P\otimes_W D).              \tag{2}
\]
For the first equality a singular matrix in \(Q(A)\) kills a nonzero
element of \(A\) by right clearing, and right fractions of \(A\)
already exhaust \(Q(A)\). For the second, present \(P\) as an
idempotent summand of a finite free module. For a prime right
Noetherian ring \(V\) and nonzero idempotent \(a\), the corner
has quotient \(aQ(V)a\). Indeed for \(z\) in that corner choose
regular \(s\in V\) with \(zs\in V\). For any nonzero
\(j\in aVa\), pick \(0\ne y\in jV\cap sV\) by essentiality,
then \(r\) with \(yra\ne0\) by primality. This element belongs
to \(j(aVa)\), and multiplying by \(z\) on the left leaves
it in \(aVa\). The corner denominator ideal is therefore
essential and contains a regular element. Every regular corner
element is invertible in \(aQ(V)a\) by padding with \(1-a\).
[Corner properties](corner-transfer-torsion-absorption-2026-10-31.md)
A full corner \(eAe\) at any nonzero idempotent of \(A\) inherits
(1) with \(eEe=\operatorname{End}_W(eP)\). Indeed \(eP\ne0\) is
finitely generated projective and its trace is a nonzero two-sided
ideal in the simple ring \(W\), so it is a generator.

Apply the component, commuting-degree and finite-group reductions of
the [finite central theorem](lane-W62-A-finite-central-neutral.md).
These only regroup degrees and take such full corners. After them the
group is a free lattice \(F\) acting faithfully on a commutative
Noetherian domain \(C\) in the neutral centre. The neutral ring \(B\)
is finite and torsion-free over \(C\), and \(B_K\) is central simple
over \(K=\operatorname{Frac} C\). For centrality at the last
finite-subgroup step, a central element of the localized finite
crossed product commutes with the old central field, so only its
neutral term survives by faithfulness. That term is in the old
central field by central simplicity and is fixed by the finite group,
hence is in \(K\). At free rank zero the source is simple Artinian,
forcing \(E=Q(A)=A\) and \(W\) Artinian, impossible. Thus \(F\ne0\).

Invert \(C\setminus\{0\}\) to obtain \(S\) and fix a primitive
idempotent \(e\in B_K\). By the
[generic matrix description, equation (2)](lane-W62-S-strong-lattice-orders.md),
\(S=M_m(\Delta*F)\) with \(\Delta=eB_Ke\) a central division algebra
over \(K\). The idempotent \(e\) has rank one in \(Q(A)\);
use (2) to interpret it as the projector onto a right \(D\)-line.
In a basis on this line identify \(eQ(A)e\) with \(D\).

**Integral matrix coefficients.** Choose \(v\in P\) and
\(\ell\in\operatorname{Hom}_W(P,W)\) with \(ev\ne0\) and
\(\ell e\ne0\). Both choices exist since the vectors and their duals
span after tensoring with \(D\), by finite projectivity. Write
\(\alpha,\beta\in D^\times\) for the coordinates of \(\ell e,ev\)
in the chosen basis and dual. For every \(s\in eQ(A)e\cap A\),
\[
                           \alpha s\beta=\ell(sv)\in W.                 \tag{3}
\]
In particular take \(s=ce\) multiplied by one fixed nonzero
\(b\in C\) clearing \(e\), for all \(c\in C\). Then the embedded
copy of \(C\) in \(D\) satisfies a scalar sandwich, with fixed
factors \(\alpha\) and \((be)\beta\). The neutral identity on this
line is one. All rational scalars belong to \(C\): the inverse of
each nonzero integer is central and neutral and remains fixed
through the reductions.

We recall the Bernstein degree implications of the
[scalar sandwich proof](lane-W62-W-weyl-suborders.md).
Equation (3) on all powers gives nonnegative degrees on \(C\).
Its degree-zero elements lie in \(\mathbb Q\): their sandwiches
lie in a finite dimensional filtered piece of \(W\), and a
degree-zero rational principal symbol algebraic over \(\mathbb Q\)
is constant. Since \(F\) acts faithfully and fixes the rationals,
\(C\ne\mathbb Q\). Choose \(c\in C\) of positive degree.
Every degree-zero symbol of the division algebra \(\Delta\)
centralizing \(c\) is rational by the Poisson bracket and Euler
identity in that proof. Successive subtraction of rational
multiples of powers of a least positive-degree element then proves
\(\Delta\) commutative. Its centre is \(K\), so \(B_K=M_m(K)\).

A generic homogeneous unit in \(eSe=\Delta*F\) realizes each
coefficient action in \(D\) by conjugation. Thus every
\(\sigma_g-1\) lowers Bernstein degree on \(C\). Fix one degree
\(g\) acting nontrivially. The difference argument of the scalar proof gives
\[
                  C=\mathbb Q[t],\qquad \sigma_g(t)=t+1.               \tag{4}
\]
Its only coefficient hypotheses were the scalar sandwich, a
homogeneous unit in the fraction division ring implementing this
action, and transcendence degree at most one. The last follows
since ratios of symbols in equal degrees are rational, giving
dimension at most \(n+1\) through Bernstein degree \(n\).

**The integral neutral order.** In the representation
\(B\subset M_m(K)\) take the lattice \(L=B C^m\subset K^m\).
It is finite free over the principal ideal domain \(C\), of rank
\(m\), and is preserved by \(B\). The inclusion
\(B\subseteq\operatorname{End}_C(L)\) is generically equality, so
its cokernel is killed by a nonzero polynomial. In particular the
fibres \(B/\mathfrak p B\) are simple for all but finitely many
maximal ideals \(\mathfrak p\subset C\). Simplicity of a fibre
is invariant under the grading action: the mutually inverse
degree bimodules descend modulo \(\mathfrak p\) and
\(\sigma_g\mathfrak p\) to inverse equivalences of those two fibres.
Every maximal ideal of \(\mathbb Q[t]\) has infinite orbit under
translation by one: a nonconstant monic polynomial cannot be
periodic in characteristic zero. Thus every fibre is simple.

The natural unital representation of each fibre on
\(L/\mathfrak p L\) is injective by simplicity and is onto by
dimension: \(B\) is finite free of rank \(m^2\). Nakayama for the
finite cokernel gives
\[
                        B=\operatorname{End}_C(L)\cong M_m(C).         \tag{5}
\]
A diagonal matrix idempotent \(f\) of rank one now lies in \(B\).
It is full in degree zero. Inserting \(BfB=B\) between components
shows \(fAf\) strongly \(F\)-graded over \(C\); it is simple as a
full corner and a domain by its generic lattice crossed product.
It has rank one on \(P\otimes_W D\), as in (2). Applying (3)
with \(f\) gives fixed nonzero scalars sandwiching all of \(fAf\)
into \(W\). The [scalar obstruction](lane-W62-W-weyl-suborders.md)
then forces \(fAf=\mathbb Q\), contradicting (4). This rules out
(1). The rectangular transfer proof constructs exactly an intermediate
ring as in (1), so the conclusion is independent of the original
matrix sizes and representations.
