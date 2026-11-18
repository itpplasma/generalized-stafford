# Affine generation from finite central subrings

Task W40-L. Mode: REPAIR. Research base: `cc3a67e`.
The independent review record is maintained in the task ledger.

All rings have the same identity when included in one another. Modules
and ideals are right-sided. Regular means a non-zero-divisor on both
sides. Module-finite means finitely generated as a module. For a
commutative ring, maximal spectra have the induced Zariski topology;
dimension is the supremum of lengths of strict chains of nonempty
irreducible closed subsets. The support of a module consists of primes
at which its localization is nonzero.

## 1. General theorem

Let \(R\ne0\) be simple and right Noetherian. Assume that, for each
regular nonunit \(d\in R\), there are a finite integer \(D_d\ge0\) and a
family \(\mathscr A_d\) of unital subrings \(A\subseteq R\) such that:

1. Every finite subset of \(R\) is contained in some
   \(A\in\mathscr A_d\), and every such \(A\) contains \(d\).
2. Each \(A\) is module-finite over a commutative subring
   \(Z_A\subseteq Z(A)\).
3. For every \(A\in\mathscr A_d\), the space
   \(\operatorname{Max}(Z_A)\cap\operatorname{Supp}_{Z_A}(A/dA)\)
   is Noetherian and
   \[
   \dim\left(\operatorname{Max}(Z_A)\cap
          \operatorname{Supp}_{Z_A}(A/dA)\right)\le D_d.       \tag{1}
   \]

Then for every regular \(d\), every nonzero \(t\), and every
\(f\in R\), there exist \(H,U,V\in R\) such that

\[
                         1=dU+(f+Ht)V.                      \tag{2}
\]

Taking \(f=Bd\) and \(t=ad\) proves the full G3 identity for every
regular \(d\), nonzero \(a\), and prescribed \(B\):
\[
                         1=dU+(B+Ha)dV.
\]
The multiplier
may depend on all inputs. There is no field, centre-size, cocycle,
grading, or tail-rank assumption in this theorem.

The proof converts the asymptotic fullness of \(d\) into arbitrarily
large local surjective capacity for one prescribed family of maps.
The uniform bound (1) lets a central local-to-global theorem select
one map from that same family.

### The two imported results

**Asymptotic fullness.** For every regular \(d\) in a simple right
Noetherian ring and every \(\epsilon>0\), there are positive integers
\(r,b\) and matrices over \(R\) satisfying

\[
              I_r=X(dI_b)Y,\qquad r/b>1-\epsilon.             \tag{3}
\]

This is Proposition 1 of [amplified fullness](lane-W33-F-amplified-fullness.md),
via the asymptotic generator theorem cited there. It has no centre or finite-dimension hypothesis.

**Prescribed-family local-to-global selection.** Let \(Z\) be
commutative, \(A\) a module-finite \(Z\)-algebra, \(M\) a right
\(A\)-module, \(N\) a finite right \(A\)-module, and
\(\mathcal H\subseteq\operatorname{Hom}_A(M,N)\) a
\(Z\)-submodule. Suppose
\(Y=\operatorname{Max}(Z)\cap\operatorname{Supp}_Z(N)\)
is Noetherian and has dimension at most \(D\). If at every
\(\mathfrak q\in Y\) a tuple of \(D+1\) maps from \(\mathcal H\)
gives a surjection
\(M_{\mathfrak q}\to N_{\mathfrak q}^{D+1}\), then
\(\mathcal H\) contains a global surjection \(M\to N\).

This is Baidya, *Surjective and splitting capacities*,
arXiv:1710.06010v2, Definition 1.1 and Theorem 2.4(2)(a), PDF
pp. 4 and 9, with \(L=M\), \(F=G=\mathcal H\), and target
multiplicity one. The primary text uses right modules over the
possibly noncommutative algebra, and explicitly permits a prescribed
submodule of Hom. No projectivity assumption on \(M\) is needed.
Primary source: <https://arxiv.org/pdf/1710.06010v2>.

### Proof

If \(d\) is a unit, take \(H=V=0\) and \(U=d^{-1}\).
Otherwise fix \(d,t,f\), and put \(D=D_d\). By the right Ore condition for
regular elements there are a regular \(\beta\) and \(e\in R\)
with

\[
                              f\beta=de.                    \tag{4}
\]

The element \(\tau=t\beta\) is nonzero. Simplicity supplies

\[
                    1=\sum_{j=1}^{m}p_j\tau q_j.             \tag{5}
\]

