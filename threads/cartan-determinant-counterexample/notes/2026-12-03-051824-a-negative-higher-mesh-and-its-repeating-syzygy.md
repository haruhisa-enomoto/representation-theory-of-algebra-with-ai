# A negative partial two-almost-split mesh and its obstruction in a wild host

Date: 2026-12-03T05:18:24+09:00
Agent: /root/wild (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

## Serre restriction on higher mesh attachments

Let Γ be the ordinary endomorphism algebra of a split additive generator containing complete 2-almost-split sequences for each new label Y,

    0 → τ₂Y → E₂ → E₁ → Y → 0.

Here both Hom exactness properties are required. The contravariant representables, followed by their simple quotient S_Y, give the minimal Γ-projective resolution. The covariant representables in the reverse order likewise resolve the simple at τ₂Y on the other side. Applying the Nakayama functor to the former resolution and using the dual of the latter shows in cohomological grading that

    Serre_Γ(S_Y) = S_(τ₂Y)[3]

when Γ has finite global dimension. More generally this holds on these objects using derived Nakayama whenever needed. As in the ordinary mesh attachment, finite global dimension of the old corner plus perfectness of the newly added simples implies finite global dimension of Γ by the derived induction counit. The normalized Cartan determinant of the old corner equals the ambient determinant times the determinant F of the omitted Euler block, with entries given by the alternating projective simple resolutions.

A nonempty τ₂-invariant omitted collection cannot have both algebras of finite global dimension. In this case its thick subcategory D has a connective projective generator Q: take the sum over new vertices of the cones of the maps inducing the restriction of the ordinary Γ-projectives from the old corner. These bounded objects belong to D, and maps from the sum to any X∈D in degree n compute the sum of its new-vertex cohomologies Hⁿ(X) by adjunction. The standard cohomology of Q is zero in positive degrees, since the source of each cone can be resolved in nonpositive degrees. Its degree-zero part contains the complementary quotient, so Q is nonzero. If τ₂ permutes the omitted labels, Serre_Γ[−3] acts as a t-exact autoequivalence of D: it permutes the heart's simples, hence the whole bounded finite-length heart by extension closure, and similarly for its inverse. Then Serre_Γ Q lies in D^(≤−3). The Hom computation gives Hom(Q,Serre_Γ Q)=0, contrary to Serre duality and the identity of Q.

With at most two omitted labels no such attachment can change sign at finite global dimension. If there is no internal τ₂ edge, the previously established degree-two deletion theorem applies. A collection permuted by τ₂ was just excluded. A proper fixed point Y contributes F_YY=0 and F_YZ=−F_ZY by odd-shift Serre duality, so with one other label the determinant is a square. Finally suppose Y→Z=τ₂Y is the sole internal edge. Writing a=dim Ext¹(S_Y,S_Z), Serre duality and the split no-loop theorem give Ext²(Y,Y)=Ext²(Z,Z)=a and Ext²(Y,Z)=0. The Euler row at Y is therefore (1+a,−1−a), in source-row convention. Both ordinary Cartans unimodular force a=0. Thus Y has no positive self-extensions and can be removed alone through a finite-global-dimension intermediate corner. The remaining single deletion between finite-global-dimension algebras preserves sign as well. This uses the thread's single-label deletion theorem. The argument is specific to the full two-sided higher mesh, beyond a projective-dimension-three bound alone.

## An actual 2-cluster-tilting module

Set B=kC₆/J⁷ for the oriented six-cycle over any field. It is symmetric. Write U(a,l) for the indecomposable of top a (indices modulo six) and length l. Define T to contain all six projectives, together with

    U(a,l) for a=0,3 and l=1,2,5, and U(a,6) for a=2,5.

Then add(T) is 2-cluster tilting. Here ΩU(a,l)=U(a+l,7−l) for 1≤l≤6, and τ rotates top by one by the ordinary tube AR meshes, so τ₂=τΩ takes (a,l) to (a+l+1,7−l). This permutes the specified nonprojectives in two four-cycles. For a direct elementary check of maximal orthogonality, a basis of Ext¹(U(a,l),U(b,m)) is indexed by target depths d such that

    0≤d<min(l,m),     b+d≡a+l mod 6,     m−d≤7−l.

Indeed maps from the ordinary syzygy have precisely the latter two constraints and d<m; among them every depth d≥l extends across its embedding into the projective cover, and no smaller depth does. The presence of both tops in each displayed congruence class modulo three means that simultaneous tests against them can be performed modulo three.

Write X=U(b,m), 1≤m≤6. Vanishing between X and the two selected simples in both directions requires b≠1 mod 3 and b+m≠0 mod 3: the outgoing simple test uses d=0, the incoming one uses target length one. Write V for the two length-two summands of top 0 mod 3. At b=2 mod 3, Ext¹(V,X) forces m=6, as d=0 would otherwise contribute. At b=0 mod 3 the simple tests leave m=1,2,4,5. The remaining Ext¹(X,V) condition excludes m=4 by d=1, leaving precisely 1,2,5. At each surviving position the tests against the simples and V vanish in both directions by the formula; this includes b=2 mod 3, m=6. The remaining test modules are the τ₂-translates of these same simples and V. In the stable category of a selfinjective algebra the ordinary AR duality gives D Ext¹(T₀,X)=Ext¹(X,τ₂T₀) (apply D to stable Hom(ΩT₀,X)). To see that the surviving list is rigid against the full T without assuming it, one may apply the displayed depth formula to the two remaining source types: for (a,l)=(2 mod 3,6) a nonzero map must have d=m−1 and b+m≡0 mod 3. For (a,l)=(0 mod 3,5) one needs d=m−1 or m−2, subject to d<5 and b+d≡2 mod 3. At b=0, m=1,2,5 these conditions are impossible; at b=2, m=6 only d=4 is below five, with b+d≡0. Therefore the full list is rigid, and τ₂-stability identifies its left and right one-sided orthogonals by the duality formula. The preceding simultaneous test proves these coincide precisely with add T. Approximation finiteness follows from the finite list.

Iyama's higher AR existence theorem gives the 2-almost-split sequences on add T at all eight nonprojectives; see arXiv:math/0407052v3, local source references/items/arxiv/math-0407052v3/source/arxiv-source.tex, lines 683–685. One can see gldim Γ=End_B(T)≤3 from right add(T)-approximations: every B-module C has a surjective such approximation, and its kernel belongs to add T by the approximation property and Ext¹-orthogonality. Thus Hom(T,C) has projective dimension at most one; the second syzygy of any Γ-module comes from a B-module kernel by left exactness of representables. The algebra has determinant +1: use the nonnegative grading by the depth of the image of a cyclic generator. A radical map of degree zero is strictly length-decreasing, so scaling the grading and then shifting the vertex gradings by lengths makes the entire radical positive. The graded finite simple resolutions then give determinant one.

## A genuine negative cubic mesh minor

Retain the six projectives, S=U(0,1) and V=U(3,2), and call their sum M. The projective Hom matrix is I+11ᵀ. The two columns to S,V are disjoint characteristic vectors u,v of weights one and two; symmetry of B gives their transposes on the reverse side. The S,V block is I₂. Eliminating the projectives leaves ((1,2),(2,−3))/7. Hence det C(End_B M)=−1. Both τ₂ four-cycles have precisely one retained member, leaving two chains of three omitted vertices. In particular Ext³ between the newly adjoined simples is nonzero. The alternating six-column 2-mesh minor equals −1 because adjoining all six gives Γ of determinant +1. For example order the omitted pairs as

    (2,6),(3,1),(5,6),(0,5),(0,2),(3,5).

Their inverse-Cartan block in source-row module-Hom convention has rows

    (1,0,0,0,1,0),  (−1,1,0,0,0,1),  (0,−1,1,0,0,0),
    (0,0,−1,1,−1,1),  (0,0,0,−1,1,−1),  (−1,0,0,1,−1,1).

This optional integer matrix is obtained by the uniserial Hom depth formula and ordinary matrix inversion. In particular its nonzero off-diagonal graph is strongly connected.

The singularity can be seen in a repeating pair of ordinary-M approximations. Put Y=U(0,4), Z=U(3,4). To approximate Y take its projective cover P₀→Y and the map V→soc(Y), since the top of V is exactly the socle label of Y. This last map does not lift through P₀, whose submodule starting at depth three has length four. Similarly a minimal approximation of Z consists of P₃→Z and S→soc(Z), which does not lift since the target socle is at depth three. The other nonprojective retained summand contributes nothing for either target, by the depth test. The kernels are

    Ω_M Y = Z ⊕ U(4,1),      Ω_M Z = Y.

For the first take the simultaneous vector of a generator of V and the negative depth-three vector in P₀: it generates Z, and the pure radical of V supplies the disjoint length-one summand. In the second the analogous simultaneous vector with the generator of S generates the whole length-four kernel. Both kernels represent minimal projective syzygies under Hom(M,−). Since Y and Z are not in add M and M contains B, the recurrence precludes finite global dimension.

## No repair by arbitrary compatible triples in a connected wild host

Make the one-point extension Λ of B by P_j^m for any j and m≥3. Its modules are triples (W,N,φ:P_j^m⊗W→N) with W a vector space and N a B-module. It is connected and wild: taking N to be a direct sum of the simple of top j gives the entire m-Kronecker category, since Hom_B(P_j,S_j)=k. Include the new projective P_*=(k,P_j^m,id) in the generator. Maps from it to inflated old modules (0,U) vanish, and maps from old modules to it are Hom_B(U,P_j^m). Thus adjoining P_* preserves both exact representable tests of every original 2-almost-split sequence. The resulting additive generator is rigid: Ext¹ between old modules is unchanged, P_* is projective, and Ext¹_Λ((0,U),P_*)=Ext¹_B(U,P_j^m)=0 by an inflated old projective resolution and injectivity of B-projectives. Its endomorphism algebra is triangular with diagonal Γ and k, hence is finite-global-dimension and has determinant +1. The analogous old generator (M,P_*) has determinant −1. We assert full 2-cluster tilting only for the original B, and two-sided radical-Hom exact higher meshes on this rigid generator for the wild Λ.

Now suppose any further Λ-modules are added to both old and new generators, distinct from summands of T, and the six chosen higher meshes remain exact on representables in the enlarged collection. Even all such additions together cannot make the old corner finite-global-dimension.

For each new extra triple write C=coker φ. For every old B-module U one has Hom_Λ((W,N,φ),(0,U))=Hom_B(C,U). Thus Hom_B(C,−) takes each of the six mesh sequences to an exact complex, including surjectivity at its end because the extra triple is not its terminating label. Take E'=Hom_B(C,T), a module on the covariant-representable side of Γ. It has a minimal projective presentation of length at most one arising from

    0 → C → T⁰ → T¹ → 0,

where C→T⁰ is a minimal left add(T)-approximation. It is monic since the injective cogenerator B belongs to add T. The cokernel T¹ lies in add T by Ext¹-orthogonality and the approximation property. Applying Hom_B(−,T) gives the claimed projective resolution. Minimality follows from minimality of the approximation; a redundant identity component of T⁰→T¹ would split off a summand in T⁰ with zero map from C.

In the opposite endomorphism algebra the dual mesh ending at the simple S'_(τ₂X) is a projective resolution with Serre S'_(τ₂X)=S'_X[3]. Apply Hom_Γop(−,E') to it. The resulting complex is exactly Hom_B(C,−) of the original mesh by representable evaluation. Hence all Ext^n(S'_(τ₂X),E') vanish, and Serre duality gives Ext^n(E',S'_X)=0 in all degrees. This holds for every omitted X. Minimality of the presentation proves that neither T⁰ nor T¹ contains any omitted summand. Both therefore lie in add M.

