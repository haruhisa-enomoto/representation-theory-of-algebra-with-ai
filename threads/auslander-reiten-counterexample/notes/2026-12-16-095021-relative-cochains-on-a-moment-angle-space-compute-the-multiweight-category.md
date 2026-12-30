# The multiweight category is a matrix of relative cochains on a moment-angle space

Date: 2026-12-16T09:50:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The unpinned comparison gives graded local systems on the [mapping torus of doubling](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md). On the constant lines a single pinning plays the role of the pair (D²,S¹). The point of keeping the **different weights** is that a change of weight is represented by the relative orientation class. This determines maps, compositions and higher operations for all tuples in the punctured-square construction and its analogues.

Let K be a simplicial complex on [d], containing ∅. Allow ghost indices, that is, i with {i} absent. Write

    Z_K = ⋃_{σ∈K} (D²)^σ × (S¹)^([d]∖σ).

This is the moment-angle space. Take the standard cellular dg algebra R_K on uᵢ of degree 1 and vᵢ of degree 2 with

    d uᵢ=vᵢ,       d vᵢ=0,       uᵢ²=uᵢvᵢ=vᵢ²=0,
    v_S=∏_{i∈S} vᵢ=0 for S∉K.

Different indices graded commute. Put v_∅=1. Compare [Denham–Suciu, *Moment-angle complexes, monomial ideals, and Massey products*](https://arxiv.org/abs/math/0512497v4), local `references/items/arxiv/math-0512497v4/source/arxiv-source.tex` lines 1282–1342 for the cellular algebra of Buchstaber, Panov and Baskakov. The [earlier polyhedral construction](2026-12-06-104747-polyhedral-products-of-modules-and-their-extension-groups.md) gives endomorphism descent for a different input. Here the whole many-object diagram, including all relative terms, comes from the integral ARC leaf.

**Result.** There is a finite directed algebra of face diagrams using the actual common and pinned three-layer algebras. For its marks Nₓ indexed by x∈ℕᵈ the full dg category of derived maps is quasi-equivalent to

    Hom(x,y) = v_S R_K  ⊂ R_K,     S={i : xᵢ≠yᵢ},                       (1)

with composition multiplication. The result holds over fields, and on the indicated finite free marks over ℤ or after any commutative base change. In particular

    Extʲ(Nₓ,Nᵧ) = H^(j−2|S|)(Z_{link_K S})   if S∈K,
                  0                           otherwise.                 (2)

The link uses **all** remaining indices, including ghosts. This is also the relative cohomology of Z_K modulo the union of its coordinate boundary pieces |zᵢ|=1 for i∈S. In a product of disks, every changed weight requires its disk interior. Thus orthogonality is exactly the nonface condition.

For the punctured square this means the boundary of D²×D², a three-sphere. Two labels changing in both positions give zero maps. A change in just one gives classes in degrees 2 and 3, the shifted cohomology of a circle. Equality gives the usual degrees 0 and 3. The synchronized family used in ARC lies on the diagonal of this grid.

## 1. A finite category for the face diagram

Let A₀ be the ordinary common algebra Γ and A the pinned quotient adding the padded equation g=1. We use the [three-layer calculation](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#1-the-functors) for both. Independence for the extra relation follows by the same Jacobian test, since T₀ in the equal-weight complex can also prescribe the extra output. Let Pᵢ be the pinned length-i mark and use its restriction for A₀. For a face σ take A_σ to be the ordered tensor product with A in positions in σ and A₀ elsewhere. For σ⊂τ there is a quotient A_σ→A_τ.

An object is a diagram of left modules X_σ with maps X_σ→X_τ over A_σ for inclusions, compatible on chains. Concretely the block from σ to τ is A_τ with right action through A_σ, or zero if the faces are not ordered. Multiplication uses the quotient maps. The resulting algebra C_K is finite free and directed, by ordering faces and then the layer vertices. The mark Nₓ is the diagram of exterior products of the indicated P along the faces, with identity transitions. This is the diagram version of the [two readings of a square](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#3-two-readings-of-a-square). If one uses the free dg layers with formal degree −1 relation cells instead, their maps to the ordinary quotients respect the whole diagram and are quasi-isomorphisms. Indeed the relation lists span primitive submodules of the two-step paths, there are no longer paths, and no other generator can compose nontrivially with a relation cell.

We specify the descent used here. On objects for which the transitions are derived isomorphisms after restriction, maps are the homotopy limit of the facewise maps, with transition maps given by restriction and those identifications. One proof resolves any diagram by the simplicial sum over strict chains σ₀⊂⋯⊂σᵣ. The term for a chain is induced at σᵣ from the derived extension of X_σ₀ along A_σ₀→A_σᵣ. The faces compose arrows or use a transition. Use free resolutions before extension. At any face τ this augmented resolution is contractible by adjoining τ to the end, with the usual degeneracy convention. Mapping into Y gives the chain cochains with values RHom_{A_σ₀}(X_σ₀,Y_σᵣ), which take the indicated form for cartesian Y.

For the multiplicative version on our marks one may use the bar resolutions at each face, with their strict maps on restriction of arguments. The chain cochains are the usual homotopy-limit model with cup product cutting the face chain in two and composing the restrictions. To see multiplicativity directly, use the two bar indices, one for the face chain and one for the algebra arguments at its first face. An inner string at the first face passes to any later one by the algebra map. The diagonal cuts both strings into prefix and suffix, applying that map to the arguments used at the later face. It commutes with the boundaries by the two bar identities, with the sign for interchanging the inner and outer strings. It is coassociative since cuts into three pieces agree. Acting by cochains on the initial part of the resolution thus gives the composition law, and composing with augmentation recovers the cochain. This is a dg model for derived maps, since the resolution is projective. Equivalently it computes the enriched limit of the face categories on cartesian objects.

At a single face use the tensor of the coordinate bar resolutions for these marks. The comparison with the single bar can also be made by the shuffle of the strings in the different directions. This sends a shuffle of pure letters to the sum of their interleavings with Koszul signs, using identity in the other positions. Cross terms in the differential cancel in pairs, and a cut of an interleaving amounts to cuts in every factor followed by two shuffles. Thus this is a coalgebra comparison for the cuts. It lifts identity and is a quasi-isomorphism between projective resolutions. It is natural under the quotient maps. In particular the entire diagram of dg categories of maps can be computed using tensors of one-coordinate diagrams.

## 2. One coordinate including the restriction arrow

For A the cohomology category has identities and one arrow of degree 2 for each ordered pair of distinct weights. For A₀ it has the identities and one degree-one loop at each weight, with no mixed terms. Products of nonunits are zero on either side. The restriction map kills all nonunits. These facts follow from the [loop and disk calculation](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#3-local-systems-and-pinning), with integral unit pivots.

This **diagram**, not just each dg category separately, is formal. Here are details to account for coherence. In any finite set of weights, resolve each of the two graded categories by the free dg category with a generator for every nonempty composable string of nonunits. A string of length l has degree the sum of the l degrees minus l−1. Its differential is the signed sum over cutting the string into two. These are the bar-cobar signs, or equivalently orient the set of possible cuts in their order and add a cut with the Koszul differential sign. Projection to single letters is a quasi-isomorphism. For fixed underlying word of length >1 the complex of choices of cuts is the tensor of elementary two-term disks, one for each possible cut.

Lift the single generators to representing cycles in the algebra cochains and choose images inductively for longer ones. The differential to be filled is closed and has degree at least 3 for A or at least 2 for A₀, so the obstruction vanishes. For the arrow from the first resolution to the second send all positive generators to zero. Its two composites into the actual common cochains are homotopic as dg functors. To construct the homotopy use those cochains tensored with the cellular cochains of an interval with its ordered cup product. Prescribe the endpoints and fill each generator in string order. For a generator of degree j the relative obstruction lies in H^(j+1) of the common cochains tensored with the relative interval, hence in common Hʲ, zero for j≥2. Evaluation at the two endpoints gives a zigzag of objectwise quasi-isomorphisms of arrows. All of this also respects evaluation at the chosen root. Positive generators have zero evaluation, even in the interval step from the pinned source since their degrees are at least 2. Identity maps are unital throughout.

Over ℤ the bar resolutions can be taken relative to vertices, with finite free terms and split cohomology groups for these inputs. The string resolutions are sums of split complexes by the cut description. The quasi-isomorphisms remain so under base change, since an acyclic complex of free abelian groups is contractible. One can use infinite object sets by making choices generator by generator, or work on every finite subfamily.

There is a particularly simple replacement of the formal arrow. At an equal label take

    k{1,u,v} → k{1,u},       du=v on the left,    v ↦ 0,

where positive products are zero. At unequal labels take kv→0, with |v|=2. Compose by the same multiplication, so the off-diagonal terms form the relative ideal of a disk. The maps **from** the cohomology diagram sending identities to 1, degree-two arrows to v and common loops to u are quasi-isomorphisms and commute with restriction. This completes the replacement.

## 3. Taking the limit

Tensor the disk diagrams in the d coordinates. The actual inverse limit computes the homotopy limit. One way to see this on map complexes is to use monomials v_I u_J with disjoint I,J, in each fixed cochain degree. The face diagram has one copy of the coefficient ring exactly on the faces containing I, with identity restrictions there, and otherwise zero. Here I must contain S, since every change of label requires the relative disk. The higher inverse limits vanish because the subposet of faces containing I has a least face when nonempty. Equivalently, in the chain complex of §1 the monomial occurs exactly when the entire chain contains I in every face, and adjoining I contracts the positive chain degrees. The chain filtration is finite. Inclusion of the strictly compatible families is multiplicative by the cut rule.

The surviving basis is precisely the set of monomials as above with S⊂I∈K, allowing equality. The differential replaces one u by its v, with the ordinary signs. Multiplication is that of R_K. This proves (1) including compositions. In the standard cell structure of the disks these are just cochains zero on the indicated union of boundary pieces. Factoring off v_S gives the shift of R_{link_K S}. Alternatively the complement of the indicated union in Z_K is

    (int D²)^S × Z_{link_K S}

when S∈K and empty otherwise. Compact supports give the same shift by the relative orientation. This proves (2).

For equal labels the usual squarefree Hochster decomposition follows immediately. In multidegree J (all indices occurring once) send the cochain v_I u_{J∖I} to the oriented simplex I of the induced complex K|_J with degree shifted by |J|+1. The sign is corrected by the product over i∈I of (−1) raised to the number of elements of J before i. The differential then adds a vertex with its incidence sign. For J≠∅ this gives

    H̃ᵐ(Z_K;k) = ⊕_{∅≠J⊂[d]} H̃^(m−|J|−1)(K|_J;k),                      (3)

where the index includes J=[d] and the complex {∅} contributes in reduced degree −1. The same formula on links computes every mixed extension. It follows that if all vertices occur, H⁰=k and H¹=H²=0 over every coefficient ring k. A missing vertex instead gives a degree-one class.

## 4. How large is this part of the category?

Over a field suppose all vertices occur. In the bounded cartesian category take the objects whose cohomology at ∅ is in the multiweight family of the mapping torus, meaning a finite direct sum of the exterior delay constructions with multiplicity spaces carrying commuting actions of the d copies of π. These objects form precisely the thick category generated by the Nₓ.

Indeed the cohomology diagrams are cartesian because restriction is exact. Each singleton pins g on its axis. Thus all h-actions on the multiplicities are identity, and the relation ha=a²h with a invertible forces all a-actions to be identity as well. A face adds only quotient relations, so its ordinary action is then uniquely determined by that at ∅. This shows that each cohomology diagram is a finite sum of the Nₓ. Conversely these sums have only the evident degree-zero maps, and no first extensions by (2)–(3). They are closed under kernels and cokernels of their maps and under extensions. Hence complexes with such cohomology form a thick subcategory, and finite truncations prove the assertion.

This gives one geometric description of a whole bounded part of the integral construction over fields. It retains the grading at a boundary circle, forgets that grading on filling the circle, and performs the compatible fillings indexed by K. In particular the cochain computation is unaffected by the other arithmetic components of the representation space.