Choose \(0<\epsilon<1/[m(D+1)]\), and take the matrix witnesses
in (3). Cofinality gives one \(A\in\mathscr A_d\) containing
\(d,t,f,\beta,e\), all entries of \(X,Y\), and all coefficients
of (5). Write \(Z=Z_A\), and set

\[
 M=\tau A,\qquad N=A/dA,\qquad
 \mathcal H=\{\phi_H:H\in A\},
 \quad \phi_H(z)=Hz+dA.                                    \tag{6}
\]

Each \(\phi_H\) is right \(A\)-linear, and centrality of \(Z\)
makes \(\mathcal H\) a \(Z\)-submodule of Hom. In fact it is
finite over \(Z\), as an image of \(A\), although the cited
selection theorem does not require this extra fact.

Fix a maximal ideal \(\mathfrak q\) of \(Z\). The ring
\(A_{\mathfrak q}\) is semilocal because it is finite over the
commutative local ring \(Z_{\mathfrak q}\). Indeed, every simple
module is finite over that local ring. Its maximal ideal acts by zero,
by simplicity and Nakayama. Hence \(\mathfrak q A_{\mathfrak q}\)
lies in the Jacobson radical, and the quotient modulo
\(\mathfrak q A_{\mathfrak q}\) is finite-dimensional over the residue
field. Put \(\overline A=A_{\mathfrak q}/J(A_{\mathfrak q})\).
For a simple left \(\overline A\)-module \(W\), put
\(E=\operatorname{End}_{\overline A}(W)^{\mathrm{op}}\) and view
\(W\) as a right \(E\)-space. Let \(n=\dim_E W\). The identity (3) acts on the corresponding finite
direct sums of \(W\), and rank of a product cannot increase, so

\[
         rn\le b\operatorname{rank}(d|_W),\qquad
         \operatorname{corank}(d|_W)<\epsilon n.             \tag{7}
\]

Similarly (5) implies

\[
                       \operatorname{rank}(\tau|_W)
                                      \ge n/m.              \tag{8}
\]

In each block \(M_n(E)\) of \(\overline A\), let
\(h=n-\operatorname{rank}(\overline d)\) and
\(s=\operatorname{rank}(\overline\tau)\). Equations (7)-(8)
give

\[
                                (D+1)h\le s.                 \tag{9}
\]

As right modules over the block, \(\overline\tau\overline A\)
has \(s\) copies of the simple row module, while
\(\overline A/\overline d\overline A\) has \(h\). Thus one can
choose a surjection

\[
 \overline\tau\overline A\longrightarrow
             (\overline A/\overline d\overline A)^{D+1}      \tag{10}
\]

simultaneously in all blocks. Each component of this map extends
from the right ideal \(\overline\tau\overline A\) to
\(\overline A\), by semisimplicity. Such an extension is left
multiplication by some \(\overline H_j\), followed by the quotient
map. Lift the finitely many \(\overline H_j\) to
\(A_{\mathfrak q}\).

The resulting tuple in (6) is surjective from
\(M_{\mathfrak q}\) onto \(N_{\mathfrak q}^{D+1}\) modulo the
Jacobson radical; hence it is surjective by Nakayama. The reduction
of \(\tau A\) need not inject into \(\overline A\): its natural
image is \(\overline\tau\overline A\), which is all (10) needs.
Clearing a common central denominator puts the \(H_j\) in \(A\)
without changing local surjectivity.

The prescribed family therefore has local surjective capacity at
least \(D+1\) on the support in (1). The selection theorem gives
one \(H\in A\) for which \(\phi_H\) is surjective. Equivalently,
there are \(P,Q\in A\) with

\[
                            1=dP+H\tau Q.                    \tag{11}
\]

Using (4) and \(\tau=t\beta\),

\[
                1=d(P-eQ)+(f+Ht)\beta Q.                    \tag{12}
\]

Thus \(U=P-eQ\) and \(V=\beta Q\) prove (2), with all factors
in the original ring and in the indicated order. QED.

The proof applies at a single chosen regular anchor whenever that
anchor has a cofinal family satisfying (1); other anchors need not
meet the hypothesis.

## 2. Locally finite crossed products

Let \(R\) again be simple and right Noetherian, and suppose

\[
                         R=\bigoplus_{g\in G}u_gB
\]

