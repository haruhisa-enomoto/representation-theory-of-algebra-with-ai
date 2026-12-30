# Second extensions bound the number of shifted-column maps a source extension can lose

Date: 2026-11-18T18:39:25+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner check are deferred.

For the [factorized receiver](2026-11-18-183904-an-exterior-factorization-identifies-all-second-extensions-and-lifts-every-upper-first-tensor-class.md) U=F⊕H⁹⊕P₀⁵⁷⊕V¹⁰⁸, put A=D⊕V¹⁰⁸. Let m=(982,76130,67836,1368,0). Every source M of vector m fitting into

    0 → Aᵠ → M → L → 0,         pdΓ L ≤ 1,

gives infinite left as well as infinite right regular injective dimension, for every q and every first product. This includes nonsplit sources, although the map D→F already surjects in first extensions into all old targets.

Write eⱼ(X,W)=dim ExtʲΓ(X,W). All right powers of the intermediate right projective simple E survive by the kernel triangle. Under finite left dimension the ratio from M to U in degree two at P₀ is q. Indeed Ext²(M,P₀) restricts isomorphically to Ext²(Aᵠ,P₀), the inclusion D→F identifies the second groups, and e₂(U,P₀)=1+108·20. In degree one at V and F the original columns have zero first groups since their syzygies are at zero. Thus the [same regular ratio](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md#a-common-ratio-for-positive-extension-groups) gives e₁(M,W)=q e₁(U,W) for these two inputs.

## Restricting the field map to copies of V

Define k to be the codimension of the image of Hom(M,V)→Hom(Aᵠ,V). Since D is generated at three, Hom(D,V)=0. Also End(V)=ℚ. Hence the image is a subspace of the dual multiplicity space of V¹⁰⁸ᵠ. All maps from M to V vanish on a common Vᵏ inside Aᵠ, given by its annihilator. We have e₁(A,V)=e₁(U,V) by the factorization and the presentation of H. The exact sequence into V, with Ext²(L,V)=0, therefore gives

    e₁(L,V)=k.

In fact 20k≤q. To see this, restrict Ext²(M,P₀) first to Aᵠ and then onto Vᵏ. Dualizing gives a 20k-dimensional subspace in D Ext²(M,P₀). On this subspace the signed field map at degree two into P₀ has zero component on every V coordinate of U. Each ordinary map M→V vanishes on Vᵏ. The P₀ and H summands and the original columns have zero second group. Only F, with e₂(F,P₀)=1, receives this entire subspace.

Under finite left dimension some common sufficiently high signed right power identifies the full field source with the full field target. Let h be the total homology dimension of that power on E, so h>0. On Ind B it is qh by the degree-two ratio. The restricted source is a split sum of 20k copies before applying the power, and its composite with the full isomorphism has injective homology. The map factors through one copy of the power on Ind B. Thus 20kh≤qh. This argument accommodates arbitrary marked field coordinates and maps from V to F.

## The two incompatible multiplicity bounds

Let gᵢ,ℓᵢ be the multiplicities in the minimal projective cover and first projective term of L, respectively. Write pᵢ(L)=gᵢ−ℓᵢ. Since L₄=0 and pdΓ L≤1, its first projective term is supported on generators at zero, one and two. Evaluating into V, which has two dimensions at each of one and two and zero elsewhere, the ℓ₂ relation coordinates receive no boundaries. Only the g₂ generators can contribute boundaries to the ℓ₁ coordinates. Consequently

    ℓ₂ ≤ k/2,      ℓ₁+ℓ₂−g₂ ≤ k/2,      ℓ₁ ≤ p₂(L)+k/2.

The old projective coordinates of m are (589992,−242530,60996,1368,0). The corresponding coefficients of A at one and two are −864 and 215. Nonnegativity of g₁ gives

    242530−864q ≤ ℓ₁ ≤ 60996−215q+q/40,
    q ≥ 7261360/25961 > 279.

On the other hand χ(F,F)=−179 and F has an identity endomorphism. Hence e₁(F,F)≥180. The presentation of D gives e₁(D,F)≤dim F₂=99. The presentation of H gives χ(H,F)=5·12−2·56=−52, hence e₁(H,F)≥52. Cancelling the V coordinates in the first ratio at F and applying the exact sequence gives

    e₁(L,F) ≥ q [e₁(F,F)−e₁(D,F)+9e₁(H,F)] ≥ 549q.

Since F₀=0, the first projective term gives e₁(L,F)≤75ℓ₁+99ℓ₂. Combining the bounds on the two multiplicities yields

    549q ≤ 75(60996−215q)+174q/40,
    q ≤ 30498000/111131 < 275.

The two bounds contradict one another. Right infinity holds independently of the extension hypothesis.

## Canonical implications

Vanishing of all maps to V on a common submodule costs twenty second-field dimensions for each missed copy. The one remaining quadratic receiver bounds that loss even when there are many independently marked maps. For the stated determinant-one vector this excludes every extension of the indicated core with quotient of old projective dimension at most one.
