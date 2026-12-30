# Finite witnesses for a fixed outgoing test on the reflected elliptic algebra

Date: 2026-11-19T14:20:56+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the rational resonant example with b−a=3δ and its [finite tests on the reflected opposite algebra](2026-11-19-140015-a-resonant-elliptic-pencil-with-a-two-dimensional-space-of-kernel-vectors.md#finite-tests-on-the-resonant-reflected-algebra). Denote this last three-vertex algebra by A. Its four first arrows form the space E, its four last arrows form B, and its twelve-dimensional corner space is H. Fix a basis c₁,…,c₁₂ of H. Write O,Y,Z for the source, middle and sink of an A-module W. Let N be the sum of the three outgoing tests in the linked note. Two assertions hold.

1. There is a finite enlargement of the incoming test that keeps the infinite division representation and removes every finite common orthogonal with dim Z=1, including the known seven-dimensional witness.
2. For every finite M with Hom(M,N)=0, some nonzero finite W has Hom(M,W)=Hom(W,N)=0. This holds without any hypothesis on the division representation. In particular the torsion class defined by N cannot be generated as a torsion class by one finite module.

## Two equations for the outgoing test

The first outgoing summand, an injective cogenerator of the last two layers extended by zero, requires W to be generated at its source. Then its first arrow map E⊗O→Y is onto. Denote the kernel by K and its four coordinate maps into O by πᵢ. The second test uses L(I), the free-middle lift of the endpoint sink injective I with spaces k¹²,k. A map from W to L(I) is given by its sink functional ψ. Its source components must be ψcⱼ, and those source maps extend over the middle precisely when each ψcⱼπᵢ kills K. Vanishing to L(I) is equivalent to

    Σᵢ,ⱼ cⱼ πᵢ(K) = Z.

The third summand, R(V), is the cofree-middle lift of the endpoint dual of the multiplication representation S₁→S₂ in the polynomial ring on H. A map to V on endpoints is determined by a map from Z to H* with components ψᵢ satisfying ψᵢcⱼ=ψⱼcᵢ. Indeed these identities give precisely the symmetric form needed at the other vertex. Thus vanishing to R(V) means surjectivity of

    d_W : Λ²H ⊗ O → H ⊗ Z,
    (cᵢ∧cⱼ) ⊗ v ↦ cᵢ ⊗ cⱼv − cⱼ ⊗ cᵢv.

This description is natural for morphisms of endpoint representations.

## Removing the witnesses with a one-dimensional sink

For a finite witness of the original pair the corners jointly inject O into Z¹², the source has dimension at least two, the first arrow map is onto and its kernel is nonzero. When Z=k, identify O with an o-plane in H*, where 2≤o≤12. For each such o and 0≤m<4o, take the Grassmannian of o-planes with tautological source bundle S. Inside the relative Grassmannian of (4o−m)-planes K in E⊗S, require the four aggregate last-arrow rows E⊗S→k defined by the corner evaluations to kill K. This closed incidence scheme T is projective. Its universal module has bundles S, (E⊗S)/K and the trivial line. All its fibres are generated at the source, since the corners are jointly injective and some corner is nonzero. Every finite common orthogonal with this sink dimension occurs, after framing its sink.

Every fibre has zero Hom to N. Indeed nonzero K has some nonzero projection, and the jointly injective corners carry some such projection nontrivially to the line. For R(V), dualizing d gives the equations ψᵢcⱼ=ψⱼcᵢ between linear forms on O, with ψᵢ scalars. A nonzero tuple ψ would force all forms cⱼ to be proportional, whereas they span O* of dimension at least two.

Choose a very ample twist on each nonempty T. For large d, let G_d be the module of sections of the three bundles of the universal module twisted by d. Evaluation onto every rational fibre is surjective. Also Hom(G_d,N)=0. To see this, tensor a finite projective presentation of the opposite-side module DₖN with the universal module. Its cokernel vanishes by the fibre test just proved and Nakayama. After twisting sufficiently, the map on global sections is onto by Serre vanishing for its coherent kernel. Taking sections of sums of vertex bundles gives the tensor presentation for G_d, proving the assertion. The same vanishing argument applied to the surjective first-arrow and corner rows shows that G_d is generated at its source.

Write J for the indicated division representation on the reflected opposite algebra. There are three corners whose actions u₁,u₂,u₃, after one change of sink frame, satisfy u₁=1 and [u₂,u₃] invertible. Indeed on the primal chart the three are ℓ,ℓt,ℓy₁. On the opposite chart left normalization gives simultaneous conjugates of tᵒᵖ,y₁ᵒᵖ and their commutator is a unit. Extend the three corner directions to a basis. For e large enough S(e) is globally generated. Given a section q of S(e), write aᵢq for the section of the twist of the sink line obtained from the i-th corner. For a section h of the line bundle of degree d−2e in these twists, put vᵢ=h(aᵢq)q. Then aᵢvⱼ=aⱼvᵢ. For any morphism to J, using the corner with action 1 gives f_o(vᵢ)=uᵢf_o(v₁); the equations for i,j=2,3 force f_o(v₁)=0. Hence every vᵢ is killed.

The sections (aᵢq)q generate S(2e). In any geometric fibre the q specialize to a spanning family. Allowing arbitrary linear combinations gives every fibre vector over the geometric field; for each nonzero vector some aᵢ evaluates nontrivially. The span of these quadratic expressions is obtained from sections over k itself: expand on a k-basis of H⁰(S(e)), taking each basis section and each sum of two. Therefore finitely many of these products generate S(2e) as a sheaf. After another sufficiently large twist their multiples by sections of the twisting line span the sections of S(d), by vanishing for the kernel of this sheaf surjection. We have shown Hom(G_d,J)=0. Take a sufficiently large d for each of the finitely many incidence schemes. Adjoining all their G_d to the original incoming test preserves both required vanishings and gives a nonzero map into each finite candidate with dim Z=1.

## A family with no small nonzero source images

The following construction only uses the four arrows on each cut, twelve corners, and that the relation space in B⊗E contains no geometrically decomposable nonzero tensor. The latter condition holds here. Before taking the opposite, the four relations split into the two X and the two Y relations supported on disjoint first-arrow spaces. In each colour every nonzero combination has tensor rank two, since in its four matrix-unit last-arrow coordinates the coefficients at the two first arrows have disjoint supports and are both nonzero. The Y basis is obtained by an invertible change of last-arrow coordinates. Projecting a decomposable relation to either colour would have rank at most one. Taking the opposite preserves tensor rank.

Fix two independent first arrows v,w∈E. Put L₀={(bv,bw): b∈B} in H⊕H and P=(H⊕H)/L₀. Every nonzero scalar projection of L₀ to H is injective, because b(λv+μw) is a nonzero product for b≠0 and (λ,μ)≠(0,0). In particular dim L₀=4 and dim P=20. For n≥1 take O=k²⊗kⁿ and Z=k^(11n). With e₁,e₂ a basis of k² put

    K = {v⊗e₁⊗u + w⊗e₂⊗u : u∈kⁿ},      Y=(E⊗O)/K.

Choose a map g:P⊗kⁿ→Z. The quotient of H⊗O onto P⊗kⁿ followed by g gives all corner actions. The last arrows descend to Y precisely because g kills the pairs in L₀⊗kⁿ before quotient. The projections of K span O, so the formula for L(I) gives vanishing whenever the corners span Z. The vertex dimensions are (2n,7n,11n).

There is a nonempty open of g with d_W invertible. For n=1 write A₁,A₂:H→k¹¹ for the two corner matrices. For each (λ:μ) the map from the parameter g to λA₁+μA₂ is onto Hom(H,k¹¹), since the subspace (λ,μ)H meets L₀ trivially. Matrices of rank at most ten have codimension two, so the incidence with the one-dimensional pencil leaves a nonempty geometric open where every pencil member is onto. By the Kronecker form the pencil is the single rectangular shift block of size (11,12): a regular block would drop rank somewhere geometrically, a tall block would prevent surjectivity, and the column excess leaves just one wide block. Basis changes in H and Z preserve invertibility of d_W. Thus use matrices dropping the last and first coordinate. The dual kernel of d_W consists of 12-by-11 matrices Ψ for which ΨA₁ and ΨA₂ are symmetric. Symmetry gives zero first and twelfth rows of Ψ. For 2≤i≤12 and 1≤j≤10 it gives Ψᵢⱼ=Ψᵢ₋₁,ⱼ₊₁ by the two symmetries; the eleventh column is zero because Ψᵢ,₁₁=Ψ₁₂,ᵢ₋₁ for i≥2. Hence Ψ=0. Both sides of d_W have dimension 132. Direct sums of n such choices prove nonemptiness of the invertibility open for every n.

We may at the same time require every proper nonzero subspace S⊂O to have corner images spanning a space of dimension strictly greater than 11 dim(S)/2. For dim S=s, its image E_S from H⊗S into P⊗kⁿ has dimension at least 8s. Indeed projection onto the first H⊗kⁿ coordinate injects (H⊗S)∩(L₀⊗kⁿ) into (Bv)⊗pr₁(S), of dimension at most 4s. For fixed S the restriction of g to E_S is arbitrary. Rank at most ⌊11s/2⌋ has codimension at least

    (8s−11s/2)(11n−11s/2) > s(2n−s)

for 0<s<2n. The right side is the Grassmannian dimension. Stratifying by dim E_S gives the same upper dimension bound for the incidence of all bad pairs. Its image is closed by projectivity of the Grassmannian. There are finitely many s. These opens and the invertibility open meet in the irreducible affine parameter space, and they admit a rational g over our infinite starting field. Invertibility of d_W forces the corners to span Z. This proves Hom(W,N)=0.

Finally let Hom(M,N)=0 and take 2n>dim M_o. Any morphism M→W has a source-generated image I. Surjectivity of d_M descends to d_I by the endpoint surjection. Injectivity of d_W restricts to d_I by the inclusions. Consequently 66 dim I_o=12 dim I_z. If I_o is nonzero, it is a proper subspace of O; its corner images already span strictly more than (11/2)dim I_o, contradicting equality. If I_o=0 then I=0 by source generation. This gives the promised finite common orthogonal for every M. The construction answers the fixed-outgoing-test problem even for incoming tests unrelated to the elliptic chart.
