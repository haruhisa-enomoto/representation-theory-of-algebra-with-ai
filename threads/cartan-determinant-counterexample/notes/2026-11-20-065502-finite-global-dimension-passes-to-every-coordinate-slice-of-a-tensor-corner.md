# Finite global dimension passes to the coordinate slices of a tensor corner

Date: 2026-11-20T06:55:02+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

Let R and T be split basic finite-dimensional algebras of finite global dimension over the same field. Denote their primitive vertex sets by V and W. For A⊂V×W take the corner of R⊗T on A. If that corner has finite global dimension, so do all corners of R on the nonempty sets A_y={x:(x,y)∈A} and all corners of T on the nonempty sets Aˣ={y:(x,y)∈A}. There is no condition on the arrows between different fibers. The zero corner can be allowed with the evident convention.

## Which omitted-simple augmentations must be perfect?

For any such algebra B, write P_i for its right projectives, S_i for its simples, I for its omitted vertices, e for the sum of the retained idempotents and S for the sum of the S_i with i∈I. Put E=RHom_B(S,S), a dg algebra with the vertex idempotents. The ordinary corner eBe has finite global dimension if and only if every left E-module Δ_i=RHom_B(P_i,S), i∈I, is perfect. These Δ_i are the one-dimensional vertex augmentations in the bar cochain model.

Here are details of the criterion. If eBe has finite global dimension, form the evaluation triangle

    (P_i e) ⊗ᴸ_{eBe} eB → P_i → L_i.

The induced term belongs to thick(eB), the first map becomes an isomorphism on restriction to e, and L_i has bounded finite-dimensional cohomology supported on I. Ordinary cohomological truncations and composition series therefore put L_i in thick(S). Since RHom_B(eB,S)=0, one has RHom_B(L_i,S)≃Δ_i, which is perfect over E.

Conversely RHom_B(−,S) induces the usual contravariant dg Yoneda equivalence from thick(S) to perfect left E-modules. If Δ_i is perfect, choose L_i in thick(S) representing it. For any P and for L in thick(S) the natural map

    RHom_B(P,L) → RHom_E(RHom_B(L,S), RHom_B(P,S))

is a quasi-isomorphism. This follows for each L=S_j from the representable E-module, hence for finite shifts, cones and summands. Consequently the chosen isomorphism is induced by a map P_i→L_i. Its cone X is left orthogonal to S. A bounded minimal complex of B-projectives representing X has zero differential upon applying Hom_B(−,S_j) for each j. Left orthogonality forces every term to use only retained projectives. This proves the exact orthogonality identity

    {X in perf(B) : RHom_B(X,S)=0} = thick(eB),

with the perpendicular taken on the left in perf(B). On restriction to e one has L_i e≃0, so P_i e is perfect over eBe. For retained i this already holds by projectivity. For any finite right eBe-module U, the ordinary induced B-module U⊗_{eBe}eB restricts back to U. Restriction is exact and sends every B-projective to a module of finite projective dimension. A finite B-projective resolution of the induced module now proves finite projective dimension for U. This establishes the criterion without a smoothness assumption on E. In this split setting finite global dimension of an ordinary finite-dimensional algebra also implies bimodule smoothness, but E here is a dg endomorphism algebra and the criterion concerns its augmentation modules.

## The augmented retract

Use the radical-relative bar resolution of R/rad R over the semisimple vertex algebra. Its convolution cochains form a dg model for the Ext category of all vertex simples. The degree-zero part consists of the vertex identities, and every positive cochain is killed by a strict augmentation to the discrete category. Cup product is concatenation. Equivalently a cochain acts by cap product on the bar resolution, giving the model's quasi-isomorphism to derived endomorphisms. In this model RHom_R(P_i,S) is quasi-isomorphic as a left module to the ordinary vertex augmentation. Indeed Hom_R(P_i,bar resolution) is concentrated in nonpositive degrees, its cohomology consists of the i-th vertex in degree zero, and the degree-zero bar element at e_i representing that vertex is killed by every positive cap action. Retaining a subset of simple vertices takes the full dg subcategory. Write E_R and E_T for the full models. The tensor dg category E_R⊗E_T models derived Hom between external simples: tensor the projective resolutions and apply the ordinary Künneth isomorphism for derived Hom of the two perfect factors. The cap actions in each coordinate give this quasi-isomorphism compatibly with composition and idempotents.

Let D be the full dg subcategory of E_R⊗E_T on the omitted pairs (x,y)∉A. Augmenting the T factor gives an idempotent-fixing retraction onto D₀, the product over y of the full subcategories of E_R on V∖A_y. The inclusion is tensoring a first-coordinate map with 1_y. Consequently a vertex augmentation for D is the inflation of the same augmentation for D₀.

