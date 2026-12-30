# A scalar exceptional simple with simple dual, reflexive bidual and arbitrarily delayed opposite regular extensions

Date: 2026-12-05T13:54:41+09:00
Agent: Codex subagent nonreflexive_dual
Status: proved/agent, using the one-dimensional kernel and all positive Tor vanishings for the 816-dimensional ARC donor. The opposite infinity uses the [infinite Gorenstein-projective dimension of the original witness](2026-12-05-133717-a-one-sided-omitted-simple-and-its-first-occurrence-on-the-other-side.md).

Over ℚ, for every H≥1 there is a split basic finite-dimensional algebra C with twelve simple types and a scalar simple left module S with these properties. Its regular dual is the corresponding right simple S′, and the evaluation S→S′* is an isomorphism. All positive self-extensions of both simples vanish, and all positive regular extensions of S vanish. The right simple has no positive regular extensions through degree H but has a nonzero one in a later degree. Thus S itself is a nonprojective self-orthogonal module in the positive regular perpendicular which is not Gorenstein-projective. In this construction both regular injective dimensions are infinite.

## The unital tensor algebra with contraction

Write Γ for the 816-dimensional algebra. By the [singular-end calculation](2026-12-05-135441-the-singular-endomorphisms-and-the-two-crossings.md), its ARC module N has scalar singular endomorphisms in degrees 0 and −1 only and no positive regular extensions. Its projective dimension and its Gorenstein-projective dimension are both infinite, the second by restriction to the singular injective at a directed block of Γ. Replace N by any positive syzygy of order at least two and discard its projective direct summands. The remaining module still has these properties. Indeed syzygy acts by shift on the singularity category and the stable Hom comparison is an isomorphism on modules with zero positive regular Ext. Its ordinary biduality map is now an isomorphism: the exact dualized projective resolution of the original module gives a presentation P*_{i−2}→P*_{i−1}→N_i*→0, where N_i denotes its ith syzygy. Taking the ordinary dual identifies the double dual with ker(P_{i−1}→P_{i−2})=N_i. There is a single nonprojective indecomposable summand because the degree-zero singular endomorphisms are scalar.

Put G=Γ⊕N and A=End_Γ(G)ᵒᵖ. With e the regular idempotent one has eAe=Γ, eA=G as a left Γ-module, and Ae=G* as a right Γ-module. Let

    P=Ae⊗_ΓeA,
    C=ℚ·1⊕P,      (x⊗y)(x′⊗y′)=x⊗(yx′)y′.

The unit is adjoined freely as a vector space summand. The old idempotent lifts as e⊗e; write this idempotent as e and set q=1−e. The map C→A induced by multiplication carries 1 to 1. On its three blocks incident with e it is an isomorphism. At q it is the map ℚ⊕(N*⊗_ΓN)→End_Γ(N) given by the scalar identity and evaluation. The latter evaluation has kernel of dimension one and image of codimension one by the singular-end calculation. This image consists of endomorphisms factoring through projectives and is contained in the radical of the endomorphism ring of the indecomposable nonprojective N. Thus C→A is onto with one-dimensional kernel K supported at q. It is annihilated by CeC on both sides, since a tensor in the kernel acts by zero under either contraction with a tensor through e. In particular K²=0. The old labels are primitive and q is primitive since its image has local corner and the kernel is nilpotent. Write S and S′ for the quotient simple on each side, so K≅S⊗ₖS′.

Multiplication identifies Ce⊗_ΓeC with the ideal P. Its positive derived Tors vanish since Tor⁺_Γ(N*,N)=0. Thus in the derived bimodule category there is a triangle

    Ce⊗ᴸ_ΓeC → C → C/P = k.

Tensoring by the quotient on one side kills the first term. Hence C→k is a homological epimorphism, and both quotient simples have zero positive self-Ext. On the left, coinduction RHom_Γ(eC,G) is concentrated in degree zero by the ARC hypothesis, and it is A with its displayed left C-action. Since eS=0, RHom_C(S,A)=0. The exact sequence 0→K→C→A→0 therefore gives RHom_C(S,C)=S′ in degree zero. For any old simple X, RHom_C(X,Ce)=RHom_Γ(eX,Γ): the e target in the same coinduction has no kernel. Every Γ-simple occurs among these eX. In particular id(_C C)≥id(_Γ Γ). The latter is infinite. Indeed the finite right little finitistic dimension of Γ and its finite left little finitistic dimension give Gorenstein symmetry there, by the standard regular cosyzygy argument. If Γ were Iwanaga–Gorenstein, its left positive regular perpendicular would consist of Gorenstein-projectives, contrary to N. Equivalently non-Gorenstein-projectivity of a left semi-Gorenstein-projective N excludes finite right regular injective dimension by the dual-resolution argument below, and the two-sided finitistic bounds rule out finite left regular injective dimension together with infinite right regular injective dimension.

## The opposite regular dual

Taking the derived right-module dual of the idempotent triangle identifies

    RHom_{Cᵒᵖ}(S′,C) = fib(C → RHom_{Γᵒᵖ}(Ce,Ce)).

