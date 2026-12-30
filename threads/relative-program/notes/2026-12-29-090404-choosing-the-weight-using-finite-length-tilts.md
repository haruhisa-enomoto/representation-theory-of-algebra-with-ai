# Choosing the weight using finite-length tilts

Date: 2026-12-29T09:04:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a version of [the induction on a common cone](2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md)
for the full cone needed in the finite-count problem. It uses torsion
pairs, HRS tilts and finite-length quotients. There is no silting or
completion theorem in the proof.

Let W be a sincere finite right module for a finite-dimensional algebra
over a field. Use the notation of [the length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md)
with tₓ,Tₓ,Fₓ,J(x) also for real weights. Write H(U)=U^⊥[1] ∗ U for the
HRS heart of a torsion class U and Hₓ=H(tₓ). All perpendiculars
use Hom and ∗ puts the subobject first. For torsion classes
we abbreviate functorially finite to f.f.

**Theorem.** If V={}^⊥W fails to be functorially finite there is a
primitive integral weight x with W in Fₓ and Hₓ of infinite length
such that

    v[L]=0 for x-tight L⊆W,     v[J(x)]≥0    imply    v∈ℝx.       (1)

Tight means weight zero. This is the input for [the tensor argument](2026-12-29-090404-detecting-quotients-with-a-single-tensor-functor.md).

## Finite tilts

We give details of the facts we need so that they can be used
without a parametrization of torsion classes.

