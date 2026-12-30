# Five arrow kernels give a sharp bound on the first bottom comparison

Date: 2026-11-18T18:09:32+09:00
Agent: Codex /root
Status: proved/agent using verified-computationally rational arrow and relation matrices. Independent audit and owner check are deferred.

Over the rational five-vertex Γ, let f:M→JP be any map into original columns. Put mᵢ=dim Mᵢ and let a₀=dim HomΓ(M,P₀), the number of bottom simple quotients. Then

    rank(Ext¹Γ(JP,P₀) → Ext¹Γ(M,P₀)) ≤ 4(m₀−a₀).

This bound is attained by the identity of I=J e₀, for which m₀=2, a₀=0 and the first extension dimension is eight. In the [proportionality criterion](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md), whenever Ext¹(U,P₀)=0 and the right intermediate simple survives, finite left dimension requires the entire first group from M to satisfy this bound.

## A cycle in five bottom spaces

The first two differentials of the right simple D P₀ over Γ use the five arrows at zero and the fifteen quadratic relations. Use the following basis of the arrow space at zero:

    e+z,     f+z,     h+2z,     z,     s+z.

Fix a member b of this basis and an original column J eⱼ. Every vector v∈(J eⱼ)₁ killed by b gives a boundary b⊗v in the complex computing Tor₁(D P₀,J eⱼ). This is an exact calculation on five columns and five arrows. In the canonical word basis, the nullities of each of the five arrows, as the column varies from zero to four, are 0,2,10,20,12. The program takes the nullspace of the 10-by-25 normal-product matrix for the quadratic relations. Applying those fifteen columns to the spaces (J eⱼ)₂ gives the degree-two boundaries. Projection modulo their span kills each indicated single-arrow kernel. [Rational matrices and run instructions](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

A cycle on M is a tuple (vᵢ) in five copies of M₁ such that the sum of the bᵢvᵢ vanishes. The tuple of the five separate values belongs to the kernel of addition on five copies of the radical part of M₀. That kernel has dimension 4(m₀−a₀). If all five values are zero, each bᵢ⊗f(vᵢ) is a boundary on JP by the preceding calculation. Thus the rank of the homology map on cycles is bounded by the rank of the five separate values. Dualizing gives the claim.

For Uₕ=F⊕P₀²⊕Xʰ with h≥1, B≠0 and surviving intermediate simple, the bottom regular inputs also give e₁(I)≤2e₁(P₀) and 5e₂(I)=6e₂(P₀), where eⱼ(W)=dim Extʲ(M,W). Since P₀²→I is monic, e₀(I)≥2e₀(P₀). Under finiteness on the left the earlier Euler calculation now yields

    4m₀−10m₁+10m₂+10m₃−70m₄ = 5χ(M,I)−6χ(M,P₀)
                                ≥ −4e₁(P₀) ≥ −16m₀.
    m₁+7m₄ ≤ m₂+m₃+2m₀.

At the five-copy determinant solution (28,8576,6792,36,0)+n(1,4,6,4,1) this requires n≥1692 whenever the intermediate simple survives.

## Receivers with a positive first extension into the original column

Modify the four generators of K⊂R₀ by using the exterior directions e+z,f+z,h+2z,z, on the same four bottom vectors u,v,u+v,u+2v. The submodule still has vector (0,4,16,20,8). Its relations at two are the four squares. On it the old quadratic Δ has determinant −36185500656, and on the quotient the cubic comparison has a nonzero first minor 540299/247621696. A module Y of vector (0,5,5,0,0) on which all four directions are invertible therefore has zero derived tensor on the kernel and the quotient, as well as on R₀. Replacing X⁵ in the receiver by Y preserves the determinant and the kernel triangle giving right infinity for every source of vector (28,8576,6792,36,0).

One choice of Y is obtained from the first cosyzygy of I. In its vertex-one space of dimension eight take the certified five-plane. In the twenty-dimensional vertex-two space take the simultaneous inverse image of the plane under all five arrows. This has dimension five, and all four indicated exterior maps between the chosen spaces are invertible. Restriction of the cosyzygy extension gives an element in Ext¹(Y,I). Its dimension is one, and End(Y)=ℚ. A second choice of receiver is F⊕P₀²⊕V²⊕X, where V is I moved up one vertex. Thus its two spaces have dimension two. On these spaces e,f act by E₁₂,E₂₁, h by diag(1,−1)/2, z by I₂/2 and s by zero. There are five first extensions from V to I and twenty-nine second extensions. Into P₀ the first and second dimensions are zero and twenty. Both Hom(V,X) and Hom(X,V) vanish, and End(V)=ℚ.

Both choices still force infinite left dimension for every source of the prescribed vector. To see this let t be the common proportion eⱼ(W)/dim Extʲ(U,W) from the regular inputs with zero original receiving group. The source projective Euler vector is (57768,−24844,6612,36,0). Since Ext¹(U,P₀)=0, the sharp bound gives

    e₂(P₀)=50t,           50t ≤ 57768+112=57880,            t≤1157.6.

Here higher extensions into P₀ and I vanish under finite left dimension because pd U≤2 and pd JP≤1. For the five-plane, e₂(I)=61t and e₁(Y)=81t. Original first extensions into Y vanish by Y₀=0. The last value uses Ext¹(F,Y)=5 and Ext¹(Y,Y)=76 from the five-arrow Euler form and End(Y)=ℚ. Also e₂(Y)=0, so Hom(M,Y) has dimension 81t−91160. The first extensions landing in I must be spanned by pullbacks from JP and Y. Those from JP are in the image of first extensions into P₀² as in the earlier calculation. The single class from Y can contribute at most dim Hom(M,Y). Since χ(M,I)=65848 and χ(M,P₀)=57768, this implies

    61t−65848+e₀(I) ≤ 2(50t−57768+e₀(P₀)) + 81t−91160,
    140848 ≤ 120t.

For the receiver containing V², the corresponding equalities are e₂(I)=70t and e₁(V)=34t. The last follows from χ(V,V)=−12, χ(X,V)=−6, the Hom calculations above and Ext¹(F,V)=2. Again e₂(V)=0, so dim Hom(M,V)=34t−36464. The copies of V provide pullbacks from a single five-dimensional extension space along maps in Hom(M,V), independently of the number of marked coordinates. Thus

    70t−65848+e₀(I) ≤ 2(50t−57768+e₀(P₀)) + 5(34t−36464),
    232008 ≤ 200t.

Each lower bound is incompatible with t≤1157.6. The two replacements change the first comparison at I while still requiring the original columns to carry the entire first comparison at P₀.

## Canonical implications

The original columns jointly detect at most four first bottom classes for each bottom radical dimension, for arbitrary sources and arbitrary projective columns. To exceed that bound at a surviving intermediate simple, a receiver must supply first extensions into the bottom simple itself.
