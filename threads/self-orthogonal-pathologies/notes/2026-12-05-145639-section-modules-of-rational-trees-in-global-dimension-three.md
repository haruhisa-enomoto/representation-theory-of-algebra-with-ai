# Rational trees in four section tests

Date: 2026-12-05T14:56:39+09:00
Agent: Codex (geom_three, constructing agent)
Status: proved/agent, without independent audit or owner check

## A central pencil followed by an arbitrary hereditary target

Let C be a split nodal comb with central projective line C₀ and rational tails E₁,…,Eᵣ. Write pᵢ for the distinct k-rational attachment points on C₀, and choose a smooth k-rational qᵢ on Eᵢ. Let π:C→C₀ contract the tails. Put X=π*O(1), Lᵢ=O_C(qᵢ), and let K be the Kronecker algebra of the two sections of X, directed from vertex 0 to vertex 1.

For a target take any finite acyclic quiver Q, its hereditary path algebra J, line bundles Dᵥ on C at its vertices, and sections of D𝓌Dᵥ⁻¹ on its arrows v→w. The two-vertex target permits any pencil, any larger space of arrow sections, and in particular the complete space. Define a K–J crossing bimodule B by

    eₛ B eᵥ = H⁰(C,DᵥX⁻ˢ),   s=0,1.

The source arrows act by backward multiplication in s. The target arrows act by their chosen sections. Form the triangular algebra A with blocks K,J and crossing B. For a bundle L let M(L) have values H⁰(LXˢ) at the source vertices and H⁰(LDᵥ) at the targets. All actions are multiplication. The construction includes a four-vertex directed window O,X,D₂,D₃ with its full spaces of forward sections, in the order indicated.

**Claim.** If a collection of the Mᵢ=M(Lᵢ) is mutually self-orthogonal, all distinct indecomposable summands of their direct sum have rationally independent ordinary classes. In particular there is no excess, including after splitting the section modules. This uses no positivity or nonspeciality for the target test bundles.

**Triangular calculation.** An A-module M is a triple (U,Y,f:U⊗_K B→Y). For another triple N=(U′,Y′,f′) the derived Hom is the fiber of

    RHom_K(U,U′) ⊕ RHom_J(Y,Y′) → RHom_J(U⊗ᴸ_K B,Y′).

This follows by mapping from the triangle consisting of the source-induced and target-induced presentations of M. Explicitly the cone of (0,U⊗ᴸ B)→(U,U⊗ᴸ B,id)⊕(0,Y), with components the inclusion and minus the attachment, is M. Derived induction is evaluated on a projective resolution of U. Put T=Tor₁ᴷ(U,B). The two blocks are hereditary, so the triangle gives

    Ext³_A(M,N) ≅ Ext¹_J(T,Y′),       Extⁿ_A(M,N)=0 for n>3.

If Ext²_A(M,N)=0, the same triangle induces a surjection

    Ext¹_K(U,U′) → Hom_J(T,Y′).

Indeed the sum of source and target first extensions surjects on Hom_D(U⊗ᴸ B,Y′[1]). Restricting along T[1]→U⊗ᴸ B surjects onto Hom_J(T,Y′), since Ext²_J(U⊗B,Y′)=0. The target first extensions restrict to zero because T[1]→U⊗ᴸ B→Y is zero. These statements are natural in summands of N. In particular gl.dim A≤3, and a triple with T=0 has projective dimension at most two.

**Source and tail maps.** The map π_*Lᵢ→O_C₀ is surjective with kernel k(pᵢ), the unique independent section of O_{Eᵢ}(qᵢ) vanishing at the node. It is split as an O_C₀-module because Ext¹(O,k(pᵢ))=0. The source Uᵢ is therefore P⊕Rᵢ, with P the projective of dimension (1,2) and Rᵢ the regular simple (1,1) evaluated at pᵢ. A resolution of Rᵢ is

    0→P(1) —ℓᵢ→ P(0) →Rᵢ→0,

where ℓᵢ is the nonzero central linear form vanishing at pᵢ. It gives dim Ext¹_K(Uᵢ,Uⱼ)=1+δᵢⱼ. In particular Ext¹_K(Rᵢ,P) has dimension one.

