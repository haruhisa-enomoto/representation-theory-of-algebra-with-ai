# Idempotent quotients of marked symmetric algebras realize duals of ideals

Date: 2026-12-05T10:00:06+09:00
Agent: Codex subagent socle_subdivision
Status: proved/agent

All rings are finite-dimensional, ordinary, split basic algebras over the same field k. Write D for field duality. Number arrows by the matrix H with entry dim e_i(rad R/rad² R)e_j. These results hold over every field for split basic R.

## The construction

Let K be any two-sided ideal of R, let B=R/K be split basic, let M={}_RB_B be the regular B-module with left action via the projection, and form the ordinary triangular algebra S=[[R,M],[0,B]]. Denote the old and added block idempotents by e and f. In T(S)=S⋉DS mark any subset of the added vertices, and quotient by their primitive socle lines. Write Λ for the result, Γ=fΛf and J_W for the kernel of B→the product of the marked vertex fields. Its four blocks are

    eΛe=T(R),     eΛf=B,     fΛe=DB,     Γ=B⋉D(J_W).

Both crossing modules have their Γ-actions via B. In the old corner the product b φ (b∈B, φ∈DB) evaluated at r∈R is φ(r̄ b). Consequently the image of this product is D(B) inside D(R). Moreover the natural map B⊗_Γ DB=B⊗_B DB→DR is that inclusion, under the isomorphism b⊗φ↦bφ. Hence

    Λ/ΛfΛ = R⋉D(K),       Λf⊗_Γ fΛ → ΛfΛ is an isomorphism.

For the last equality the three blocks meeting f give their tautological isomorphisms. The old-old block is the displayed inclusion. In particular, K=rad² R gives exactly the desired next dual radical quotient. This is an ordinary idempotent deletion from a [marked trivial extension satisfying Gorenstein symmetry](2026-12-05-091115-gorenstein-symmetry-for-partial-socle-quotients-of-symmetric-trivial-extensions.md).

## Higher return at all added vertices marked

Take B=R/rad²R and mark every new vertex. The algebra Γ=B⋉D(rad B) has square-zero radical. Its arrow multiplicity matrix is H+Hᵀ. For every nontrivial component, every edge of this graph can be traversed in both directions. We claim Torⁿ_Γ(B,DB) is nonzero for arbitrarily large n if B has an arrow.

Use right modules. The sequence 0→C=D(rad B)→Γ→B→0 is a minimal projective presentation, and C is semisimple. Fix one connected component with an arrow. C has a nonzero simple summand there. Over the radical-square-zero Γ the simple summands of successive syzygies follow walks in the doubled graph, with multiplicities. Each label of the component therefore occurs as a summand of arbitrarily late syzygies of B, since one may insert a walk across an edge and back. If Extⁿ_Γ(B,B) vanished for all large n, dimension shifting would give Ext¹_Γ(S_i,B)=0 for every simple of the component. Induction on module length implies that the component of B is injective. But its summands e_iB are indecomposable with pairwise distinct simple tops as Γ-modules. Their number equals the number of indecomposable injectives in the component. Hence they would exhaust the indecomposable injectives and B would be a faithful injective cogenerator there. The nonzero C on this component annihilates B. This contradiction proves the claim by D Torⁿ_Γ(B,DB)=Extⁿ_Γ(B,B).

In particular the ordinary idempotent quotient map is not homological and its formal derived quotient has homology in arbitrarily negative degrees. More explicitly the mapping cone of Λf⊗ᴸ_Γ fΛ→Λ has degree −n−1 term in cohomology Torⁿ_Γ(B,DB) at e,e for every n≥1. The construction gives an injective multiplication and still misses the derived hypothesis. For the special case R=k[x]/(x²), B=R, the ordinary quotient R is selfinjective, while both regular dimensions of Λ are infinite. Indeed each of the two finite-side conditions on Λ would make the marked simple perfect over S by the marked-simple criterion. Restriction of a projective right S-module to the f-coordinate is projective over B because eSf=B and fSf=B. The marked simple restricts to the unique B-simple, which has infinite projective dimension by its x-periodic resolution. This excludes a universal inference from finiteness for the ordinary quotient to finiteness of its marked cover, even in a symmetric one-loop example.

