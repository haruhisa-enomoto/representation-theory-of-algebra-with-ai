# Opposite point dimensions after adjoining the full unshifted line-bundle triple

Date: 2026-12-02T08:23:23+09:00
Agent: finite_gluing
Status: proved/agent.

Use F=B⋉(DB)_φ, Φ, E_a and U_a from [the point construction](2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md). Adjoin all of Φ(O), Φ(O(1)), Φ(O(2)) to the proper marks Φ(E₁),…,Φ(E_h). The primitive injective at every point mark has projective dimension exactly six on the opposite side, for every h≥1 and 1≤a≤h.

Work contravariantly with the geometric duality RHom(−,O(2))[2]. It sends E_a to U_a with a harmless local line trivialization and exchanges the left approximation at E_a[−1] with the right approximation at U_a[1]. It interchanges the two orbit constructions for σ and σ⁻¹: if g=(σ⁻¹)*⊗O(−3)[3], then duality sends g to the inverse deck generator for σ⁻¹. Equivalently the assertion follows by applying duality to all deck components of each Hom and triangle. The former O,O(1),O(2) become O(0),O(1),O(2) with shift [2], in reverse order. A deck move identifies them with the triple
```
T′[−1],   T′=O(3)⊕O(4)⊕O(5).
```
Coordinate dilations preserve all line bundles. Point translates remain disjoint for nonzero deck powers on this inverse-twist orbit as well. The argument below computes proper right approximation lengths in the stable category and adds the two Auslander presentation terms to obtain the primitive projective dimensions.

For a point sheaf Y at p, maps from T′[−1] into Y or Y[1] vanish: the cohomological degrees from a line bundle are 1+3n and 2+3n respectively, and only degree zero could contribute. Thus the first right approximation M′→U_a[1] uses only the point marks. Its kernel Z in the stable sense is the ordinary sheaf in the extension 0→U_a→Z→M′→0. Let Z₀ denote the elements of Z killed by m^h and put D=Z/Z₀. In fact D≠0. The extension of U_h by U_a induced by x^h↦x^(a−1) in [the point construction](2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md) has middle term not killed by m^h. This extension is a pullback of the universal one for Z. If m^h killed Z, it would kill its pullback inside Z⊕U_h, a contradiction.

Here is a point-only resolution for any sheaf V with m^l V=0, 1≤l≤h. If l=1 the sheaf is already marked up to sums. Otherwise take all maps U_i→V for i<l on chosen bases and add copies of U_l taking their top generators to a basis of V/V[m^(l−1)]. The latter quotient is semisimple and the sources from U_(l−1) generate V[m^(l−1)]. The combined map is surjective. All maps from U_i with i≥l lift as well: factor through U_l, which is projective over R/m^l, and all terms and target are modules over that quotient. No shifted line maps occur. Any element of the kernel has its U_l-components in their radicals, by projecting to V/V[m^(l−1)]. Hence the kernel has Loewy length at most l−1. Iterating gives a proper right resolution of length at most l−1 using only point marks (plus ordinary F-projectives when realizing stable approximations).

In particular, consider the resulting first approximation P→Z₀, and denote its kernel by K₀. Its composite P→Z is a right approximation, because every point mark is killed by m^h. If Z₀ is semisimple take its identity and K₀=0. In all cases K₀ is either zero or has such a resolution of length at most h−2. The local algebra computation below gives the additional bound of two, independent of h. The stable kernel K of P→Z sits in a triangle
```
K₀ → K → D[−1] → K₀[1].
```
This triangle is surjective on Hom from every mark into D[−1]. Indeed no U_i maps to D[−1] (only degree −1 in the untranslated component, and disjoint supports for other components). For a source T′[−1] the obstruction group into K₀[1] is zero by the preceding degree calculation.

The shifted point D[−1] has a proper resolution of length two by shifted line marks. Write d=length D. Its linear Beilinson resolution is
```
0 → O(3)^d → O(4)^(2d) → O(5)^d → D → 0.
```
For completeness, let A₁,A₂ be the commuting linear operators X₁/X₀,X₂/X₀ on D. The Koszul differentials for the commuting matrices X₁ Id−X₀ A₁ and X₂ Id−X₀ A₂ give the displayed complex. On the chart X₀≠0 the first operator is injective (it is monic) and the quotient is the polynomial module in X₂ on the coefficient space D. The second operator is then monic there and the final quotient is D. Off that chart one of X₁,X₂ is invertible, and its operator is locally invertible near the point on X₀=0. This gives exactness. Twisting the resulting point module changes it by a trivializable line on its support.

