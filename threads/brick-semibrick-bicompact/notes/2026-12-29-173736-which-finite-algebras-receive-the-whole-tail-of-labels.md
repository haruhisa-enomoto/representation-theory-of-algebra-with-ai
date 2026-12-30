# A dichotomy for extension of the nearby presentations to a finite algebra

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F, with torsion pair t,f strictly separated by θ. Write t_g and
t̄_g for the classes of modules with strictly positive, respectively
nonnegative, g-weight on all nonzero quotients, and f_g and f̄_g for
the two negative tests on submodules. Use σ_g for the actual minimal
projective presentation of the covered integral class g, and M_g
for its cokernel. All algebras apart from F are finite-dimensional,
over an algebraically closed field.

## The alternatives

Suppose B→D is any unital algebra homomorphism with Q=coker(B→D)
belonging to t as a left B-module. Exactly one of the following holds.

1. There is a B-algebra map D→F. It is unique. In this case
   F→F⊗_B D is invertible, and every sufficiently long label
   admits a D-action extending its B-action.
2. On a whole neighborhood of θ the strict and weak torsion
   radicals of every finite D-module on restriction to B both
   agree with its t-radical. On this neighborhood the induced
   projective presentations D⊗_B σ_g have integral linear
   multiplicities in the split Grothendieck group of actual
   arrows. This holds also for D⊗_B M_g in the split group of
   modules.

In fact each of invertibility of the indicated unit, existence
of compatible D-actions on labels of unbounded dimension, and
failure of either linearity assertion on every neighborhood
characterizes the first alternative. In stating linearity we take
integral weights with directions in the neighborhood. The
corresponding summands belong to a fixed finite list.

## Proof

For every sufficiently near g the fixed module Q belongs to t_g,
by strictness on all its nonzero quotients. If a B-quotient Y/Z
of a D-module belongs to f̄_g then Z is a D-submodule. Indeed
the action defect is a B-map

    Q⊗_B Z → Y/Z

whose source is in t_g. In particular both g-radicals, and also
the θ-radical, are D-stable.

Suppose uniform agreement fails. For g approaching θ there
are then nonzero images of one of the radicals in the quotient
by another. These are D-modules X each in t̄_g∩f or t∩f̄_g.
For each such X every B-endomorphism is D-linear by the same defect
test. Take a nonzero image Y of least dimension among such
endomorphisms. Then Y is a brick: composing its endomorphism
with the epimorphism onto Y and the inclusion back into X
would otherwise lower that dimension. It is a D-module and
retains the two indicated signs.

For each sufficiently late fixed genuine stage S of F there is
a B-epimorphism Y→T onto a module faithful over S for all
such g sufficiently close to θ. Indeed take a fixed sufficiently
long positive label T, faithful over S. We have Hom_B(T,Y)=0
by strict positivity on all nonzero quotients of T. Also Y∈𝒦
by the test at its fixed defining module. Only finitely many
bricks in 𝒦 are Hom-orthogonal to T and none of them has the
two indicated signs arbitrarily close to θ. Hence Hom_B(Y,T)≠0.
Every nonzero such map must be epic, since a proper submodule
of T is in f and has strictly negative g-value uniformly by
finiteness of the possible nonzero submodule classes.

Since F⊗_B Q=0 by the core property of F, the map F→F⊗_B D
is surjective. A nonzero element s of its kernel would already
be killed in S⊗_B D for a sufficiently late genuine stage S
containing s, by the filtered union. But for Y and π:Y→T as
above, the map

    S⊗_B D → Homₖ(Y,T),           a⊗d ↦ a π d

is well-defined, and s π≠0 by surjectivity and faithfulness.
This proves the unit is invertible. The same proof works if one
just has labels of unbounded dimension admitting D: take one
faithful over S with both actions, and use its identity for π.

When the unit is invertible the commuting right action of D
on F⊗_B D produces a B-algebra map to F by transporting it
to the left regular module F. Conversely any such map gives
a left inverse to the unit by multiplication, hence an inverse,
also proving uniqueness. Its finite image lies in a genuine
stage. Thus all sufficiently long labels admit D.

Under uniform agreement the [arrow argument](2026-12-29-173736-linear-multiplicities-of-the-differentials-at-every-vertex.md) applies
directly to P={}_D D_B: the right adjoint R is restriction,
and every cokernel of a restricted map is the restriction of a
D-module. In particular

    hom_D(D⊗_B M_g,Y)=g[t(Res Y)]

uniformly, giving both split linearity assertions as there.
Finally if all sufficiently long labels admit D, take such a
positive label T. On an arbitrarily small open cone about θ
one can choose T so long that a weight arbitrarily near θ
in the cone is negative on T itself, since θ[T]/dim T tends
to zero. One may impose this strict inequality at a rational
weight, and by homogeneity at an integral weight in the cone.
On a smaller open cone about θ the Hom from M_g to T equals
g[T] by the strict sign on quotients. Any single linear formula
on the original cone would thus take a negative value, impossible.
This excludes split linearity of the cokernels, hence also
of the arrows, and proves every assertion.

## A largest algebra with a prescribed row

Let e be a sum of vertex idempotents containing every negative
vertex and put L=eBe. Consider

    A = {x∈F : eB x ⊆ eB}.

This is a finite-dimensional algebra containing B with eA=eB,
and it embeds by right multiplication into D=End_L(eB)ᵒᵖ.
Indeed if eB x=0 then Bx is supported on the positive vertices
and hence lies in t. But F has no nonzero finite t-submodule.
Likewise eD=eB, by restriction to eBe in the source. Explicitly
regard d∈D as an endomorphism of eB. For v∈eB the element
v d∈eD is identified with d(v)∈eB.

For **every** intermediate algebra A⊊C⊆D, the second alternative
above holds for B→C. Indeed C/B is supported at the omitted
positive vertices. A B-algebra map C→F would necessarily give
its image in A, since eB C⊆eB. Moreover its composite with
A→D is precisely the inclusion of C by evaluating on eB,
a contradiction. By contrast B→A is in the first alternative.
This gives a strict change at the same A independently of
the chosen larger algebra. When e is a sole negative vertex,
A⊊D follows from the primitive corner result of [the arrow
test](2026-12-29-173736-linear-multiplicities-of-the-differentials-at-every-vertex.md): in that case tD≠0 with tD∩B≠0. Indeed tD is
computed on the same coinduction module as there. A=B is
allowed.

This result uses neither the right sign on C/B nor a bound on
the rank of C.

## Exact criterion on several vertices

In the last setup eσ_g has integral linear multiplicities in
the split group of arrows on some neighborhood of θ **if and only
if A⊊D**. To see this, the functor on projectives of D given by
restriction to e identifies them fully faithfully with add(eB)
over L. Indeed eD=eB, eDe=L, and the map on endomorphisms of the
regular object is the defining isomorphism Dᵒᵖ=End_L(eB).
This identification also works on arrows, preserving and
reflecting summands and their multiplicities. It takes D⊗_B σ_g
to eσ_g. Now use the two alternatives on D itself.

Consequently the test concerns a concrete subalgebra of the
fixed finite-dimensional endomorphism ring, even when e is
not primitive. It is not enough here just to know rank
preservation upon adjoining individual operators.
