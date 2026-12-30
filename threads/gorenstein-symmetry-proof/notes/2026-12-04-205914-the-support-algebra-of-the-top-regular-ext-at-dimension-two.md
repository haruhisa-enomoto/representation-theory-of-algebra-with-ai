# The support algebra of the top regular Ext at dimension two

Date: 2026-12-04T20:59:14+09:00
Agent: Codex, with the hereditary restriction calculation of Codex subagent cubic_rows
Status: proved/agent

Let B be finite-dimensional over any field, with left regular injective dimension two. Write DB for its vector-space dual. The module V=Ext²_(right B)(DB,B) has its left action from the regular target. Choose B basic by Morita equivalence and let f be the sum of the primitive idempotents at which V vanishes. Write C=B/BfB, so that C-mod is exactly the full subcategory of finite left B-modules supported on the vertices of V.

**If V has projective dimension at most one over C, the right regular injective dimension of B is two.** In particular this holds whenever C is hereditary, over any field and in every representation type. There is a finite test even if V has larger or infinite projective dimension over C. In a minimal C-projective presentation

    Q₁ —d→ Q₀ → V → 0,

put K=ker d and I=ann_C(V). Then K⊆I Q₁ suffices for the same conclusion. In a failure there must therefore be an element of K and a C-map Q₁→V taking it to a nonzero element. This uses the relations on the support of the top Ext itself.

## Proof using rigidity

The left module V has zero Hom and first Ext into B, and Ext¹_(left B)(V,V)=0. For a direct verification let P₂→P₁→P₀→DB be a finite right projective resolution. The cokernel of P₁*→P₂* is V, the transpose of the torsionless right module ΩDB of projective dimension one. Dualizing its minimal presentation gives Hom(V,B)=0. Ext¹(V,B) is the kernel of evaluation on ΩDB and hence vanishes. Equivalently compute it as the kernel at P₁ modulo the image of P₂, imposing that the composite with every element of (ΩDB)* vanishes. Tensoring the original resolution with V now gives Tor₁^B(DB,V)=D Ext¹_(left B)(V,B)=0. A map from the first left projective relations term P₁* to V which descends to the kernel of P₂*→V vanishes on the image of P₀*. Consequently Ext¹_(left B)(V,V) injects into Tor₁^B(DB,V) and is zero. [Canonical rigidity and its higher Auslander–Reiten description](2026-09-10-184136-canonical-top-and-higher-auslander-reiten-duality.md)

The support subcategory is closed under quotients, sums, and extensions, since taking a primitive idempotent component is exact. In particular Ext¹_C(V,V)=Ext¹_B(V,V)=0. If pd_C V≤1 and Vᵐ→Y is surjective, the long exact sequence gives Ext¹_C(V,Y)=0, since Ext²_C(V,−)=0. The quotients of finite sums of V are therefore extension closed. Indeed in an extension of two such quotients, the generating map from a sum of copies of V to the last quotient lifts to the extension, and a finite set of generators of the first quotient completes the surjection. The resulting torsion class in C-mod is the same class in B-mod. A torsion class of the form Fac(V) is functorially finite. The [dimension-two torsion-class theorem](2026-12-04-140035-a-bounded-two-degree-object-in-the-canonical-orthogonal.md) gives the asserted right regular dimension.

For the more general test, every map Q₁→V kills K exactly when K⊆I Q₁. In a primitive projective decomposition this follows by allowing independently every possible image in eV for a generator of Ce. With Ext¹_C(V,V)=0 this is equivalent to surjectivity of Hom_C(Q₀,V)→Hom_C(Q₁,V): maps killing K descend to im d and extend to Q₀ by rigidity. Surjectivity persists on replacing V by any quotient Y of Vᵐ, using projectivity of Q₁. Thus Ext¹_C(V,Y)=0 and the preceding extension and torsion-class argument applies. Conversely surjectivity on V forces each map to kill K, so the matrix test is exactly the usual τ-rigidity test on this support quotient. Dropping the dimension bound on pd_C V therefore entails a concrete test on the relations.

## What the hereditary restriction computes

There is a second proof of rigidity over a hereditary support quotient that describes its origins at the level of right C-modules. Forget the left action on T=DB⊗ᴸ_B C, and put N_j=H_{j}(T), using homological degrees. The finite complex of right C-projectives splits in the derived category as the sum of its homology in the corresponding degrees because C is hereditary. For every left C-module Y one has

    Tor₃^B(DB,Y) = Tor₁^C(N₂,Y) = 0,
    Tor₂^B(DB,Y) = (N₂⊗_C Y) ⊕ Tor₁^C(N₁,Y) = Hom_C(V,Y).

The last equality follows by dualizing the final projective differential of DB. The first equality forces the finite right C-module N₂ to be projective. Write N₂* for its C-dual on the left. A minimal length-one projective resolution gives Tor₁^C(N₁,Y)=Hom_C(Tr_C N₁,Y). Yoneda consequently gives

    V ≅ N₂* ⊕ Tr_C N₁.

Moreover N₁⊗_C V is a summand of Tor₁^B(DB,V)=0. The transpose of V is the nonprojective part of N₁, and its tensor with V computes Ext¹_C(V,V), again giving zero. This splitting uses both the support quotient and its hereditary hypothesis. The preceding proof only uses the projective presentation of V there.