is a crossed product over a locally finite group. Here \(u_1=1\),
each \(u_g\) is a unit normalizing the coefficient ring \(B\), and
\(u_gu_h=u_{gh}\alpha(g,h)\) with \(\alpha(g,h)\in B^\times\).
Locally finite means that every finite subset of \(G\) lies in a
finite subgroup. The graded support of an element is the finite set
of degrees with nonzero coefficients. Let \(B\) be finite over a
commutative domain \(C\subseteq Z(B)\), preserved
by all \(u_g\). The cocycle may take arbitrary values in
\(B^\times\). Because these values commute with \(C\), the
induced action of \(G\) on \(C\) is an honest group action.

Assume a cofinal family of finite subgroups \(F\) satisfies

\[
 C^F\text{ is Noetherian},\qquad C\text{ is finite over }C^F.  \tag{13}
\]

Assume also that, for every nonzero \(c\in C\),

\[
          D_c=\dim\bigl(\operatorname{Max}(C)\cap V_C(c)\bigr)
                              <\infty.                       \tag{14}
\]

Then (2), and hence full G3, holds in \(R\). There is no bound
on \(\dim C\) in this statement, and the bounds \(D_c\) may
depend on \(c\).

We find one coefficient \(c\in dR\cap C\), express its quotient
support as a finite image of \(V_C(c)\), and apply the general theorem.

### A fixed coefficient controls each anchor

First every nonzero element of \(C\) is regular in \(R\).
The \(C\)-torsion elements of \(B\) form a \(G\)-stable ideal
\(J\). Its extension \(JR=RJ\) is a proper two-sided ideal
unless \(J=0\); properness follows from its degree-zero part and
the fact that \(1\) is not \(C\)-torsion. Simplicity gives
\(J=0\), and the direct sum proves regularity on both sides.

Fix regular \(d\). Choose a finite subgroup \(F_0\) containing
its support. Left multiplication by \(d\) on
\(A_{F_0}=\bigoplus_{g\in F_0}u_gB\) is an injective map of
finite right \(C\)-modules. After tensoring with \(\operatorname{Frac}C\)
it is an invertible finite-dimensional linear map. Solve for the
image of \(1\) and clear a right scalar denominator to obtain

\[
                         c=dp\in C\setminus\{0\},
                         \qquad p\in R.                      \tag{15}
\]

Restrict (13) to a cofinal family containing the supports of
\(d,p\). Each \(A_F\) is finite over the commutative central
Noetherian ring \(Z_F=C^F\). Since
\(cA_F\subseteq dA_F\), the module \(A_F/dA_F\) is a quotient
of \(A_F/cA_F\). It remains to bound the latter's central support
uniformly by the fixed integer in (14).

### Exact support formula

For \(\pi_F:\operatorname{Spec}C\to\operatorname{Spec}Z_F\),

\[
 \operatorname{Max}(Z_F)\cap
       \operatorname{Supp}_{Z_F}(A_F/cA_F)
       =\pi_F\bigl(\operatorname{Max}(C)\cap V_C(c)\bigr).    \tag{16}
\]

Indeed, put \(c_g=u_g^{-1}cu_g\). As right \(C\)-modules,

\[
                    A_F/cA_F\cong
                          \bigoplus_{g\in F}u_g(B/c_gB).     \tag{17}
\]

The finite \(C\)-module \(B\) is faithful. Local Nakayama thus
gives \(\operatorname{Supp}_C(B/c_gB)=V_C(c_g)\). Support
under a finite scalar restriction is its image under contraction,
and all \(V_C(c_g)\) have the same image as \(V_C(c)\), since
\(F\) fixes \(Z_F\). Maximal ideals lie over, and contract to,
maximal ideals in the finite integral extension. This proves (16).

The restricted map in (16) is closed and surjective. More explicitly,
the image of \(\operatorname{Max}(C)\cap V_C(I)\), for an ideal
\(I\supseteq(c)\), is
\(\operatorname{Max}(Z_F)\cap V_{Z_F}(I\cap Z_F)\), by lying-over
for the quotient. A closed surjection from a Noetherian space
cannot increase dimension: lift a chain of irreducible closed
subsets by successively choosing a component of each preimage
that maps onto the corresponding irreducible member. There are
finitely many components, their images are closed, and the distinct
images make the lifted inclusions strict. Therefore (16) implies

\[
 \dim\left(\operatorname{Max}(Z_F)\cap
       \operatorname{Supp}_{Z_F}(A_F/cA_F)\right)\le D_c.      \tag{18}
\]

The same bound holds for its quotient \(A_F/dA_F\). The general
theorem now applies, with \(D_d=\max(0,D_c)\). Empty support
means the quotient is zero and requires no selection. QED.