For an augmented algebra retract D₀→D→D₀ and a right or left D₀-module U, if its inflation to D is perfect, then U is perfect over D₀. For left modules the two-sided bar maps induced by the inclusion and projection exhibit

    D₀ ⊗ᴸ_{D₀} U  as a retract of  D₀ ⊗ᴸ_D U

in the derived category of left D₀-modules. Use the identity on both end factors and the inclusion or projection on all internal factors. Their composite is the identity. If U is perfect after inflation, extension of scalars makes the second complex perfect. The argument works objectwise over the common product of vertex fields and requires no convergence comparison. Apply this to the perfect augmentations supplied by the criterion for the tensor corner. All slice augmentations are perfect, so the same criterion for R proves all the column assertions. Interchange R and T for the rows.

## A converse for crosses anchored at an exceptional simple

Let R=T, let S_t have RHom(S_t,S_t)=k in degree zero, and let t∉J. Suppose RHom(S_j,S_t)=0 for every j∈J, or suppose all the opposite-direction Hom complexes vanish. Omit exactly (t,j) and (j,t), j∈J. The omitted dg category is quasi-equivalent to two orthogonal copies of the full Ext category on J. Tensoring with the identity of S_t is quasi-fully faithful on each copy by Künneth, and both cross Hom complexes are acyclic because at least one factor is zero. To see this as dg categories, the inclusion of the two blocks with their cross morphisms set to zero is a dg functor, and is a quasi-isomorphism on every morphism complex. Thus by the augmentation criterion the tensor corner has finite global dimension exactly when the ordinary corner omitting J does. The exceptionality and Ext vanishing are used for this converse only.

## The ordered four-vertex algebra

Use the Cartan matrix of the 2,503-dimensional ordered algebra in source-row convention,

    21 22 102 143
    22 21 102 143
    56 56 265 372
    88 88 417 585.

Every nonempty proper principal minor has absolute value greater than one. Its full determinant is one and the recorded hosts with this matrix have finite global dimension. Thus any finite-global-dimension corner of R⊗T, for arbitrary split smooth T, must retain entire R-columns or none. Such a corner is exactly R⊗(eTe). In particular the only nonzero tensor-square corner of finite global dimension is the full square: retained columns must be complete and the same is true of rows. This extends to every tensor power. It applies to the eight-parameter geometrically ungraded family verbatim, since only its smoothness and the common Cartan matrix enter.

There is also an arithmetic exclusion for every transpose-stable corner of the square of this particular matrix. The six anti-invariant basis elements correspond to unordered two-point labels. The restricted determinant there is a principal minor of ∧²C, independently of the diagonal labels retained. All 62 nonempty proper principal minors have absolute value greater than one. If all or none of the two-point labels are retained, the anti determinant is +1. For each of those two shells the sixteen choices of diagonal labels give no negative invariant unit. Thus even before homology the ordered matrix admits no such signed-unit corner.

## One missing transpose orbit

For any split host R with det C=1, put E=C⁻¹. Omit (i,j) and (j,i), with i≠j. Set p=E_ii E_jj and q=E_ij E_ji. The invariant and anti-invariant determinants of the remaining tensor corner are respectively p+q and p−q. Indeed the full sectors are Sym²C and ∧²C up to choice of basis convention, each of determinant one. Their inverses are the two sectors of C⁻¹⊗C⁻¹. The single-row Jacobi minor is the indicated sum or difference. In particular if both resulting determinants are −1, then p=−1, q=0. The two single-deletion determinants in R are E_ii and E_jj; one is already negative. If the signs are opposite, then p=0, so one single-deletion determinant is zero. The slice theorem proves that no signed-unit example of this form can be a first counterexample: it would already exhibit a smaller smooth negative ordinary corner of R, or would have a singular slice with zero determinant.

For the sixteen-object returning four-axis host exactly 30 one-orbit deletions give both determinants −1. For the plane host exactly 16 do so. The all-field returning-host corner theorem already excludes its negative single-deletion corners. The following two direct tests also exclude the signed units of both hosts without transferring the returning-host census to the plane host.

