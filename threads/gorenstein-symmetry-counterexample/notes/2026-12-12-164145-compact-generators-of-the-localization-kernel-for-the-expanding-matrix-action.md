# Compact generators of the localization kernel for the expanding matrix action

Date: 2026-12-12T16:41:45+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Use the [smooth connective algebra L and the matrix action](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md). Write A=H⁰L, write f:D(L)→D(L) for the fully faithful endofunctor, and g for its left adjoint. The convention is left modules. Then

    ker g is generated as a localizing subcategory by finitely many compact objects.

The key point is to use three-term tests. A two-term map between vertex sums which is invertible on all f-images has the same vertex counts on the two sides, by unimodularity. In the directed algebra A this would already be an isomorphism on the sums of projectives, by triangularity and positivity of the multiplicities. In a three-term test we can have zero alternating count at each vertex and still test a nontrivial condition at the middle term.

## Three-term tests

For each vertex z and old label i use V_{z,i} as in the path criterion. It gives the space at z of fSᵢ, where Sᵢ is the old simple. At the outside vertices p,o,P,Q,t the dimensions are

    r_p(i)=1,          r_z(i)=1+[i=z] for z=o,P,Q,t.

Between two distinct outside vertices in increasing order we have paths for all labelwise scalar matrices. From p to any internal vertex z and from any such z to t we also have these paths, including when z is on the line. Here internal means strictly between p and t. The resulting matrices prescribe the action on the fSᵢ simultaneously.

Consider a diagram of tests on an A-module N,

    N_p^a  ─α→  N_z^b  ─β→  N_t^c,                                 (1)

given by paths. Allow z=p with α absent or z=t with β absent. Require the matrices to be labelwise scalar on the prescribed coordinates and (1) to be exact at the middle for each fSᵢ. Use only outside units if z is outside, and require one of the two maps to be absent if z is a line vertex.

We will construct a compact L-module K such that

1. RHom(K,fSᵢ)=0 for every i;
2. RHom(K,X)=0 implies exactness at the middle of (1) on each HʲX.

### Completing the matrices

Complete (1) to a diagram D₀→D₁→D₂ of vertex sums, using only the following nonzero blocks:

    first map:     p→internal,    internal→t,    p→t,
    second map:    p→internal,    internal→t,    p→t.

Here D₀ will have p and internal vertices only and D₂ internal vertices and t only. Give D₁ exactly the sum of the vertex counts of D₀ and D₂. In D₀ use 15m copies of p and 2m copies of each of o,P,Q. In D₂ use 10m copies of t and 2m copies of each of o,P,Q. If z is on the line use also b copies of z in D₀, hence in D₁. The integer m in this proof is free to be arbitrarily large, independently of the earlier tag parameter.

Make the complete sequence short exact on all the fSᵢ, separately for each i. To check the counts, let U,W be the total dimensions from p in D₀ and from t in D₂, and C,D the internal dimensions in D₀,D₂ on that label. Thus U=15m, W=10m or 20m, and C,D each lie between 6m and 8m plus a bounded contribution. Use the following pairings in the two maps:

    block                   first          second
    internal→t                 C            D−U+W
    p→internal              C+U−W              D
    p→t                      W−C             U−D.

All six counts tend to infinity. Pair each coordinate in D₀ and D₂ with a separate coordinate of D₁, using the indicated blocks. These numbers use exactly the required dimensions at each position. The second map is zero on the coordinates reached by the first.

Reserve the indicated b middle copies for (1), allowing no other entries in their incoming rows or outgoing columns. For z internal choose a basis there splitting image and complement for (1) and adapt bases of the first p copies and last t copies to α and β. This uses rank(α) pairs in the first p→internal block and rank(β) pairs in the second internal→t block. For z=p or t this just reserves pairs in one p→t block by injectivity or surjectivity. The remaining counts are nonnegative for large m and the unpaired spaces can be matched arbitrarily within the blocks. Returning to the original coordinates preserves the required middle rows and columns. This proves existence of simultaneous matrices since we can take arbitrary scalar matrices separately on every label in each of the indicated blocks.

Use actual path entries in A giving these matrices and the chosen α,β literally at the reserved middle positions. For the other entries use the outside units or paths supplied at the start. The two maps have product zero in A: a composable pair can only pass through an internal middle vertex. A line vertex there is entirely reserved with one map absent. Hence the product uses only outside units, where the composition equations reduce it to its actual matrix. This matrix is zero by the matching.

### The compact test

Use the vertex projectives contravariantly to represent the three vertex sums. Lift the two maps to closed degree-zero maps, and lift the zero product by a homotopy, possible by the equality in H⁰L. The resulting three-term twisted complex K of projectives is compact. Equivalently RHom(K,X) has associated columns D₀(X),D₁(X),D₂(X) placed in horizontal degrees 0,1,2, with the given maps between adjacent columns and the homotopy between the extreme columns. There is no longer compatibility required to square to zero.

