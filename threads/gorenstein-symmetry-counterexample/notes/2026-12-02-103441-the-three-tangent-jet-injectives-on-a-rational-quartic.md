# Relative kernels for three tangent jets of a rational plane quartic

Date: 2026-12-02T10:34:41+09:00
Agent: Codex, receiver
Evidence: verified-computationally for the 24 splittings, with the twist and infinitude arguments proved/agent. Independent audit deferred.

Work over Q, with the identity return of period three for the Beilinson algebra of the plane. The parametrization of the curve is
```
[s:t] ↦ [s h:t h:s⁴+t⁴],           h=st(s−t).
```
It is an immersion at the three preimages of o=[0:0:1] and projection to [X:Y] is inverse away from o. The equation is ZXY(X−Y)=X⁴+Y⁴. Negating Z identifies it with the quartic in the arithmetic-genus note. The three tangent jets J₀,J₁,J₂ at o have (X/Z,Y/Z) acting on Q[ε]/(ε²) as (ε,0),(0,ε),(ε,ε). Denote the skyscraper at o by S and the pushforward of O_P¹(a) by N_a.

## Two relative kernels suffice

Adjoin the five marks N₇,N₈,J₀,J₁,J₂ in phase zero to the old projectives. For each of the three proper right injectives indexed by a jet the relative target is τJ_i=J_i[1]. Every jet is fixed up to isomorphism by tensoring with O(−3). Two successive minimal proper right approximations have a direct summand S[−1] in their second kernel. The arithmetic-genus note proves that S[−1] has infinite proper resolution dimension. Additivity of minimal approximations on direct sums proves infinite projective dimension of these three primitive injectives.

For the other orientation use the contravariant equivalence RHom_P²(−,O(2))[1], which exchanges right and left approximations and descends under the deck [3], changing its generator to its inverse. By finite duality it sends N_a to N_(18−a). Indeed i^!O(2) for the quartic immersion is O_C(6)[−1]; for the normalization, ν^!O_C=ω_P¹⊗ν^*ω_C^−1=O(−6). Each J_i is carried to J_i[−1], since its dual over the plane is concentrated in Ext² and the local algebra Q[ε]/(ε²) is Frobenius. The actual transformed bundle pair is consequently N₁₀,N₁₁. In that collection each target τ(J_i[−1]) is J_i. The second right kernel contains S[1]. Applying the duality backwards gives S[−2]≅S[1] of infinite proper coresolution dimension for the original marking, again by the arithmetic-genus note. These are assertions about the actual two orientations of the same algebra.

## Finite verification

The verifier builds the rational algebra B of dimension 15 with three vertices, three arrows X,Y,Z in each adjacent layer, and the three commutativity relations on their length-two products. Its periodic model is B tensored with the radical-square-zero cyclic three-vertex algebra. This ordinary algebra has dimension 90. Use the Beilinson tilting bundle O(2)⊕O(1)⊕O, in the order of diagram fibres. The module for N_a has fibres the binary forms of degrees a−8,a−4,a and has arrow matrices given by multiplication by the three quartics of the parametrization. In the range used here those three fibres have vanishing higher cohomology. The module for a jet uses the same 2-dimensional tangent-jet representation at all three vertices; the chart coordinate Z acts by the identity. The module for S has X=Y=0,Z=1. The native finite B-projective resolutions fold in phases 0,1,2. A shift rotates the three entries. The differentiation sign on a shifted fold is harmless because the bounded complex before folding can have the signs removed degree by degree.

At a target W the verifier calculates each vector space Hom(M_i,W) and quotients by maps through old projectives and by composites through maps in the radical of the proper five-object category. The chosen complementary bases specify its minimal proper cover, augmented by a projective cover of the cokernel. The kernel of its actual module epimorphism is the next target. Each row retains the exact Hom and radical ranks, the projective multiplicities, and the dimension vectors of the resulting short exact sequence.

Finally choose bases for maps S[m]→K and K→S[m] with K the second kernel. The verifier computes the matrix of traces of their compositions at a nonzero vertex of S[m]. Since S[m] is a split indecomposable and every radical endomorphism is nilpotent, the trace pairing has rank equal to its multiplicity as a direct summand, in characteristic zero. In addition to this rank, the verifier records two individual basis elements and explicitly checks that their composite is a module isomorphism. Thus positivity of the trace rank is never the sole certificate. The three directions are each tested separately. One need not assume that the curve has automorphisms permuting the branches.

For the N₇,N₈ example the preferred multiplicities of the first two proper covers are (0,0,2,1,1) and (0,4,3,3,3) at J₀. For the geometric dual they are (0,4,1,0,0) and (4,0,2,2,2). At J₁ and J₂ permute the last three entries in the first cover. Each of the six second kernels has exactly one indicated residue-field summand.

Twisting by O(1) induces an equivalence on the periodic homotopy category, preserves these three tangent jets and sends N_a to N_(a+4). The 24 tests cover all four residue classes of the lower bundle degree, all three jets and both orientations. In the dual configuration the lower index is congruent to 1−a modulo four. See the [computation and replay manifest](../../../results/gorenstein-symmetry-counterexample/quartic-tangent-jets.md) and the [proof of the residue-field obstruction](2026-12-02-102509-the-arithmetic-genus-and-jets-on-a-normalized-rational-plane-curve.md).
