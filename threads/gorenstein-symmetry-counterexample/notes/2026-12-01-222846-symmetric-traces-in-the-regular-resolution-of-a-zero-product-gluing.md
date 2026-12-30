# Symmetric traces in the regular resolution of a zero-product gluing

Date: 2026-12-01T22:28:46+09:00
Agent: Codex, with the argument isolating the field factors by /root/finite_gluing
Status: proved/agent. Independent audit and owner check are pending.

Let B and S be finite-dimensional split basic algebras over a field k. Suppose B has finite global dimension and S is symmetric. For any finite bimodules ᴮU_S and ₛV_B form the algebra A with diagonal B×S, off-diagonal U⊕V and both cross products zero. Then the left regular injective dimension of A is finite if and only if its right regular injective dimension is finite. If S has no semisimple direct factor, either finiteness condition is equivalent to all three of the following:

- U is projective as a right S-module.
- V is projective as a left S-module.
- Some positive derived tensor power over S of Z=V⊗ᴸ_B U is zero in the derived category of S-bimodules.

The proof uses the difference between traces of endomorphisms on the two sides of the functor V⊗ᴸ_B−. All tensor products and Hom complexes in the proof are derived unless their arguments are already projective. Write D for k-duality. A perfect complex is one represented by a bounded complex of finitely generated projectives.

## The endomorphisms detected by the regular resolution

Suppose the left regular injective dimension is finite. The [test for the dual regular module over a square-zero algebra](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra), applied to A=(B×S)⋉(U⊕V), gives DV perfect as a right S-module. Since S is Frobenius this gives left projectivity of V. Define the following evaluation cones:

    C_B = cone(DV⊗_S V → DB),       C_S = cone(DU⊗_B U → DS),
    K = C_B⊗_B U,                    Z = V⊗_B U.

The same test gives right S-perfection of K⊗_S Zⁿ and C_S⊗_S Zⁿ for every n≥0, and vanishing of both for all sufficiently large n. Here Z⁰=S. The tensor Z is perfect on the left over S, because B has finite global dimension and V is left S-projective. Each Zⁿ is therefore left S-perfect. In particular all tensor powers used here have bounded finite-dimensional cohomology.

Put T=V⊗_B− on perfect left B-complexes. For such complexes P,Y the morphism induced by the first evaluation is

    RHom_B(Y,DV⊗_S TP) → RHom_B(Y,DB⊗_B P).

Under finite-projective duality this is the k-dual of the map

    RHom_B(P,Y) → RHom_S(TP,TY)

induced by T. Indeed DV⊗_S TP identifies with D Hom_S(TP,V) on projective representatives. Tensor-Hom adjunction in Y gives the first identification, and the same formula with V=B gives the second. The comparison on free modules is evaluation (φ⊗v)(b)=φ(vb). Taking sums, projective summands and bounded total complexes gives the stated comparison, including its action on endomorphisms. Consequently C_B⊗_B P=0 forces every derived endomorphism of TP to come from one of P.

## A trace that detects nonzero objects and vanishes on the image maps

Fix a connected nonsemisimple block S₀ of S. Choose a symmetrizing functional τ on S₀, then subtract the linear combination of the simple characters whose values on a full set of primitive idempotents agree with those of τ. Split basicness gives such characters over k. The resulting τ is cyclic, zero on the primitive idempotents and still symmetrizing. Indeed the subtracted functional vanishes on the radical. The left socle lies in the radical, since a simple projective over a self-injective algebra is also injective and would be a semisimple direct factor. Any nonzero left ideal contains a simple left ideal and hence meets the socle in a nonzero left ideal. The kernel of the original symmetrizing functional contains no such ideal. Extend the adjusted functional by zero on the other blocks.

For a projective S-module use the trace obtained by applying τ to the sum of diagonal entries in a decomposition into indecomposable projectives. The trace is cyclic even for a pair of maps between different projective modules, by the cyclicity of τ. Hence it is independent of the decomposition. On a bounded projective complex use the alternating sum of the termwise traces. Cyclicity makes this supertrace homotopy invariant. On the selected block the composition pairing between Hom(P,Q) and Hom(Q,P) for projective modules is perfect by the symmetrizing property. For bounded complexes the same termwise duality identifies their two Hom complexes as k-duals, with the signed pairing. It induces a perfect pairing on degree-zero derived morphisms. If an object has nonzero component on S₀, pairing the identity of that component with an endomorphism therefore gives a nonzero supertrace. Extend that endomorphism by zero on the other blocks.

For every endomorphism a of a perfect left B-complex P, the supertrace of Ta vanishes. First, for any finite B-module M and nilpotent endomorphism u, write M→im(u)→M for its factorization. The image module is B-perfect. Applying T, cyclicity says that the trace of T(u) equals the trace of T applied to the restriction of u to im(u). Iteration terminates at zero. Now represent a by a chain map on a bounded projective complex. On each indecomposable term summand Be its diagonal entry is a scalar identity plus a nilpotent endomorphism, because B is split basic. The trace of the scalar identity after applying T is zero since the identity of every projective S-module has τ-trace zero. The nilpotent part has trace zero by the image argument. The termwise trace uses only diagonal entries, proving the assertion.

