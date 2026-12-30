# Invariant subspaces of powers of every four-dimensional coefficient

Date: 2026-11-18T13:25:33+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** In the two orthogonal subspace tests equivalent to full Asai, a nonzero witness of arbitrary dimension implies a nonzero finite witness over every field if the geometric basic coefficient E has dimension at most four. Both test multiplicities are unrestricted. In unbounded dimension the same conclusion holds if rad(R)E is uniserial of length two and dimension two, or if the radical layers of E have dimensions (1,m,1) from top to bottom, or under the duals of these conditions. Here R is the basic action algebra over the algebraic closure. All of these cases admit uniformly open arithmetic models of the varieties of invariant subspaces of E⊗V, with arbitrary multiplicity space V and arbitrary subspace dimension.

Pass to the geometric basic action by a full idempotent. This preserves the invariant-subspace configurations and their scalar maps. For the arithmetic argument it suffices to cover every geometric point of the invariant Grassmannians by images of smooth charts, in all multiplicities over a single arithmetic localization. A hypothetical bicompact failure then has finite witnesses on closed fibres. Their two vanishing Hom conditions are open and lift to a finite witness on the geometric generic fibre. This argument and the cases of dimension at most three and of square-zero radical in dimension four were proved in the [small coefficient theorem](2026-11-18-123733-small-coefficients-and-matrix-unit-actions-in-the-subspace-test.md). We work over an algebraic closure and spread a basis of R and its radical, primitive idempotents, radical layers, and the fixed action matrices together. Direct summands and dimensions in these fixed spaces persist after localization. All variable parameter spaces below concern finite V.

## Extending a configuration from a uniserial radical of length two

Let L=rad(R)E have dimension two and radical length two. Write its middle and bottom coordinates in bases adapted to the primitive idempotents. Some radical element carries the middle coordinate to the bottom, and all radical actions on L are scalar multiples of that map. For an invariant K₀⊆L⊗V write X for its middle projection and Z for its intersection with the bottom. Thus X⊆Z⊆V and the remaining datum is a map s:X→V/Z. If the two coordinates have different idempotents this map is zero. A simultaneous change of frame in V puts every configuration in a sum of members of one finite list. Choose flags for ker s⊆X⊆Z and split off a basis of im s in V/Z. Each nonzero elementary entry of s uses a separate pair of basis vectors, and every remaining vector is a separate one-dimensional component. These forms work over all geometric fibres.

For each finite list member (V_i,K_i) compute the socle of (E⊗V_i)/K_i as the common kernel of the radical of R. Keep the finitely many kernel ranks and idempotent components by localization. For K₀ written as a sum of these configurations, the quotient by K₀ and its socle are the corresponding sums. Every invariant K with K∩(L⊗V)=K₀ gives a semisimple K/K₀ in this socle, since rad(R)K lies in the intersection. Conversely choose arbitrary idempotent subspaces in the socle with direct sum disjoint from (L⊗V)/K₀, and take their inverse image. Disjointness is open on a product of Grassmannians. These Grassmannians and arbitrary frames of V give smooth covers, with only the finite list of ranks kept in advance. This covers arbitrary top dimension. Annihilators in the dual space identify the geometric invariant Grassmannians for E with the corresponding ones for the dual coefficient over the opposite algebra.

## Simple top and bottom with three radical layers

Let the successive layers have dimensions 1,m,1. Split the layers respecting their idempotents, and denote the middle space by L. A radical element acts by a vector a from the top into L, a covector b from L to the bottom, and possibly a scalar c from top to bottom. The vectors a span L because the first radical layer is generated from the top. The products ba' span the full top-to-bottom scalar block, since the second radical layer is nonzero. Write B⊆L* for the span of the covectors, which decomposes over the middle idempotents.

For an invariant subspace of E⊗V let X⊆V be its top projection, Z⊆V its pure bottom part, and Y⊆L⊗V the middle projection of its intersection with the two lower layers. Invariance gives X⊆Z and
```
L⊗X ⊆ Y ⊆ ker(L⊗V → (L/Bᵒ)⊗(V/Z)),
```
where Bᵒ is the annihilator in L. Conversely choose X⊆Z first, then the idempotent components of Y between these two bounding subspaces. For prescribed dimensions these are flag and Grassmann bundles. The lower intersection is the graph, modulo Z, of a map h:Y→V/Z, supported only at the bottom idempotent. To describe the rest choose a middle lift l:X→L⊗V at the top idempotent and a bottom lift at that idempotent when it equals the bottom one. Using redundant full lifts covers all subspaces. For each radical element the remaining equation in V/Z is
```
h(a⊗x) = b l(x)     (x∈X).
```
The c term vanishes because X⊆Z. Only the restriction h₀ to L⊗X and the projection l₀ of l to (L/Bᵒ)⊗(V/Z) occur. The allowed h₀ and l₀ have the indicated idempotent components, and all extend or lift. The displayed linear equations on these components are one fixed scalar system tensored with Hom(X,V/Z). Keep its rank once. The remaining choices are locally affine bundles, so these charts work in every multiplicity.