In the finite column filtration the first-page differential on cohomology is the given diagram evaluated on HʲX in every row j. For X=fSᵢ it gives zero on the second page by short exactness. For arbitrary X the middle column of the second page survives, since any further differential changes the column by at least two. This holds without boundedness of X. Thus vanishing of RHom(K,X) gives exactness in that column. In particular a vector supported at the reserved middle copies and killed by β is a cycle. Being a boundary it lies there in the image of α, by projection to these copies. This proves properties 1 and 2.

## Recognizing the image on modules

We give a finite list of diagrams (1). In the following discussion N is any A-module satisfying their middle exactness, without finiteness assumptions. Use Jᵢ:p→t for the unit from label i to the first coordinate at i, J=∑ Jᵢ and J′:p→t for the unit to the extra t-coordinate on label t. We use the same symbols for their maps on N.

First require the following injections and surjection, respectively, by using z=p or t:

    J: N_p → N_t,          (x,y) ↦ (Jx+J′y, (J−J_t)y)  from N_p² to N_t²,
    (J,J′): N_p² → N_t.

The second injection on label t reads both entries in distinct coordinates of the first output. On any other label it reads them in distinct outputs. The other two tests also hold on every fSᵢ.

At o let Iᵢ:p→o be the unit to the first coordinate of label i, I=∑ Iᵢ and let E:o→t read just the extra coordinate of o to its own label. Use the test

    N_p ─I→ N_o ─E→ N_t.

It has the required middle exactness on the fSᵢ. Now I on N is injective because J factors through it. Each Iᵢ lands in ker E. Thus there are endomorphisms πᵢ of N_p with Iπᵢ=Iᵢ. Postcomposing by the sum of first-coordinate units gives Jπᵢ=Jᵢ, and using individual first-coordinate units gives Jⱼπᵢ=δᵢⱼ Jⱼ. Hence the πᵢ are mutually orthogonal idempotents of sum 1. Likewise J′πᵢ=δᵢₜ J′. Write Uᵢ=im πᵢ. The two tests involving J′ give exactly the isomorphism

    N_p ⊕ U_t → N_t,          (x,y) ↦ Jx+J′y.

For each internal z choose individual paths

    a_λ:p→z,           b_λ:z→t

for every coordinate λ at z of every label i(λ), inserting from p and reading to the first coordinate in t. We require

    b_μ a_λ = δ_{μλ} J_{i(λ)}        in A.

For outside vertices this is the multiplication law. On the line use the paths in the [construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#producing-the-paths), reading by C_h after the u arrows for the common coordinates and by b_z for the extra. The equality follows from uₐ A_{a−1,h}=A_{a,h}, the killing of extra input, the equations on b_z and (2) of that construction.

Require by two tests (1) that the row of the a_λ is onto N_z and the column of the b_μ is injective from N_z. These hold on the fSᵢ. The product above and injectivity of J identify N_z with the sum over λ of the U_{i(λ)}. Indeed each a_λ kills the other summands, is injective on the indicated one, and the images are independent by applying the b_μ. Their sum is the whole space.

In these coordinates all outside units have the prescribed actions. To see this, precompose and postcompose with individual coordinate maps through p and t, using the outside multiplication equations. We already know the action of every unit p→t. At a line vertex the incoming maps on the allowed columns give precisely the isomorphism just obtained, by the formula for a_λ. These are exactly the conditions characterizing the heart image in the [embedding construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#the-heart-and-the-assignments). The reading of the old arrows there works on arbitrary label spaces. Thus N is in the image.

## Generation

Each test K belongs to ker g: g preserves compacts since f preserves sums, and maps from gK to all shifted simples vanish by property 1. A nonzero compact over L would have a highest nonzero cohomology and a nonzero map to a shifted simple.

The joint right orthogonal to these finitely many K is therefore at least the image of f. Conversely every object of the orthogonal has all its cohomology modules in that image, by property 2 and the recognition just proved. The image is closed under triangles, sums and products by full faithfulness and the finite matrix prescription. It contains all the bounded objects with those cohomologies by truncation, then all bounded-above such objects by the homotopy limit of their lower truncations, then all such objects by the homotopy colimit of their upper truncations. The comparisons are isomorphisms on cohomology since the truncations stabilize in each degree and products and sums here are exact on the underlying complexes. Hence the orthogonal is exactly the image. Localization at the finite compact tests has this same local subcategory and thus the same kernel, proving the assertion.

The opposite-side localization on right modules given on compacts by projective duality has the same compact-generation property. Indeed the compact quotient of per L by the thick closure of the K is per L after idempotent completion, by compact localization. Taking opposites and using projective duality gives the corresponding quotient for right modules. Passage to Ind then gives the localization generated by those dual compacts. On vertices the functor on compacts is obtained by substituting the very same matrices, now on right vertex projectives with the dual variance.
