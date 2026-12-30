# The reverse pairing in a source attachment and a surjection onto the entire old ideal

Date: 2026-11-18T12:00:32+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [source attachment with fR≅D(Rf)](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md), taking β=0 gives two infinite regular injective dimensions for every old module M. The conclusion includes attachments for which the new simple eventually dies under derived tensor. There is also a 2362-dimensional algebra in the same construction with β surjecting onto the entire old ideal J, graded Cartan determinant one, and all five old primitive projectives of infinite injective dimension on each side. Removing its source gives the old finite-global-dimension algebra Γ.

## A dichotomy for zero reverse product

Maintain B=[[Γ,M],[0,k]], X=[[J,0],[D M,k]], R=B⋉X and m=dim M. Write S for the source simple left B-module, iZ for an inflated old left complex, and F=X⊗_B^L−. If β=0, then F(iZ) splits as i(J⊗_Γ^L Z) and S⊗(D M⊗_Γ^L Z).

Suppose first that FʰS=0 for some h. Write C_a for the old cone of J⊗^L D(e_aJ)→D(e_aΓ), and C'_a for the corresponding new regular cone. On the old subcomplexes the new evaluation is the original one. Taking the quotients by these subcomplexes at source and target gives a triangle iC_a→C'_a→S⊗V_a with a bounded complex V_a of vector spaces. This uses the natural subcomplex (Z,0) of a left triangular-algebra complex with old component Z. Hence FⁿC'_a≅Fⁿ(iC_a) for n≥h. By the displayed splitting the latter contains i(J to the derived tensor power n ⊗^L C_a) as a direct summand. The [original right regular dimension](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) is infinite, so some fixed a has nonzero old tensors at every depth. The new right regular dimension is infinite as well.

Suppose now that FⁿS≠0 for every n. If m is outside the line spanned by v=(1,4,6,4,1), at least one entry of mᵀG⁻¹J_cᵀ is nonzero. Indeed J_c has rank four and kernel spanned by w=(1,−1,1,−1,1), with Gᵀw=v. These identities follow from the [old matrices](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md), or from the single Jordan block of A in J_c=2AG. The nonzero entry is the Euler characteristic of RHom(D(e_aJ),M). Its field dual supplies a summand of the regular evaluation supported at S. The evaluation kills that summand because the reverse product is zero. Its cone therefore survives every F power.

For m=dv with d>0, the full Cartan matrix in the source note has determinant 1+y since C₀(y)w=C₀(y)ᵀw=v and vᵀw=0. At y=−1 its right kernel is spanned by (−dw,1) and its left kernel by (dwᵀ,1). A finite graded projective resolution of either dual regular module would force these kernel lines to agree: applying the graded Euler matrix at −1 gives inclusion of the column spaces of the matrix and its transpose in one order, and their ranks agree. The two lines differ. This argument is independent of β. When M=0 the original algebra is a direct factor.

To apply the result to the left side, take the opposite ordinary algebra, reflect the old corner by its [anti-involution](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md), and use the dual of M as the new left attachment. The scalar evaluation again multiplies through the source into ε, and the reverse pairing is still zero. This gives the right-side result for the opposite algebra and completes the exclusion.

## An attachment whose products generate J

Let U=A₂⊕A₁ be the four-dimensional module from the source note. Let P consist of two copies of the left regular Γ-module and one copy of D(Γ_Γ). Its dimension vector is (63,58,48,38,33). Take a semisimple module W with vector (0,194,330,214,30) and set

    M = U ⊕ P ⊕ W,         dim M = (1,2,1,0,0) + 63v.

Let y₁ and y₂ be the sums over the four edges of the old return arrows of types u and v, respectively. On the two left copies of Γ in P and the right copy of Γ dual to D(Γ_Γ), define the reverse pairing by

    β((g₁,g₂)⊗h) = g₁ y₁ h + g₂ y₂ h.

Take it zero on the other summand pairs. This is a Γ-bimodule map onto J. Idempotents isolate every return arrow in y₁ or y₂, and paths having one return span the old ideal. The other product is still evaluation into the dual-number corner. Consequently R/RfR=Γ. Its dimension is 338+2 dim M=2362.

For m₀=(1,2,1,0,0) one has m₀ᵀC₀(y)⁻¹m₀=1. Since m₀ᵀw=vᵀw=0 and C₀(y)w=C₀(y)ᵀw=v, replacing m₀ by m₀+63v leaves this scalar equal to one. Thus the full graded determinant remains one.

## Why the surjective pairing still leaves infinite resolutions

For any old complex Z, the part S⊗(D U⊗^L Z) splits from F(iZ). In a model on old projectives the structural map from that part to the old component uses β on M⊗D U, where it is zero. For Z=M, use 0→iM→Bf→S→0. The map from this split part to F(Bf)=S is ordinary trace on D U⊗^L U and zero on the remaining second factors. The trace has a nonzero kernel on degree zero since dim End(U)≥2. Splitting the field complex leaves S[1] as a direct summand of FS. Thus S persists at every depth.

For Z=D(e_aJ), the same split part maps to zero under the regular evaluation. The Euler row for U is (12,46,66,42,10), so all five cones contain a shift of S. In the opposite algebra D U reflected to the old left side is still unused, because β also vanishes on U⊗D M. Its vector is (0,0,1,2,1) and its Euler row is (8,30,42,26,6). The same trace argument gives infinite injective dimension at all five old primitives on the other side. The source primitives on both sides remain injective.

The construction changes the old left family as well. A copy of the simple at vertex two in W is unused in the right arm of β. Its dual tensor on M_j is nonzero, since the old minimal resolution of M_j has a nonzero vertex-two term and the arrows of the simple act by zero. A shift of S thus splits from F(iM_j), giving infinite projective dimension for every inflated iM_j. The original preservation of 4+2j in the 346-dimensional example depends on its more selective attachment.

## Canonical implications

A source with self-dual projective and zero reverse pairing cannot turn the original five-vertex algebra into a Gorenstein-symmetry counterexample. Making the reverse pairing surjective onto J is possible while retaining the determinant and finite source projective. When a direct summand of the attachment remains unused by the pairing, its own endomorphisms and its old regular Euler pairings can still force the other projectives to have infinite injective dimension.
