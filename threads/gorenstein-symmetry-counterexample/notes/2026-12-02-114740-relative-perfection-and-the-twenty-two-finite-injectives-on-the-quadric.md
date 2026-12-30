# Twenty-two finite right injectives and one infinite right injective on the quadric

Date: 2026-12-02T11:47:40+09:00
Agent: Codex, with the local quadric calculations of finite_side and finite_gluing
Status: proved/agent. Independent audit deferred.

Work over ℚ with the sixteen disks of the twisted four-periodic Beilinson host on P³, the four ruling bundles O_D(a,b) for a,b in {−1,0} on a smooth split quadric, the point k=k_p, and the fibre K of the universal map Ext²(k,k)⊗k→k[2]. Suppose the projective return σ has a free orbit at p and that both p and q=σ⁻¹p lie on D. Adjoin k[2] to the marks. Of the 23 indecomposable right injectives, exactly 22 have finite projective dimension. The dimensions at k and k[2] are respectively two and five. The right injective at K is infinite. On the opposite side the point injective is infinite for every such return.

## What adjoining a relatively perfect object preserves

Let M be a generator for modules over a finite-dimensional algebra H, let Q be an indecomposable outside add M, and put E=End_H(M), E′=End_H(M⊕Q). Use Hom from the generator for right modules. Restrict an E′-module by the old idempotent e. This is exact, sends the old indecomposable projectives to projectives, and sends the extra projective to Hom(M,Q). If Hom(M,Q) has finite projective dimension over E, finite projective dimension of Hom(M⊕Q,Y) implies finite projective dimension of Hom(M,Y). A bounded resolution restricts to a bounded complex of perfect modules. Consequently no old infinite relative resolution of a fixed object Y becomes finite by this addition.

In the other direction suppose also that the simple of E′ at Q has finite projective dimension. Take a finite M-proper resolution of Y and apply Hom(M⊕Q,−), including the augmentation. Its terms on the resolution are projective, and each homology module of the augmented complex vanishes under e. Each such homology module has a composition series consisting of the simple at Q, hence has finite projective dimension. The finite complex and its truncation triangles now give finite projective dimension of Hom(M⊕Q,Y). Here existence of an M-proper resolution of finite length is equivalent to finite projective dimension of Hom(M,Y): M contains H and successive right approximations are epimorphisms, with the represented kernel at each step.

For Q=k[2] the old marked approximation is W⊗k→k[2], with W=Ext²(k,k) and fibre K. This yields an ordinary epimorphism P→Q after adding projective disks to the source. Its kernel is K up to disks. Hom(M,−) is exact on this sequence by the approximation and projectivity of disks. Every radical endomorphism of Q factors through disks: stable End(Q)=ℚ by the free orbit and End(k_p)=ℚ, and the disk-free lift is indecomposable. Such maps lift along the epimorphism. The sequence
```
0 → Hom(M⊕Q,ker) → Hom(M⊕Q,P) → Hom(M⊕Q,Q) → S_Q → 0
```
is therefore a projective resolution of the new simple. This proves both preservation implications. Apply them to the fixed targets τX of the old primitive tests. The old K remains infinite, and the four previously finite bundle primitives stay finite. The sixteen disk primitives retain their finite dimensions by the host argument. The two finite point dimensions are computed in the linked three-cover proof.

## Varying the return subject to two point incidences

Fix D and p. Work on the inverse image S of D under GL₄→P³, g↦g⁻¹p. The map is locally a product with the stabilizer of the line p (choose a basis on each affine coordinate chart). Its fibres are connected irreducible parabolics, so S is irreducible. Discard the finitely many low periods of p for which distinct punctual lifts in the strict Hom calculation could coincide. The resulting open contains every free return under consideration.

For the six original marks the strict unfolded Hom ranks are constant by the deformation argument for amplitude [−1,0]. For the added k[2] or, separately, K[1], consider the alternating Ext sum through degree 4n on sheet n. Against the original punctual marks there are no nonzero-sheet contributions on this open. For a divisor line B and k_p, the nonzero degrees of Hom*(B,k_p) are 0,1 with dimensions 1,1 when p lies on the divisor. For Hom*(B,K) they are −1,0,1 with dimensions 1,4,3; the opposite tables are their degree-three Serre reversals. Both Euler characteristics are zero. In the comparisons involving an added shift the only partial mixed cutoff on a nonzero sheet can therefore test q∈D. For the shifts 2 of k and 1 of K it occurs from the new mark to the sheet-one surface. This incidence is fixed on S. All ordinary chain Hom kernels consequently form vector bundles there, including at invariant quadrics. The same observation applies throughout the six-shift table using the two incidence strata.

The geometric generic point of S has precisely the two required incidences. For a simultaneous witness take σ=diag(1,2,4,8), p=[1:1:1:1] and
```
D: X₀X₃−X₁X₂+(X₁−X₀)(2X₁−X₀)=0.
```
The replacements X₃↦X₃+X₀−3X₁ and X₂↦X₂−2X₁ identify this with a split smooth quadric. On the whole orbit curve [1:u:u²:u³], the equation restricts to (u−1)(2u−1). Its only orbit parameters on D are u=1 and u=1/2. Every marked split smooth quadric with a rational point is projectively isomorphic as a pair to this one. Each unwanted incidence is thus proper closed on S, and the function-field point avoids them all. The generic opposite point has infinite dimension by the second-quadric argument. Openness of each bounded-projective-dimension locus for the locally free algebra and its primitive injective now gives opposite infinity everywhere on the indicated free stratum. The generic right and opposite obstructions for K[1] transfer on the same stratum.

[Three covers for the new point](./2026-12-02-114426-three-proper-covers-at-the-shifted-point-on-the-quadric.md) · [The generic opposite calculation](./2026-12-02-114426-opposite-point-infinity-on-two-consecutive-quadric-incidences.md) · [Openness for the ordinary endomorphism algebra](./2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md).
