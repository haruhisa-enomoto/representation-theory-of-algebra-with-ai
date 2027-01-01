# Passing parameter products to finite gradings and tensor products of cyclic Nakayama algebras

Date: 2027-01-01T04:27:29+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Write N(a,m) for the oriented cycle on a≥1 vertices with every
path of length m≥2 killed. For a=1 this means k[x]/xᵐ. Let

    A = ⊗_{i=1}^r N(aᵢ,mᵢ),           r≥2,

and let B be the incidence algebra of the product of the r chains
on mᵢ−1 vertices. Let d be a number of parameters detected by a
family of bounded projective complexes over B as in the
[product of chains theorem](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md).
Then over every field

    dim(stable mod A), Odim A ≥ r−1+d,
    r+1+d ≤ c.gldim A ≤ gen.dim A = rep.dim A ≤ 2r.

There is no condition on the lengths aᵢ of the cycles. Even in
characteristic dividing some aᵢ, parameters can be made homogeneous
of degree zero by a finite change of parameter subring without
losing the detected product.

In particular, writing s=dim(stable mod A), one has

    c.gldim A = gen.dim A = rep.dim A = s+2 = Odim A+2

in each of the following cases, with the indicated common value.

* If ∑ᵢ 1/mᵢ ≤ 1/2 the value is 2r.
* If all but one of the mᵢ are two the value is r+1.
* In two variables the value is three for 1/m₁+1/m₂>1/2 and
  four otherwise.

For equal mᵢ=m the lower bound on the last three dimensions is
2r+1−⌈2r/m⌉. We will use this for Brauer tree algebras and Hecke
algebras. The assertions use the
[large grid result](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md)
and the [common exponent estimate](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md).

## Making parameters have degree zero

We give the parameter argument explicitly because separability
of the order of a grading group would lose some of the applications.
Suppose a family over a commutative parameter ring involves an
independent coordinate t and put u=tᵃ for an integer a≥1. Restrict
scalars to the subring with u in place of t. Work first at a
geometric parameter value t=b. On extending the u-coordinate
self-extension back to the polynomial ring in t we obtain

    0 → F[t]/(f) → F[t]/(f²) → F[t]/(f) → 0,
    f=tᵃ−bᵃ,          first map multiplication by f,

over the specialization field F. Pull back on the right along the
map from F[t]/(t−b) given by multiplication by f/(t−b). Push out
on the left by the quotient to F[t]/(t−b). The result is exactly
the usual coordinate extension at t=b. Indeed a lift f/(t−b) of
the right generator becomes f under multiplication by t−b,
representing 1 on the left. This proof includes the case of
a multiple root. It needs no division by a in F.

For several independent coordinates apply this to their external
product. The input is the tensor product of the indicated maps on
the right, the output the tensor product of the maps on the left.
One may also have extensions in untouched coordinates, and include
the identity on their endpoints in these two maps. To see this
directly, represent the external product as the splice of the
extensions in successive variables, tensoring each step with
the current endpoints in the others. Maps on those endpoints
commute past the steps in independent variables by naturality.
Thus the recovered class is exactly the original splice, up to
the fixed choice of order of the variables.

This comparison persists when tensoring with a family flat on
the open in use. For several replaced coordinates the old
polynomial ring is finite free over the new one. Shrink the new
base by removing the image of the complement of the old open.
This leaves a nonempty open, since the map is finite and dominant
between irreducible affine spaces of the same dimension. Every
finite-length module supported on a fiber there sees only the
old good open. Tensoring with the restricted family is the same
as first extending the finite-length parameters to the old ring
and then applying the original family. Nonvanishing of the
original product therefore implies nonvanishing of the new one.
A dense family of tests remains dense under this operation.

## The graded lift

Use the finite grading group

    H = ⊕ᵢ ℤ/aᵢ,              deg xᵢ=eᵢ,

on R=k[x₁,…,xᵣ]/(x₁^{m₁},…,xᵣ^{mᵣ}), with the standard generators eᵢ.
The category of H-graded R-modules with degree-zero maps is the
ordinary module category of A. Indeed the components give the
spaces at the vertices, the variables give the arrows, and the
commutation relations between distinct coordinates and the
individual length relations present exactly the tensor product.
The shifts of free graded modules give projectives.

Take the family in the product of chains theorem, with t₁=1
and other coefficients t₂,…,tᵣ in the potential ∑ᵢ tᵢ xᵢ^{mᵢ}.
Keep the d coordinates of the original grid family in degree zero,
but now set

    γ=m₁ e₁,                    deg tᵢ=γ−mᵢ eᵢ.