For a single anchor it is enough that one coefficient
\(0\ne c\in dR\cap C\) satisfy (14). No condition on the
other principal coefficient supports is required at that anchor.

## 3. Scope and examples of the hypotheses

The general theorem retains cofinal finite central subrings and
anchorwise Noetherian support with uniformly finite dimension.
The central rings themselves need not be Noetherian, domains, or algebras
over a field. Noetherian central rings with uniformly bounded maximal
spectra are a sufficient special case. Neither general hypothesis is
proved here for every simple right Noetherian ring. The crossed-product
corollary produces the support bound from a fixed coefficient divisor,
but still retains (13) and finite principal maximal support (14).

In fact the finite-central-stage hypothesis cannot hold universally.
Already in the first Weyl algebra
\[
 R=A_1(\mathbb Q)
   =\mathbb Q\langle x,\partial\mid \partial x-x\partial=1\rangle,
\]
no unital subring containing \(x,\partial\) can be finite over a
commutative central subring. To see this, write an element of \(R\)
uniquely as \(a=\sum_{j=0}^N f_j(x)\partial^j\). Then
\[
 [a,x]=\sum_{j=1}^N j f_j(x)\partial^{j-1},\qquad
 [\partial,f_0(x)]=f_0'(x),
\]
where \([a,b]=ab-ba\). The Weyl monomial basis and characteristic
zero show that the simultaneous centralizer of \(x,\partial\) is
\(\mathbb Q\). Thus a central subring \(Z\) of any such \(A\)
lies in \(\mathbb Q\). If \(A\) had finitely many \(Z\)-module
generators, their rational span would contain \(A\); this contradicts
the rational linear independence of \(1,x,x^2,\ldots\in A\).
Cofinality would require a stage containing \(x,\partial\), so it
is impossible. This is an obstruction to the proposed structural
premise, not to G3, which already holds for this Weyl algebra.

Finite classical Krull dimension of \(C/cC\) is sufficient for
(14), and is stronger than the actual condition used. A global finite
bound on \(\dim C\) is sufficient for all such supports but is not
needed. The proof gives no automatic finite-dimensional descent by
replacing \(C\) with the finitely generated subring of input coefficients:
that subring's dimension can exceed the ambient dimension and change
with the finite subgroup.

Standard sufficient cases of (13) include a Noetherian coefficient
ring with all relevant finite group orders invertible, and a coefficient
ring essentially of finite type over a Noetherian subring fixed
pointwise by the group. Modular invariant module-finiteness is not
automatic. The appropriate finite-group finiteness alternatives are
recorded in Kollár, *Quotients by finite equivalence relations*,
Proposition 23:
<https://library.slmath.org/books/Book59/files/63kollar.pdf>.

The [constant-separation theorem](lane-W38-S-singular-constant-tails.md)
uses a different hypothesis: its tails have rank at least the minimum
nonzero rank in a normalized homogeneous constant algebra. Its final
multiplier is already allowed to lie in the whole ring. The present
theorem has no constant-rank threshold, but retains the central support
conditions above; neither statement is asserted to supersede the other.

For a concrete comparison, the [circle grading](lane-W39-C-circle-grading.md)
has coefficient ring \(C=k[a,b]/(a^2+b^2-1)\),
\(k=\mathbb R(s)\), with \(B=C\). The finite rotation groups fix
\(k\), so (13) holds by the finite-type invariant theorem just cited.
This \(C\) is a one-dimensional Noetherian domain. For nonzero
nonunit \(c\), the ring \(C/cC\) is zero-dimensional Noetherian
and hence Artinian; (14) therefore holds with dimension zero.
The present theorem applies at every regular anchor with \(D_d=0\),
including the rank-one tail \((1+a)+bJ\) exhibited in that note.
Every permitted constant algebra for that fixed grading has minimum
nonzero rank two. This supplies a positive control below its constant
threshold. G3 in this ring was already known from its finite-length
quotients; the new conclusion here is a different applicable mechanism.

The [earlier W38 example](lane-W38-S-singular-multipliers.md) remains
a control: its scalar multiplier
space fails at singular tails, while this theorem permits the
coefficient-valued maps needed by the local-to-global selection.
There is no novelty claim, no formalization, and no promotion of
universal G3. The [G3 module bridge, Theorem S](cyclic-critical-reduction-2026-10-31.md),
[ideal bridge](unmarked-cyclicity-2026-11-01.md), and
[finite-list bridge](lane-W34-S-simultaneous-inputs.md) yield the corresponding
module, right-ideal, and simultaneous-input conclusions in each ring
covered by the theorem.
