Date: 2026-09-08T02:16:17+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent

# Integral lifts over the fixed ray algebra

## 1. Statement

Let A0=kP be the categorical projective companion in characteristic
two. Put F=F2, R=Z_2 (the complete ring of 2-adic integers),
and K=Frac(R). The normed ray multiplication defines the fixed
free R-algebra A_R=R P. Its grading is the categorical grading,
and its special fibre is A_F=F P.

The following conclusions hold.

1. The normalized graded indecomposables of A_F lift to finite
   free graded A_R-modules. Their full Hom category E_R is
   finite free, reduces to the graded full module category C_F,
   and has projective corner exactly A_R, with the usual
   opposite convention for representables.
2. Over K, and over its algebraic closure, these modules are
   the full set of indecomposables. Their Hom category is E_K.
   In particular K P is representation-finite with this same
   positive graded full module category.
3. Every positive homogeneous Hochschild two-class of A_F is
   the reduction of a cocycle over A_R. It can be obtained
   from a free positive polynomial deformation of A_R. A lift
   of a class of specified ray-lattice weight can preserve that
   weight. The lifted cohomology class is annihilated by some
   power of two.

Scalar extension gives the corresponding lifting statement for the
F2-defined generators of the positive classes over k. No uniform
power of two annihilating all these integral classes is asserted.
This theorem does not construct a normed basis in the deformed
special fibre.

## 2. The split special fibre and degree-zero extension vanishing

The [split-form construction](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md)
provides the full graded module category over F2, including its
projective labels and normalized indecomposables. Its projective corner
is F2 P: choose a nonzero projective path in each one-dimensional
homogeneous ray space. All its nonzero structure constants are one
over F2. Evaluation gives the normalized graded modules M_i over
this particular algebra, rather than merely over an unspecified form.

Their extension groups satisfy

```text
Ext^n_(A_F)(M_i,M_j)_d=0       (n>=1, d>=0).           (1)
```

This is Section 2 of the
[positive-deformation note](2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md).
The proof includes d=0. Its graded extension argument forces a
splitting also when both degree inequalities are equalities, and
its syzygy argument uses nonnegative shifts. Alternatively its result
over algebraic closure descends to F2 by faithful scalar extension
of the finite-dimensional cochain spaces. We also have no negative
Hom degrees and only scalar identities in degree zero.

If a specified ray-lattice weight is needed, use the
[weight-lifting theorem](2026-09-07-183653-canonical-weights-and-marking-polynomials.md)
to refine these gradings. Choose a basis of the free integer
weight lattice and lift each basis weight to C_F; their tuple
is a simultaneous lattice grading. Retain the categorical grading
as a separate component, giving a (Z times L)-grading. A chosen
section of weights can differ from the categorical grading by
nonprojective object shifts. Vanishing (1) applies to every required
fine component within its nonnegative categorical degree, which is
all the lifting argument needs.

## 3. Lift modules over A_R, then lift every morphism

Keep the vertexwise graded ranks of M_i fixed over R. Suppose
its action has been lifted over R/(2^n). Arbitrary homogeneous
lifts of its matrices modulo 2^(n+1) have an associativity defect
divisible by 2^n. Dividing that defect by 2^n and reducing modulo
two gives the ordinary normalized module-action two-cocycle of
degree zero. Its class in Ext^2(M_i,M_i)_0 vanishes by (1),
so a homogeneous action correction removes it. Primitive identity
actions are fixed throughout.

Induction and completeness of R produce a graded A_R-module
M_i^R on the prescribed finite free module. The same argument
with Ext^1(M_i,M_i)_0 proves uniqueness up to a graded
isomorphism reducing to the identity. The coordinate changes are
identity modulo successive powers of two, so their infinite product
converges in the finite matrix algebra over R.

For a homogeneous map M_i->M_j of degree d>=0, the successive
morphism defects lie in Ext^1(M_i,M_j)_d. Equation (1) lifts
the map through every modulus and hence over R. The Hom space
over R is a kernel between finite free matrix modules, so is
finite free. If a morphism reduces to zero, division of all its
matrix entries by two is again a morphism; thus reduction of
this Hom space has precisely the original Hom space as quotient.
Lifting a basis and applying Nakayama gives its asserted rank.
There are no negative-degree morphisms: reduction would vanish,
and repeated division by two followed by separation forces the
original map to vanish.

At projective labels choose the actual modules e_x A_R. At
injective labels choose the appropriately shifted R-linear duals
of A_R e_x. They have the prescribed special fibres, so the
uniqueness just proved identifies them with the corresponding lifts.
Thus G_R=sum_i M_i^R contains the regular projectives and the
shifted dual injectives. Its full graded Hom category E_R is
finite free with reduction C_F, and its projective corner is
exactly the fixed A_R. This construction avoids having to identify
the projective corner of an unrelated integral mesh lift.

## 4. A dimension argument for quadratic lifts

We use the following elementary integral fact. Suppose a finite
graded F-algebra C has a quadratic presentation for which the
arrow-prefix relation sequences are projective resolutions of its
right simples of length at most two. Lift its arrows and any
basis of these quadratic relations to R, and let Q_R be the
resulting homogeneous quadratic algebra. Then Q_R is finite free
with the same Hom ranks as C; its fraction-field algebra has
global dimension at most two.

Each fixed-degree piece of Q_R is finitely generated. Above the
maximum degree D of C its reduction is zero, so Nakayama
makes the piece zero. Hence Q_R is finite over R. Let H
be the integer Hom-dimension matrix of C, let M record arrows,
and let L record the chosen relations, in compatible row conventions.
Set Z=I-M+L. The given resolutions say

```text
Z H=I.                                              (2)
```

