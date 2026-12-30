# Recovering the moving bricks from a hereditary category

Date: 2026-12-25T15:02:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a hereditary algebra the vanishing tests giving
generalized Auslander–Reiten failures have a converse
with some useful consequences.

* A single pair of perpendicular modules can suffice
  as input. For example take a unipotent automorphism
  in characteristic zero and **any** nonzero module Z
  with σZ perpendicular to Z in the direction from
  σZ to Z. No rigidity, brick or indecomposability
  assumption is needed.
* The full subcategory obtained from a module whose
  late translates are perpendicular to it is a sum
  of length categories with one simple each. Every
  indecomposable in it is uniserial there. Different
  translates of any one of these indecomposables have
  zero Hom and Ext in both directions at **all** distinct
  times. This conclusion allows arbitrary fields and
  exact symmetries of hereditary categories.
* For the [algebras realizing a hereditary symmetry](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md)
  with C a path algebra, **every failure of generalized
  ARC provides an input for the ordinary ARC construction**
  over the original field, with the original symmetry.
  This holds also when the initial witness has a large
  endomorphism ring. The counterexample to ARC is over
  a further algebra.

For a given power as in §2 we give finite
tests once a module is specified, or in the split case
once a dimension vector for the brick is specified. No finite list of dimension vectors for a
general wild quiver is asserted.

## 1. Late vanishing determines a length category

Use finite left modules over a finite-dimensional
hereditary algebra C over k, with an exact k-linear
autoequivalence σ. Write U ⟂ V for

    Hom_C(U,V)=0=Ext¹_C(U,V).

Let Z≠0 and suppose

    σⁿ Z ⟂ Z                       for all sufficiently large n.        (1)

Let 𝒲 be the smallest full subcategory containing all
σⁱ Z for integer i and closed under isomorphisms, finite
sums, extensions, kernels and cokernels of its maps.
Such a subcategory is called wide. It is closed under
summands by taking idempotents. Then for **all** U,V in
𝒲 we have

    σⁿ U ⟂ V                       for all sufficiently large n,
    ⟨U,V⟩ = dim Hom_C(U,V) − dim Ext¹_C(U,V) = 0.                      (2)

Indeed the first assertion holds for translates of Z
by shifting the bound. For either fixed argument, the
perpendicular class in the other argument is wide by
the long exact sequences and heredity. For example for
a map between two objects receiving zero Hom and Ext¹
from X, its image receives zero Hom by inclusion in
the target and zero Ext¹ as a quotient of the source.
The two short exact sequences then handle the kernel
and cokernel. Dualize for the other argument. This
works with eventual vanishing by taking a common bound
for finitely many tests. Close first in one argument
against all translates, then in the other. For the
Euler equality take a sufficiently large multiple of
the permutation order of σ on the simple C-modules.
The Euler form only sees composition multiplicities.

The category 𝒲 is abelian, with the inherited exact
sequences. Its objects have finite length there since
chains of proper subobjects are chains in C-mod. The
simple objects B of 𝒲 therefore have the following
properties in C-mod.

    End(B) is a division algebra D_B,
    dimₖ Ext¹(B,B)=dimₖ D_B,
    B ⟂ B′                          for nonisomorphic simples B,B′.

Indeed this is Schur's lemma and (2). All extensions
among these objects are in 𝒲. In particular all simple
orbits are infinite, by (2) and the nonzero identity.
Every object splits into its parts filtered by the
different simples. This follows by induction on length
since Hom and Ext¹ between different parts vanish
in both directions by short exact sequences. There
are just finitely many orbits of simple objects in 𝒲.
In fact the subcategory of objects filtered by the
translates of the composition factors of Z in 𝒲 is a
Serre subcategory of 𝒲. By minimality it is all of 𝒲.

Each indecomposable summand X therefore has all its
𝒲-factors isomorphic to one B. Its distinct translates
are pairwise perpendicular. Moreover the **bricks**
(objects with division endomorphism ring) in 𝒲 are
exactly its simples. A longer indecomposable admits
a nonzero noninvertible endomorphism by mapping onto
B and including B back into it. This also gives an
elementary extraction from Z. Split off one nonzero
indecomposable, and as long as it has a nonzero
noninvertible endomorphism take an indecomposable
summand of its image. The dimensions decrease strictly.
In particular a brick supplied as Z was already simple
in 𝒲.