All the matrices still respect the grading. The rank-one factor
has odd-to-even xᵢʲ, with the odd generator in degree j eᵢ.
The reverse arrow tᵢ xᵢ^{mᵢ−j} gives the common two-step shift γ.
The lifted grid maps have entries 1 and xᵢ^{j−l} with the prescribed
shifts and the horizontal differential preserves degree. These
facts verify the grading directly, even though the earlier group
with all mᵢeᵢ equal is no longer being used. Reduction by the
powers and taking the cokernel respect this grading too.

For each i≥2 replace the coordinate tᵢ by uᵢ=tᵢ^{bᵢ} where bᵢ is
the order of γ−mᵢ eᵢ in H. Use the preceding change of subring and
shrink the new open as above. The result is an A-family, with
parameters acting in degree zero. On forgetting the H-grading its
coordinate product is nonzero on the indicated dense set. In fact
the product in the product of chains theorem is the external
product of the old grid splice with the individual tᵢ coordinate
extensions, applied to the cokernel family. This is exactly the
situation of the preceding comparison. Since forgetting the
grading is exact, the class is nonzero over A. Using the
[polynomial model and geometric detection](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md)
after further generic freeness proves the Odim assertion.

For the stable dimension apply the
[uniform ghost proof](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md#a-uniform-ghost-argument).
Here the two-sided periodic resolution is made of graded free
modules after scalar restriction, since the monomial basis of
the old parameter ring over the new one is homogeneous. After
shrinking on the new base, both graded cokernels are componentwise
free. Exactness on thick points follows from the same cancellation
of x₁^{m₁} as in the product of chains theorem. There are only
finitely many families representing all stable shifts, the two
cokernels with their finitely many H-shifts. Hence for any fixed
test module one can make Hom exact on the short sequences of
finite-length parameters for every shift by finitely many rank
conditions. At a point there over a finite separable extension,
rectangular thickening gives a nonzero composite of r−1+d ghosts,
excluding generation in that many layers. Restriction and extension
of scalars for the separable extension give the bound over k itself.

Each cyclic factor is Frobenius by pairing complementary paths to
length mᵢ−1, so A is Frobenius. Apply the
[stable dimension bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
and the [kernel bound](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md).
For the upper bound each factor has a split additive generator
consisting of the cyclic uniserial quotients of vertex projectives.
Indeed a nilpotent homogeneous operator admits a homogeneous
Jordan basis, by the usual basis construction on its images and
kernels, choosing homogeneous complements. Each chain has a
one-dimensional top and residue endomorphism field k. The
endomorphism algebra of the additive generator has global
dimension at most two by taking kernels of maps of generator
summands. Tensoring the generators gives the global dimension
bound 2r by tensoring resolutions of split simples.

## The smaller upper bounds

If all exponents except m₁ are two, the ideal generated by arrows
in the other directions has r-th power zero. Its quotient is a
product of copies of N(a₁,m₁), hence representation-finite. The
[ideal filtration bound](2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md)
gives r+1. Use d=0 for the matching lower bound.

In the remaining two-variable case write m=m₁ and n=m₂, exchanging
variables if needed so that m=3 and 3≤n≤5. The ungraded
[short and long flag proof](2027-01-01-031047-one-fewer-flag-position-gives-the-complete-two-variable-formula.md)
uses epimorphism chains over D=k[x]/xᵐ with y as arrow. Use its
left-module convention and take H-graded chains of the same two
lengths with the arrows homogeneous of degree e₂. They have
finite type. Indeed for an ungraded chain C take the chain with
a copy of each term in every degree, with x shifting by e₁ and
each arrow shifting by e₂. This preserves epimorphisms and takes
a projective first term to a graded projective first term. Every
graded chain is a summand of this construction on its forgetful
image, by including its components in the matching degree copies
and projecting from those copies back to the matching components.
Since the underlying allowed chains have finite type, the same
holds for these graded ones.

The approximation in the cited proof is homogeneous with the
natural gradings on Yᵢ=yⁱX, K=ker y^{n−1}, Kᵢ=yⁱK, and a graded
projective epimorphism P→X. All the component lifts there preserve
degree, including the initial lift for a long chain by graded
projectivity. In the kernel formula the initial submodule U of
P⊕K is graded and every displayed difference map has degree zero.
Thus the proof supplies the same one-step proper resolutions by
the finitely many graded chain modules. This gives the bound
three over A, since taking the opposite cyclic quivers and reversing
labels identifies the left and right versions. The lower bound
again uses d=0.
