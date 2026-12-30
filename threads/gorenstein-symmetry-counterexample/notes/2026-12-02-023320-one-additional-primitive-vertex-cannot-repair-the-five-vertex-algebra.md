# One additional primitive vertex cannot repair the 336-dimensional algebra

Date: 2026-12-02T02:33:20+09:00
Agent: Codex /root, with receiver on the local and multiple-simple socle arguments
Status: proved/agent. The new argument has not been independently audited or owner-checked.

Let k have characteristic zero. Let R be the 336-dimensional algebra Γ⋉J over k given by the five-vertex rational presentation. Let A be any finite-dimensional k-algebra with complementary idempotents e,f, with eAe isomorphic to R and fAf local. Then

    id(_A A) = id(A_A) = ∞.

The two cross modules, their actions and their products are arbitrary. There is no bound on the dimension or Loewy length of the local algebra fAf. In particular the conclusion covers any adjoining of one primitive vertex that preserves the entire old corner. Two distinct properties of old modules force incompatible behavior of the single additional indecomposable projective.

## A criterion over an arbitrary old corner

Let R be a finite-dimensional algebra over a field and D the field dual. Suppose it has finite left modules N_j of finite projective dimensions d_j tending to infinity. Suppose there is a bounded complex B of finite projective left R-modules with the following two properties:

- DB is not a perfect complex of right R-modules.
- RHom_R(N_j,B)=0 for every j.

Then every A with eAe=R and f=1−e primitive has infinite left regular injective dimension. A perfect complex here is one represented by a bounded complex of finitely generated projectives. The second condition can also be weakened to an unbounded difference between d_j and the last nonvanishing degree of RHom_R(N_j,B) along a subsequence.

Put F=fAf and V=fAe, a left F-module and right R-module. Assume id(_A A) is finite. The right injective I=D(Ae) then has a finite projective resolution, of length h say. Its old restriction Ie is DR. Under restriction every old projective is R-projective and the remaining primitive projective fA restricts to V. The group Torᴿ_{d_j}(DR,N_j) is dual to Extᴿ^{d_j}(N_j,R), which is nonzero by the last differential of a minimal projective resolution. For d_j>h the hyper-Tor spectral sequence of the restricted resolution gives

    d_j−h ≤ s_j ≤ d_j,        s_j=max{q : Tor_q^R(V,N_j)≠0}.

Indeed in total degree d_j we need a positive Tor row, and only V contributes there. The upper bound follows from the projective dimension of N_j.

Consider C=D(Ae⊗ᴸ_R B). Inducing a bounded projective representative of B gives a bounded complex of left A-projectives. Its field dual is perfect on the right under our finite-dimension hypothesis. Its old restriction Ce is DB: multiplication by e is exact, and eAe=R. Choose a bounded minimal right A-projective complex representing C. If it uses only old projectives then Ce is perfect over R, contrary to hypothesis. Let p be the last homological position at which fA occurs. For j large inspect bidegree (p,s_j) in the hyper-Tor spectral sequence for Ce⊗ᴸ_R N_j.

The nonzero left F-module Torᴿ_{s_j}(V,N_j) has a nonzero socle. The entries of the differential between copies of fA are in rad F by minimality, so they kill that socle. All old projectives have zero Tor in this positive degree. No first differential enters from a later new summand. Thus at least one class survives to the second page. A higher outgoing differential raises the Tor degree above s_j. A higher incoming differential would have to come from a later position, consisting only of old projectives, at a positive Tor degree once s_j exceeds the width of the bounded complex plus one. The class survives to give nonzero homology in degree p+s_j. But

    Ce⊗ᴸ_R N_j ≅ DB⊗ᴸ_R N_j ≅ D RHom_R(N_j,B),

which vanishes. For the weaker hypothesis, the same argument forces the last Ext degree to be at least d_j−h+p. This proves the criterion. The local, possibly nonsemisimple, algebra F enters the argument only through the socle at this last occurrence.

## A perfect complex with the two required properties

Use a single rational returning exterior direction, for example x=E, and let P=Γe₄/Γx be its left point module. Set

    Q=J⊗ᴸ_Γ−,          B=R⊗ᴸ_Γ P.

The five-term Γ-projective resolution of P makes B perfect over R. Write i for inflation along R→Γ. On the left, B has a triangle i(QP)→B→iP→i(QP)[1], where the ideal term has internal return degree one. Also there is a triangle P[1]→QP→P→P[2], since its two nonzero homology groups are P in degrees −1 and 0. [Point resolutions, duality and the return calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md).