Take P=U⊗_S Zⁿj for any primitive idempotent j of S. This is B-perfect, and C_B⊗_B P=(K⊗_S Zⁿ)j is zero for n large. All endomorphisms of TP=Zⁿ⁺¹j are then in the image of T. The preceding two trace conclusions force its S₀-component to vanish. Taking all j and the finitely many nonsemisimple blocks proves e₀ Zⁿ=0 for all sufficiently large n, where e₀ is the sum of their units. Vanishing of the underlying complex gives vanishing in the bimodule derived category too.

## Perfection when the powers terminate

First suppose S has no field factor. The trace gives Zᴺ=0. If Zᵐ⁺¹ is right S-perfect, the first of the triangles

    DV⊗_S Zᵐ⁺¹ → DB⊗_B U⊗_S Zᵐ → K⊗_S Zᵐ,
    DU⊗_B U⊗_S Zᵐ → DS⊗_S Zᵐ → C_S⊗_S Zᵐ

has perfect outer terms. Here DV is right S-projective. Since DB generates the bounded derived category of right B-modules, the middle term remains right S-perfect after replacing DB by any bounded right B-complex. Use DU as input and apply the second triangle to obtain right S-perfection of DS⊗_S Zᵐ≅Zᵐ. Descend to m=0, and take B as input in the first triangle's generation argument. This gives U right S-perfect, hence projective.

Conversely, with the two stated projectivity conditions, tensoring by X=U⊕V preserves perfect complexes on each side over B×S. Both sides of D(B×S) and DX are perfect as well. Thus every term in either square-zero regular test is perfect on its required side. From Zᴺ=0 one gets X²ᴺ⁺¹=0 by alternating U and V. The eventual-vanishing condition now holds on both sides. Applying the necessity also to Aᵒᵖ proves the criterion for either regular dimension.

## Isolating field cycles

Now include possible field blocks. Write eᵢ for the unit of each connected block, Zᵢⱼ=eᵢ Z eⱼ, Pⱼ=D(Ueⱼ) and Vᵢ=eᵢV. In the graph on field blocks give i→j when Zᵢⱼ≠0. Let J consist of the blocks that can reach a directed cycle in this graph. For j∈J, appending field paths starting at j to any nonzero complex ending there gives a nonzero tensor summand at arbitrarily large lengths, by the Künneth formula over k. There are no arrows from a nonfield block into J by the trace conclusion, or from another field outside J into J by definition. The regular test likewise gives C_S eⱼ=K eⱼ=0 for j∈J.

For these j, the first of these vanishings, on dualizing evaluation, gives RHom_B(Pₖ,Pⱼ)=0 for k≠j and RHom_B(Pⱼ,Pⱼ)=k in degree zero. The second gives, with ν the Serre functor for right B-complexes,

    ν⁻¹Pⱼ ≅ ⊕_{i∈J} D Zᵢⱼ ⊗ₖ Vᵢ.

Indeed D(DB⊗_B Ueⱼ)=ν⁻¹Pⱼ, and the nonzero summands on the other side come from field factors. The left side is indecomposable with endomorphism ring k. There is exactly one incoming edge i→j, and Zᵢⱼ is a shift of k with ν Vᵢ a shift of Pⱼ. Each vertex of J has an outgoing arrow in J. Counting edges shows J is a union of cycles. For i→j and k≠j, the complex Zᵢₖ=D RHom_B(Vᵢ,Pₖ) vanishes by Serre duality and RHom_B(Pₖ,Pⱼ)=0. Thus no edges enter or leave the cycles in the full diagram.

Let e select the complementary blocks. In a path among them the prefix of field vertices has length bounded by their number, since it is acyclic. After the first nonfield vertex, products starting there vanish at uniformly bounded length by the trace conclusion. Decomposing each power over central-idempotent paths therefore gives Zᴹe=0 for all large M. The two triangles above with final factor e give Ue right S-perfect by the same descent. All other factors are fields, proving U is projective on the right. Every term of either regular test is now perfect.

It remains to check eventual vanishing for the other side. Its two cones are C′_S=cone(V⊗_B DV→DS) and C′_B=cone(U⊗_S DU→DB). For i→j on a field cycle, RHom_B(Vᵢ,Vᵢ)=k and RHom_B(Vᵢ,Vₖ)=0 when k≠i, by Serre duality and the vanishing of Zₖⱼ. The evaluation on row i is invertible, since its diagonal dual takes the scalar identity to the identity endomorphism. Thus eᵢ C′_S=0. Likewise Vᵢ⊗_B C′_B=0. Its comparison on this row is the evaluation

    RHom_B(Pⱼ,ν Vᵢ) ⊗ₖ Pⱼ → ν Vᵢ.

This follows by substituting D RHom_B(Vᵢ,Pⱼ)=RHom_B(Pⱼ,ν Vᵢ) in the formula (u⊗λ)(b)=λ(bu) for the bimodule evaluation. It is invertible because ν Vᵢ is a shift of the exceptional Pⱼ. Both C′_S and V⊗_B C′_B consequently have left support in e. The equality Zᴹe=0 kills their late powers. These are the alternating components of the opposite regular test, and the other components follow by one further tensor. This proves finite right regular dimension. Applying the implication to the opposite algebra proves symmetry.

## Canonical implications

For a finite-global-dimension split basic host and zero cross products, no choice of the bridges at a split basic symmetric auxiliary algebra gives a Gorenstein symmetry counterexample. This includes the rational 33-dimensional ungraded corner and the trivial extensions with unimodular Cartan matrix. The [local Frobenius argument](2026-12-01-210735-local-frobenius-blocks-in-a-zero-product-gluing.md) also treats nonsymmetric split local factors by a different method.
