# Cyclic subspaces of codimension at most one on two projective spokes

Date: 2026-11-23T09:39:16+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic rank-three E-finite algebra over an algebraically closed field. Consider a two-spoke projective sign orthant, oriented with a common source by taking the opposite if necessary. Let Hᵢ be its two nonzero spaces of projective maps, S the common source ring and Rᵢ the two target rings. Suppose that for general hᵢ∈Hᵢ,

    codim(Rᵢhᵢ,Hᵢ) ≤ 1,      codim(hᵢS,Hᵢ) ≤ 1       (i=1,2).

Then this orthant contains only finitely many indecomposable two-term presiltings. There is no bound on the dimensions of the Hᵢ, on the radical length, or on the maps between targets.

In particular, at dimensions (3,3) it suffices that the local action at both ends of each spoke be nonscalar. The rank-three Demonet implication holds whenever each primitive corner of the basic algebra has dimension at most two.

## Five cones of multiplicities

Write E for the source stalk in degree −1 and Lᵢ for the target stalks in degree zero. Let Pᵢ be the complex with differential hᵢ, and T the complex with differential (h₁,h₂) on one source copy and one of each target. Integral coverage lets us choose the hᵢ so that P₁,P₂,T are all presilting. Indeed each condition is open dense in the corresponding affine matrix space. We also impose the generic rank conditions below. These complexes can be used in the [quiver of degree-one maps](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) whether or not T is indecomposable.

Use x for the source multiplicity and yᵢ for the targets. There are five unimodular cones.

| Range | Generating list |
|---|---|
| x≥y₁+y₂ | E, P₁, P₂ |
| max(y₁,y₂)≤x≤y₁+y₂ | P₁, P₂, T |
| yᵢ≥x≥yⱼ, for (i,j)=(1,2) or (2,1) | Lᵢ, Pᵢ, T |
| x≤min(y₁,y₂) | L₁, L₂, T |

For example the multiplicities in the second list are x−y₂, x−y₁, y₁+y₂−x. In the third list they are yᵢ−x, x−yⱼ, yⱼ. We write [X,Y]¹ for Hom in the homotopy category from X to Y[1]. A graph with at most one arrow on each unordered pair of three vertices has Dynkin or affine underlying graph. Such a list has finite presilting type under the present coverage, by the quiver-root estimate and exclusion of rational accumulation directions in rank three.

## The two one-leaf complexes

Write Dⱼᵢ=eⱼAeᵢ for changes from target i to target j, and set

    uᵢ=dim Hᵢ/Rᵢhᵢ,       vᵢ=dim Hᵢ/hᵢS,
    cᵢⱼ=dim Hⱼ/(Dⱼᵢhᵢ+hⱼS)     (i≠j).

These are respectively the dimensions of [Pᵢ,Lᵢ]¹, [E,Pᵢ]¹ and [Pᵢ,Pⱼ]¹, by taking the differential space modulo the two term compositions. In particular cᵢⱼ≤vⱼ≤1.

We claim c₁₂+c₂₁≤1. If both were one, then v₁=v₂=1 and Dⱼᵢhᵢ⊆hⱼS for general independent pairs in both directions. Neither Hⱼ is a cyclic right S-module, since otherwise a general vector would generate it. Hence its top Hⱼ/Hⱼ rad S has dimension at least two by Nakayama's lemma. The image of hⱼS in that top is the line of hⱼ. Keeping a general hᵢ fixed and varying hⱼ forces Dⱼᵢhᵢ to have zero projection to the top. By linearity DⱼᵢHᵢ⊆Hⱼ rad S. This argument works in both directions.

Pass to the two tops, on which the source acts scalarly and the intertarget changes vanish. Take at each target an Rⱼ-module quotient of dimension two, using a composition series. At multiplicities (2,1,1) the resulting matrix space has dimension eight. Its acting group has effective dimension at most 4+2+2−1=7, since a split local algebra on a plane has image of dimension at most two and the common scalar is redundant. The projection is linear, surjective and equivariant, so the original open orbit would give an open orbit here. This proves the claim.

## The arrows at T

We have [T,Pᵢ]¹=0 since Rᵢhᵢ+hᵢS=Hᵢ. The latter equality is the open-orbit tangent equation for hᵢ, whose stabilizer is the invertible locus of the linear intertwining equations. Also [T,Lᵢ]¹ is a quotient of [Pᵢ,Lᵢ]¹ by the additional subspace Dᵢⱼhⱼ. This quotient map is induced by the chain projection T→Pᵢ. All arrows out of the Lᵢ and all arrows into E vanish.

Let bᵢ=dim[Pᵢ,T]¹. The degreewise split sequence Lᵢ→T→Pⱼ for j≠i is a triangle. Its exact sequence gives

    [Pᵢ,Lᵢ]¹ → [Pᵢ,T]¹ → [Pᵢ,Pⱼ]¹ → 0.

The last map is onto because [Pᵢ,Lᵢ]²=0. Thus bᵢ≤uᵢ+cᵢⱼ≤2. If bᵢ=2, both outside spaces have dimension one, the inclusion Lᵢ→T has nonzero action on the first, and the projection T→Pⱼ surjects onto the last. In particular bⱼ≤1, since cⱼᵢ=0.

The lists E,P₁,P₂ and L₁,L₂,T now have simple underlying graphs. The same holds on P₁,P₂,T unless some bᵢ=2. In this event its arrows are Pᵢ⇒T, Pᵢ→Pⱼ and possibly Pⱼ→T. The doubled direct edge maps onto [Pᵢ,Pⱼ]¹ by the fixed projection T→Pⱼ. The [direct-edge and path bisections](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md#the-five-pivot-positions-at-dimensions-three-and-two) give finite type on this cone.

It remains to treat Lᵢ,Pᵢ,T when bᵢ=2, as all its arrows are simple otherwise. Choose the extension triangle

    Lᵢ → Z → Pᵢ → Lᵢ[1]

of a nonzero class ξ in the line [Pᵢ,Lᵢ]¹. It is presilting and compatible with both its endpoints by [one-sided bisection](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md). Composing ξ with Lᵢ→T gives a nonzero class in [Pᵢ,T]¹ by the preceding exact sequence. Hence [Z,T]¹ has dimension at most one, by applying Hom(−,T) to the new triangle. Precomposition with T→Pᵢ carries ξ onto a generator of [T,Lᵢ]¹ whenever the latter is nonzero. Since [T,Pᵢ]¹=0, applying Hom(T,−) gives [T,Z]¹=0. The two subdivided lists are Pᵢ,Z,T and Lᵢ,Z,T. The first has at most a doubled and a single arrow into T, and the second has a simple underlying graph. The same path bisection finishes the first. This treats all integral multiplicities.

## Three small primitive corners

On a three-dimensional spoke a nonscalar endpoint action gives a cyclic subspace of dimension at least two at a general vector. In fact a linear operator preserving every line is scalar. This proves the (3,3) assertion.

If every primitive corner has dimension at most two, the tangent equation Hᵢ=Rᵢhᵢ+hᵢS immediately gives both codimension bounds. Each endpoint span has dimension at most two and the spans share khᵢ. This applies to both orientations of every mixed orthant. Single-spoke orthants have finite type by rank-two bisection. Finiteness of the complete list of indecomposable two-term presiltings is equivalent to brick-finiteness. In particular a brick-infinite algebra in this class has infinitely many bricks of one ordinary dimension vector stable for a single integral weight, by the fixed-weight characterization of E-finiteness.
