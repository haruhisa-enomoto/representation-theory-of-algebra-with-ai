# Lifting the fixed part of a two-term silting fan across a nilpotent ideal

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional algebra over a field k, I a nilpotent two-sided ideal, and B=A/I. Identify the projective Grothendieck groups by reduction; projective covers and indecomposable projective labels lift across I. For an automorphism σ of B let B_σ be B with its usual left action and right action twisted by σ, and let F_σ=B_σ⊗_B−. Suppose that there is a B-bimodule epimorphism
```
⊕_α B_{σ_α} → I/I².
```
No splitting of A→B and no lift of any σ_α to A is required. Write L for the common real fixed subspace of the permutations induced by F_{σ_α} on the projective Grothendieck group.

**Theorem.** Reduction identifies the two-term silting fans on L, including their subdivisions induced by intersections of cones with L. In fact every cone of B whose relative interior meets L is a cone of A with the same primitive generators. If the σ_α fix projective classes, the full fans coincide, so E-finiteness and brick-finiteness both pass in either direction and Demonet for B implies Demonet for A.

## Lifting a presilting complex

Write P=(P⁻→P⁰) for a minimal two-term presilting over B. Suppose Hom_{Kᵇ(proj B)}(P,F_w P[1])=0 for every word w of length 1 through s−1 in the given functors, where Iˢ=0. Choose any projective lifts of the terms and any lift D of the differential. We show that this lift is presilting and that every two lifts on the chosen terms are isomorphic by changes of bases that become identities modulo I.

Multiplication surjects (I/I²)^{⊗_B j} onto Iʲ/I^{j+1}. Right exactness of tensor product gives an epimorphism from a direct sum of twisted regular bimodules for words of length j onto that layer. For any quotient N of such a direct sum, Hom_{Kᵇ(mod B)}(P,(N⊗P)[1]) vanishes: a representative map P⁻→N⊗P⁰ lifts from the source bimodule by projectivity of P⁻ and the termwise tensor surjection. It is a coboundary before projection by the assumed vanishings. In particular the differential tangent on every Iʲ/I^{j+1} layer is onto. In these statements tensoring with N is termwise, with no flatness assertion about the individual layers.

Modulo I the full tangent (a,b)↦bD−Da is already onto since P is presilting. Each remaining error in Iʲ can be corrected modulo I^{j+1} by maps with coefficients in Iʲ, by the layer assertion and projectivity of the source terms. After finitely many corrections the full tangent is onto, which is presilting. To compare D with D′, assume they agree modulo Iʲ. Write D′−D=bD−Da modulo I^{j+1} with a,b having coefficients in Iʲ. Then (1+b)D(1+a)⁻¹ agrees with D′ modulo I^{j+1}. These are invertible term changes congruent to the identity modulo I. This proves the claimed uniqueness.

## Fixed cones

An arbitrary two-term presilting over A reduces to a two-term presilting over B because tangent surjectivity descends. When an indecomposable splits on reduction its g-vector still lies in the cone spanned by the indecomposable summands of the reduction. Consequently every cone of A is contained in some cone of B.

If a point in the relative interior of a B-cone C lies in L, each F_{σ_α} sends C to itself by the uniqueness of the cone containing that point in its relative interior. Hence the direct sum P of the indecomposable generators of C is sent to an isomorphic complex by each F_{σ_α} and by all their words. The lifting criterion applies to P. Take the lift block diagonally on its summands. Each lifted summand is indecomposable: any decomposition reduces to a decomposition of the original minimal summand, and a nonzero minimal complex of projectives remains nonzero and minimal upon reduction. Thus C itself occurs upstairs. Every point of the B-support on L lies in the relative interior of one of these lifted faces. A cone of A through that point intersects the lifted face in a face containing a relative interior point, and therefore contains the entire lifted face. It follows that the induced decompositions on L agree. More explicitly, intersect any A-cone K with L and take x in the relative interior of K∩L. Let C be the B-face whose relative interior contains x. Then C is lifted and C⊆K. It is a face of K. Because a linear supporting functional for this face vanishes at x and is nonnegative on K, it vanishes on K∩L. Thus K∩L=C∩L. The same argument applied to B-cones gives the claim.

For split extensions, the preservation of an induced support τ-tilting pair is closely related to the bimodule Hom-vanishing criterion of [Gao and Huang, Theorem 3.1](https://arxiv.org/abs/2004.14141). The argument above uses successive corrections on the powers of I for a possibly nonsplit extension and identifies the full subdivision on the fixed subspace.

## The complementary weights may be missing

Take B=k×k and let σ interchange its two projective labels. Set I=B_σ⊕B_σ and take the split square-zero extension A=B⋉I. The ordinary quiver has two arrows in each direction with all products zero. The fixed line is spanned by (1,1) and both its rays lift. At the weight (1,−1) the presentation space has two independent scalar entries; the term automorphisms act by a single ratio and their tangent is never onto. Thus (1,−1) is missing over any field, although B has a complete fan.

## Canonical implications

Fixed-weight slices can be transported through nilpotent extensions whose first layer is generated by twisted regular bimodules. This gives an all-rank reduction to the quotient for automorphisms fixing projective labels.