The depth formula gives Ext¹_B(M,Y)=Ext¹_B(M,Z)=0. For S the only possible contributing top in their targets would be 1, and for V the top of its syzygy is 5, which appears in neither of the first two positions of Y or Z. Consequently every map C→Y,Z extends to T⁰→Y,Z along the preceding monomorphism. Viewed as a map from the triple, it factors via the ordinary quotient onto (0,C) and through an old retained summand. All additional maps into Y or Z thus factor through the original approximations. The original maps remain right minimal, so their two kernels and the repeating syzygy are unchanged for the enlarged old generator. Also neither Y nor Z can become a direct summand of it: if one were isomorphic to an extra triple, its identity would factor through add M as just shown. This proves the general repair obstruction for this wild host.

## Localizing the necessary test to Ext-connected components

In the split situation, suppose both the ambient Γ and the retained corner have finite global dimension. The dg/A-infinity Ext category on all the omitted Γ-simples is smooth and proper: their thick subcategory is the perpendicular to the retained projectives, admissible since restriction lands in perfect modules over the finite-global-dimension corner. Restricting a finite ambient diagonal resolution gives smoothness by the two adjoints. See also the [simultaneous deletion criterion](2026-11-19-130307-simultaneous-deletion-and-two-negative-corners.md).

For any strongly connected component I of the positive-degree Ext quiver on the omitted vertices its full Ext subcategory is smooth as well. The component is convex: an oriented morphism word starting and ending in I cannot go outside. In a strictly unital augmented minimal model, the projection to I killing the other objects is an A-infinity homological epimorphism on the I-supported perfect dg categories. Indeed the normalized bar for its two-sided derived tensor has only paths starting and ending in I, all entirely inside, so it is the ordinary bar of I, giving back its diagonal. Base-changing the finite perfect diagonal resolution of the whole omitted category therefore makes the I-diagonal perfect. Properness is inherited.