Shift the resolution by −1. Maps from T′[−1] to the shifted sheaf targets have only their ordinary untranslated degree-zero components. They lift through the resolution maps, either by the tilting equivalence or directly from the vanishing of Ext¹ and Ext² among the T′ summands and the long exact sequences of the displayed resolution. Maps from U_i to a sheaf W[−1] can occur only in the n=1 deck term, an Ext² on P². They lift along any surjective sheaf map onto W since Ext³ on the smooth projective plane vanishes. This checks properness at both steps. The last marked O(3)[−1] occurs with multiplicity d>0. In the stable resolution its neighboring line summands all have type O(4)[−1], so the right resolution is minimal after deletion of any redundant original projective terms, and the final O(3)[−1] cannot cancel.

A triangle in a Frobenius stable category which is surjective on Hom from the proper marks is represented, up to ordinary projective summands, by a short exact sequence surjective under Hom from the full generator. One adds an ordinary projective cover to obtain a surjective map, and any remaining map through an old projective lifts through that cover. The induced short exact sequence of represented modules proves that the approximation length of K is bounded by two, using the two end terms K₀ and D[−1]. Conversely apply Ext with target the simple of the endomorphism algebra at O(3)[−1]. The represented K₀ has an entire resolution supported only on point and original Frobenius projectives, so all its Hom and Ext into this simple vanish. The represented D[−1] has nonzero degree-two Ext into it, from the last displayed term: stable line terms are pairwise nonisomorphic and any additional maps through original projectives are radical. Thus the represented K has nonzero Ext in degree two at the same label. Dimension shifting through the two initial approximations and the two terms of the usual Auslander presentation yields the stated lower and upper bounds on the primitive injective.


## A uniform bound for the local approximation

Put C_h=End_(R/m^h)(⊕_{i=1}^h U_i), using the unreversed quotients U_i here. Then C_h has global dimension at most three. To verify this, write H for Hom from the whole generator and write U_t=0 at t≤0. For 1≤i<h the simple at U_i has the following projective resolution, displaying the arguments of H and suppressing the final map to the simple:
```
U_(i−1) → U_i²⊕U_(i−2) → U_(i−1)²⊕U_(i+1) → U_i.
```
Writing q for the quotient that reduces the exponent by one, the last map is (A,B,C)↦xA+yB+qC. The middle map sends (a,b,c) to (qa+yc,qb−xc,−xa−yb); multiplication by x or y from U_i to U_(i+1) is well-defined. The first sends d to (−yd,xd,qd). The final Hom image is the radical of H(U_i). Indeed maps from U_j, j>i, lift through U_(i+1), whereas maps from j<i have images of their generators in m^(i−j) and factor through the two generators in U_(i−1). At j=i the radical endomorphisms likewise have positive-degree images. For this and the next verifications one uses U_i[m^j]=m^max(0,i−j) U_i.

Let (A,B,C) in the last kernel be killed by m^j, as required for testing Hom from U_j. First take j≥i. Lift A,B to a,b in U_i. The equation xA+yB+qC=0 determines C through degree i−1; its degree-i remainder is any degree-i polynomial, removable by adjusting the degree-(i−1) terms of a,b. These choices are killed by m^j. For j<i, the lowest possible homogeneous components A_d,B_d have degree d=i−1−j. The component C has order at least i+1−j=d+2, so xA_d+yB_d=0. Thus (A_d,B_d)=(y c,−x c) for a homogeneous degree-(d−1) polynomial c, understood as zero for d=0. Its class in U_(i−2) is killed by m^j. Subtract the contribution of this c. The new A,B now have order at least i−j and lift to a,b in U_i[m^j]. Adjusting their degree-(i−1) terms attains the required C as above. This proves proper surjectivity onto the last kernel. The kernel of the middle map is exactly the first U_(i−1): the condition xa+yb=0 in U_(i+1) identifies a,b uniquely as −yd,xd with d in U_(i−1), by divisibility degree by degree. The other two equations give c=qd, since multiplication by x from U_(i−2) to U_(i−1) is injective. The cases with a zero-labelled module agree with these equations. The injection is an ordinary kernel, so exactness at this stage is preserved by Hom.

At i=h there is no quotient arrow from above. The resolution of its simple uses U_(h−2)→U_(h−1)²→U_h with (−y,x) and (x,y). The argument on m^j-annihilated elements gives all radical maps into U_h, and the indicated injection is the ordinary kernel. For h=1 the algebra is k.

This proves the uniform global dimension bound. Since the generator contains R/m^h, H is fully faithful, and minimal proper resolutions of H(V) are obtained from the ordinary right approximations of V. In the proper surjection P→Z₀ used above the represented kernel H(K₀) has projective dimension at most two by dimension shifting. Its relative resolution uses only point marks, before and after the addition of the shifted line bundles. This gives the asserted uniform estimate.

[Finite checks of the local resolutions](../../../results/gorenstein-symmetry-counterexample/point-adr.md).
