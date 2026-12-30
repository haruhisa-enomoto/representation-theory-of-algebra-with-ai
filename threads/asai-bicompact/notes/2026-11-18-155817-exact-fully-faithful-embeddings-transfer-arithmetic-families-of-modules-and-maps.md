# Exact fully faithful embeddings transfer arithmetic families of modules and maps

Date: 2026-11-18T15:58:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use finite left modules over finite-dimensional algebras. Consider algebras with the following property over the geometric field. For each fixed finite list of modules there is one integral arithmetic localization with families through all geometric tuples of varying modules of arbitrary finite dimensions. The parameter bases are universally open over it, and the Hom spaces in both directions among all fixed and varying modules are vector bundles commuting with base change. Families may fix any prescribed modules on the list. We can take reduced parameter bases and local frames as needed. Geometric representation-finite, string and Dynkin or Euclidean hereditary algebras have this property, as do products of them. [Finite and hereditary Hom families](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md#families-through-arbitrary-tube-modules) and [string and band Hom families](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md#hom-spaces-in-families-of-strings-and-bands).

**Theorem.** If mod Λ admits a geometric linear exact fully faithful functor to mod Γ and Γ has this property, Λ has it. In particular the property passes to finite-dimensional ring epimorphic images, including all quotients. Every-field Asai then holds on every one-point extension of Λ by any finite module and on Λ⊗kQ for any finite acyclic quiver Q, including geometric forms. All scalar tests for every finite Λ-coefficient have finite detection.

Consequently all these conclusions apply to geometric special biserial Λ, also with nonmonomial relations. In the missing-operator cut with diagonal quotient Δ, every-field finite detection through missing dimension two holds as well when Δ is a finite-dimensional ring epimorphic image of a geometric representation-finite, string or Dynkin or Euclidean hereditary algebra. For arbitrary missing dimension there is a separate test using one fixed module described below.

## Spreading the embedding with a single injective cogenerator

Let F:mod Λ→mod Γ be the given functor and M=F(Λ). Right multiplication on the regular module gives M its commuting right Λ-action. On finite free modules the functor is M⊗_Λ−, and finite presentations and right exactness give this description on all finite modules. Exactness makes M projective on the right: finite-dimensional vector duality makes D_k M injective on the left by the tensor-Hom identity, and dualizing returns a projective. The right adjoint G is Hom_Γ(M,−).

Full faithfulness on finite modules is equivalent to the unit Y→G F Y being an isomorphism there. In fact it suffices to test the single finite injective cogenerator J=D_k Λ. Both the identity and GF are left exact. For every finite Y an injective copresentation 0→Y→J^m→J^n is obtained by embedding Y and then its cokernel into finite powers of J. The unit is an isomorphism on the two powers and hence on their kernel.

Spread the algebras, the finite bimodule, and a splitting of M off a finite free right Λ-module. Spread also its unit on J, retaining the rank of the finite Hom differential and the invertible unit. In every geometric fibre of this single localization the tensor functor stays exact and is fully faithful by the same injective copresentation. This argument uses no bound on m,n. For restriction along a ring epimorphism Γ→Λ one can equally spread the isomorphism Λ⊗_Γ Λ→Λ of multiplication. The standard restriction criterion follows directly by tensor-restriction adjunction: multiplication is the counit at the regular module; for arbitrary Λ-modules tensor that bimodule isomorphism with the module, so the counit is again an isomorphism. Conversely fully faithful restriction makes the counit an isomorphism on Λ.

## Recovering the smaller algebra in families

For any tuple Y_i in a geometric fibre start the Γ-charts at X_i=F Y_i. Include M and the F-images of all fixed modules among the fixed data. On a chart G X_i is a vector bundle with a Λ-action by precomposition. Its image F G X_i is a vector bundle, since M is split off a finite free right module. The evaluation ε_i:F G X_i→X_i is a Γ-map, and it is an isomorphism at the starting point by the unit and the adjunction identities. Restrict to the open where this holds, fixing component ranks locally. Now G X_i gives Λ-modules through the original tuple, and the Hom bundles between the X_i, transported by G and ε_i, give all the Hom bundles for the smaller algebra. In detail the unit is an isomorphism on each geometric fibre, hence in these locally free families wherever needed; the natural fully faithful identifications and evaluation inverses give the bundle maps. Fixed Λ-modules require no variation. This proves the theorem on one localization for each fixed list.

For submodules in powers of a fixed coefficient, take the bundle of Hom from a varying module into the fixed powers and impose injectivity. These families parametrize the desired subspaces with their given ranks. For an ordinary one-point extension the attachment ranges through Hom from a fixed coefficient power to the varying old module. For the tensor product with kQ each arrow is an unrestricted module map between its endpoint modules. Thus all the ordinary dimensions in each of these applications have universally open covering families. The scalar witness argument or the [ordinary finite-field specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) gives the every-field conclusions.

For a geometric special biserial presentation, take the same quiver and impose only its zero-path relations, including all paths of sufficiently large length. This gives a finite-dimensional string algebra mapping onto the given algebra. Indeed at most two arrows enter or leave each vertex, and at most one successor and predecessor of each arrow survives the monomial relations by special biseriality. The quotient case therefore applies without a restriction on the remaining linear relations.

## Missing dimension at most two over ring epimorphic images

Use the [two-direction reconstruction](2026-11-18-155359-two-missing-off-diagonal-directions-over-finite-string-and-tame-hereditary-quotients.md). If one of the two actions on a two-dimensional D is nonscalar, there are only finitely many auxiliary module types, so the mixed-power quotient charts over Δ suffice. The same applies through missing dimension one and to full cuts. These arguments work for any Δ admitting the exact fully faithful embedding above. In the two-scalar case suppose the embedding is restriction along a geometric ring epimorphism Γ→Δ with Γ of one of the indicated three types. If Γ is representation-finite, so is Δ because restriction preserves indecomposability and reflects isomorphisms.

Write S for the two-arrow pencil, J₀(S) for its Δ-module with scalar diagonal characters and linearly evaluated off-diagonal arrows. On restricting this family to Γ, the same pencil formula holds with the two restricted characters and the pulled-back derivation. Choose the splitting of E→T equivariant for lifts of the image of a split semisimple complement of Γ. That image is semisimple, and its inverse image in R has split semisimple quotient by the square-zero I, so such lifts exist over the geometric field. The restricted derivation vanishes on this complement and on products of two elements of rad Γ. Passing to basic Γ preserves the two one-dimensional character spaces, and passing to Γ preserves all Hom between the inflated modules by full faithfulness.

Thus the calculation for string or hereditary presentations in the [pencil proof](2026-11-18-155359-two-missing-off-diagonal-directions-over-finite-string-and-tame-hereditary-quotients.md#the-image-of-a-kronecker-pencil-in-string-and-hereditary-quotients) applies to Res J₀(S) on Γ itself. In effective rank at most one it is a sum of fixed types controlled by one pencil rank. In rank two the hereditary component is the Kronecker component, or the two string arrows send Kronecker strings and the primitive band to the same words in Γ with the same parameters. Obtain simultaneous families for S, Res J₀(S) and the inflated variable quotient target X. Include the restriction of the regular Δ-module among the fixed Γ-modules. On the target impose the open evaluation isomorphism of the previous section so that X acquires its Δ-structure. The fully faithful Hom identifications give the final attachment bundle over Δ. This lifts every incoming-side witness. Restriction along the opposite map is fully faithful too, and the same proof applies to the outgoing side. In particular the two-missing-direction theorem applies to every geometric special biserial diagonal quotient.

## The obstruction to recovering the auxiliary module by restriction

For any positive missing dimension, use the algebra map ρ:Δ→Ω in [the missing-operator quiver construction](2026-11-18-155609-the-bipartite-quiver-of-the-missing-off-diagonal-maps-in-arbitrary-codimension.md#restriction-from-the-triangular-algebra). Put

    K_ρ = ker( Ω⊗_Δ Ω → Ω )

for the multiplication map, using the left Ω-module structure on the first factor. For each finite Ω-module S, evaluation at 1 gives a split surjection of Δ-modules

    Hom_Δ(Ω,Res_ρ S) → Res_ρ S.

Its section is s↦[ω↦ωs]. Its kernel has dimension dim Hom_Ω(K_ρ,S). Indeed multiplication has the left Ω-linear section ω↦ω⊗1. The tensor-restriction adjunction identifies restriction of an Ω-map along this section with evaluation at 1 and separates out Hom_Ω(K_ρ,S).

Assume Δ has the simultaneous Hom-family property above. If Hom_Ω(K_ρ,S)=0 at a closed-fibre witness on the incoming side, lift it using only Δ-charts. Start at X=Res_ρ S and its Δ-quotient target Z. Include the restricted regular Ω-module, the restricted projective cokernel L_F measuring the multiplicity-support rank, and B as fixed modules. The map Res_ρ Hom_Δ(Ω,X)→X is an isomorphism at this point and stays so on an open. There the coinduced module S'=Hom_Δ(Ω,X) supplies an Ω-module through S and restricts back to X. The equality

    Hom_Ω(L_F,S') = Hom_Δ(Res_ρ L_F,X)

keeps the support ranks by adjunction. The maps to Z from Res_ρ S' and B are the original Δ-Hom bundles. Impose the open normalization and reconstruction conditions. The two Hom vanishings at the witness lift, contradicting generic failure.

It follows that over this type of Δ every closed-fibre witness of a failing test on one suitable arithmetic open has a nonzero map K_ρ→S, or the corresponding map on the dual cut for outgoing line placement. In particular if ρ is a ring epimorphism finite detection holds over every field in all missing dimensions. The opposite algebra map for the dual splitting is the opposite of ρ after exchanging the two endpoints, since the missing maps and the off-diagonal block both transpose under trace duality. More generally on the incoming side it suffices that K_ρ have zero downstream part. Every normalized S is cogenerated downstream and then Hom_Ω(K_ρ,S)=0. There is no finite-representation-type assumption on Ω in this criterion.

## Canonical implications

Exact fully faithful embeddings preserve the simultaneous Hom families used in arithmetic detection. This treats arbitrary special biserial quotients in the one-point and diagram applications. On missing-operator cuts over such a diagonal quotient a single finite multiplication kernel detects an obstruction to recovering the entire auxiliary witness by restriction, in arbitrary codimension.
