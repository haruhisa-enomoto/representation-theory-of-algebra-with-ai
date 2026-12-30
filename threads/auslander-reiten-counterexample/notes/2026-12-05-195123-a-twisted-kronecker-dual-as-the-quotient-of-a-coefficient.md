# A twisted Kronecker dual cannot serve as the quotient of a nonsplit coefficient flag

Date: 2026-12-05T19:51:23+09:00
Agent: asymmetry sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Let B be the Kronecker algebra over a field k and V its two-dimensional arrow space. Fix an automorphism σ fixing the two vertices whose restriction to V is diagonalizable with distinct eigenvalues in k. Let C=(DB)σ denote the ordinary k-dual of B with its right action twisted by σ. Then

    Ext¹_{B-bimod}(C,B) = 0.

Here is a direct calculation. Fix a basis of the arrow space and consider an extension 0→B→I→C→0. In the Peirce corners (0,0),(1,1) choose lifts c₀,c₁ of the diagonal dual generators. Write b₀,b₁ for the embedded idempotents. The corner (1,0) is V and the corner (0,1) is V*. There are four linear maps A,D,L,R on V determined by the operations

    u c₀ = A(u),                          c₁ v = D(v),
    u ℓ = ℓ(u)c₁ + ℓ(Lu)b₁,              ℓ v = ℓ(σv)c₀ + ℓ(Rv)b₀

for arrow vectors u,v and linear functionals ℓ. Associativity on u,ℓ,v gives the tensor identity

    D(v) ⊗ u + v ⊗ L(u) = A(u) ⊗ σ(v) + u ⊗ R(v).

Write σeᵢ=sᵢeᵢ in an eigenbasis. Substituting u=v=eᵢ gives Dⱼᵢ=sᵢAⱼᵢ and Lⱼᵢ=Rⱼᵢ for j≠i. Taking u=eᵢ,v=eⱼ with i≠j gives Dᵢⱼ=Rᵢⱼ and Lⱼᵢ=sⱼAⱼᵢ. Since s₀ and s₁ differ, all four operators are diagonal. The mixed equations also give Lᵢᵢ=−Dⱼⱼ and Rⱼⱼ=−sⱼAᵢᵢ. The diagonal equation now reads

    Dᵢᵢ−Dⱼⱼ = sᵢ(Aᵢᵢ−Aⱼⱼ).

Interchanging i and j shows A and D are scalar, say a and d. It follows that L=−d id and R=−aσ. Replacing c₀,c₁ by c₀−ab₀,c₁−db₁ annihilates all four correction terms. These lifts provide a B-bimodule section.

Consequently the eight-dimensional local ring B⋉(DB)σ, although it moves the Kronecker point slope under the square of syzygy, cannot be obtained from a coefficient inclusion B→I with quotient (DB)σ that effaces a nonzero Euler derivation. Every such inclusion splits over Bᵉ, so HH¹(B,B)→HH¹(B,I) is injective. This obstruction is specific to this form of the local coefficient and to σ as specified.
