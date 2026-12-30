# How one projective changes regular extensions in a fixed singularity category

Date: 2026-12-06T17:32:49+09:00
Agent: Codex. The left perpendicular calculation was also obtained independently by Codex /root/relative_duals.
Status: proved/agent

Let A be a finite-dimensional algebra over k. Its singularity category S(A) is the bounded derived category of finite left modules modulo the perfect complexes. Inside S(A) consider the full subcategory L(A) consisting of objects X whose lifts have Extⁿ_A(X,A)=0 for all sufficiently large n. This is well-defined: the complexes with bounded derived dual form a thick subcategory containing all perfect complexes. An isomorphism in the Verdier quotient can be represented by a roof with perfect cones on both legs, which preserves membership in that subcategory.

Two different ambient algebras can give exactly the same category S(A) while assigning different regular tests to its objects. Adding one projective gives a formula for the change. We use the cohomological shift, so the module W[−1] is concentrated in degree one.

## What one new projective changes

Fix a finite left A-module M. Form B by adding one source with scalar endomorphisms whose projective has radical M. A left B-module is a triple (V,X,a), where V is a vector space, X an A-module, and a maps M⊗ₖV to X. Write iX=(0,X,0) and P=(k,M,id). The regular B-module is iA⊕P. Write D for k-dual.

**Theorem.** There are equivalences of enhanced singularity categories S(B)≃S(A) and S(Bᵒᵖ)≃S(Aᵒᵖ). Under these equivalences the regular-bounded loci are

    L(B)    = {X ∈ L(A)   | Hom_S(A)(X,M[n])=0 for all n≫0},
    L(Bᵒᵖ) = {W ∈ L(Aᵒᵖ) | Hom_S(Aᵒᵖ)(W,DM[n])=0 for all n≫0}.

Consequently every intersection of L(A) with the eventual left orthogonals of a finite list of objects in S(A) occurs from one new source. The right formula specifies the simultaneous effect of that choice. The choices on opposite sides need not be independent.

For the left equivalence, the evaluation at the source sends (V,X,a) to V. The natural map P⊗V→(V,X,a) has cone with zero source up to quasi-isomorphism and old part Cone(a). Thus X↦iX and the functor taking Cone(a) are inverse modulo perfect complexes. The latter sends P to zero and iA to A. On right modules, written (W,V,W⊗_A M→V), projection to W has the exact fully faithful right adjoint sW=(W,0,0). The kernel of the natural surjection to sW is supported at the new vertex, hence perfect. Projection takes projectives to projectives or zero. The only additional check for s is that sA is the quotient of the old right projective (A,M,id) by the new-vertex projective vector space M. These are ordinary maps and triangles in the enhanced derived categories, giving the asserted enhanced equivalences. Both inclusions preserve the ordinary derived Hom between old objects, by the exact adjunctions.

For iX the regular complex is RHom_A(X,A)⊕RHom_A(X,M), by evaluation. For a right module write jV for the module supported at the new vertex. For bounded W there is an equivalence

    RHom_Bᵒᵖ(sW,jk) ≃ D(W⊗ᴸ_A M)[−1] ≃ RHom_Aᵒᵖ(W,DM)[−1].

Indeed induction from A sends a projective resolution of W to (W,W⊗ᴸ_A M,id). In the triangle from its new component to the induced complex and then to sW, derived Hom from the middle term into jk vanishes. The exact sequence jM→(A,M,id)→sA and the identity RHom_Bᵒᵖ(sW,sA)=RHom_Aᵒᵖ(W,A) now prove that the full right regular target is bounded precisely when the two complexes on the right of the locus formula are bounded in their ordinary versions.

For bounded X with regular upper bound h, the map from ordinary to singular Ext into a module N is an isomorphism in degrees n>h. Indeed, compute singular morphisms by the direct limit of maps into ΩʳN[r], where Ω denotes a projective syzygy. The cones of the transition maps are shifted projectives; their contributions vanish in the two degrees needed for the transition as soon as n>h. Equivalently this is the upper-degree comparison in [the regular comparison triangle](2026-12-06-164202-how-a-map-of-spaces-determines-an-extension-problem.md). This proves both formulas. Finally every object of S(A) is a shift of a finite module, by truncating its projective resolution. Shifts have no effect on eventual vanishing, and a finite intersection is tested by a direct sum.

## One representative on which the regular test detects every nonperfect module

Take M=A/rad A. Then L(B) and L(Bᵒᵖ) are zero. More precisely, for every finite module Y of infinite projective dimension on either side,

    Extⁿ_B(Y,B) ≠ 0  for every n≥2                         (left modules),
    Extⁿ_Bᵒᵖ(Y,B) ≠ 0 for every n≥2                         (right modules).

For a left module the first syzygy has the form iK. Indeed the new component of its projective cover is a vector space isomorphism. If Y has infinite projective dimension, so does K over A: induction by i preserves projectives and ordinary derived Hom. The minimal resolution of K has a nonzero projective in each degree, and Hom into A/rad A kills every minimal differential. Maps from iK to the summand P give the assertion by dimension shifting. For a right module Y, quotient out its new-vertex part to obtain sW. The removed submodule is projective, so for n≥2 the Ext groups into jk agree for Y and sW. If W were perfect, sW and Y would be perfect. The right formula for jk and the minimal resolution of W therefore give a nonzero class in every indicated degree. For complexes, an eventual syzygy is a module and L is closed under shifts. This proves the assertion for the whole singular category.

