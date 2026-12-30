# The central boundary excludes every source at the scalar quartic and a rank-one quartic covers both groups

Date: 2026-11-18T16:16:21+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Keep the rational rows C,B of the [universal positive comparison](2026-11-18-161414-a-single-added-row-lifts-every-missing-positive-class-and-a-quartic-receiver-passes-the-graded-test.md#making-the-added-row-annihilate-the-entire-receiver). For U=P₄/τP₀ with τ=efh(s−3z), every first source, product and pointing gives infinite ordinary right regular injective dimension. The proof computes the connecting map at the first Lie weight on the ordinary pullback. Changing τ to τ′=efh(s−3z)−fhzs removes that obstruction. The corresponding pullback reaches both required first-weight groups, but still has excess degree-zero homology.

## The connecting class for the scalar quartic

Put L₁=N(V₁,3), H₁=D L₁ and I=Je₀. The [last-field and central-class arguments](2026-11-18-161414-a-single-added-row-lifts-every-missing-positive-class-and-a-quartic-receiver-passes-the-graded-test.md#larger-source-bottoms-and-the-ordinary-factorization) force f_J onto I, H₁⊗^L f_U an isomorphism, and h f_U=κ f_J for a nonzero h:U→L₁ and the embedding κ:I→L₁. The pullback of the central self-extension of L₁ by κ f_J must be nonzero. In particular Tor₁(H₁,f_J) must be nonzero by tensor–Ext duality. We prove that on N=h⁻¹(κI) the projection N→I induces the zero map on that Tor. Every f_U as above factors through N and therefore yields a contradiction.

It suffices to take h sending the top generator to the highest-weight vector v₊=(1,0)ᵀ. Indeed SL₂ is transitive on the nonzero vectors of V₁. The Chevalley–Eilenberg construction is equivariant, and the cubic efh and z are invariant. On the exterior letters the traceless part of Dₓᵀ identifies the dual of sl₂ with sl₂ by the trace form, so D_{a x}=a⁻ᵀ Dₓ aᵀ for a∈SL₂. The bottom matrix A=E₁₂−E₂₁ of κ satisfies A a⁻ᵀ=a A, and the volume is invariant. The prescription of κ at one by its exterior wedges then proves equivariance of κ(I). This transports the entire computation to every nonzero h.

Use v₋=(0,1)ᵀ and dual coefficient basis w₊,w₋. The kernel N₀ of h is generated at two by r=f(s−h−3z), using h for the exterior letter inside words. Its elements at one have basis e r,h r,z r. Before quotienting the bottom by τ one has

    f r=0,      s r=(3h+3z)r,      e h r=−τ,      h z r=fhzs.

These follow by s f+f s=2hf and s h+h s=−ef. The bottom of N₀ after quotienting has basis e z r,h z r. Lifts in P₄ of the two generators at one over κ(I₁) are

    b₊= 2ehz+(−eh+ez)s,     b₋=−efz−efh−2hz s.

On v₊ an exterior normal form γ+βs acts by (γ+β(h+3z))v₊+β f v₋. Substitution gives precisely κ(v₊),κ(v₋), either by direct wedges or by the identities x∧κ(v)=ω A Dₓv.

Write ∂ for the differential of the right resolution of H₁ tensored with a left input. It acts by s minus eE₁₂ᵀ+fE₂₁ᵀ+hHᵀ+3zI on exterior elements with dual coefficient columns, H=diag(1,−1). In I the vector v₊⊗w₋−v₋⊗w₊ spans the one-dimensional first Tor, by the two-by-two original arrows. The boundary of its lift in P₄ is

    ∂(b₊⊗w₋−b₋⊗w₊) = 2(e z r+e h r)⊗w₊.

For verification its w₊ component is −f b₊−(s−h−3z)b₋=4ω−2(efh+efz)s. Its w₋ component is (s+h−3z)b₊+e b₋=0. In N₀ the resulting class is 2e z r⊗w₊. It survives in H₀(H₁⊗N₀). The e r and h r terms have zero differential there since e h r=0, and

    ∂(z r⊗w)=−e z r⊗E₁₂ᵀw+h z r⊗(3I−Hᵀ)w.

The e z r component of this image lies in k w₋. Thus the connecting map Tor₁(H₁,I)→H₀(H₁⊗N₀) for N₀→N→I is injective. Exactness makes Tor₁(H₁,N)→Tor₁(H₁,I) zero. This excludes a finite ordinary right side for the scalar quartic without any condition on the dimension or presentation of M.

## A quartic of rank one on the first weight

Replace τ by τ′=τ−fhzs and put U′=P₄/τ′P₀. The coefficient of the cubic s term modulo z−h is unchanged in B₀, since fhz becomes zero there. Hence B⊗^L U′=0. The receiver vector and all the graded determinant-one source vectors are unchanged. On the left Lie generator τ′ acts by (j−1)I+E₁₂ in the weight-one representation at j=1, and more generally by (j−1)I plus the raising operator in Vⱼ. Consequently H₀⊗^L U′=0 and H₁⊗^L U′ has dimension one in each of degrees zero and one. The only nonzero maps from U′ to L₁, up to scalar, take the top to v₊. This map lifts across the central self-extension by taking the top to v₊−εv₋. Indeed (E₁₂+εI)(v₊−εv₋)=0. Its central pullback therefore vanishes.

Let N′ be the preimage of κI under this map. The lifts b₊,b₋ still give a surjection N′→I, and N′ has all of U′₀. Consequently H₀(H₁⊗N′)→H₀(H₁⊗U′) is surjective. The inclusion is also surjective on first Tor. In P₄ the differential on e r⊗w₋ is 2τ⊗w₋, and on z r⊗w₋ it is 4h z r⊗w₋. Thus

    ∂((e r/2−z r/4)⊗w₋)=τ′⊗w₋.

The element is a cycle in N′. Under the connecting isomorphism onto the kernel of H₁⊗P₀→H₁⊗P₄ from the presentation of U′, it maps to w₋, the generator of ker(E₁₂ᵀ). This proves the asserted surjectivity.

The inclusion itself has excess ordinary homology. Compute ∂ from N′₁⊗k² into the unquotiented bottom of P₄⊗k². On e r and h r the images lie in the one line kτ⊗w₋ since they are e h r times Hᵀ−I and −E₁₂ᵀ. The z r directions add at most two dimensions. The two lifts b₊,b₋ add at most four, giving rank at most seven. Quotienting by τ′ removes at least one of these dimensions by the displayed cycle. As N′₀⊗k² has dimension eight, its degree-zero homology has dimension at least two. The target degree-zero homology has dimension one.

For this perturbed receiver, finite right dimension still forces H₁⊗^L f_U to be an isomorphism by the same higher added extension and positive-depth last field. It also forces f_J onto I, now by ordinary Hom dimensions. Any nonzero proper image supported at zero has at least two independent maps to L₁. An image with a single generator at one and full bottom also has at least two: a map into L₁ is determined by its two-by-two bottom matrix, and the s condition on the one-dimensional upper space imposes at most two scalar equations. Either case would give dim Hom(M,L₁)≥2, while the required isomorphism gives dim Hom(M,L₁)=1. Since the central class pulls back trivially to U′ it must now pull back trivially by κ f_J as well. The explicit N′ reaches the required groups but fails the isomorphism. A different source mapping through N′ would have to remove its excess without losing its first-Tor cycle. Finiteness on either side of such a construction is open.

## Canonical implications

The scalar quartic fails for every first source. A rank-one change of its action on L₁ keeps the universal positive comparison, derived annihilation of the whole receiver and the graded determinant-one family. The ordinary pullback on the changed receiver covers both first-weight homology groups and has an excess in degree zero.