Write H_K for the dimension matrix of Q_K. Over K the
ordinary arrow-prefix relation sequence is exact except possibly
at its first relation term, with kernel dimension matrix U>=0.
Consequently

```text
Z H_K=I+U,         H_K=H+H U.                        (3)
```

Finite generation and reduction give H_K<=H entrywise. Since
H and U have nonnegative entries, (3) forces H_K=H and
then U=0 by (2). A finite module over the discrete valuation
ring R has special-fibre dimension equal to its rank exactly
when it has no torsion. Thus Q_R is free with the claimed
ranks, and U=0 gives the stated simple resolutions over K.
This proof makes no assumption of prior realization over K.

Apply the fact to E_R. It is generated in degree one, by
degreewise Nakayama and generation of C_F. Its degree-two relation
kernel is a direct summand of the free length-two path module,
since its quotient is the free module (E_R)_2. Lift a basis
of the quadratic mesh relations of C_F inside this kernel.
The resulting Q_R maps onto E_R. The preceding rank calculation
makes that map an isomorphism. Thus E_K has global dimension
at most two. The resolutions stay exact after every field extension.

## 5. Recover finite representation type in the fraction field

Put G_K=G_R tensor_R K. Its graded Hom category is E_K;
flat scalar extension commutes with the kernels defining these
Hom spaces. Degree-zero endomorphisms of each summand are K,
and the positive-degree ideal is nilpotent. Thus the summands
are indecomposable and pairwise nonisomorphic. G_K is a generator
and cogenerator by the projective and dual-injective choices above.

The elementary generator-cogenerator argument in Section 4 of the
positive-deformation note now applies. For any module X, an
injective copresentation makes Hom(G_K,X) a second syzygy over
End(G_K). The global-dimension bound makes it projective. Full
faithfulness of Hom(G_K,-), since G_K contains the regular
module, then puts X in add G_K. The same proof works after
algebraic closure of K. This proves assertions 1 and 2.

In particular E_K is its actual full module category, not just
an abstract quadratic lift with the same dimensions. Since it
is generated in degree one, its grading is the categorical radical
grading. No normalization of integral mesh signs was needed.

## 6. Lift positive cocycles by polynomial relation perturbations

The [positive Hochschild restriction theorem](2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
Section 3, identifies positive HH^2(A_F) with the mesh-correction
cokernel of C_F. These field identities descend from algebraic
closure to F2, or follow from the same module-lifting proof
and scalar extension. Represent a class by a tuple z_v of
homogeneous corrections to its quadratic relations, of positive
internal degree q. Lift that tuple into E_R. With refined
gradings as in Section 2, every relation and its correction lift
in their specified lattice components.

In the separated arrow completion over R[t], impose

```text
r_v-t z_v,                                         (4)
```

using the quadratic relations of E_R constructed in Section 4.
The associated grading is a quotient of E_R tensor_R R[t].
It vanishes above D, so the separated filtration terminates;
fixed paths lifting a homogeneous basis of E_R span (4)
over R[t].

After scalar extension to an algebraic closure of K, every
scalar specialization t=lambda is free on these paths, by the
completed perturbation theorem in Section 4 of the split-form note.
That theorem uses exactly the length-two relation resolutions just
proved. A polynomial relation among the paths therefore has all
coefficients zero at every lambda. The field is infinite, so
the relation is zero. Since R[t] injects into this polynomial
field, the original paths were already independent over R[t].
Thus (4) is finite free, with the prescribed associated grading.

Take its projective corner and adjust the leading path scalars
to the specified basis of A_R. This gives a free positive
polynomial deformation of exactly A_R. Its coefficient of t
is a positive Hochschild cocycle mu_R reducing to the given
special-fibre class. The construction can preserve the specified
lattice weight throughout. It supplies a lift of the class;
it does not assert that an arbitrarily preselected cochain is
the literal reduction of this particular mu_R.

## 7. Rational exactness and integral torsion

Over algebraic closure of K, assertion 2 permits application
of the already proved away-from-two positive Hochschild vanishing
to A_K and its positive full module category E_K. Hence

```text
HH^2(A_K)_q=0             for q>0.                   (5)
```

Faithful scalar extension gives the equality over K itself.
Thus mu_R=d f_K for a homogeneous one-cochain over K.
Only finitely many coefficients occur. Clearing their powers-of-two
denominators gives 2^a mu_R=d f_R for some a>=0 and an
R-valued cochain f_R. This proves the torsion assertion. For
a specified lattice component, project f_K to that component;
the bar differential preserves it.

The proof requires neither an assumed Hochschild base-change
isomorphism in characteristic two nor a vanishing assertion for
HH^3(A_R). It uses the established field-level restriction theorem,
degree-zero extension vanishing, the dimension comparison, and the
away-from-two theorem, with the projective algebra fixed throughout.

## 8. Independent audit

The fresh-context auditor /root/audit_two_object_return read this exact
proof and the needed sections of the split-form, positive-deformation,
weight-lifting, and positive-Hochschild notes. It found no invalidating
gap after one grading clarification: the categorical degree is retained
as a separate component of the fine grading, as now stated in
Section 2. The audit checked fixed-corner identification, the quadratic
dimension comparison, fraction-field realization, and polynomial flatness.
It matched the established ray-comparison and away-from-two inputs to
their required scope; it did not repeat their external-source audit
or audit a full characteristic-two basis proof.

## Canonical implications

Positive characteristic-two classes now have integral lifts which
are rationally exact. This supplies a route for eliminating any
normalization obstruction valued in a torsion-free integral cokernel,
provided its formation and gauge law are proved over R. That
additional check is required in each application. Integral lifting
alone is not the characteristic-two normed-basis theorem.