### A precise description of the summands

Fix B and put D=D_B. Up to isomorphism there is one
indecomposable B_l of each positive length l in the
part filtered by B. It is uniserial in 𝒲, meaning its
subobjects in 𝒲 form a chain. We include the argument
to allow a nonsplit ground field.

Start with B₁=B. Inductively take a nonsplit sequence

    0 → B → B_{l+1} → B_l → 0.

For a uniserial B_l the quotient onto its top gives
dimₖ Hom(B_l,B)=dimₖ D. Thus Ext¹(B_l,B) has this
dimension by (2), and all nonzero choices are equivalent
under automorphisms of B. Pullback onto the socle
induces an isomorphism Ext¹(B_l,B)→Ext¹(B,B) since it
is onto by heredity and the dimensions agree. Hence
the new copy of B is the unique simple subobject, as
another one would split this pullback. Every nonzero
subobject contains it. Passing to the quotient gives
the uniserial assertion. In particular B_l has
subobjects B_j for all j≤l. To see this inductively,
pull the displayed extension back along the inclusions
of the shorter B_j in B_l. Each pullback is nonsplit
by the socle test, so its middle term is B_{j+1}.

Every automorphism of the socle extends to B_l. This
holds at length one. For the induction, pushing the
sequence out by the specified automorphism gives a
nonzero class. One may obtain the same class by pulling
back along an automorphism of B_l, since restriction to
its socle is an isomorphism on Ext¹, its automorphisms
surject onto those of its socle by induction, and
Ext¹(B,B) is one-dimensional also on the right over D.
Equality of the two classes gives the required middle
automorphism.

Now quotient any object filtered by B by one simple
subobject. By induction the quotient is a direct sum
of the B_l. If the extension class is nonzero select
a longest summand with nonzero component. Each shorter
or equal summand can be included in this one. Pullback
of the selected class along that inclusion is nonzero
by the socle calculation, and automorphisms of the
smaller summand give all nonzero values by the same
argument. Elementary changes of the direct sum using
these maps thus kill every other component. This gives
B_{l+1} and the remaining direct summands. It proves
the asserted classification.

For U,V in 𝒲 write supp(U),supp(V) for their sets
of simple factors there. We have the exact timing rule

    σⁿ U ⟂ V   ⇔   σⁿ supp(U) ∩ supp(V) = ∅.                            (3)

Indeed a common simple gives a nonzero map using the
top of one summand and the socle of the other. The
converse was proved above. Thus (2) automatically holds
also for large negative n. The possible exceptions are
exactly differences of positions on the finitely many
orbits. This is a classification inside the category
generated by **one** Z. It does not assume that mixing
two unrelated such categories preserves (1).

## 2. A finite test for the whole orbit

We can use (2)–(3) even when given just finitely
many perpendicularities. Represent some power σ^b by
precomposition with an automorphism φ of C. This is
possible by taking b to fix the simple classes. Then
σ^b preserves the regular module up to isomorphism and
one can apply it to right multiplications, then use
free presentations. Take b=1 if σ is already specified
by an automorphism.

Over an algebraic closure consider the eigenvalues
of φ acting on C. Choose t killing the torsion subgroup
of the multiplicative group generated by this finite
list. In positive characteristic also take t divisible
by a power of the characteristic at least dimₖ C, to
kill all unipotent parts. Take t also divisible by
the permutation order of φ on the simple classes. Put d=bt.

**Criterion.** For a given Z, (1) holds if and only
if for each residue modulo d there is at least one
integer n in that residue with σⁿ Z ⟂ Z. For a nonzero
**indecomposable** this is equivalent to just

    σⁿ Z ⟂ Z                  for n=1,…,d.                             (4)

