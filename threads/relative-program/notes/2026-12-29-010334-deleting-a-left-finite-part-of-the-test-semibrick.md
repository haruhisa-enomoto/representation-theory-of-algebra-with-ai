# Deleting a left finite part of the test semibrick

Date: 2026-12-29T01:03:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the tilted deletion construction](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md).
Let W=B ⊕ W₀ be the sum of a finite semibrick over a finite-dimensional
algebra A over any field. Thus the summands are pairwise Hom-orthogonal
bricks. Suppose W is sincere and V={}^⊥W is noncompact, with perpendiculars
for Hom. Use ordinary composition coordinates and write

    K(W) = {x : x[L] ≤ 0 for every L ⊆ W}.

A solution is a nonzero rational x in K(W) missing from the two-term
silting fan and satisfying

    v[L]=0 for all x-tight L ⊆ W and v[Y]≥0 for every Y in J(x)
                         imply v ∈ ℝx.                                 (1)

Tight means of weight zero, and J(x) consists of weight-zero modules
all of whose submodules have nonpositive weight.

**Theorem.** Suppose B is the sum of a nonempty left finite part
of the semibrick. This means that T=Filt Fac B is a functorially
finite torsion class. Write Bᵢ for the selected bricks. There is
a sincere module W′ over a finite-dimensional algebra Γ with
one fewer simple type for each selected brick, such that

* {}^⊥W′ is noncompact,
* K(W′) maps isomorphically onto the face of K(W) cut out by
  x[Bᵢ]=0 for all i,
* every solution for W′ gives a solution on this face for W.

In particular the ordinary test (1) suffices downstairs.

## 1. The smaller tilt

Put U=T ∩ {}^⊥B. Then U ⊆ V because T has no maps to W₀.
The following standard facts are included to make the simultaneous
deletion explicit.

Every nonzero map X → Bᵢ with X in T is onto, with kernel in T.
For X a quotient of a sum of B, precompose with the quotient map.
The resulting nonzero map from the sum is a split epimorphism with
kernel in add B by the semibrick condition. This kernel maps onto
the desired kernel. For extensions use the restriction to the first
term. If nonzero it is already onto, and the new kernel is an
extension of the last term by the kernel of the restriction. If
zero, apply the assertion to the last term. This proves the fact
by filtration.

It follows that T ∩ U^⊥ = Filt B. Indeed a nonzero X in the
intersection must admit a nonzero map to B, since otherwise X
itself belongs to U. The kernel for a nonzero component stays in
the intersection, giving one inclusion by induction. The converse
follows from the definitions. Thus

    U^⊥ = Filt B ∗ T^⊥

by taking the T-radical, with the first class the subobject class.

In the finite module heart H₀=T^⊥[1] ∗ T, every Bᵢ is simple.
Indeed an H₀-subobject belongs to T and the kernel of its ordinary
map into Bᵢ belongs to T^⊥. The preceding kernel property forces
a nonzero subobject map to be an isomorphism. Consequently Filt B
is Serre there. The torsion pair

    ({}^⊥_{H₀} B, Filt B)

is functorially finite. Over the heart algebra the first class is
generated under quotients by the projectives for the complementary
simples, and the second is the module category of a vertex quotient.
For example bicompactness suffices by
[the length criterion](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
Thus its tilted heart has finite length. This heart is exactly

    H = U^⊥[1] ∗ U,

since {}^⊥_{H₀} B = T^⊥[1] ∗ U by ordinary cohomology and
Hom(T^⊥[1],B)=0. Apply the same length criterion to the tilt of
mod A to see that U is functorially finite. In H all Bᵢ[1] are
simple. Indeed the shifted torsion-free part of the last tilt is
closed under quotients in H, so any quotient of Bᵢ[1] is in
(Filt B)[1], and its kernel there is also in (Filt B)[1] since
Filt B is Serre in H₀.

## 2. The face and the tests

Now use §§1–3 of the tilted deletion construction with this U.
In H take Z=J ⊕ W₀[1], where J is the U-radical of an ordinary
injective cogenerator. Restrict to the corner Γ deleting the Bᵢ[1]
vertices by the functor E. Put W′=E(Z). Noncompactness follows
from that construction. In particular, for z in K(W′) the
corresponding ordinary weight

    x = −z E

belongs to K(W) and vanishes on all Bᵢ. The identification uses
alternating ordinary cohomology.

Conversely such an x is nonnegative on all of T. Indeed the
quotients of the Bᵢ have nonnegative weight, and every quotient
of a sum has a filtration by individual quotients by taking
successive images. It has a unique expression as −z E since E
kills precisely the selected basis vectors on the heart lattice.
For an H-subobject Y of Z its ordinary negative cohomology is a
submodule of W₀ and its degree zero is in U. Hence

    z[EY] = x[H⁻¹Y] − x[H⁰Y] ≤ 0.

Every submodule of W′ is the restriction of such a Y by generating
up inside Z. Thus z belongs to K(W′). This proves the face
assertion. In particular K(W′) contains no line, so W′ is sincere.
A missing simple type would give both signs of its coordinate.

Let z be a solution. Missingness passes to x by §3 of the tilted
deletion construction. Suppose v satisfies the antecedent of (1)
at x and write v=−b E. For every x-tight object in T the value
of v is zero. In fact a filtration as above is by tight quotients
Bᵢ/L, and both Bᵢ and L are tight submodules of W. For any z-tight
submodule E(Y) of W′ both terms in the last display have weight
zero, so this observation gives b[EY]=0.

Every D in J(z) ∩ {}^⊥W′ lifts to R[1] with R in J(x) ∩ V by §3
there. Thus b[D]≥0. For arbitrary D in J(z), its torsion part for
{}^⊥W′ and the remaining quotient are both z-semistable. Indeed
the quotient is in FiltSub W′, hence has weight at most zero, and
the subobject does too. The quotient has b-value zero, by a
filtration by tight submodules of W′. This gives b[D]≥0 for
all of J(z). Now (1) downstairs forces b proportional to z, as
desired.

## Canonical implications

In a least-rank failure of the implication from noncompactness to
(1) at a missing weight, replace W by any
[minimal list with the same submodule cone](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone).
No nonempty subset of the resulting semibrick is left finite.
In particular every summand separately generates a torsion class
which is not functorially finite. The theorem also proves the
missing-weight assertion whenever the deletion leaves rank at
most three, by [claim 128](../CLAIMS.md#128-three-surviving-vertices-and-deletion-in-a-tilted-heart).
