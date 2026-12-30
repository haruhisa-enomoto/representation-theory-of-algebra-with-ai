# Two consequences of the cogenerator in a tilted heart

Date: 2026-12-29T09:04:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over a field k and x integral on the
composition lattice of mod A. Use t,T for strict, respectively weak,
positivity on all nonzero quotients, F for nonpositivity on submodules
and J for the weight-zero objects of F. The HRS heart H=F[1] ∗ t has
nonnegative additive size x by alternating cohomology. Its zero-size
objects are exactly J[1], so this subcategory is Serre. The quotient

    Q : H → L=H/J[1]

has finite length by size. Its Grothendieck group is the ordinary
composition lattice modulo the classes in J, by boundedness of the
heart and the Serre quotient formula. In particular L has finitely
many simple types.

Use the [Asai cogenerator observation](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#1-two-principles-and-the-proof-of-the-theorem).
For an ordinary injective cogenerator I let D be its t-torsion
part. Every Y in t embeds in Dⁿ in both hearts, since its ordinary
cokernel stays in t. Also Q is faithful on maps into D, since t is
closed under H-subobjects and meets J[1] in zero.

## The length criterion

**H is noetherian. It has finite length if and only if every simple
of L has finite-dimensional endomorphism ring.** Equivalently L is
Hom-finite.

Indeed, in an ascending or descending chain of H-subobjects of X,
successive differences eventually have size zero. For two nested
terms Y ⊆ Z in this tail we have an ordinary exact sequence

    0 → H⁻¹Y → H⁻¹Z → N → H⁰Y → H⁰Z → 0,      N in J.

Thus ascending chains stop. The negative parts increase inside
H⁻¹X and the positive parts decrease by quotients. For descending
chains we only need to bound the growing H⁰Y. If the stated
endomorphism rings are finite-dimensional, then

    dim Hom(H⁰Y,D) ≤ dim Hom_L(QH⁰Y,QD)

is bounded in terms of the two lengths and the finitely many
simple endomorphism dimensions. Indeed both arguments are of
finite length, and the first is a subquotient of QX. A basis
on the left gives an embedding of H⁰Y into a bounded sum of D.
This finishes the descending chain argument. Conversely if H is
length, every simple of L lifts to a simple by taking a composition
series in H. Localization leaves its endomorphisms unchanged.

## Perturbation

If v is nonnegative on J then x+εv is nonnegative on T for all
sufficiently small ε>0. This is the part of
[one-sided perturbation](2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
used in choosing a weight.

Filter D in H by taking a composition series after Q, lifting its
terms to subobjects and taking the largest lift of each term.
Subobjects lift in a Serre quotient and the largest lift exists
by noetherianity and closure under sums. The lift at zero is zero.
Each factor B therefore has simple image and no nonzero size-zero
subobject. Intersect the resulting filtration on Dⁿ with an object
of t. Each nonzero factor has class [B]+[N] for some N in J since
its quotient in B is in J[1]. Thus it suffices to keep x+εv
positive on the finite list of B. Finally every member of T is an
extension of a semistable quotient by an object of t.

## When only one simple survives

Suppose x is primitive, has both signs and satisfies

    v[B]=0 for x-tight B ⊆ W,   v[J]≥0   imply   v ∈ ℝx,        (1)

where W∈F and tight means weight zero. Then L has just one simple s
since every simple multiplicity kills J and hence satisfies (1).
Its multiplicity is x by primitivity. A simple subobject of the
image of a positive ordinary simple lifts to a representative V
in t. Dually a simple quotient of the image of a shifted negative
ordinary simple lifts to U[1] with U in F. If H fails to have
finite length then End_L(s) is infinite-dimensional by the criterion.