When d=1 even for decomposable Z a single successful
comparison suffices. For an arbitrary module Z of
C-length l, it suffices to test the first 1+l(l−1)/2
positive times **in each residue**, asking for one
success per residue. Indeed if (1) holds, (3) gives
at most l(l−1)/2 exceptions among all positive times.
There are at most l distinct simple factors in 𝒲,
and an unordered pair contributes at most one positive
difference.

In particular in characteristic
zero a unipotent automorphism works with d=1. So does
scaling arrows by powers of a fixed unit of infinite
multiplicative order.

Here is the proof of the criterion in any characteristic. Take the ring
of functions of m∈ℤ over the algebraic closure generated
by λ^m for λ in the torsion-free group generated by the
eigenvalues of φ^t, and also by m in characteristic zero.
It is a domain. Indeed the group is free abelian of finite
rank. Its group algebra, with the optional polynomial
variable, maps injectively to functions. For distinct
λ the exponentials are independent by Vandermonde.
With polynomial coefficients in characteristic zero,
the shift minus λ lowers the polynomial degree on its
own term and preserves the degree on each other term.
This separates the terms, and a polynomial vanishing
at all integers is zero. The same proof works on
any infinite positive arithmetic progression since
raising the λ to a common positive power does not
identify distinct ones.

In this argument call a set of times large if
in each residue r modulo d it contains all r+dm where
some specified nonzero function of this ring does
not vanish. The function can depend on r. Such sets
are closed under finite intersections by multiplying
functions, under enlargement, and under translation
by the shift formula. Every such set contains arbitrarily large
positive multiples of any prescribed positive integer, by
the assertion on progressions for the zero residue.

For σ^{r+dm}Z, use φ^{tm} on a fixed representation
of σʳZ. Its entries are in the ring of functions by
Jordan form, including negative powers. The test on
Hom into Z is injectivity of a linear system with
these coefficients. A successful test gives a nonzero
minor, with the empty minor allowed. The Ext¹ test
then follows from the Euler form provided it is zero.
Indeed σ^d fixes all simple classes so the Euler pairing
is constant in that residue.

Thus one success in each residue gives simultaneous
vanishing on a large set. Repeat the wide closure
argument of §1 with large sets in place of large
positive integers. All the closure properties used
there hold. The Euler calculation still works by
taking a large multiple of the permutation order.
A finite orbit of a simple is excluded by taking a
multiple of its period. We have now proved the same
description, so (3) gives (1) for the original Z.
The converse is immediate. An indecomposable under
(1) works at **every** nonzero integer by (3), which
proves (4). In particular existence of *some* nonzero
Z satisfying (1) is equivalent to existence of a
nonzero module satisfying (4), by taking a summand.

## 3. Split hereditary algebras and descent to the original field

Let C=kQ for a finite acyclic quiver Q. An exact k-linear
symmetry σ is represented by an automorphism carrying
vertex idempotents to vertex idempotents. Indeed choose
the identification of the regular module by its summands,
one of each indecomposable projective. Use the induced
permutation on dimension vectors, also denoted by σ.
Write d as in §2 for this automorphism.

For existence of a nonzero Z in (1) it is equivalent
to find a **scalar** brick X over k with vector v≠0
such that

    ⟨σⁱ v,v⟩=0,          Hom_C(σⁱ X,X)=0             (1≤i≤d).           (5)

The same existence test over an algebraic closure gives
the same answer. Indeed (5) implies (4) by heredity, so
it implies (1). Conversely (1) survives scalar extension
by the ordinary quiver Hom and Ext calculation. Over
the algebraic closure extract a simple in §1. It has
scalar endomorphisms and satisfies (5) by (2)–(3).

For this vector v, assigning matrices to all arrows
means choosing a point of an affine space over k.
The conditions End(X)=k and the Hom vanishings in (5)
are open conditions defined over k by minors. Pick one
nonzero minor for each at the given geometric point.
Over an infinite field a nonzero product of these
polynomials is nonzero somewhere over k, by polynomial
interpolation. This proves descent. If k is finite or
algebraic over a finite field the matrix of the
automorphism has finite order, so (1) is impossible
even after scalar extension. The argument does not
require a descent theory of individual isoclasses.

### When σ fixes the simples