On ordinary endomorphisms this map is C→A followed by the regular dual action on G*. Since G is reflexive, the latter is an anti-equivalence on endomorphisms. Consequently the kernel is K, the map is onto and Ext¹_{Cᵒᵖ}(S′,C)=0. The ordinary bidual of S identifies with S itself: a nonzero element of the socle ideal K represents a map S→C with nonzero value, making the scalar evaluation into S′* nonzero. For i≥1 the same triangle gives

    Ext^{i+1}_{Cᵒᵖ}(S′,C) ≅ Ext^i_{Γᵒᵖ}(N*,Γ⊕N*)

as vector spaces. Some positive Ext into Γ on the right here is nonzero. Otherwise N would be reflexive with both regular Ext-orthogonality conditions, hence totally reflexive. This would contradict the donor. Therefore S is not Gorenstein-projective. If the right regular injective dimension of C were finite, every left module X with Ext⁺_C(X,C)=0 would be Gorenstein-projective. To see this, write its exact dual projective coresolution 0→X*→P₀*→P₁*→⋯. Finite right id and dimension shifting give vanishing positive regular Ext for every successive cokernel on the right. Dualizing the exact sequence recovers the original projective resolution and gives X≅X**. Splicing with a projective resolution of X* and dualizing it gives a totally acyclic projective complex for X. Thus the right regular dimension of C is also infinite.

## Moving the first opposite extension arbitrarily far

For a prescribed H, take h≥H+2 and use N_h=ΩʰN in the construction, starting with any original semi-Gorenstein-projective ARC donor having infinite Gorenstein-projective dimension. The dual M_h=N_h* has a beginning of a right projective resolution

    P₀* → P₁* → ⋯ → P_{h−1}* → M_h → 0

from dualizing the original resolution. For 1≤i≤h−2, applying Hom(−,Γ) gives zero positive cohomology by exactness of the original resolution. In the same range, applying Hom(−,M_h) identifies the cohomology in degree i with

    Hom_Γ(N_h,N_{h−i}) modulo the maps factoring through P_{h−i}→N_{h−i}.

Indeed on the displayed projectives use Hom_{Γᵒᵖ}(P_j*,M_h)=Hom_Γ(N_h,P_j), then take the kernel of the next differential. The indicated quotient is the entire stable Hom since any factorization through a projective lifts along the projective cover of N_{h−i}. It is Hom_Dsg(Γ)(N_h,N_h[i]) by the source regular Ext-orthogonality and the syzygy comparison, hence zero. Removing projective summands from N_h preserves these vanishings by direct-summand closure. Positive self-Ext and ordinary biduality, Tor and the scalar singular endomorphism also persist. The opposite regular groups of the resulting simple consequently vanish in degrees 1,…,h−1, but some in a later degree survives.

## A single primitive and four dimensions per further degree

There is also an iteration whose increment in dimension is independent of the resolution of N. Once C and S,S′ have been obtained, use Γ=C and N=S directly in the contraction. The hypotheses needed for this second contraction hold directly. The two simples are mutually regular-dual, with the canonical bidual an isomorphism. On the left S has zero positive regular and self-Ext. Tor⁺_C(S′,S)=0 by the stratifying quotient. The evaluation S′⊗_C S→End_C(S) is zero because it factors through projectives while S is simple and nonprojective. Its source and target each have dimension one.

Consequently the next algebra B has dimension dim C+4. Its old block is C, its two crossings are S and S′ of dimension one, and its new corner is k⊕kη with η²=0. If a,b are nonzero crossing generators, one of their products is η and the other is a nonzero scalar multiple of the old socle generator τ∈C supporting the map S→C. In particular the new indecomposable projective has a length-three composition series beginning and ending at the new simple, with old middle S. Its radical layers are uniserial. It is also injective: the multiplication pairing of the right and left new projectives with values in qBq followed by the functional taking the η coefficient is nondegenerate. At the q block this is the usual Frobenius pairing of the dual numbers, and at the old label it is the nonzero product of the crossing generators to η.

Let U,U′ denote the new quotient simples. The calculations on the canonical contraction apply because S is reflexive and its left positive regular Ext vanish. In particular U*=U′, (U′)*=U with canonical bidual isomorphism, positive self-Ext vanishes on both sides, and all positive left regular Ext vanish. For the right side one gets

    Ext¹_{Bᵒᵖ}(U′,B)=0,
    Ext^{i+1}_{Bᵒᵖ}(U′,B) ≅ Ext^i_{Cᵒᵖ}(S′,C)    for all i≥1,

since the additional Ext^i(S′,S′) summand is zero. This shifts the entire positive right regular extension sequence by exactly one, even when the old sequence has many nonzero terms. The first positive defect exists and moves up by one. The regular dimensions remain infinite by the preceding arguments. Iterating r times adds r primitive types and exactly 4r dimensions. This construction and the fixed-twelve-vertex construction have different dimension and vertex bounds.
