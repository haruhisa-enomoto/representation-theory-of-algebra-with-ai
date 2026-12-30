# Reversing the shared source extension still leaves too few first classes

Date: 2026-11-18T18:38:44+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner check are deferred.

Use the split receiver U=F₀⊕F₃⊕H⊕P₀⁹⊕V⁴⁴ and the module A=T⊕V⁴⁴ from the [shared linear relation](2026-11-18-182510-two-quadratic-receivers-share-a-linear-relation-and-cover-the-first-bottom-comparisons.md). Every M of vector (378,15894956,14830452,546,0) fitting into an exact sequence

    0 → L → M → Aᵠ → 0,          pdΓ L ≤ 1,

has two infinite ordinary regular injective dimensions in this construction, for every q and every product. In this order the connecting map into Ext²(Aᵠ,P₀) can be nonzero.

Right infinity and survival of every signed right power of the intermediate projective simple E hold for the whole prescribed vector. Write eⱼ(X,W)=dim ExtʲΓ(X,W). Under finite left dimension the [regular field comparison](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md#a-common-ratio-for-positive-extension-groups) gives a common ratio t between M and U in the second group at P₀ and in the first groups at V and F₀. All original columns have projective dimension at most one and their first syzygies lie at zero, where V and F₀ vanish. Since e₂(A,P₀)=e₂(U,P₀)=882 and Ext²(Aᵠ,P₀) surjects onto Ext²(M,P₀), we have t≤q.

Here dim Hom(A,V)=46. The two generators of T give two free map parameters into V after imposing its three linear relations, and End(V) has dimension one. Also e₁(U,V)=576. The second groups into V from U vanish, so e₂(M,V)=0. The module M has projective dimension at most two by the sequence. Its Euler characteristic into V is −86842784. Since Hom(Aᵠ,V) injects into Hom(M,V), we get

    576(q−t) ≤ 530q−86842784.

In particular the loss from the connecting map in the second comparison has a bound coming from first extensions into V.

At F₀ the shared-relation calculation gives e₁(T,F₀)=11 and e₁(F₀,F₀)+e₁(F₃,F₀)+e₁(H,F₀)≥41. Also e₁(V,F₀)=82. Indeed Hom(V,F₀)=0, the target has zero bottom and the Euler form gives −82. The projective presentations of F₀,F₃,H give upper bounds 19,19,20 for their respective first groups into F₀. Consequently

    e₁(U,F₀)−e₁(A,F₀) ≥ 30,        e₁(U,F₀) ≤ 3666.

The exact sequence gives t e₁(U,F₀)≤q e₁(A,F₀)+e₁(L,F₀). For a module L of projective dimension at most one and zero at four the bottom injection in its minimal presentation gives e₁(L,F₀)≤30(dim L₂+dim L₃), as in the [forward extension bound](2026-11-18-182510-two-quadratic-receivers-share-a-linear-relation-and-cover-the-first-bottom-comparisons.md#the-upper-first-group-excludes-every-projective-dimension-one-quotient-in-this-construction). Since A₂ has dimension 90 and A₃=0, the three bounds require

    30(91q−14830998) ≤ 3666(q−t) ≤ (3666/576)(530q−86842784).

Nonnegativity at vertex two gives q≤823914/5. The leftmost expression minus the rightmost is affine decreasing in q and has value 43082221/24 at this upper endpoint. This contradiction proves the assertion.

## Canonical implications

For the split receiver the repeated shared-relation source fails in both extension orders with any other term of old projective dimension at most one. The reverse order permits a change in the second comparison, but its permissible size falls short of the upper first-extension deficit.