* U is f.f. if and only if U=Fac M, equivalently U^⊥=Sub N, by the
  [Asai argument](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
  These are the quotients or submodules of finite sums. Both are
  equivalent to H(U) having finite length. In this case the heart
  is itself a finite module category, that is, equivalent to
  finite modules over some finite-dimensional algebra.
* Indeed the simple classes of a length heart form a basis of the
  ordinary composition lattice by alternating cohomology. And its
  objects have bounded Loewy length. They are extensions of
  subobjects of sums of tI by quotients of sums of (P/tP)[1], using
  an injective cogenerator I, a projective generator P and the
  U-radical t. To see that one object generates under quotients,
  start with the sum G of the simples. At each step take the
  extension of the current G by a sum of simples with components
  bases of Ext¹(G,S) for each simple S. These spaces are finite
  by the ambient derived category. Any map from G to a quotient
  by a semisimple subobject lifts on this extension, by pullback.
  Inducting on Loewy length gives the generator. Now use the
  [local lemma on subquotients](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#2-finite-subquotients-and-the-change-of-heart)
  to get a projective generator.
* For rational x, finite length of Hₓ is invariant under ordinary
  duality and reversal of sign. Indeed H(Tₓ) is the inverse tilt
  of Hₓ moving the Serre subcategory J(x)[1] down to degree zero.
  In the reverse direction the Serre subcategory is J(x).
  A Serre subcategory in a finite module category consists of
  modules on a subset of vertices and is functorially finite.
  Thus the two hearts have finite length simultaneously. Here and
  below the length criterion for another tilt applies in its
  ambient derived category by the same Asai argument, which uses
  the hearts, their short exact sequences and cohomology.
* For a finite semibrick B, write

      V_B={}^⊥B,      T_B=Filt Fac B,     A_B=T_B ∩ V_B,

  with Filt meaning extension closure. In H(V_B) the Bᵢ[1] are
  simple. A nonzero quotient is Y[1] from an ordinary map Bᵢ→Y
  with Y in V_B^⊥ and cokernel in V_B. A nonzero map Y→B exists
  and cannot kill the image, so the first map splits by the
  semibrick property. Its complement lies in both halves, hence
  vanishes. Dually the Bᵢ are simple in H(T_B). When T_B is f.f.,
  tilting the latter at the torsion-free Serre subcategory Filt B
  gives H(A_B). Indeed the left perpendicular to B there is
  T_B^⊥[1] ∗ A_B. Hence A_B is f.f. and the Bᵢ[1] are again
  simple, as the shifted Serre class.
* Suppose U is f.f. and all Bᵢ[1] are simple in H(U). Then
  J=Filt B is a finite module category since J[1] is Serre there.
  For a f.f. torsion class R in J the inverse tilt moving R[1]
  to degree zero has the form

      (U^⊥ ∩ R^⊥)[1] ∗ U ∗ R = H(U ∗ R).

  Indeed R[1] is torsion in H(U) and its right perpendicular is
  the product of the first two classes. The tilt is intermediate
  for the original heart and therefore has the asserted form.
  It has finite length since R[1] is generated under quotients
  of sums by one object. A shifted simple of the internal tilt
  at R stays simple here. A quotient of it comes from a map
  in H(U) to an R[1]-free object with cokernel in R[1]. That
  target belongs to J[1] by extension closure, so the quotient
  is already internal.

## Reduction to simultaneous stability

For a pointed rational polyhedral cone D say x passes the test
in D when x is nonzero rational in D and

    v in the span of the smallest face containing x,  v[J(x)]≥0
                         imply v ∈ ℝx.                              (2)

We seek a point passing this test with Hₓ of infinite length.
For K={x : W∈Fₓ} the span condition in (2) is exactly the tight
condition in (1), by the active inequalities. There are only
finitely many submodule classes, and K is pointed since submodules
in a composition series span the lattice. The test is unchanged
on passing to any face containing x.

There is a sincere semibrick S of submodules of W such that
D={x:S∈J(x)} is a face of K with the Sᵢ stable throughout its
relative interior. Here stable means simple in J(x). A semibrick is a finite list of
pairwise Hom-orthogonal bricks, identified with their direct sum. To see this,
start with S empty and R=W, and maintain a face

    {x : S∈J(x), R∈Fₓ},

with the Sᵢ stable and all nonzero submodules of R strictly negative
in its relative interior. First replace R by a sum of submodules of
its individual listed summands with the same face, minimizing the
counts in each length lexicographically from largest down. Modulo the span of the Sᵢ
classes, the class of any remaining summand B of R is outside
the cone of the other submodule inequalities, including its proper
submodules. Otherwise replace B by representatives of its proper
submodule classes. The cone of these rows is pointed by strictness.
Thus B gives a facet where just that additional row becomes tight.
Move B into S and continue on this facet. Stability of B and of
the old Sᵢ follows from strictness of all proper nonzero submodule
inequalities there. Each step lowers dimension. When R is empty,
pointedness gives sincerity of S.

Then V_S contains V. If V_S were f.f., give the Sᵢ[1] size
zero and all other simples size one in H(V_S). This weight belongs
to D, being nonpositive on V_S^⊥ and zero on S. It is strictly
positive on nonzero V_S since those objects have no shifted
subobjects. As D⊆K, all maps from V_S to W therefore vanish by
considering their images. This gives V_S=V, a contradiction.

## Induction

For any such S and common cone D assume every point passing (2)
has a finite-length tilt. We prove that V_S and T_S are both
f.f. By duality it suffices to prove this for V_S. Induct
on d=dim D. For d=0 the Sᵢ are stable at zero, hence ordinary
simples, and the assertion holds.

A point passing (2) with a length tilt must span an extreme ray
of D. Indeed the simple classes of J(x) are independent since
J(x)[1] is Serre in Hₓ. They span the hyperplane of x by (2).
Each must occur in S as a stable factor. Otherwise a functional
positive on an absent simple and zero on the others would kill
the tight rows and violate (2). Thus the tight rows already span
that hyperplane. Conversely every extreme ray passes (2).

For d=1 take x on the ray. Then V_S=tₓ. In fact all but one
of the simple types in Hₓ are the shifts Sᵢ[1]. The remaining
simple is in tₓ by taking a simple subobject of a positive ordinary
simple, which exists by sincerity and x[S]=0. A nonzero tₓ-free
quotient of a member of V_S would after shifting have a simple
quotient, impossible by degrees and orthogonality. This proves
the base case.

Take d≥2. For each proper nonzero face G let B consist of the
distinct stable factors of S at a relative-interior point of G.
Their common cone is G, because the tight submodules are filtered
by B and each factor is a subquotient between two tight rows.
Indeed on G those rows both keep weight zero and the subquotient
stays semistable.
Induction makes V_B and T_B f.f. Thus J=Filt B is a finite
module category. The classes of the Bᵢ are independent and span
the annihilator of G by the same tight rows.

Apply induction inside J to S. It is sincere there and stable at
the restriction of an interior point relative to D. Its common
cone in J has dimension d−dim G, since the span is cut out by
the Sᵢ and restriction is onto with kernel span G.

Here is why the hypothesis of induction holds internally. Suppose
an internal u passing (2) has an infinite-length tilt. A finite
list of u-semistables suffices in (2), by compactness of the unit
sphere in the indicated span modulo ℝu. For each original extreme
ray p restricting to a positive multiple of u include also one
internal u-semistable which fails p-semistability in mod A.

To justify this last choice, suppose all internal u-semistables
were p-semistable. Apply the exact inclusion J→mod A on bounded
derived categories, then tilted degree-zero cohomology for p and
the quotient by J(p)[1]. On the internal tilted heart for u this
functor inverts every denominator of the analogous quotient for u.
Indeed the kernels and cokernels of such a map are killed in
all degrees after passage to the outer quotient. It thus sends
the unique simple of the inner quotient to a nonzero object, by
using a representative V in tᵤ. We have p[V]>0, so its ordinary
p-torsion part has positive size. This embeds the endomorphism
ring of that simple into a finite-dimensional algebra, contradicting
[the length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md). Here u has both signs since a
one-sign weight has finite tilt, with strict class zero or generated
by the projectives at positive vertices.

Impose semistability of the list on D and require restriction to
be a nonnegative multiple of u. An extreme ray x of the resulting
cone exists with nonzero restriction. Indeed add a large multiple
of a relative-interior point of G to a lift of u. At that point
the tight submodules of the tested objects and S belong to J by
their semistable filtrations, so only internal inequalities lack
slack. Now v as in (2) at x restricts to a multiple of u by the
internal tests, since each internal tight submodule of S is
x-tight. Hence v kills the listed objects, and also all their
tight submodules by nonnegativity on subobject and quotient.
These active equations force v∈ℝx by extremality. But x cannot
be an original extreme ray, by the additional tests. This is a
contradiction and completes the two applications of induction.

## Getting a rational point

Suppose V_S is not f.f. On a compact rational
section P of D write M(x)=V_S ∩ Tₓ. Every M(x) lies in a maximal
such class by compactness, since conditions of containing fixed
modules are closed. Let U range over f.f. torsion classes
inside V_S making the Sᵢ[1] simple in H(U).

**No maximal M(x) is contained in U.** Take a nonzero member of
V_S ∩ U^⊥ by torsion decomposition. A simple quotient of its shift
in H(U) must be C[1] outside the Sᵢ[1]. Thus C belongs to V_S by
simplicity, and every proper quotient belongs to U since passing
to a nonzero U-free quotient would give a proper heart quotient
after shifting. Give size zero to C[1] and the Sᵢ[1] and one to
all remaining simples. The weight is nonzero since d≥2, lies in D
and gives a class M containing U and C. This proves the assertion.

For each G as above, using superscript J for the internal classes,
we now have two choices by composition,

    U⁺ = V_B ∗ V_Sᴶ,                U⁻ = A_B ∗ A_Sᴶ.

They lie in V_S because S is filtered by B. On the relative
interior of G, M(x)⊆U⁺. Indeed the V_B-free quotient is filtered
by submodules of the Bᵢ. Nonnegative total weight forces each
nonzero piece to be a whole Bᵢ by stability. Hence the quotient
lies in J. Thus every point giving a maximal class is interior
relative to P.

**At such x no U lies in tₓ.** Otherwise subtract εw from x,
where w gives size zero to Sᵢ[1] and one to all other simples
of H(U). For small ε>0 the new y stays in D. On nonzero U
it is uniformly positive after division by ordinary length,
by testing the finitely many quotient classes of a generator.
For nonzero R in M(x) ∩ U^⊥ one has x[R]≥0, and −w[R] bounds
ordinary length up to a constant. Indeed R[1] has no simple
quotient among Sᵢ[1]. Its top therefore has length at most
−w[R]. Use the projective covers in H(U) to bound heart length
and then the finite list of simple classes to bound ordinary
length. Taking U-radicals gives uniform positivity on M(x).
Thus M(x)⊆tᵧ⊆M(y), with equality by maximality, normalizing y as
needed. Subtracting a still smaller multiple of ordinary length
from y strictly separates tᵧ and Fᵧ with uniform margin. Rational
approximation gives a positive integral size on Hᵧ, making it
length. The Sᵢ[1] are simple there by interior stability and the
Serre property. Thus M(x) itself is a U, already excluded.

For every G remove the open set of points strictly positive on
nonzero A_B. This removes the relative boundary. On the relative
interior of G a filtration by quotients of the Bᵢ has positive
weight unless filtered by whole Bᵢ, impossible in A_B outside
zero. Every maximal point survives since there the same reasoning
with S gives strict positivity on nonzero A_Sᴶ. Removal would
mean U⁻⊆tₓ. The remainder E is a nonempty finite union of compact
rational polytopes since each A_B has a finite generator.

Choose an extreme point x of conv E. It lies in E and is rational.
Take z giving a maximal class containing M(x), so z∈E. For small
ε>0 also x+ε(x−z)∈E. Indeed for each G a negative test on A_B stays
negative. Otherwise A_B⊆M(x) by quotient closure, so any zero test
there is nonnegative at z and stays nonpositive on extrapolating.
Extremality gives z=x. Hence x is the unique point with M containing
M(x). For v as in (2), x+εv stays in D and after normalization
has this containment by [one-sided perturbation](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md#perturbation).
Thus v∈ℝx. This contradicts d≥2 since x is interior and a point
passing (2) was shown to span an extreme ray. The induction and
the theorem follow.
