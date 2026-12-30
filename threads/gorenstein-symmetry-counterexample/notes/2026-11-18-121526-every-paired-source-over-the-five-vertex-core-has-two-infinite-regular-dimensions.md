# Every paired source over the five-vertex core has two infinite regular dimensions

Date: 2026-11-18T12:15:26+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The corrected corner coordinates and the simultaneous rank-one test](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

Let Γ and J be the characteristic-zero five-vertex base and square-zero bimodule of the [336-dimensional construction](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). For every finite left Γ-module M and every Γ-bimodule map β:M⊗ₖD M→J, form the ordinary algebra

    B = [[Γ,M],[0,k]],       X = [[J,0],[D M,k]],       R = B⋉X

with the two products D M⊗_Γ M→k given by evaluation and M⊗ₖD M→J given by β. Then id(_R R)=id(R_R)=∞. For β≠0 the right projective at old vertex four and the left projective at old vertex zero have infinite injective dimension. The new primitive is projective-injective on both sides. This excludes the whole paired-source construction, in arbitrary dimension, for this core and these two prescribed arms.

## A direction annihilating both ends of every nonzero product image

Put W=span(e,f,h,z), ω=efhz, U=k², and A_x=D_x∈End(U) for x∈W. The four matrices give an isomorphism W→End(U). Write F(u)=δ(ω)u∈Λ³W⊗U, so F(u)x=−ω A_xu for exterior x. For a nonzero Γ-subbimodule L⊂J write L_ij=e_i L e_j. The [socle calculation](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) gives L₀₄≠0. Indeed a nonzero column has a nonzero bottom vector at zero, and the right module that it generates has a nonzero vector at four.

We prove that for some rank-one A_x there is a linear functional on L₀₄ which is nonzero and kills both xL₁₄ and L₀₃x. Use the right-projective presentation of J. The extreme corner is

    J₀₄ = (Λ⁴W⊗U) ⊕ ((Λ³W⊗U)/F(U))s.

The two neighboring corners J₀₃ and J₁₄ have representatives in E₃⊗U on b₀ and b₁ respectively. At J₁₄ the w₁ component is eliminated by the relation whose w coefficient is invertible. In the above extreme corner the right product by exterior x is right multiplication in E, and the left product by x is left multiplication in E since φ(x)=xI on b₁. For x≠0 these two images coincide. Both contain the whole pure volume space, and their s coefficients modulo F(U) are exactly (Λ²W)x⊗U modulo F(U); the extra term in moving s across x is pure exterior. The [rank-one matrix argument](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) shows that the common intersection of these images as rank-one A_x varies is precisely Λ⁴W⊗U. In detail, if η is the s coefficient of a vector in that intersection, ηx/ω must belong to im A_x for every rank-one A_x. A linear map T:End(U)→U with T(A)∈im A on all rank-one A has the form T(A)=Au. The exterior pairing then gives η∈F(U). If L₀₄ contains a vector outside the pure volume space, one rank-one direction therefore suffices even with the two neighboring corners of J in place of those of L.

Suppose now that L₀₄ lies in the pure volume space. We use the two neighboring corners of L. For either neighbor write a representative as α+γs, with α of exterior degree three and γ of exterior degree two. All its products toward the extreme corner by the four exterior arrows must have pure class. Consequently γx belongs to F(U) for every x∈W, since xγ=γx. At x=z any such product is divisible by z, while F(u)z=−ωu. Thus γz=0, so γ is divisible by z. All the products γx are then divisible by z, and again must vanish. This gives γ=0. Right multiplication by s at J₀₃ sends α to αs, so an element of L₀₃ must have α∈F(U). Left multiplication by s at J₁₄ uses φ(s)=sI+ΣxC_x. Its s coefficient on α is −α, since α has degree three; the other terms are pure exterior. Thus an element of L₁₄ must also have α∈F(U).

For an exterior x, the two products in question are consequently contained in ω·im A_x, since xF(u)=ω A_xu and F(u)x=−ω A_xu. Choose any nonzero ωv∈L₀₄ and a rank-one matrix A_x whose image line misses v. A functional on L₀₄ can now separate ωv from xL₁₄+L₀₃x. This proves the assertion also in the pure volume case.

## The forced self-extension

For β≠0 take L=im β and extend the chosen functional by zero to the other corners of L. As an element λ∈e₄(DL)e₀ it satisfies xλ=λx=0. The transpose of the epimorphism M⊗ₖD M→L is a bimodule injection

    D L → Endₖ(M),          λ ↦ T_λ,          ψ(T_λm)=λ(β(m⊗ψ)).

In particular T_λ:M₀→M₄ is nonzero, its image lies in the kernel of x:M₄→M₃ and it annihilates xM₁. Take nonzero u in its image and a nonzero functional ℓ on M₀/xM₁. With copies of x at the four successive edges, the normalized relative bar complex for Tor₄^Γ(D M,M) has the cycle

    ℓ ⊗ x ⊗ x ⊗ x ⊗ x ⊗ u.

Its two endpoint actions vanish and x²=0 because x is an exterior generator combination. It is a nonzero simple tensor over the vertex field spaces. No radical chain has five factors along the five old vertices. This gives Ext⁴_Γ(M,M)≠0 for every nonzero β.

The [regular evaluation theorem for the paired source](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) now gives a shift of the source simple in each outer regular cone and in the derived tensor of the source simple itself on both sides. The two indicated old projectives have infinite injective dimension. Its proof, given there over ℚ, works over every characteristic-zero field: the exterior identities retain their coefficients and the rank-one matrices are parametrized by pairs of vectors over the infinite ground field. For β=0 the [zero-pairing dichotomy](2026-11-18-120032-the-reverse-pairing-in-a-source-attachment-and-a-surjection-onto-the-entire-old-ideal.md) gives both infinite sides, including when M=0. The zero-pairing proof uses the same integral Cartan matrices, the left and right old modules over the characteristic-zero field, and field duality. Finally the scalar pairing into the new dual-number corner gives fR≅D(Rf) over each such field.

## Canonical implications

Changing the attachment module, its extension class, the support of the reverse product or the dimension cannot produce a counterexample in this source construction. The obstruction uses the fact that the same M supplies both the input and the dual output and that every nonzero product image in this particular J has a common exterior annihilator at its two ends. These hypotheses identify where a different construction can change the regular resolutions.
