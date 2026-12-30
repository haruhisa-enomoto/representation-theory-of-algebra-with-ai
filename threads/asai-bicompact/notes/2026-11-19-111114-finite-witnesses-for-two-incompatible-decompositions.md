# Finite witnesses for two incompatible direct-sum decompositions

Date: 2026-11-19T11:11:14+09:00
Agent: OpenAI Codex
Status: proved/agent. Four finite instances were also checked over ℚ with QPA. Independent audit and owner check are pending.

Fix positive integers p,q with pq>1 and a field k. We construct finite cross-orthogonal tests for which the image of any common orthogonal f:X→Y carries isomorphisms Oᵖ≅Z and O≅Zᑫ. This is possible on a nonzero image in infinite dimension. Every finite witness has zero image. The least dimensions on the pure source and target sides are respectively 2q+2 and 2p+2. Over an infinite field both minima persist after adding any finite tests that remain cross-orthogonal and retain a witness with nonzero image.

## The algebra and tests

Let B have vertices o,h,z and arrows a₁,…,aₚ,a⋆ from o to h and b₀,b₁,…,b_q from h to z. Impose b₀a⋆=0 and bᵢaⱼ=0 for i,j≥1. Write cⱼ=b₀aⱼ and dᵢ=bᵢa⋆ for the remaining paths of length two. Then dim B=2p+2q+5. In a representation with spaces O,E,Z mark the row α of all first arrows and the column β of all last arrows. Their product is block diagonal:

    α : O^(p+1) → E,         β : E → Z^(q+1),
    βα = diag(C,D),          C=[c₁ … cₚ] : Oᵖ → Z,
                            D=[d₁ … d_q]ᵗ : O → Zᑫ.

Here a flat representation means that α and β are invertible. On such a representation C,D are isomorphisms. Finite dimension forces O=Z=0 since pq>1, and then E=0. For a nonzero infinite example take O and Z countably infinite-dimensional, choose vector space isomorphisms C:Oᵖ→Z and D:O→Zᑫ using bases, take E=Z^(q+1), and put β=I and α=diag(C,D). Its zero entries impose exactly the required relations.

In the morphism category of B, which is the module category of a (6p+6q+15)-dimensional algebra, impose the [image tests](2026-11-19-111006-invertible-arrows-on-the-image-of-a-module-map.md#testing-the-image) for α,β. Thus both matrices are surjective on X and injective on Y. Add an incoming module (P→0), where P has spaces (k,k^(p+1),0) and α=I. Add an outgoing module (0→S), where S has spaces (0,k^(q+1),k) and β=I. The tests are cross-orthogonal since both matrices are surjective on P and injective on S, and the two added objects have disjoint support. The identity of every flat representation still passes. Every finite common orthogonal is a direct sum of a pure source (X→0) and a pure target (0→Y).

## Least finite dimensions

For a pure source the requirements are surjectivity of α,β and injectivity of the joint column of all corners cⱼ,dᵢ. Indeed, Hom_B(P,X) is the joint kernel of the corners. A nonzero such X has Z≠0. The surjections D and β give dim O≥q dim Z and dim E≥(q+1) dim Z. The total dimension is at least 2q+2.

For s≠0 take the module Xₛ with O=kᑫ, Z=k, E=k^(q+1) and β=I. Let the dᵢ be the coordinate functionals, put c₁=s d₁ and set c₂,…,cₚ to zero. The formula for βα defines all first arrows. The row C and the column D are surjective, and the dᵢ have zero joint kernel. This attains 2q+2, over any field.

For a pure target the requirements are injectivity of α,β and surjectivity of the joint row of all corners. A map to S is determined by a functional at z which kills all corner images. A nonzero such Y has O≠0. The injections C and α give dim Z≥p dim O and dim E≥(p+1) dim O. Take O=k, Z=kᵖ, E=k^(p+1) and α=I. Let c₁,…,cₚ be the coordinate inclusions, set d₁=c₁ and set every other dᵢ to zero. The corresponding β is injective and this target has dimension 2p+2. In particular setting p=q=n≥2 gives least nonzero finite witness dimension 2n+2 on a family of varying algebras.

## Finite enlargements over an infinite field

Let m:P′→Q′ and n:R′→S′ include all the original incoming and outgoing modules as direct summands, remain cross-orthogonal, and admit an arbitrary common orthogonal with nonzero image V. By the image tests, V is flat and both (V→0) and (0→V) pass the enlarged tests. We produce Xₛ on the pure source side. It has to satisfy Hom_B(P′,Xₛ)=0 and Hom_B(Xₛ,K)=0, where K=ker n. In particular Hom_B(V,K)=0. The original tests force α,β on P′ to be surjective, so the row C on P′ is surjective.

A map P′→Xₛ has sink functional annihilating all entries of

    [ c₁ on P′ − s d₁ on P′,  c₂ on P′, …, cₚ on P′ ].

At s=0 this row is surjective. It is therefore surjective generically. The functional determines the whole map because β on Xₛ is an isomorphism and its dᵢ have zero joint kernel.

For the other vanishing work over F=k(s). On V identify Z with Oᵖ by C and denote the coordinate projections by πⱼ. The pq operators tᵢⱼ=πⱼdᵢ together give an isomorphism O→O^(pq). In particular t=t₁₁ is surjective with nonzero kernel. Choose a right inverse r of t and 0≠u∈ker t. On the countable product of copies of O the vector (rⁿu) for n≥0 is killed by no nonzero polynomial in t. Indeed u,ru,…,rⁿu are linearly independent, as follows by applying successive powers of t. Localizing this product over k[t] therefore gives a nonzero vector space over k(t). Identify t with s⁻¹ and choose a nonzero F-linear functional on the localization. By restriction and F-linear extension it yields a nonzero functional ψ on (∏ O)⊗ₖF satisfying ψt=s⁻¹ψ.

Use (∏ V)⊗ₖF as a representation over F, taking products before extending scalars. Its sink functional φ=ψπ₁ satisfies

    φc₁=ψ=s φd₁,          φcⱼ=0   for j>1.

At o take the tuple of functionals (φd₁,…,φd_q), and at h take one copy of φ on each of the q+1 sink coordinates of β. These maps define a surjection onto Xₛ over F. At o this follows from the surjectivity of D and of φ. The middle and sink surjections follow from β being invertible and φ being nonzero.

Hom_B(V,K)=0 is preserved by the product and the extension of scalars used here. Indeed it is equivalent to (DₖK)⊗_B V=0, with the indicated column convention, and DₖK is finitely presented. The quotient Xₛ consequently has no map to K over F. Both finite Hom vanishings are open in the parameter by their linear equations, whose matrices have entries polynomial in s. Since k is infinite, some s∈kˣ satisfies both. This supplies a pure source witness of exactly the original minimum dimension 2q+2.

The opposite of B for (p,q) is the displayed algebra for (q,p), by exchanging the two diagonal blocks. Duality interchanges α with the opposite β and P with the opposite S. The algebraic dual of an arbitrary witness satisfies the dual finite Hom vanishings, by finite presentation or the [duality formula for common orthogonals](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#1-elementary-facts), and the dual of a map of nonzero image again has nonzero image. Apply the source assertion to the opposite diagrams, then dualize the resulting finite module back. This gives a pure target of dimension 2p+2. Both original lower bounds continue to hold since the original tests are summands.

The [finite verification record](../../../results/asai-bicompact/rectangular-image-witnesses.md) checks the original pair and the displayed witnesses, with s=1, for four choices of (p,q) over ℚ.
