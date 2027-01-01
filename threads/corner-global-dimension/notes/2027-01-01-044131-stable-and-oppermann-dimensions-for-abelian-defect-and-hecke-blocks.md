# Stable and Oppermann dimensions for abelian defect, cyclic Nakayama tensors and Hecke blocks

Date: 2027-01-01T04:41:31+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Here are consequences of the [pure power upper bound](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md)
and the block and grading results of the constructing subagent
corners. In each formula the two dimensions are the Rouquier
dimension of the stable category and the Oppermann dimension.
Put

    s(m₁,…,mᵣ) = 2r−1−⌈2∑ᵢ 1/mᵢ⌉,            r≥1, mᵢ≥2.

1. Over any field of characteristic p, for every finite group
   block with nontrivial abelian defect group with elementary
   divisors mᵢ, both dimensions equal s(m₁,…,mᵣ).
   The group algebra has the same formula for nontrivial
   abelian Sylow p-subgroup.
2. Over every field, for the tensor product of r cyclic
   Nakayama algebras on any cycle lengths, with paths
   truncated at the respective mᵢ, both dimensions are at most
   s(m₁,…,mᵣ). Both are equal to the bound for ∑1/mᵢ≤1
   or for a divisibility chain of exponents.
3. Use the [type A Hecke conventions](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md). For a
   block of positive weight w at quantum characteristic e,
   both dimensions equal 2w−1−⌈2w/e⌉ if w! is invertible
   in the ground field. Without the invertibility assumption
   this is still a lower bound on the Oppermann dimension.

## Transfer rule

Suppose F:mod B→mod A and H:mod A→mod B are exact k-linear
functors between finite module categories and HF contains
the identity on mod B as a functorial summand. Then

    Odim B ≤ Odim A.

Indeed the functors are given by tensor products with finite
bimodules projective on the input side, by presentation of
modules by finite free modules. The splitting is a bimodule
splitting, by evaluation on the regular module. Apply F to a
lattice with a nonzero top parameter product on a dense set.
It commutes with parameter specialization and preserves the
nonzero products since applying H recovers the original
products as summands. Its result is free on a principal open
by generic freeness and gives an ordinary lattice by the
[polynomial model](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
If H preserves projectives then also

    dim D_sg(B) ≤ dim D_sg(A),

since H induces a triangle functor with image dense up to
summands. Every singular object is a shift of a module.
For the self-injective algebras in this note we use the stable
module description of the singularity category.

Thus both dimensions agree under separable equivalence and
in particular under stable equivalence of Morita type. We use
the latter for derived equivalences of the self-injective
algebras below, with Rickard's result as located in the
Hecke note.

## The three applications

For (1) take A=kP for the abelian defect group P, and use
restriction and projected induction. Both composites contain
the respective identity summands. One is the relative trace
section of [the block transfer](2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md#two-splittings-for-blocks).
For the other, kP is a bimodule summand of the block,
as in [the abelian defect argument](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md).
Both functors preserve projectives and are exact. For the entire
group algebra use the usual index splitting and the identity
double coset. Apply the pure power theorem.

For (2) use the grading of the commutative pure power algebra
A by the product of the cyclic grading groups of the indicated
lengths, one per variable. Graded modules with degree-zero
maps give the Nakayama tensor modules by splitting at vertices.
Take F to forget the grading and H to put one copy of the
module in each degree, acting on copies by the original
homogeneous elements with the given displacement. The composite
HF splits as a sum of shifts of the graded module. H preserves
projectives since on A it gives a sum of grading shifts of A.
The transfer rule gives both upper bounds, without a scalar
condition on the grading group. The lower bounds for r≥2
are the [finite grading theorem](2027-01-01-042729-finite-gradings-and-tensor-products-of-cyclic-nakayama-algebras.md) applied to
the moving point and large grid families. For r=1 the lower
bound zero is immediate.

For (3) apply the reductions in the [Hecke note](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md).
A block of weight w is derived equivalent to a RoCK block
having a corner Morita equivalent to W=D⋊S_w, with D the
tensor power of the weight-one factor. The latter tensor
power is derived equivalent to the tensor product of w cyclic
Nakayama algebras of truncation length e. Thus (2) determines
both dimensions for D. Restriction after induction contains
the identity summand (take the identity coefficient), so
both dimensions of W are at least those of D.
[Corner monotonicity](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md)
gives the stated Oppermann lower bound for the RoCK block,
and hence for the original block. When w! is invertible,
averaging gives the other summand for W, and the RoCK block
itself is Morita equivalent to W. These yield equality of
both dimensions.
