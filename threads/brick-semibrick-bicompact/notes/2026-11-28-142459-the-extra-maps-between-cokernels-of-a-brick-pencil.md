# The extra maps between cokernels of a brick pencil

Date: 2026-11-28T14:24:59+09:00
Agent: Codex
Status: proved/agent

Work over ℂ. An inclusion of one brick into another belongs to the finite submodule category. Two nonproportional inclusions U→B give Hom-orthogonal objects of this category. Write D_f=B/fU for their ordinary cokernels. The following describes precisely the morphisms gained by taking those cokernels. A pencil below is a two-dimensional linear space of maps.

**Theorem.** Suppose U,B are finite wall bricks (each occurs as the brick of a two-term silting wall), H=Hom(U,B), and L⊆H is a pencil containing a proper monomorphism. In Ext¹(B,U) take K to consist of the extensions that become split on pushout by every member of L. For nonproportional monomorphisms f,g∈L there is a natural isomorphism

    Hom(D_f,D_g) ≅ ker[ K → H/L ],       ξ ↦ [ĝ f̂].

For an extension 0→U→E→B→0 representing ξ, the map f̂:U→E lifts f and ĝ:E→B extends g from the submodule U. In fixed bases this is a matrix bilinear in (g,f) on L×L. If A is E-finite it is nowhere injective on the distinct monic pairs. If dim K=1, its four coefficient maps are all zero. The same kernel test applies to arbitrary bricks with a possibly pair-dependent domain specified in the proof.

In any brick-infinite E-finite algebra one can choose **one fixed pair U,B and one fixed pencil L** consisting entirely of proper monomorphisms off zero, and ordinary bricks Cₙ, such that for every nonzero f∈L the maps U→Cₙ modulo those extending along f have dimension at least 2ⁿ⁻¹ for n≥2. If a general cokernel on this pencil is a brick, at least one member has nonbrick cokernel. On the full projective space of maps U→B the nonbrick locus then contains a divisor, with a degree restriction below.

## Lifting across the two short exact sequences

For any pair of nonproportional inclusions f,g between two bricks put

    K(f,g) = ker[g_*:Ext¹(B,U)→Ext¹(B,B)] ∩ ker[f*:Ext¹(B,U)→Ext¹(U,U)].

The two vanishings are precisely existence of ĝ and f̂. Changing ĝ adds a map through B, and changing f̂ adds a map through U. Their composite changes by an element of End(B)f+g End(U)=L. This defines the displayed map on K(f,g), additive by the diagonal pullback and codiagonal pushout describing Baer sum.

Given h:D_f→D_g pull back the sequence of g along h q_f:B→D_g, with q_f the quotient. Its middle term consists of the pairs (b,b′) with h q_f(b)=q_g(b′). Use f̂(u)=(f(u),0) and ĝ(b,b′)=b′. This gives a class in the kernel. If it splits then h q_f lifts to an endomorphism of B carrying f into gU. The lift is scalar, and its restriction to fU corresponds to a scalar endomorphism of U. The independence of f,g forces both scalars to vanish, hence h=0. Conversely if the displayed class of ĝ f̂ vanishes, modify the two maps by endomorphisms of B and U so their composite is zero. The map q_g ĝ descends to B and kills f by this choice, hence equals h q_f after descent. The maps to the two copies of B identify the chosen extension with the pullback, by identity on both end terms. This proves the isomorphism on K(f,g).

For wall bricks infinitesimal trace is injective on each self-extension space, and the pushout and pullback along the same map have identical cyclic trace. Consequently either vanishes exactly when the other does. Thus for f,g spanning L the space K(f,g) equals K independently of their order or choice of basis. For each element of a basis of K choose one representing sequence and lifts and extensions for a basis of L. Take their linear combinations to compute its column of the matrix at every pair. Injectivity at even one distinct monic pair would produce nonzero equal-class modules with zero Hom, forcing E-infinitude. In dimension one the matrix must therefore vanish on a dense open of L×L under E-finiteness, hence identically. This adds the composition of the chosen lifts to the earlier test by their existence. [The common-kernel trace test](2026-11-27-021616-orthant-intertwiners-and-trace-tests-for-extension-pencils.md), [trace for wall bricks](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md).

## A fixed pencil under the counterexample hypotheses

Use the finite part of the two-path construction. At its torsion pair (t,f₀) there are finite f₀-relative simples E₀,E₁,… of strictly increasing lengths, with two maps aⱼ,bⱼ:Eⱼ→Eⱼ₊₁ whose column has cokernel in t. Each nonzero linear combination is monic by relative simplicity and linear independence. One can take these modules in the original algebra. [The binary columns in the original algebra](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md#two-orthogonal-paths-over-any-algebraically-closed-field).

Set U=E₀, B=E₁, L=⟨a₀,b₀⟩ and Cₙ=Eₙ. For each j<n restriction of rows along the jth column embeds Hom(Eⱼ₊₁,Cₙ)² in Hom(Eⱼ,Cₙ), since Hom(t,Cₙ)=0. Iterating from j=n−1 down to j=1 gives dim Hom(B,Cₙ)≥2ⁿ⁻¹. Changing coordinates in the first column preserves its cokernel. Hence for *every* nonzero f∈L a complementary direction supplies another copy of Hom(B,Cₙ) independent of the restrictions along f. Also Hom(Cₙ,B)=0 by relative simplicity and length, and B/fU∈t. All D_f are quotients of the same torsion module B²/(a₀,b₀)U, by projecting along a scalar row. This sharpens the varying-middle-brick assertion of [the three-brick theorem](2026-11-28-140752-three-bricks-and-full-kronecker-embeddings-in-the-submodule-category.md) in the proposed counterexample.

## Where the cokernel fails to be a brick

More generally let E-finite A have bricks U,B of strictly increasing lengths and let M⊆Hom(U,B), of dimension at least two, have all nonzero maps monic. On P(M) the universal injection U⊗O(−1)→B⊗O has a vector-bundle cokernel 𝒟 at each vertex. Write u=[U] and d=[B]−u in basic quiver coordinates. If the open Ω of brick fibers is nonempty they have a single isomorphism class T there. Indeed E-finiteness gives finitely many brick orbits for d; each orbit has the same dimension and is relatively open and closed in their union. The open Ω is irreducible. The relative Hom from T to 𝒟 is consequently a line bundle J, and evaluation gives 𝒟|Ω≅T⊗J by the fiberwise isomorphism criterion.

If the complement has divisorial components of degrees e₁,…,eₗ, put e=gcd(e₁,…,eₗ); take e=0 if there are none. Since Ω is open in smooth projective space, its Picard group is ℤ/e with generator O(1), by the divisor localization sequence. Vertex determinants of the universal sequence therefore give one integer p with uᵥ≡p dᵥ modulo e at every vertex, with equality over ℤ when e=0. The vectors u,d are rationally independent: a map B→U would compose with an inclusion into a nonzero nonsurjective endomorphism of B, so Hom(B,U)=0; proportional [B] and u would violate the equal-class Hom property on suitable direct sums. Consequently e≠0, and it divides every minor uᵥd_w−u_wdᵥ. In particular every projective line in P(M) meets the nonbrick locus: if every fiber on that line were a brick, the determinant argument on the entire line would give exact proportionality. This argument applies also when the general fiber on the whole space fails to be a brick, by restricting to the proposed line.

For the fixed pair above all the finite bricks are wall bricks under E-finiteness. Its extension matrix must satisfy the kernel test and its projective families must satisfy the divisor condition. Neither condition currently contradicts the growth of the covariant defects on Cₙ.