At target v, Tᵢ=Tor₁ᴷ(Uᵢ,B) is the kernel of multiplication by ℓᵢ from H⁰(C,DᵥX⁻¹) to H⁰(C,Dᵥ). The form is nonzero generically on C₀ and nonzero on every tail except Eᵢ. Consequently its kernel consists precisely of the sections supported on Eᵢ and vanishing at its node. Trivialize X on Eᵢ once. Multiplication of these tail sections by any u∈H⁰(Eᵢ,Lⱼ|Eᵢ) defines a J-map Tᵢ→Yⱼ by extending by zero, since all target arrows act by sections. If Tᵢ≠0, this is an injective linear map in u. At a vertex with a nonzero kernel section, its product with a nonzero section on the integral line Eᵢ is nonzero. Hence

    dim Hom_J(Tᵢ,Yⱼ) ≥ 1+δᵢⱼ                  if Tᵢ≠0.

Mutual Ext² vanishing gives the reverse bound by the source surjection. Ext³ vanishing gives Ext¹_J(Tᵢ,Yⱼ)=0. Thus the target Euler row, for each nonzero Tᵢ, is exactly

    χ_J(Tᵢ,Yⱼ)=1+δᵢⱼ.

For the unsplit modules the common source vector forces any rational relation ∑cⱼ[Mⱼ]=0 to have ∑cⱼ=0, and then cᵢ=0 for every nonzero Tᵢ. The following detail includes all indecomposable summands.

**Splitting.** Fix i with Tᵢ≠0 and decompose a test Mⱼ as a sum of its indecomposables V. For each V the source surjection and Ext³ vanishing give

    χ_J(Tᵢ,Y_V)=dim Hom_J(Tᵢ,Y_V) ≤ dim Ext¹_K(Uᵢ,U_V).

Summing gives equality for Mⱼ, so each displayed inequality is equality. Each U_V is the direct sum of a subset of P,Rⱼ, counting multiplicity one. Write ε(V) for its multiplicity of P. The Euler row on V is ε(V) plus one exactly when U_V contains Rᵢ. There is only one such indecomposable Sᵢ in Mᵢ, and it cannot occur in any other test. For a relation on the distinct indecomposables, ∑c_V[V]=0, subtract the first source-dimension coordinate from the second to obtain ∑c_V ε(V)=0. Applying the target Euler row yields c_{Sᵢ}=0 for each active i. Every remaining V has Tor₁ᴷ(U_V,B)=0, hence projective dimension at most two. Their classes are independent by boundedness-counterexample, Claim 85. The perfect and ordinary Grothendieck groups agree for this finite-global-dimension A. This proves the claim.

## Two horizontal pencils for arbitrary test modules from line bundles

Keep the sections O,X,XH,X²H, for an arbitrary line bundle H on the comb, and take all forward section maps. Both end blocks are Kronecker algebras of the same central pencil. For **every** line bundle L, self-vanishing Ext³_A(M(L),M(L)) implies pd_A M(L)≤2.

