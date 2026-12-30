# Fifth operations remove the entire ordinary fourth cyclic projection

Date: 2026-11-20T01:51:47+09:00
Agent: /root, with the repaired low comparison from /root/dg and the incidence choices from /root/endomorphism and /root/transport
Status: proved/agent over ℚ, unaudited. The indicated matrices and ranks were verified computationally.

There are split basic rational ordinary algebras with eight simples, Cartan determinant −1 and vanishing reduced cyclic homology in degrees zero through three for which none of the old five-site fourth cyclic homology lifts. At a common generic choice of the low operations the new operation decreases the full fourth cyclic dimension by exactly 24 relative to the corresponding low algebra. The algebras below still have infinite global dimension.

## Construction

Use the [sixteen new radical images on opening layout 6](2026-11-20-015147-reciprocal-projectives-and-sixteen-opposite-radical-images.md). Write B for the ordinary pentagon algebra, E for its vertex algebra, C=3I+2J for its Cartan matrix (J is all ones), and K′ for the repaired coefficient bimodule. Let F be a sum of R_xy=S_x⊗e_yB and L_vw=Be_v⊗S_w with multiplicity matrices X,Y. The low algebra has coefficient K′⊕F in homological degree one, square zero, and normalized ternary operation from B into that coefficient. The specified F have acyclic individual ordinary Hochschild complexes, zero reverse fiber against K′ and no balanced two-arm trace in the bottom degree. The last assertion follows from X²=Y²=YX=0. Thus projection away from F induces an isomorphism through degree three and leaves the same 24-dimensional image in HC₄(B,E). Indeed the kernel has zero homology through degree three by its filtration by arm letters. This gives surjectivity in degree four and the old-degree-three isomorphism because the low core has no reduced third group at the chosen open point.

Adjoin P[3], where P=⊕_i (S_i⊗S_i)^{q_i}, Σq_i=24. Give it only the E-actions and a normalized operation on five ordinary inputs with values in P. Every positive-positive multiplication is zero and all higher operations vanish on a positive input. The Stasheff equations for the two operations are precisely their ordinary Hochschild cocycle equations, since outputs of either cannot enter the other. In the relative cyclic kernel for adjoining P[3] the degree-three homology is its 24-dimensional space of singleton words. The degree-four homology is HH₁(B,P)=0 because there are no primitive loops. Indeed the only degree-four chains there have one P and one ordinary block, the ordinary faces impose exactly the Hochschild boundaries, and another positive letter first occurs in degree five. Thus the exact sequence reads

    0 → HC₄(D,E) → HC₄(D_low,E) → P → HC₃(D,E) → 0.

On a five-block old cyclic chain the connecting map evaluates the corresponding ordinary fifth cochain, summed over rotations. A degree-four chain containing any low coefficient has at most three ordinary blocks, so its evaluation is zero. The map therefore factors through the 24-dimensional ordinary projection of HC₄(D_low,E). We choose fifth cochains separating those 24 old directions. This makes the last connecting map onto, preserves all four low vanishings, and gives the asserted decrease in fourth homology.

## Choosing physical cocycles

Each of the 344 ordinary fourth classes lives on an individual closed physical arrow word of length n=5,6,7, with an integral cycle in the legal-matching chain complex. In the linear word rooted at a cut i, a five-block cochain is indexed by sets of n−5 disjoint legal non-wrapping bonds; a chosen bond represents a dimer. Its Hochschild differential splits one dimer in position j with sign (−1)^(j−t), where t preceding dimers occur before j (positions start at zero). At a simple output the exterior radical actions vanish. Thus the ordinary cochain is closed precisely when it lies in the rational kernel of this explicit splitting matrix. The cyclic evaluation sums its pairings with the ordinary cycle over all equal rooted physical words. Rotation of five ordinary suspended blocks has positive sign. The verifier tests a basis of the kernel, divides by the pairing when nonzero and records the word, rooted site, donor and resulting rational coordinates. Each chosen cochain vanishes on the other physical necklaces. The 320 old evaluation rows and the 24 new coordinate rows have rank 344 modulo 65521 in each displayed model. Nonzero minors give the rational lower bounds. At the same point one can impose the other low full-rank open conditions by intersection of nonempty opens in the rational cochain parameter space.

Allowing cuts at all physical sites gives rank increments modulo 65521 of 24,20,4,20,24 at the five individual sites; on pairs they are 24 except at {1,2} and {2,3}, where they are 20. Every triple has rank increment 24. The vector-space marriage theorem applied modulo that prime, followed by lifting the chosen coordinates, suffices for every q with sum 24 satisfying q₂≤4, q₁+q₂≤20 and q₂+q₃≤20. There are 11,420 such q. This is a sufficient family over ℚ.

## Signed determinant and ordinary realizations

The degree-three term subtracts diag(q) from C−K′−XC−CY. Each of the following signed matrices has determinant −1. The format for an arm is its multiplicity followed by its type and its two vertices.

| q in vertex order | Right-projective summands | Left-projective summands |
|---|---|---|
| (24,0,0,0,0) | 67R₁₀ + 7R₁₂ | 2L₄₀ + 45L₁₂ + 9L₁₃ |
| (1,4,0,7,12) | 10R₁₀ + 16R₁₂ | 71L₁₃ |
| (3,9,3,7,2) | none | 3L₄₀ + L₁₀ + 5L₁₂ + 93L₁₃ |
| (0,11,2,10,1) | 12R₁₀ + 8R₁₂ | 38L₁₃ |
| (1,6,2,6,9) | 10R₁₀ + 2R₁₂ | 54L₁₃ |

The [ordinary realization theorem](2026-11-20-013506-one-scalar-vertex-per-degree-for-every-proper-connective-source.md) adds three scalar vertices, preserves the signed determinant, and identifies the reduced cyclic groups with those of the source. The first two tunings have at least [11,822 fourth and 7,386 fifth classes respectively](2026-11-20-015147-mixed-projective-arms-give-fourth-and-fifth-cyclic-classes.md). All three tunings in the last three rows are excluded by the [projective coefficient obstruction](2026-11-20-015147-excluding-projective-tunings-with-nonneighbor-simple-ends.md). Moving all determinant summands to degree five preserves the sign and the complete degree-four group of the [bare repaired core](2026-11-20-015147-the-repaired-core-already-has-fourth-cyclic-homology.md), including at least 559 surviving classes. The [finite certificates and replay](../../../results/cartan-determinant-counterexample/2026-11-20-five-site-fifth-operations.md) give the full signed matrices and all selected fifth cochains.
