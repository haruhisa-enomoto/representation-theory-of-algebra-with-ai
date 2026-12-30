# Hereditary quiver deformations after a socle cut

Date: 2026-11-18T12:59:34+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let Γ be a basic finite-dimensional algebra over an algebraically closed
field, let E be a finite Γ-module, and fix a submodule J⊆E. A configuration
consists of a Γ-submodule K⊆E⊗V for a finite vector space V. Its morphisms
are linear maps on V carrying one submodule into the other. Call K
admissible when there are no maps in either direction between it and
(k,J). For a [two-sided socle cut](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md)
this is exactly the full subcategory of ordinary modules over the
original algebra in that quotient chamber.

Write eₓ=dim Eₓ, jₓ=dim Jₓ, kₓ=dim Kₓ and r=dim V, using the
vertex spaces of Γ. Form the hereditary quiver Q with eₓ arrows from
vertex x to one new sink. The eₓ coordinate maps of Kₓ⊆Eₓ⊗V give a
representation X of Q with dimension r at its sink and kₓ at source x.
Its endomorphisms are precisely the scalar-space maps
on V preserving all Kₓ. In particular a configuration is a brick
exactly when X is a brick. For such an object the hereditary Euler
formula gives

    dim Ext¹_Q(X,X) = 1 − r² + Σₓ kₓ (r eₓ − kₓ).                    (1)

**Theorem.** If there are admissible bricks with r→∞ on which (1)
is o(r²), there are infinitely many nonisomorphic admissible bricks
of one fixed r and one fixed tuple (kₓ). For an algebra with no
fixed-dimension infinite brick family, every socle cut with a
brick-finite quotient therefore has dim Ext¹_Q(X,X)≥εr² on all
sufficiently large bricks surviving the cut, uniformly over its
finitely many quotient chambers. Rigid hereditary representations
give the special case with the left side zero.

## Admissibility without the Γ equations

In the product of the ordinary Grassmannians of the Kₓ, the admissible
locus is open. Incoming orthogonality means that the map

    V → ⊕ₓ Homₖ(Jₓ,(Eₓ⊗V)/Kₓ),    v ↦ (j ↦ j⊗v mod Kₓ)

is injective. Outgoing orthogonality means that the contractions with
the linear forms vanishing on Jₓ, applied to all Kₓ, span V. Before
the Γ equations are imposed, this locus is nonempty exactly when

    Σₓ jₓ (eₓr−kₓ) ≥ r,           Σₓ (eₓ−jₓ) kₓ ≥ r.                (2)

For the first condition parameterize Kₓ by a general quotient matrix
Eₓ⊗V→k^(eₓr−kₓ). The rows restricted to separate basis lines of Jₓ
give arbitrary matrices, whose joint rank can be r exactly at the
displayed inequality. Full quotient rank is another nonempty open
condition. For the second condition use general frames k^(kₓ)→Eₓ⊗V
and project to the Eₓ/Jₓ coordinates. The two resulting nonempty
open sets meet by irreducibility. This proof includes the zero and
full choices at individual vertices.

Fix sets of vertices where Kₓ must be zero or all of Eₓ⊗V, leaving
the other vertices arbitrary. Suppose every choice with these endpoint
values is Γ-invariant. Call the resulting subset of the normalized
box 0≤uₓ≤eₓ a face, with uₓ=kₓ/r. On this face let P be the rational
polytope cut out by (2) divided by r. A rational u in P is realized
by admissible configurations after clearing denominators.

If there is no fixed-tuple infinite brick family on this face, then

    1 − Σₓ uₓ(eₓ−uₓ) > 0                    throughout P.            (3)