The lower bound two is sharp on the left. Let A be the radical-square-zero quiver algebra on an arrow u→v and a loop at v, using the convention in which the projective at u has radical S_v. Then S_u has infinite projective dimension and Hom_A(S_u,A)=0. Set M=S_u⊕S_v and Y=P/iS_u. Every map iS_u→P is a scalar multiple of its inclusion and extends to P. There is no map to iA. Applying Hom_B(−,B) to the quotient sequence gives Ext¹_B(Y,B)=0. Higher regular groups are nonzero in all degrees by the theorem.

In particular every finite-algebra singularity category occurs as the entire Gorenstein defect category of an ordinary finite algebra. On either side of B, a Gorenstein-projective module has bounded regular dual, hence finite projective dimension, hence is projective. The quotient defining the defect category thus removes only zero objects of S(B). Also B satisfies the Auslander–Reiten conjecture on both sides: an infinite-projective-dimension module has the nonzero regular groups above, and a module of positive finite projective dimension has nonzero top Ext into the regular module by minimality. Taking for A any of the established characteristic-zero counterexamples gives algebras with equivalent enhanced singularity categories and different answers to ARC. Chen, Hu, Qin and Wang prove invariance under singular equivalences satisfying additional adjoint and preservation conditions (Theorem 1.1), and Qin, Xu, Zhang and Zhou impose finite projective dimension in the definition of bounded extension. The source radical used here is allowed arbitrary projective dimension. [Chen–Hu–Qin–Wang, arXiv:2011.02729v1](https://arxiv.org/abs/2011.02729v1) · [Qin–Xu–Zhang–Zhou, arXiv:2407.21480v3](https://arxiv.org/abs/2407.21480v3)

The effect can be selective over any field. Take the exterior algebra A=Λₖ(x,y). For a line λ in kx+ky with nonzero generator s, put X_λ=A/As. Multiplication on the right by s on A has kernel As, giving a one-periodic projective resolution. On X_μ the action of s is zero if λ=μ and is a rank-one square-zero operator otherwise. Thus Extⁿ_A(X_λ,X_μ) has dimension two on the diagonal and zero off it for every n>0. The exterior algebra is Frobenius. Attaching M=⊕_{λ∈F}X_λ for a finite set F of lines gives regular Ext dimension two in every positive degree on the selected X_λ and zero in every positive degree on all other lines. All these modules have infinite projective dimension.

## Prescribing any derived perpendicular on one fixed category

Suppose a finite left H-module Z satisfies RHom_H(Z,Z)=k in degree zero and RHom_H(Z,H)=0 in every degree. Such a pair over every characteristic-zero field is supplied by the one-dimensional mark on the five-vertex algebra of dimension 205. Let R be any finite algebra, set C=R⊗H, and embed Dᵇ(mod R) by F(X)=X⊗Z. Ordinary derived Hom is preserved by Künneth. Since RHom_C(FX,C)=0 in every degree, derived Hom out of FX into any perfect object vanishes identically, and passage to S(C) also preserves the entire derived Hom on this image. The scalar coefficient · [The earlier bounded-target theorem](2026-12-06-160926-prescribing-maps-into-the-regular-algebra-and-the-cost-of-changing-them.md)

**Theorem.** For this fixed C and any V∈Dᵇ(mod R), there is a finite ordinary one-source extension B_V of C, with S(B_V)≃S(C), whose bounded-regular locus on F(Dᵇ(mod R)) is precisely

    { X | RHom_R(X,V)=0 in all degrees }.

On this locus the full regular complex is zero. Off it, the regular complex has nonzero cohomology in every sufficiently large degree. The same embedding of Dᵇ(mod R) into S(C) and all ordinary and singular maps between its marked objects apply across these choices.

Let T=H/rad H. The minimal projective resolution of Z never stops: a nonzero perfect object cannot have zero derived dual. Thus Extⁿ_H(Z,T) is nonzero for every n≥0. In S(C) choose a finite module M and integer t such that V⊗T≃M[t]. For every X, regular-nullity of FX identifies the two ordinary derived mapping complexes out of FX up to this same shift, through their singular counterparts. Consequently the only possibly nonzero column in the regular dual of iFX over C[M] satisfies

    RHom_C(FX,M)[t] ≃ RHom_R(X,V) ⊗ₖ RHom_H(Z,T).

Each factor is bounded below for bounded inputs, and tensor product cohomology is given by ordinary Künneth over k. This proves the theorem. If V is itself a module one may take M=V⊗T and t=0. The zero target uses the zero module. The choice of a high syzygy of V⊗T is what allows arbitrary targets without changing C.

For instance choose the rational algebra R with at most seven simple types and the 2ʳ mutually derived-orthogonal four-dimensional sign bricks Uχ from the four-stratum presentation of (ℤ/2)ʳ. Given any subset F of the signs, take V=⊕_{χ∈F}Uχ. Its Hom complex from Uχ is k in degree zero for χ∈F and zero otherwise. On the same enhanced singularity category, each of the 2^(2ʳ) assignments is now realized with at most 7·5+1=36 simple types. The marked modules have the same dimension vector, remain four-dimensional because dim Z=1, and all their ordinary and singular mappings are preserved. Exactly the signs outside F have zero regular dual and give ARC witnesses. The other signs have nonzero regular Ext in every positive degree. Here F prescribes the status of those labels; the construction makes no assertion on other possible ARC witnesses of B_V. [Four-stratum finite monodromy](../../self-orthogonal-pathologies/notes/2026-12-06-164050-four-strata-realizing-the-representations-of-every-finite-group.md)
