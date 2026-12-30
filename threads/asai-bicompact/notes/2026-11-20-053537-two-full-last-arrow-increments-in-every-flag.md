# Two full last-arrow increments in every flag

Date: 2026-11-20T05:35:37+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

In the [reduced local-block presentation](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md) of a hypothetical failure, let t be the number of independent five-source blocks, b the number of extra middle relations, e the dimension of their last span in the native sink, and g the number of further independent sink equations. Thus t=3(e+g)+1. The reduced presentation must have t≥49 and b≥5. In particular high quotients of finite sums of the local block using at most four extra middle equations modulo the source relations force finite detection. At the first remaining block count there are 245 sources, twelve sink equations forced by the new middle relations and four further sink equations.

## Bounds on a single middle vector

For a middle vector in L⊗V whose span under the last arrows has dimension at most r, the dimension of its multiplicity support is at most H(r), where

| r | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| H(r) | 0 | 3 | 8 | 11 | 18 |

It suffices to bound the common kernel on one block of a (4−r)-dimensional space of last arrows. The endpoint cases follow from joint injectivity and the native middle dimension. In the diagonal eight-dimensional middle the Y first slots on the three Y generators have distinct row coordinates in the three-dimensional sink G. Their three corner functionals are pairwise nonproportional. Indeed the [divisor calculation](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md#the-elementary-first-cut-after-identifying-sources) shows that the two secondary fibres can coincide only for a double primary fibre or 2P=0. Transversality separates each secondary fibre from the primary.

For r=3 take one nonzero last arrow. Its rank on the free X-on-Y slots is at least three, and its rank on the Y-on-X slots is at least two even modulo the local rank-two equation. Its Y matrix on the diagonal gives at least two independent rows, since its image cannot be annihilated by two of the three distinct corner functionals. Thus its total rank is at least seven.

For r=2 let D be the two-plane of last arrows in the kernel. If D contains an X-invertible direction, that direction gives six independent free X-on-Y images, at least two Y-on-X images and all three diagonal images via the X slots. This alone bounds the kernel by seven. Otherwise D contains a Y-invertible direction, since the two determinant quadrics in the projective space of last directions have no common line. The joint kernel on the Y-on-X first slots is then zero: a nonzero rank-one tensor cannot enter the rank-two local line at an invertible direction, while a rank-two tensor carries independent matrices of D to independent tensors before quotienting by that line. The joint kernel on the free X-on-Y slots has dimension at most three. On the diagonal, the invertible Y direction hits all three rows, so at most five dimensions remain. This proves the bound eight.

For r=1 the annihilating three-plane has zero joint kernel on each off-diagonal summand, as in the [rank-one argument](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md#how-many-maps-can-the-extra-middle-equations-kill). On the diagonal Y slots each fixed row gives a map from W onto a two-dimensional first-dual space. The three kernels are pairwise complementary two-planes, by the distinct corner functionals and the full Y matrix presentation. A three-plane contains at most one of them, so the three restrictions have ranks at least 1,2,2 in some order. The diagonal kernel has dimension at most 8−5=3.

## The same flag in the native block and in the residues

Choose any ordered basis of the added middle equations. Write rᵢ for the successive increments of their collective last span, and nⱼ for the number of increments equal to j. Delete whole multiplicity supports successively in this order. At the i-th step the previous last images have vanished, so the projected vector has last span of dimension at most rᵢ and costs at most H(rᵢ) further directions. This remains true when some formerly independent middle equations become zero. Deleting all their supports leaves the clean first cut, with at least twelve sinks per remaining block before the g further sink equations. The elementary first-cut criterion therefore requires

    8t ≤ 8Σ H(rᵢ) + g.

The inequality also holds if no block remains. The [residue flag bound](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md#how-many-maps-can-the-extra-middle-equations-kill) gives g≥2+2n₁+n₂+n₃ for the very same flag. Substituting t=3(e+g)+1 and e=Σrᵢ into the first inequality and then using the second gives

    48n₄ − 7(n₂+n₃) − 46n₁ ≥ 54.

In particular every flag has at least two full increments. If e=9, exactly two full increments and one increment of size one would be necessary. Their left side is only fifty, excluding e=9 altogether.

At e=8 every flag has precisely two full increments and all its other increments vanish. Then b≤2. In fact every nonzero middle vector has last rank four by placing it first, since joint last evaluation is injective. The images of two independent vectors are either complementary four-planes or the same four-plane by placing them first and second. Equality is impossible: a projective pencil of isomorphisms between fixed four-spaces over the algebraic closure has a singular member. Thus W⊗A→F is injective on W tensored with each two-plane in the middle relation space A, where F is its eight-dimensional last span. If dim A≥3, restrict to a three-plane A₀⊂A. The kernel in W⊗A₀ has dimension at least four. The projective variety of four-by-three matrices of rank at most two has codimension two, so this kernel contains a nonzero tensor supported on a two-plane of A₀. This contradicts the injection. The argument takes place geometrically, as do the preceding necessary finite-detection tests.

The [two-middle exclusion](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md) now rules out e=8. Hence e≥10. At e=10 every flag needs two full increments and at least one positive smaller increment, so g≥3 by the residue bound. For e≥11 we already have g≥2. Therefore e+g≥13 and t≥40.

Finally, if b≤3 then the standalone last multiples of any lifts have dimension at most twelve. Their intersection of dimension j with the native corner kernel satisfies j≤12−e≤2. The [overlap inequality](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md#moving-a-lifted-system-while-retaining-its-intersection-with-the-native-relations) requires 52j>5t+4, impossible for t≥40. This excludes three extra relations regardless of the number of blocks in the original quotient.

## The last full increment

A linear map W⊗A→F with dim W=4 whose flags all have increments zero or four is injective after removing the common kernel in A. To see this, in the quotient assume there is a nonzero kernel tensor of least matrix rank k, supported on a k-plane A₀. Rank one is impossible since each nonzero vector in A gives an injection on W. The earlier k−1 basis vectors of A₀ give an injection, and the last gives a deficient increment, necessarily zero. Hence the kernel on W⊗A₀ has dimension four. Its projective three-space must meet the variety of four-by-k matrices of rank at most k−1: the codimension is 5−k≤3 since 2≤k≤4. This contradicts minimality. In particular when such a system has image dimension 4 or 8 its effective middle dimension after removing the common kernel is one or two. For the original system A the common kernel is zero by joint last injectivity. If all its flags had just those increments, we would have e=4b and consequently j=0 for every lift, contrary to the overlap inequality.

We use a further consequence of the [source-coefficient deletion](2026-11-20-052902-mixed-last-relations-are-necessary-in-the-elliptic-block-quotients.md#removing-the-source-coefficients-of-added-relations). On u remaining blocks, if there are at most p extra middle generators and at most g further sink equations beyond their last span, g<8(u−12p) gives a finite witness. This estimate needs no high assumption on the remaining quotient: its proof deletes source coefficients, then applies the elementary first-cut criterion. After deleting the multiplicity support of a subset of the original middle generators, the projected last span is exactly the last span of the remaining projected generators, so at most the original g extra sink equations are needed. A middle vector all of whose last values were on the removed support also disappears by joint injectivity. Thus a common kernel in an abstract quotient of the equation space contributes no middle generators after that support deletion.

Suppose e=8+r for r=2 or 3. The flag inequality leaves precisely the three positive increments 4,4,r in every ordering: splitting the remainder as 1+1 or 2+1 violates the displayed inequality. If some vector has rank r, delete its multiplicity support at a cost of at most H(r). The abstract quotient by that vector and its last span has image dimension eight, with only zero or four increments on every flag. It has effective middle dimension two by the preceding argument. The remaining quotient thus forces finite detection if g<8(t−H(r)−24).

Otherwise all nonzero vectors have rank four. There must be a pair with combined last span 4+r. Indeed restrict to a four-dimensional equation subspace, available since b≥4. The kernel of W tensored with this subspace has dimension at least 16−e≥5. Its projectivization meets the four-by-four rank-at-most-two variety of codimension four. There is no rank-one kernel tensor, so some two-plane has deficient last span. Its two images cannot coincide by the singular-pencil argument at e=8. The flag condition leaves precisely 4+r. Delete the two multiplicity supports successively, at cost at most 18+H(r). The abstract quotient by this pair has image dimension four with only zero or four increments. It leaves at most one effective middle generator, giving finite detection if g<8(t−18−H(r)−12).

At r=2, t≥40 and g=(t−1)/3−10, so even the latter stricter inequality holds: at t=40 its right side is 16 and g=3. At r=3 the residue bound requires g≥3 and hence t≥43. At t=43 the stricter right side is again 16 and g=3. In both cases the right side increases faster than g. This excludes e=10,11 in all sizes.

We now have e≥12. Since some flag must have a positive partial increment, g≥3. If e=12, a flag with a partial increment and two full ones can only split the remaining four as 2+2: the split 3+1 and all refinements violate the flag inequality. Thus g≥4 at e=12. If e=13 then every positive partition after the two required full increments has total residue cost at least two, giving g≥4 also. We conclude e+g≥16, hence t≥49. At equality only e=12, g=4 is possible. Finally 52j>5t+4 gives j≥5, whereas b≤4 would give j≤4b−e≤4. This excludes four additional middle relations.

## Canonical implications

The local-block search requires at least 245 independent sources and five further middle equations in the reduced presentation. At the first remaining size every flag has three full increments or two full increments and two increments of size two. Both the dependence on the native relations and the flag constraints are necessary. No compatible pair is known at this size.