## Four successive one-dimensional layers

Choose homogeneous coordinate vectors numbered 1,2,3,4 from bottom to top, with respective idempotent indices i₁,…,i₄. Write the entries of a radical element as linear functionals on rad R:
```
      1   2   3   4
1         x   u   w
2             y   v
3                 z .
```
Each of x,y,z is nonzero by the four radical layers. Their linear dependences and the ranks of the fixed scalar systems used below are kept on the arithmetic base. For a subspace K of E⊗V take the leading coordinate spaces F_j of its intersections with the first j layers. Each adjacent radical entry is nonzero somewhere, so F₄⊆F₃⊆F₂⊆F₁⊆V. Parametrize this flag. A system of lifts generating K consists of a vector at position j with entry s∈F_j there and earlier coordinates T_pj(s), p<j. Each T_pj:F_j→V may be chosen zero if i_p≠i_j, since K splits over idempotents. All such lifts with these zero masks give idempotent-stable subspaces and every desired K has such lifts.

Put A=T₁₂, B=T₂₃, C=T₃₄, D=T₁₃, G=T₂₄. Let π_j:V→V/F_j be projection and A'=π₁A. Extending A' to a map A₀:V→V/F₁ can be done locally using a flag splitting. To test radical invariance subtract the prescribed lifts from the top coordinate down. On the third layer the only condition is (1); on the fourth one first obtains (2).
```
(1)   x π₁ B = y A'|F₃ .
(2)   y π₂ C = z π₂ B|F₄ .
```
For s∈F₄ the second-layer remainder v s+y C(s)−z B(s) lies in F₂ by (2). Subtract its lift using A and reduce the bottom entry modulo F₁. The last equation is
```
x π₁G − z π₁D|F₄ + u π₁C − v A'|F₄ − y A₀C + z A₀B|F₄ = 0.       (3)
```
Here w s is already in F₁. The choice T₁₄ is free whenever the idempotents permit it.

Reduce (3) as an equation in (rad R)* modulo the span of x,z, using bars for the classes. The condition for solvability in G,D is exactly
```
ū π₁C − v̄ A'|F₄ − ȳ A₀C = 0.                                    (4)
```
Indeed the remaining expression before choosing G,D is supported on the dual of the block e_{i₁}(rad R)e_{i₄}. This follows also termwise using the masks on A,B,C. The intersection of span(x,z) with that dual block is spanned by x if i₂=i₄ and by z if i₃=i₁, considering only the available terms. These are precisely the cases in which G or D can be chosen. Their projections, and the restriction of D to F₄, can take arbitrary values in the allowed slots. Thus solving (3) gives an affine bundle of constant rank over solutions of (1),(2),(4).

If ȳ=0, all three remaining equations are linear in A,B,C. In local frames split V into the five pieces of the flag. For each ordered pair of pieces the equations and masks use one fixed scalar matrix on the allowed components, tensored with the maps between those two pieces. Only finitely many scalar matrices occur, irrespective of their multiplicities, so their ranks can be kept on one open. Their kernels give vector bundles.

If ȳ≠0, y is independent of x and also of z. Equations (1),(2) then give
```
A'|F₃=0,       B(F₃)⊆F₁,       B(F₄)⊆F₂,       C(F₄)⊆F₂ .
```
In particular (4) says exactly A'C=0. Stratify the induced map F₂/F₃→V/F₁ by its rank, using its kernel and image and an isomorphism of the resulting spaces. If the idempotent mask kills A, take rank zero. These rank charts are smooth and the kernel of A' in F₂ is a subbundle. Choose C with image in that kernel and B with the two displayed image conditions, subject to their masks. These are linear bundles. The remaining choices of lifts and the solutions of (3) are locally affine. This gives a smooth covering in all flag dimensions, with no further arithmetic localization.

Finally if dim E=4 and rad(R)²E≠0, radical length three gives layer dimensions (2,1,1), (1,2,1), or (1,1,2). The first case has a two-dimensional uniserial radical and the second has simple top and bottom. In the third the bottom is exactly the socle since the middle line acts nontrivially under the radical and a top vector has nonzero second-radical image. The second socle layer is the middle line, since the second radical kills precisely the two lower layers. The dual therefore has dimensions (2,1,1). Radical length four is the flag calculation above. Together with the square-zero cases this exhausts dimension four. A failure of the every-field scalar test now requires geometric basic coefficient dimension at least five.
