# Amplified invariant complements with bounded multiplicity

Date: 2026-12-29T18:16:42+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use U,V,H,E,W,A,L and the scalar-stabilizer open orbit of [trace open](2026-12-29-181642-the-full-trace-quotient-and-its-rank-one-maps.md). Write D=End Z with Z from the universal extension

    0 → U → Z → E⊗V → 0.

In particular D→Hom(U,Z) is an isomorphism by restriction, and D/k identifies with E⊗H via projection of these maps. Set L*=Ext¹(W,U). Use the short exact sequence

    0 → H* → L* → E → 0.

For **each** finite-dimensional right D-module R, there is an A-stable right submodule G of L*⊗R projecting isomorphically to E⊗R. Its dependence on R is functorial and exact. In particular one may take R simple of dimension s bounded independently of V along the zero-product tail with U fixed. The bound uses Claim 122.

## The construction

First take the right regular module R=D. Evaluation on U gives a short exact sequence

    0 → D⊗U → Z → E⊗W → 0.                                       (1)

In fact modulo the copy of U in Z the first map is just the joint monic trace in E⊗V. The construction respects the left action of D on the middle module. Apply Hom(W,−). The connecting map

    G₀ = Hom(W,E⊗W) → D⊗L*

is injective since Hom(W,Z)=0. Projecting to D⊗E gives an isomorphism of left D-modules. Indeed via precomposition Hom(W,E⊗W)≅Hom(V,E⊗W) by the mixed-products calculation Hom(V,W)≅End W. The connecting map with source V is injective since Hom(V,Z)=0, and the dimensions agree. These maps all respect precomposition on W wherever defined. Thus for any right D-module R the map

    R⊗_D G₀ → R⊗L*

obtained by tensoring the first connecting map is still injective, projects isomorphically onto R⊗E and is a map of right A-modules. This gives the assertion including functoriality and exactness. The functor is the bimodule P of 2026-12-20-052854, Two evaluations and the bimodule of first syzygies.

For a bound take Y fixed as in Claim 122. Restriction to U embeds Hom(Z,Y) in Hom(U,Y) by Hom(V,Y)=0, and this space is nonzero since the fixed monomorphism U→Y kills E by pushout. Choose any simple submodule R of this right D-module. This proves s≤hom(U,Y). Equivalently the complement obtained for R is the image of Hom(W,K) in R⊗L* for K=Y/(R⊗U) as in 2026-12-20-055727, The shortest negative label receiving the universal extension. This follows by composing the defining maps Z→Y with (1), or by the next calculation.

## Slices of the graph

Choose any section t:E→L*. With L*=H*⊕tE write the graph as the image of

    E⊗R → L*⊗R,     ξ⊗b ↦ tξ⊗b + T(ξ⊗b).

For h∈H, ξ∈E the slice (h⊗1)T(ξ⊗−) acts on R by right multiplication by a lift m_{ξ,h}∈D of ξ⊗h∈E⊗H. In particular if R is simple over an algebraically closed field the slices and the identity span the entire End_k R. The lifts differ from any other choices by scalars.

It suffices by construction to work with R=D and b=1. Represent tξ by an extension B_ξ of W by U and pull back along V→W to obtain X_ξ. The pullback is identified with the inverse image in Z of the map ξ⊗−:V→E⊗V, with the extension ends fixed. The map X_ξ→Z induces the map V→E⊗W given by ξ⊗(V→W) after quotient by D⊗U. Thus the element of G₀ projecting to 1⊗ξ is ξ⊗id_W. Its image in D⊗L* is the pullback of (1) to W by ξ⊗id_W.

The kernel of X_ξ→W identifies with U⊕(H⊗U) via the two projections to B_ξ and V. Indeed X_ξ is their fiber product over W. The map X_ξ→Z carries this kernel to D⊗U. On U it is the identity copy, and on h⊗U its coefficient is some m_{ξ,h} in D. Modulo that identity copy it gives precisely the lift condition by projection to E⊗V. Thus the pushed out extension over W has class 1⊗tξ plus the original trace extension with coefficient h↦m_{ξ,h}. This proves the formula and fixes the sign by identifying H*→L* with the pushout of the trace extension.

In particular, whenever a simple R of dimension one is available, the right A-module L* has an invariant complement to H*. For arbitrary s the matrix identity is as follows. Write A acting by precomposition on H*⊕E by blocks

    [ a  b ]
    [ c  d ].

The lower left c can be chosen arbitrarily and determines the operator up to scalar. The graph gives

    aT+b = T c T + T d

with coefficients tensored implicitly by id_R. For c=η⊗x with η∈E, x∈H, and slices C(h,ξ)=(h⊗1)T(ξ⊗−), this reads

    C(h,η) C(x,ξ) = C(ha,ξ) + h(bξ) id_R − C(h,dξ).

No assertion of a one-dimensional simple is made here.