In this example Γ=k[x,y]/(x,y)², B=Γ/(y), and the dimensions of Torⁿ_Γ(B,DB) are 1 at n=1 and 2ⁿ⁻² at n≥2. Indeed ΩB=k and Ωk=k². Maps from Γ to B vanish on y, giving Ext¹(B,B)=Hom(k,B)=k. In Hom(rad Γ,B)=k² the restrictions of Hom(Γ,B) have image the single x-coordinate, giving Ext¹(k,B)=k and the higher dimensions by shifting. Write L for the e,e block of the derived quotient above, and restrict its bimodule structure along the canonical section Q=R→eΛe. Since R≅DR is an injective cogenerator on both sides, Hom_R(−,R) and its left counterpart detect every nonzero cohomology group of L, by exactness and cogeneration. Thus the relative terms remain visible to both regular modules of the ordinary quotient after this restriction, even after removing any bounded summand.

## Obstruction independent of the chosen enlargement

The perfect category of every quotient of a split basic symmetric algebra by a selection of its primitive vertex socles has symmetric Euler form. Its Cartan matrix is the symmetric Cartan of the symmetric algebra minus the diagonal indicator matrix of the marked vertices. This identifies the perfect Euler pairing on projective generators, so its restriction to any fully faithful k-linear exact image in the perfect category is symmetric. For Q=R⋉D(K), its Cartan matrix is C_R+C_Rᵀ−C_{R/K}ᵀ, where matrices mean dimensions of the idempotent blocks, with any vanished idempotents of R/K padded by zero. Its skew part is C_{R/K}−C_{R/K}ᵀ. In particular for K=rad²R this is H−Hᵀ. Whenever H is asymmetric, per(Q) admits no k-linear fully faithful triangulated functor into the perfect category of any such marked quotient. This rules out any derived-equivalent model, any corner model, and a homological epimorphism from a marked quotient under which the inflated regular Q-module is perfect. It does not test a functor with nonperfect image or a bare comparison between two regular dimensions.

The same obstruction excludes a radical embedding Q→Σ into any such marked quotient or any split basic algebra Σ with symmetric Cartan matrix. For a unital embedding identifying rad Q with rad Σ, the images of two distinct primitive idempotents e_i,e_j are orthogonal and have disjoint supports modulo rad Σ. Thus e_iΣe_j=e_i(rad Σ)e_j=e_iQe_j, and likewise in reverse. The two block dimensions in Σ agree: decompose its idempotents into primitive summands and use symmetry of its Cartan matrix, or use its symmetric Euler form on e_iΣ,e_jΣ. Hence C_Q must be symmetric. In particular arbitrary successive vertex splittings with unchanged radical do not correct an asymmetric H.

## Separated scalar vertices

One can replace the lower B block in S by k^m and put arbitrary modules M_i from the old block at the added scalar vertices. The multiplication at e,e is then the dual of the simultaneous action R→∏_i End_k(M_i) if all new vertices are marked (and has the same degree-zero tensor for the other markings). To obtain the desired ordinary quotient and have multiplication injective, that action would need to induce an isomorphism B=R/K→∏_i End_k(M_i). Thus separated scalar auxiliaries with this triangular construction cannot supply the injective multiplication for a nonsemisimple B. Using B itself as the new block supplies exactly the missing degree-zero tensor relations, with the higher failure above.

For an arbitrary marking of the added vertices, [the graded Euler characteristic gives a further obstruction](2026-12-05-100006-higher-tor-for-all-auxiliary-markings-of-a-radical-square-quotient.md).
