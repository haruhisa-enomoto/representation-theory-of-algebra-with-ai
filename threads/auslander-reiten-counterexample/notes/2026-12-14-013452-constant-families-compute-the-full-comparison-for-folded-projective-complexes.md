# The entire comparison for a folded projective complex and arbitrary negative products on a circle

Date: 2026-12-14T01:34:52+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

This refines the [folded examples](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md) by identifying both dg categories and the actual comparison on all pairs. For the finite line see also the [ordinary line algebra](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md) and the [variant for a prescribed simple](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md). The latter keeps only one end relation, whereas here we need both. This argument is independent of an existing ARC witness. Terminology and earlier references for folding and differential modules are in the first note.

Fix any field k. Let R be a finite-dimensional k-algebra and A=R[ε]/(ε²), with ε central, internal weight 1. For a bounded complex P of finite right R-projectives let M(P) be the graded A-module with M(P)ⁱ=Pⁱ and xε=d_P x. For such P,Q put V(P,Q)=Hom_R^•(P,Q), with its ordinary Hom differential and composition. Use u of cohomological degree −1, internal weight 1 and zero differential. The algebra k[u,u⁻¹] is associative graded, without any graded-commutativity relation on the odd generator. Set

    V̂(P,Q)=V(P,Q)⊗k[u,u⁻¹]

with the graded tensor-product composition. Write σ_{≥0} for brutal cohomological truncation (keep all maps in degree zero). Denote ordinary and singular Hom cochains by E,S, computed on bounded-above projective resolutions and their quotient by finite-support cochains.

**Theorem.** Simultaneously on all P,Q the comparison of dg categories on these objects has the following model, compatible with the internal weights:

    E_A(M(P),M(Q)) → S_A(M(P),M(Q))  ≃  ( σ_{≥0} V̂(P,Q) ↪ V̂(P,Q) ).

More precisely there are dg functors from the model to E and S inducing quasi-isomorphisms on morphism complexes and forming a commutative square. Hence the weight-zero part of the comparison is modeled by σ_{≥0} V(P,Q)→V(P,Q). If the weight scaling parameter has infinite order, taking the [graded mapping torus](2026-12-13-234629-a-multiplicative-mayer-vietoris-calculation-for-all-three-hom-complexes.md) in either model gives the comparison on these objects by tensoring this last inclusion with the exterior algebra on a degree-one generator.

## Projective resolutions and constant families

Write L(P)⁻ʳ=(⊕Pⁱ)⊗_R A for r≥0, placing x⊗1 in weight i+r for x∈Pⁱ. Augment by the action and use the following homogeneous differential from step r≥1:

    Dᵣ(x⊗1)=d_P x⊗1+(−1)ʳ x⊗ε.

These maps square to zero. A vector x⊗1+y⊗ε belongs to the kernel at step r exactly when x=(−1)^{r+1}d_P y, including r=0 for the augmentation. It is Dᵣ₊₁((−1)^{r+1}y⊗1). This proves exactness. Extracting the ε-coefficient gives Hom_A(M(P),A)≅Hom_R(⊕Pⁱ,R), with inverse h↦[x↦h(d_P x)+h(x)ε]. The same holds for every A-module. As this resolution splits over R, positive regular Ext vanishes.

For a homogeneous f∈V(P,Q)^{n+w} represent f⊗uʷ by the constant family

    L(P)⁻ʳ → L(Q)^{n−r},          x⊗1 ↦ (−1)^{wi} f(x)⊗1,     x∈Pⁱ,

where both terms exist. In S take the class modulo finite support. In E take n≥0 and extend by zero where the target does not exist. This has weight w. The ε-components of the Hom differential cancel since (−1)^{r−n}=(−1)^n(−1)^r. The other part is the same formula for d_V f since d_P raises i by one. For ordinary cochains at n≥0 the last possible component causes no discrepancy since the target at cochain degree n+1 then ends at r=n+1. In the singular case all discrepancies in finitely many positions disappear. Composition of g⊗uᵛ after f⊗uʷ introduces (−1)^{v(n+w)}, exactly the tensor-product sign. This proves the dg assertions.

## Why all tails reduce to constants

In cochain degree n and weight w an arbitrary tail is a pair of sequences modulo finite support,

    aᵣ∈V^{n+w},       bᵣ∈V^{n+w−1},    x⊗1↦aᵣ(x)⊗1+bᵣ(x)⊗ε.