In this case (5) for **a given scalar brick** X is
equivalent to

    ⟨v,v⟩=0,             Hom_C(σᵈ X,X)=0,                               (6)

or equivalently to ⟨v,v⟩=0 and the σ-orbit of X being
infinite. The last condition also implies that every
two distinct iterates are perpendicular, with the
original step σ.

To see this, (6) implies an infinite orbit. A nonzero
minor giving the Hom test at d cannot vanish at all
multiples of any positive integer times d by the
function argument in §2. If the orbit were finite
those multiples could all be returns.

Conversely work over the algebraic closure. Distinct
twists of a scalar brick remain distinct by the linear
equations for Hom. If two became isomorphic, Hom
over k would already be a line and any nonzero
member would become invertible, hence be invertible. Put G=∏ GL(v_j). The affine space of
representations with vector v has dimension dim G
by ⟨v,v⟩=0. The closure of every base change orbit of
a scalar brick has dimension at least dim G−1 by
differentiating base change. Indeed the kernel consists
of its scalar endomorphisms and independent linear
parts of polynomial or regular functions give algebraic
independence by looking at lowest terms at the identity.

The closed G-stable set Hom(Y,X)≠0 is proper. Otherwise
near X solve the equations by a nonzero minor, leaving
one free coordinate and a solution specializing to the
identity. This gives an open set of representations
isomorphic to X. Its σ-translate would be a disjoint
nonempty open set of this same affine space. Now each
orbit closure from our sequence contained in the bad
set is an irreducible component by the dimension
bound. Two such orbits cannot have the same closure.
The same minor argument, now testing Hom into one of
the orbit representatives on its closure, gives an
open subset in that closure consisting of its isoclass.
This proves only finitely many times are bad, as in
[the dimension argument for a moving brick](../../auslander-reiten-counterexample/notes/2026-12-25-141935-one-infinite-orbit-of-a-brick-suffices-in-every-characteristic.md).
The Euler equality gives (1). Section 1 now excludes
even a single nonzero bad time since X is indecomposable.
In particular (5) follows. The affine space of matrices
with no relations is useful here. For a general algebra
the cited result takes a power.

## 4. From a generalized failure to an ordinary failure

Take the [hereditary construction](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#4-why-the-intermediate-algebra-satisfies-arc)
from C,σ, possibly in a hereditary ambient H via
an exact fully faithful embedding j with extension-closed
image. Its algebra R satisfies ARC. It violates
generalized ARC if and only if there is a nonzero
Z in (1). Indeed if U has infinite projective dimension
and both Ext lists bounded, the two cohomology modules
of [its periodic complex](2026-12-25-145903-the-algebra-of-periodic-complexes-with-specified-injective-terms.md#generation-and-finite-projective-dimension)
cannot both be zero. Either nonzero one supplies Z, by
the two-row classification and invariance of eventual
vanishing under syzygies. Conversely MZ supplies the
generalized failure.

Over any field already an indecomposable summand Z′
of Z works with cutoff one on **this same R**.
Equations (2)–(3) give

    Ext¹_R(MZ′,MZ′) ≃ Ext¹_C(Z′,Z′),           Extⁱ_R(MZ′,MZ′)=0   (i≥2),
    dimₖ Ext¹_C(Z′,Z′) = dimₖ End_C(Z′) > 0.

These modules are nonprojective Gorenstein-projectives.
Choosing instead B simple in 𝒲 gives a division
endomorphism algebra.

For C=kQ, use §3 to obtain a scalar X over k. Then
M=M X over R has a scalar identity, one first extension
and no others. The row Hom_R(M,projectives) along its
resolution is exact in every position by [the Tor
formula](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md) and perpendicularity in the opposite
direction. Thus [the ordinary inclusion](../../auslander-reiten-counterexample/notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m)
gives a counterexample to ARC over a further algebra
when M has a line at a vertex. Otherwise [the divided
power and determinant](../../auslander-reiten-counterexample/notes/2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md) apply.

All results in this argument from the repository are
proved/agent. The converse here is specific to the
hereditary realization. No reduction from an arbitrary
algebra violating generalized ARC is asserted.