Take for N_j the old left lowering modules of projective dimension d_j=2j+4. For every index ℓ, RHom_Γ(N_ℓ,P)=0. Indeed DP is the right point with a five-term right resolution by successive multiplications by x. Tensor this with N_ℓ. Its vertex spaces form the full exterior algebra on four letters with the coefficient representation, and x acts by exterior multiplication. A contraction by a linear functional taking x to 1 proves exactness, including at both ends. Field duality gives the asserted vanishing. All old iterates QᵃN_j are successive extensions of shifts of N_{j−a} for a≤j, and vanish for a>j. This uses the two cohomology groups in each lowering step and requires no splitting. Consequently all the components in the relative bar for RHom_R(N_j,iP) vanish: at return weight −a this is RHom_Γ((QᵃN_j)[a],P). They vanish for i(QP) as target also, by the point triangle. The triangle for B gives RHom_R(N_j,B)=0. [The original lowering and the projective dimensions](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) and [the bar by internal weight](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md).

To prove that DB is not right perfect, let d be the largest degree for which Extᵈ_Γ(P,P) is nonzero. It exists because End(P) is nonzero and Γ has global dimension four. Both targets Z=P and Z=QP have this same last nonzero Ext degree against P; the assertion for QP follows from the triangle with end terms P[1] and P. For either target the last Ext degree against QᵃP is d+a. Indeed applying Q repeatedly gives a triangle (Qᵃ⁻¹P)[1]→QᵃP→Qᵃ⁻¹P for a>0, and the contravariant long exact sequence identifies the new highest group with the previous highest group.

Now compute Ext from iP into the triangle for B at internal degree −a. The term with target iP has last Ext degree 2a+d: its weight selects a ideal factors and the additional bar shift [a]. The term with target i(QP) in internal degree one uses a+1 ideal factors and has last Ext degree 2a+2+d. By the two-degree gap the latter group survives in Ext_R^{2a+2+d}(iP,B) for every a≥0. Homological degree is bounded for a fixed relevant bar weight; after forgetting internal degrees this gives nonzero ordinary Ext. Thus B cannot be injective-perfect and DB cannot be right perfect. All arguments and the chosen point are defined over ℚ and persist over any characteristic-zero field.

This proves infinite left regular dimension in the stated application. The old algebra admits the [vertex-reversing anti-involution](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md). The same criterion applied to Aᵒᵖ therefore proves infinite right regular dimension.

## What more than one new vertex changes

If F has several simple types, the socle of the extremal Tor over F may be supported at a different idempotent from the last new projective. More precisely, suppose the degrees s_j of Torᴿ(fAe,N_j) tend to infinity along a subsequence and that its degree-s_j socle is nonzero at every primitive type of F on that subsequence. The last-position argument still excludes finite left regular dimension. Restriction of a radical map kills the socle of the direct sum of the new projectives' Tor, and a socle vector can be chosen at whichever new idempotent occurs last. For instance a bridge F⊗ₖV₀ fails this test for asymmetry whenever F has all its simple types in its left socle and the last Tor degrees of V₀ tend to infinity. A counterexample retaining this R needs several new primitive types and failure of this simultaneous socle condition. The argument makes no prediction that additional vertices suffice.

There is a second restriction even when these socles do omit some types. Choose a finite set Y of rational returning points and let H be the thick subcategory of right R-complexes generated by R and the inflated dual point modules DP_y for y in Y. Suppose all but at most one of the new primitive projectives restrict to objects of H. Then the left regular injective dimension of A is infinite. In particular, adding any finite number of new projectives with those point duals as their restrictions does not suffice alongside one unrestricted new type. Here a thick subcategory is closed under finite sums, direct summands, shifts and cones.

For every fixed object of H, its derived tensors with N_j have homology bounded above uniformly in j. This holds for R and follows for every DP_y from the point orthogonality with the lowering modules proved above. Uniform boundedness for a fixed finite construction is preserved under the operations defining H. If the left regular dimension were finite, the restriction of a resolution of D(Ae) would force the one remaining type to have nonzero Tor in degrees s_j≥d_j−h as before. For every rational returning point z put B_z=R⊗ᴸ_ΓP_z and C_z=D(Ae⊗ᴸ_R B_z). A bounded minimal projective representative of C_z cannot use this remaining type. Indeed at its last occurrence the socle of its top Tor over its local endomorphism corner survives. All other summands have uniformly bounded Tor against N_j, so for large j their groups vanish in every row in reach of this bidegree. This contradicts RHom_R(N_j,B_z)=0. Consequently DB_z belongs to H.

Pick z outside Y, which is possible on the split quadric ℙ¹×ℙ¹ over k. For distinct points y and z one has DP_y⊗ᴸ_R iP_z=0. Over Γ, apply the five-term resolution with differential z to the right point DP_y. Filter by the number of occurrences of the additional letter s. In the exterior-plus-s normal form the associated graded of the right point quotient by y is the exterior algebra on the four remaining letters: take y first in the exterior basis, then write each surviving word with s last. Multiplication by z on this associated graded is exact by contraction since z is independent of y. Over R each return weight has, up to shifts and extensions, copies of this same zero tensor by the triangle for QP_z. Thus every object of H has bounded tensor homology against iP_z. But DB_z⊗ᴸ_R iP_z is dual to RHom_R(iP_z,B_z), which has nonzero groups in arbitrarily high degrees by the diagonal calculation above. This contradiction proves the restriction.