There are finitely many weights in each cochain degree, since P,Q are bounded and the r cancels in the weight computation. Filter by the degree of the underlying R-map in V, keeping degrees at least j. This is a finite filtration. All differential terms using d_P or d_Q raise this degree. At the associated graded the only remaining differential goes from the first sequence to the second sequence one cochain degree higher,

    (aᵣ) ↦ ((−1)^{r−n}(aᵣ−aᵣ₋₁)).

It is onto by solving recursively from any starting index, and its kernel consists exactly of eventually constant sequences modulo finite support. The constant-family map gives precisely this kernel in every degree at the associated graded. Induct up the finite filtration to obtain the quasi-isomorphism to S. This proof uses all product cochains, without passing a tensor product through an infinite product.

For E the regular-dual vanishing already gives HⁿE→HⁿS an isomorphism for n>0 by the finite-support triangle. In degree zero cycles of σ_{≥0} V̂ are exactly all A-linear module maps on folding, since the sign (−1)^{wi} changes the chain-map sign into commutation with ε. These are the maps induced by our constant families. Ordinary E has no negative cohomology. This proves the theorem.

## Realizing a nonpositive dg algebra on the weight-zero part

Suppose C is any finite-dimensional nonpositive dg k-algebra in degrees [−s,0]. Construct the graded algebra D generated by C and ∂ with ∂²=0 and ∂b=db+(−1)^{|b|}b∂, so D=C⊕C∂=C⊕∂C as in the [one-end proof](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md). Take vertices 0,…,s with eⱼReᵢ=D^{j−i}, and impose both end relations,

    kill ∂C at target j=0,             kill C∂ at source i=s.

These subspaces are ideals in the finite matrix algebra before quotienting. At the missing end any additional degree-one composition gives ∂²=0 and a degree-zero element of C has differential zero. More explicitly, outgoing products at 0 have degree zero or one and thus use C⁰, C⁻¹∂ or C⁰∂, all of which send ∂C to ∂C or zero. Incoming products at s use C⁰, ∂C⁻¹ or ∂C⁰, which give the other assertion. There is no overlap of the killed spaces in the corner (0,s), since C^{−s−1}=0.

Put Pⁱ=eᵢR and use ∂ as differential. The constant diagonal action

    C → V(P,P),          b↦(Pⁱ → P^{i+|b|} by b)

is a unital dg algebra map. Products work since C has no positive degrees, so an intermediate index between two valid endpoints is always present. The differential is the commutator in (2) of the one-end proof. At either boundary, the missing term is exactly one of the imposed relations.

Filter both sides by the underlying degree of the C-coefficient, retaining coefficients of degree ≥j. End relations are filtered since the correction d b raises that degree by one. On the associated graded this is the calculation with zero differential on C. In particular for each m=0,…,s the block with coefficient C^{−m} has s−m+1 positions for b on the diagonal of degree −m, and s−m positions for the ∂-entry on the diagonal of degree 1−m. For m≥1 the latter run from source m to source s−1, since the two outer positions were killed. For m=0 they run from 0 to s−1. The differential is successive differences up to a common sign, hence surjective with kernel precisely the constant tuples. The map is therefore a quasi-isomorphism on the associated graded and thus a quasi-isomorphism.

In particular every finite nonpositive dg algebra, without an augmentation hypothesis, occurs as the endomorphism dg algebra of a bounded complex of finite projectives up to quasi-isomorphism. If C⁰=k and C⁻¹=0, the brutal nonnegative truncation of V(P,P) has just the diagonal scalars of the vertices and the successive differences onto the degree-one arrows. Its unit is a quasi-isomorphism.

**Circle consequence.** Let C₀ be any unital dg algebra with finite total cohomology, no positive cohomology, H⁰=k and H⁻¹=0. If k has a unit of infinite order, there is an ordinary framed circle V of height one in either torus model with

    (E(V)→S(V))  ≃  (Λ(τ) → C₀⊗Λ(τ)),          |τ|=1,

via the unit on C₀, compatibly with all products. To see this take a finite nonpositive model C with C⁰=k,C⁻¹=0 by the finite-model argument of the simple realization, starting with degree −2 cycles because H⁻¹=0. The results above give the comparison before and after forming the torus. The height is one by positive regular Ext vanishing on M(P) and its nonzero ordinary dual. The twisted arrow derivation gives the frame, since the identity has weight zero and survives the weight projection. Both H⁰ and H¹ of the comparison are isomorphic, and cohomology above them vanishes. Hence this circle passes the ordinary tensor test of [claim 120](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md). In characteristic zero one can take it on either side of the two-circle path space construction. Arbitrary negative products in C₀ are allowed before joining.