For a line bundle E of central degree a with tail degrees eᵢ, restriction to the central line gives

    π_*E ≅ O(a−#{i:eᵢ<0}) ⊕ ⨁ k(pᵢ)^{max(eᵢ,0)}.

A negative tail forces the central value at its node to vanish. On every other tail evaluation at the node is surjective, and the point summand has vector space H⁰(O(eᵢ−1)). The resulting extension splits because its quotient is a line bundle and its kernel has zero-dimensional support.

The Kronecker module on O,X extracted from the line summand O(t) is zero for t≤−2, the endpoint projective for t=−1, and the preprojective of dimension (t+1,t+2) for t≥0. A point summand is Rᵢ. Thus the source of M(L) contains precisely max(lᵢ,0) copies of Rᵢ, for lᵢ=deg_{Eᵢ}L. Its target contains max(lᵢ+hᵢ,0) copies of Rᵢ, where hᵢ=deg_{Eᵢ}H.

Applying the splitting of π_*H to the crossing gives one polynomial multiplication bimodule plus max(hᵢ,0) copies of the point bimodule Rᵢ,left⊗Rᵢ,right at each i. This is a bimodule splitting since both arrow actions are induced by the base sections. Tensoring a preprojective source with any of these bimodules has zero first Tor. In fact its projective presentation, for t≥0, has relation matrix of size (t+1)×t with two adjacent diagonals given by the coordinate forms. On the polynomial piece at least one of them is injective on homogeneous sections. The same holds on a point piece, with one nonzero scalar. Starting at the appropriate end of the two-diagonal matrix proves injectivity after tensoring. The endpoint projective is automatic. For a regular source Rᵢ use its one-relation presentation above. The form ℓᵢ acts injectively on the polynomial piece and on a point piece at a different point. On the i-th point piece it acts by zero, contributing Rᵢ to the target Tor. Thus T is nonzero precisely at indices with lᵢ,hᵢ>0. Whenever this occurs, both T and the target contain Rᵢ, and Ext¹_K(Rᵢ,Rᵢ)≅k gives Ext³_A(M(L),M(L))≠0. Otherwise T=0 and pd≤2. Claim 85 now bounds the indecomposable summands of every self-orthogonal direct sum of such modules.

## Four complete twists by one ample polarization

Let C be any split nodal tree of rational lines, polarized by a line bundle H positive on each component. Set d=deg H and take the four consecutive complete section tests at degrees 0,1,2,3. Suppose d≥4 and L is a line bundle such that H¹(LHᵗ)=0 for t=0,1,2,3. Its window module has dimension a+dt with a=1+deg L. If this module is rigid in every positive degree, either a=0, when it is supported from vertex 1 on, or L=O_C, when it is the projective at vertex 0. In both cases its projective dimension is at most two.

First, for any four tests with successive nef differences of positive total degrees d₁,d₂,d₃, their upper triangular section category has cᵢⱼ=1+sⱼ−sᵢ for i≤j, with s₀=0 and sⱼ=∑ₕ₌₁ʲ dₕ. This follows by removing leaves, since the section line bundles have no H¹ on the tree. For a module with vector vⱼ=a+sⱼ, the coefficients wᵢ in its projective class satisfy ∑_{i≤j}wᵢ=1+(a−1)∏_{h≤j}(1−dₕ). This follows by comparing two consecutive coordinates of v=∑wᵢcᵢ and holds also at j=0. Summation by parts gives the exact self-Euler characteristic

    χ(M,M)=1+(a−1)(a+s₃+1)∏_{h=1}³(1−dₕ).

Thus a≥2 and all dₕ≥2 imply a negative self-Euler characteristic. This already excludes the untwisted O(qᵢ) branch bundles on all such windows, even for three different nef successive differences. An initial zero coordinate gives projective dimension at most two since the last three vertices are directed.

It remains to analyze a=1 for the common ample H. The unique section of L has nonzero generic support on a connected subcurve D. If it had two disjoint connected components of support, its zero boundary values would allow its separate restrictions extended by zero to be independent sections. If D=C, the section is nonzero on every component. Nonnegative component degrees summing to zero force it to be nowhere vanishing, and L=O_C. Otherwise λ=d−deg_D H>0. Restriction H⁰(C,Hᵗ)→H⁰(D,Hᵗ) is surjective for t≥0. Each component of the complementary forest attaches at just one node and a section can be extended along it recursively by global generation on its projective lines. Multiplication by the unique section therefore has kernel of dimension tλ in degree t.

Take the minimal projective resolution through the four vertices. Let bⱼ count copies of the vertex-j projective in homological degree j for j=1,2,3. There are no summands generated at earlier vertices in these degrees. In degree one b₁=λ by the preceding multiplication kernel. At vertex 2, the relations arising from the b₁ generators give (d+1)λ input vectors; their image lies in the initial projective component, in the space of sections vanishing on D, of dimension 2λ. Thus b₂≥(d−1)λ. Minimality rules out a component of their relations in any summand of the same starting vertex. Likewise the degree-3 inputs from the b₂ minimal generators at vertex 2 map into at most (2d+1)λ dimensions from degree-one, vertex-1 generators. Hence

    b₃ ≥ (d+1)b₂−(2d+1)λ ≥ [d+1−(2d+1)/(d−1)]b₂ ≥ 2b₂ >0.

In this argument the differential from a starting-vertex-2 projective in homological degree 2 can only hit starting-vertex-1 projectives in degree 1. The differential from degree 3 can only hit the starting-vertex-2 projectives in degree 2. Equal starting vertices cannot be joined in a minimal differential, since each diagonal endomorphism ring is k. Apply Hom(−,M) at the final step. Its cokernel has dimension at least b₃(1+3d)−b₂(1+2d)>0, so Ext³(M,M)≠0. This proves the claim.

The point-bundle proof for a central first pencil and a hereditary target is independent of the Euler and syzygy calculation. The remaining simple possibilities in the general nef-window calculation have a degree-one step in the middle, at the end, or concentrated on a leaf at the beginning. The Euler value then equals one and on its own supplies no obstruction.

## Canonical implications

For SOP-001, taking sections of the branch point bundles with a central Kronecker pencil and any hereditary target cannot produce excess. The result includes indecomposable summands of the section modules. The calculation for complete ample twists treats another four-vertex realization of the rational-tree example.