For i,j away from T₃,T₄ remove both T₄ axes. Every covariant representable at a vertex removed in this step restricts on the survivors to its projective with each T₄ replaced by T₃, since T₄→X factors uniquely through T₃ for X≠T₄. The replacement survives for all removed vertices because each original hole avoids T₃ and T₄. Thus this further restriction preserves finite global dimension. The remaining basic algebra now admits a genuine grading by (ℤ/3)². Its two-hole Cartan cofactor at characters z,w is p(z)p(w)−q(z)q(w), where p(z) and q(z) are defined from the inverse of the graded single-factor Cartan matrix. The full tensor determinant at these characters is a unit since the single graded full host is smooth. When p(1)=−1 and q(1)=0, the (1,ω) character forces p(ω) to be an Eisenstein unit. The (ω,ω̄) character then requires 1−Norm(q(ω))=±1. No Eisenstein integer has norm two, so q(ω)=0. All 22 eligible returning-host and 12 eligible plane-host choices fail this necessary test. Graded covers preserve finite global dimension even in characteristic three, and their integral Cartan determinants are products of these characteristic-zero character evaluations.

For the other eight returning and four plane choices one label t is T₃ or T₄. In the certified integral minimal resolutions both are exceptional, and Ext*(S_j,S_t)=0 for the companion j. The positive self-Ext of j is concentrated in degrees 3,4 for A,gA (multiplicities 3,1) or 3,5 for Y,gY,W,gW (multiplicities 1,1). By degree every reduced product, including every higher product, vanishes on that single-object minimal algebra. Its augmentation has infinite bar homology. Thus the anchored-cross criterion, or the slice obstruction alone, proves singularity. More generally Ext to T₄ can come from T₃ only, and Ext to T₃ can come from T₂,C,gC only, in the returning host (apart from identity maps). Hence the anchored-cross equivalence applies there for any J avoiding those indicated vertices and t.

Finally the plane host has one further signed-unit pair: omitting (L,gL),(gL,L) gives invariant +1, anti −1, ordinary −1. Its single-deletion determinants are both zero. This candidate passes the double cubic character test, but the slice theorem immediately excludes it. Equivalently the degree-five class of the L self-Ext algebra has zero incoming and outgoing reduced products, including higher products, and its repeated bar words survive. Indeed its positive degrees are 3,4,5,7; a binary product involving degree five has degree at least eight and a triple product has degree at least eight. Degree five cannot be obtained as a product. The augmented retract makes this infinite family visible in the two-hole category.

The [integer verifier and output](../../../results/cartan-determinant-counterexample/2026-11-20-tensor-slice-corners.md) checks the stated ordinary, sector and cubic calculations and the cited resolution profiles. In the absence of cached integral resolution output it regenerates that output using the existing canonical executable. The proofs of the slice theorem and of the exceptional-cross converse do not depend on these finite calculations.

## Stars and disjoint exceptional pairs

The obstruction for one omitted transpose orbit extends to any omitted star, without any exceptional or Ext-orthogonality assumption. Suppose det C_R=1. For t∉J put m=|J|>0, E=C_R⁻¹, d=E_tt, T=E_{J,J}, u=E_{J,t}, and v=E_{t,J}. Omit the 2m slots (t,j),(j,t). Jacobi's identity in each full tensor sector gives the two remaining determinants

    det(dT±uv) = dᵐ det T ± dᵐ⁻¹ v adj(T) u.

This is the determinant identity for a rank-one update and is valid even when T is singular. If both determinants are units and either is negative, their average dᵐ det T is −1 or 0. The t-slice omits exactly J and has determinant det T. Every j-slice omits t and has determinant d. Thus a smooth corner with these signed units would require a smooth slice with negative determinant or a slice with zero determinant. The latter is impossible by the integral Euler inverse for finite global dimension. If (t,t) is also omitted, the fixed-sector Jacobi minor on the indicated holes is the determinant of the block matrix with rows (d²,2dv) and (du,dT+uv). It equals d² det(dT−uv), first by Schur complement for d≠0 and then by polynomial identity. Both units force d=±1. If d=−1 a j-slice already has negative determinant. If d=1 the t-slice omits {t}∪J and its determinant det E_{{t}∪J}=det(T−uv) is the common sector sign. The same computations with C_R in place of E handle retained stars: the relevant slices are now the retained singleton and the retained J or {t}∪J. In particular stars of either kind cannot supply a first negative-determinant example.

For an independent non-star test, omit the transpose orbits of two or more disjoint unordered pairs, with every endpoint an exceptional simple. Every one-coordinate slice of each such support is known to be smooth: it either is the full host or excludes one exceptional simple, whose dg endomorphism algebra is k. The two sixteen-object hosts each have exactly nine exceptional simples in the integral minimal-resolution table, namely T₂,T₃,T₄,B,gB,C,gC,D,gD. For a matching of size m use the m-by-m Jacobi minors of the two inverse sectors. For m=2,3,4 this gives respectively 378, 1,260 and 945 separate patterns per host. None has both sector determinants units with either negative. This finite assertion covers precisely the disjoint exceptional matchings; it makes no claim about other missing graphs whose necessary slices are smooth.