For a rational point take the corresponding dimension vector of Q.
General representations of that vector have injective joint maps at
the sources, give the prescribed endpoints, and satisfy (2) as actual
orthogonalities. All these properties pass to their direct summands.
By Kac's canonical decomposition, the general representation is a
sum of general Schur representations, with zero Ext¹ across distinct
summand occurrences. See [Derksen–Weyman, §2, Theorem 1 and the
preceding equivalence](https://doi.org/10.1023/A:1020007100426)
for the statement over an algebraically closed field. On the product
of the summand representation spaces there is a nonempty open set on
which the direct sum has the general properties just listed, by the
canonical decomposition and invariance under change of bases.

If some general summand had positive self-Ext¹, its orbit would have
positive codimension by the quiver Euler formula. Keeping the other
summands fixed at a point in that open set leaves a nonempty open
set of choices for this summand. It would give infinitely many
nonisomorphic admissible bricks of its one dimension vector: positivity
of the self-Ext on bricks is constant in that vector, and no finite
union of such orbits covers the open set. A nonzero summand has
positive sink dimension by injectivity of its joint source maps.
Thus the general direct sum is rigid in the absence of such a family.
Its Euler value is its positive endomorphism dimension. Division
by r² proves (3) at all rational points. The function on the left is
a positive-definite quadratic polynomial up to its linear and constant
terms. Its minimum on a nonempty rational polytope occurs at a rational
point: on the affine span of the minimal face containing its minimizer,
stationarity is a rational nonsingular linear system in rational affine
coordinates. This proves strict positivity on the closed polytope.
In particular, on any such face an unbounded sequence of bricks
already forces a fixed-tuple infinite brick family by (1) and (3)
since the Euler value of a brick is at most one.

## The cost of a coefficient relation

Pass to a convergent subsequence of the normalized tuples of the
bricks in the theorem, with limit u. For each configuration the
diagonal GL(V)-orbit has dimension r²−1. In the product of ordinary
Grassmannians its codimension is exactly (1). Thus every single
incidence condition imposed by a coefficient acting on E must have
codimension o(r²) along this sequence.

Take distinct vertices x,y and a nonzero coefficient F:Eₓ→Eᵧ of
rank s. Write b=kₓ and c=eᵧr−kᵧ. On the stratum where the image of
Kₓ under F⊗1 has dimension l, the rank condition on Kₓ has
codimension (b−l)(sr−l). This follows by choosing the intersection
with ker(F⊗1), its projection to a complement, and its graph modulo
the intersection. Asking that Kᵧ contain that image adds codimension
l c. If uₓ>0 and uᵧ<eᵧ, their sum is bounded below by a positive
multiple of r². Indeed, in a putative zero normalized limit the
second term forces l/r→0, at which point the first tends to uₓs>0.
Hence every nonzero off-diagonal coefficient has uₓ=0 or uᵧ=eᵧ.

If the local coefficient algebra acts nonscalarly on Eₓ, its radical
has a nonzero nilpotent image. The last nonzero power of such an
endomorphism is a nonzero square-zero operator F on Eₓ. Put
b=kₓ, m=eₓr and s=rank F. Let l=rank((F⊗1)|Kₓ). The same rank
stratum has codimension (b−l)(sr−l). Within it, the (b−l)-space
Kₓ∩ker(F⊗1) must contain the l-space (F⊗1)Kₓ. This adds
codimension l(m−sr−b+l). In particular l≤b−l. If 0<uₓ<eₓ,
both nonnegative codimensions cannot have normalized limit zero:
the first forces l/r→s, since (b−l)/r is bounded below; the second
then tends to s(eₓ−uₓ)>0. Every vertex with nonscalar diagonal action
therefore has uₓ=0 or eₓ.

Declare Kₓ fixed at zero wherever uₓ=0 and fixed at full wherever
uₓ=eₓ, omitting zero-dimensional Eₓ altogether. Every choice on this
face is Γ-invariant: each off-diagonal coefficient has zero source
or full target, and the diagonal actions on the remaining vertices
are scalar. Inequalities (2) persist at the limit, so u belongs to
the polytope P for this face. Formula (1) and the assumed subquadratic
defect give 1−Σuₓ(eₓ−uₓ)=0. This contradicts (3) unless the face has
a fixed-tuple infinite brick family. All members of that family have
the same ordinary class in the socle reconstruction. This proves the
theorem and its uniform contrapositive, using the finite list of
quotient torsion pairs.

## Canonical implications

In any least all-wide counterexample or minimal brick-discrete
counterexample to ordinary second brick Brauer–Thrall, every such
hereditary realization of every large brick has quadratically many
first self-extensions in its socle rank. The bound reflects the
relations of the actual quotient heart; a large brick with
subquadratically many hereditary deformations gives a family of
ordinary bricks of one dimension vector.
