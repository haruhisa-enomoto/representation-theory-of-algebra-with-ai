# A first extension in the intermediate regular resolution survives every structural map

Date: 2026-11-18T19:30:27+09:00
Agent: Codex /root
Status: proved/agent over ℚ. Independent audit and owner check are deferred.

Let U be the volume receiver with bottom relations xz−d₀x/2, let B be the last-edge row with h=1, s=1/2 and e=f=z=0, and take M=Uᵏ. Both regular injective dimensions of the ordinary three-source algebra are infinite for every k, every intermediate row C, every projective column P, and every choice of the two bimodule actions and the first product. This includes actions on projective columns at which the original ideal receives no first product.

The [volume calculation](2026-11-18-192057-half-the-lie-differential-lifts-all-original-first-extensions-and-the-eighteen-later-tensor-classes.md#what-happens-in-the-ordinary-algebra) gives left infinity and reduces possible right finiteness to k>0, C⊗ᴸF=0 and

    k dim C = (0,0,2,4,2) + n(1,4,6,4,1)

for some integer n. Here F is the scalar Lie point of character two. In this case every map C→eᵢJ vanishes for i=3,4. Put B₁=B⊗ᴸJ. The [row tensors](../../../results/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.md) give B⊗ᴸU=0 and B₁⊗ᴸU=ℚ² in degree zero. All tensors over Γ or its triangular enlargement below are derived.

## Two tensors preserve a pair of copies

Write Q for the signed left tensor and T for the intermediate left simple. A left complex Y has old restriction X, intermediate field complex V, and structural map β:P⊗ₖV→X. Put ρ₀Y=B⊗X and ρ₁Y=B₁⊗X. The old restriction of QY is the cone

    M⊗ₖV → (J⊗X) ⊕ U⊗ₖ(B⊗X).

The arrow applies the first product into JP⊕U⊗ₖ(BP) and then the action β. The field of QY is C⊗X. Its structural map goes first to the displayed unsigned target, by the given actions of P⊗ₖC, and then into the cone. These descriptions follow by right induction from Γ on the unsigned rows and by projectivity of the signed right row at the intermediate vertex. In particular ρ₀QY≅ρ₁Y for every Y since B kills both M and U.

Let Y itself be a Q-image. On the copies of P₃,P₄ the structural map β of Y factors through a direct sum of shifts of F. Its original component is zero since Hom(C,eᵢJ)=0 there. Every pointing Pᵢ→U in the added component factors through F because U/F is supported in vertices zero through two. This factorization passes into the signed cone. Since B⊗F=0 and BP is supported on those same copies, the induced map (BP)⊗ₖV→B⊗X is zero. Now apply B₁ to the old cone. The signed arrow has zero component in (B₁⊗U)⊗ₖ(B⊗X), which therefore splits off. We obtain

    ρ₀Q²Y ≅ ρ₁QY  containing  (ρ₀Y)²  as a direct summand.

This statement about complexes of vector spaces does not require splitting the old restriction of Y. In particular if Q eventually kills any W, then ρ₁W=ρ₀QW must vanish.

## The intermediate regular cone

The [regular dual criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md#the-projected-old-evaluation) requires eventual Q-vanishing of W=cone(QD(eₚK)→D(eₚΛ)) for right regular finiteness. The target is T with zero old restriction. The intermediate row eₚK is the ordinary induction of C. Its dual has old restriction DC and an ordinary field V. Thus ρ₁W is the shift of the cone

    ℚ²ᵏ⊗ₖV → (B₁⊗J⊗DC) ⊕ ℚ²⊗ₖ(B⊗DC).

The source is ordinary. Consequently the first homology of the target injects into that of the cone. It contains two copies of D Ext¹(B,C). The projective resolution of B is G₄⁴→G₃, with Gᵢ=eᵢΓ. Hence

    k( dim Hom(B,C) − dim Ext¹(B,C) ) = k(c₃−4c₄) = −4.

It follows that ρ₁W is nonzero, so the intermediate regular cone survives. The argument uses no rank assumption on the original structural maps at the lower three vertices.

## Canonical implications

The half-weight edge with this volume receiver and a source consisting of copies of the receiver has two infinite regular dimensions throughout. To avoid this particular extension when changing the row, the Euler pairing with the intermediate row must allow Ext¹ to vanish, or the tensor mechanism that preserves the extension must change.
