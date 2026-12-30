# All twelve single shifts of the two punctual marks on the quadric

Date: 2026-12-02T11:49:02+09:00
Agent: Codex, with finite_side and finite_gluing for the two local fibre calculations
Status: proved/agent with 24 graded matrix tests verified-computationally. Independent audit deferred.

For a rational point of free orbit on a smooth split quadric in P³, take the six unshifted geometric labels of the ruling-bundle construction. Adjoin one mark L[s] with L the point or its universal second-extension fibre and s∈{−3,−2,−1,1,2,3}. The resulting ordinary algebra has two infinite regular injective dimensions in every case, for every projective return.

## The Cartan tests

Put q=σ⁻¹p. In the case q∉D the only integral pair of full return-graded comparisons is the addition k[−3]. In the case q∈D exactly k[−3], k[2] and K[1] pass. This is an exact classification of the matrix test. To compute it use the four Beilinson disk layers and reduce the terms of each lift to its Euler vector as in the period-four threefold construction. On proper rows and columns the normalized entry on sheet n is the alternating sum of Ext dimensions through degree 4n+s_target−s_source, with the full virtual-stalk Euler contribution canceled on positive sheets. Every mixed entry between a divisor line and a punctual object has total Euler characteristic zero. Free orbits separate the punctual sheets. For any two sheaves in the ruling rectangle the nonconstant proper entries vanish, since Ext above three vanishes. On their own sheet the proper entry is ordinary Hom. The k,K Ext dimensions, in consecutive degrees, are
```
k to k    1,3,3,1          starting at degree 0
k to K    1,3,8,9,3        starting at degree −1
K to k    3,9,8,3,1        starting at degree 0
K to K    3,10,27,27,10,3  starting at degree −1.
```
These follow by applying Hom twice to k[1]→K→W⊗k→k[2] over the exterior algebra Λ(T_pP³); the last row also follows by the degree-three duality of the two-row endomorphism complex. More explicitly the differential in that complex is the graded commutator with the three basis bivectors. In degrees −1 and 0 the dimensions are 3 and 10 (the three lower off-diagonal scalars, then the common scalar and the nine square-zero maps). In degree one the surviving blocks are the 27 top endomorphism coefficients in Ext¹(k,k), whose common bottom block is determined by the perfect wedge pairing Ext¹×Ext²→Ext³; the lower off-diagonal coefficients die by boundaries. Degree two and the three remaining higher dimensions follow by the same duality. The mixed divisor rows are the cutoff of (1,1) and (1,4,3) starting respectively at zero and −1, and the opposite groups are their Serre reversals. Looking through all six shifts shows that the only nonconstant incidence that can affect these cutoffs is q∈D.

In every failed case each orientation has an entry with a denominator outside ℤ[1/7] at return value 7, or one of the other indicated integer specializations in the certificate. In the four passing rows of the two-stratum table the verifier reconstructs integral Laurent comparison matrices and multiplies them by the original Cartan matrix coefficient by coefficient. The finite calculations and their exact scope are in the calculation record.

## Moving the mark k[−3] independently

For this addition fix σ, p, the ruling bundles, k_p and K_p. Move the added mark to k_r[−3] with r varying in an open neighborhood of p in P³. Its Koszul resolution is algebraic locally in r with constant projective terms. The Hom ranks to the old summands are constant on a neighborhood of p. On sheet zero maps from the added point to the old point or fibre use the cutoff at degree three, which includes the whole Ext Euler characteristic of zero even when r=p. The reverse cutoff is −3, below all possible Ext. On other sheets with partial punctual cutoffs avoid the finitely many r=σⁿp for n≠0; similarly discard the finitely many short periods that affect its own Hom calculation. No conditions on divisor incidences are needed: from the shifted point to a divisor the cutoffs have degrees 3+4n, containing either all of Ext²,Ext³ or none. From a divisor into the shifted point the cutoffs −3+4n contain either all of Ext⁰,Ext¹ or none. Hence the strict Hom cycle bundles, their endomorphism algebra and the two injectives at the new idempotent are locally free with base change.

At generic r its full orbit is free and disjoint from the old point orbit, and no translate of D contains r. At that stalk the only surviving source is the new point in its own phase. The translate to be resolved is this point shifted by two. Its first cover is the basis of its three second extensions, with fibre the shifted universal K_r. Every map from the source point to K_r factors through its bottom k_r[1], so the top cohomology W⊗k_r is missed. In the next fibre this produces a nonzero group in degree one above the largest degree of any source. It propagates by one degree at every further step. The dual marking at r likewise has only one local point, so exactly this proof gives the opposite infinity as well. Openness of bounded projective dimension excludes finiteness back at r=p.

## The incidences q on D

For the k[2] addition the old right K remains infinite by restriction to the old generator, although the new right primitive has projective dimension five. The opposite k is infinite. With the K[1] addition the two successive normal actions in the right K resolution give a nonzero top class that cannot be covered. In the opposite resolution the new dual fibre cannot cover the six point classes, and the second quadric forces nonzero third cohomology. Both local arguments take place at a generic return with just the two named incidences. The constant strict Hom ranks and irreducibility of the incidence locus then give the same conclusions for every free return with q on D.

[Arithmetic for all 24 cases](../../../results/gorenstein-symmetry-counterexample/single-quadric-shifts.md) · [The incidence deformation and the point shifted by two](./2026-12-02-114740-relative-perfection-and-the-twenty-two-finite-injectives-on-the-quadric.md) · [Right fibre calculation](./2026-12-02-114740-the-second-fibre-after-adjoining-the-shifted-universal-extension.md) · [Opposite fibre calculation](./2026-12-02-114740-the-opposite-point-with-the-shifted-universal-extension.md).