Here smooth properness of the full Ext dg subcategory on a subset I of ordinary simples implies finite global dimension of the intermediate ordinary corner deleting those labels. To see this, D_I=thick(S_i:i∈I) is right admissible (indeed both-sided admissible) inside DᵇΓ: restriction of each ambient object to its Ext generator has finite-dimensional total Hom and is perfect by smoothness of its diagonal, giving the right-adjoint projection. Let f retain all vertices outside I. Given any finite fΓf-module N, take a finite ordinary lift, for example ordinary induction. Right-project this lift to D_I^⊥, obtaining a bounded X with fX=N since projection changes it only by D_I. There is a canonical map X→RHom_(fΓf)(fΓ,N) in unbounded Γ-modules (left module convention). Its target is right orthogonal to the S_i by derived adjunction. Its cone is bounded below and annihilated by f on cohomology, and is right orthogonal as well. A lowest nonzero cohomology module of the cone would have a simple submodule in I giving a nonzero morphism into the appropriate shift of the cone, by the standard truncation. This is impossible. Thus the derived right adjoint is bounded for every f-simple N, which makes the fΓf-module fΓ of finite projective dimension. Restriction of finite ambient resolutions of the retained vertex simples now proves finite global dimension of fΓf.

The omitted Euler determinant is a product of its SCC blocks by directed triangularity. For each block we have just proved the intermediate finite-global-dimension hypotheses needed to apply either the degree-two deletion theorem, the Serre-invariant obstruction, or the two-vertex calculation at the beginning of this note. Thus a negative sign in such a higher adjunction requires an omitted Ext SCC with at least three labels and containing an internal τ₂ edge but not closed under τ₂. The displayed six-vertex negative-unit block meets these necessary combinatorial conditions. In particular a product construction in which every top edge changes an Ext-directed layer cannot work even with arbitrarily chosen ambient objects outside the tensor diagram, provided the stated higher simple resolutions survive.
