# The three terminal third syzygies and their interacting coefficient algebras

Date: 2026-12-05T22:36:32+09:00
Agent: Codex (compatible_sections and lead)
Status: proved/agent, without independent audit or owner check

In the weight-R collapsed disk D take the three simple sources a₀,a₁,a_R of fourth extensions. The indecomposable nonprojective parts U₀,U₁,U_R of their third syzygies have projective dimension one. All three satisfy Ext¹_D(U_i,L_j)=0 by dimension shifting and id L_j≤3. They can therefore be added to the old projectives without losing any of the marked extensions under coinduction. The following calculations rule out three specific choices of the algebra of morphisms on the added objects. They apply also when this algebra is selected inside the stable maps by the pullback construction, whose inflation is homological. Use left representations for the coefficient quiver and right representables K(−,h) for its simple-source tests.

## Presentations and the old fourth-extension tests

Write q=(second colored R,0), b=(second plain R,1), x=(second colored R,1), y=(second colored 1,1), and z=(second colored 0,2). Set m=1+3+⋯+3^(R−1), n=m+2. The last differentials have the following nonprojective presentations, with the source of each map on the right inside P_x suppressed from the arrays:

    U_R : P_x   → P_q ⊕ P_b
    U₁  : P_x^m → P_q^m ⊕ P_b^m ⊕ P_y
    U₀  : P_x^n → P_q^n ⊕ P_b^n ⊕ P_y^4 ⊕ P_z.

In the last term R is a numeric weight, not an index of a projective resolution. In the columns at q and b the two terminal maps are the vertical d and the color change β times identities, after splitting any unused projective summands. On the second block the old interval is the single-color disk tensored with the color arrow. The colored P_y^4 in the bottom-source presentation records the four horizontal paths of cost ≤1 tensored with the single vertical step from numeric 0 to (1,1). The P_z term records the two consecutive vertical steps at numeric zero. The P_y of the middle source records the vertical two-step at numeric one. These are all the rank-two single-color vertices. For the old fourth groups and bar coefficients, see the December 5 16:28 note on the three fourth-extension groups.

Let H consist of the m padded output words of lengths ≤R−1 from y to x. Let A have basis 1,x₁,x₂,x₃, let V be the words of lengths ≤R and let Z have basis the three diagonal r's. Write μ:H⊗A→V for word concatenation and δ:Z→V for the diagonal quadratic-linear differential. Set

    E=ker[(μ,δ):(H⊗A)⊕Z→V].

It has dimension n and embeds in H⊗A by forgetting its Z-coordinate, since δ is injective. The bar computation in the cited note gives precisely these coefficients for the final differential. Its P_y entries for U₀ are the four contractions E→H against A*, up to the common incidence signs, and its P_z entry uses the Z component. For U₁ the P_y entry is the universal row of all m arrows in H. In particular all three U_i are supported on ranks three and four.

In this situation a stable map between the U_i is a linear map between their P_x multiplicity spaces compatible with the displayed P_q,P_b,P_y,P_z coefficients. A compatible map lifts on the other projectives by its coefficient matrices. Any map inducing zero on P_x factors through the old source projectives. There are no homotopies from a sum of the four rank-three projectives to P_x, and no maps between distinct projectives on that rank. Thus the composition of compatible coefficient maps computes stable composition.

The resulting three-object category K₀ has m arrows 1→R, four arrows 0→1, and no independent arrows 0→R. The composites are all of E* and have relation space of dimension r=4m−n=3m−2. Indeed maps from 1 to R are the functionals on H, maps from 0 to 1 are the contractions just described, and every E-functional is a sum of their compositions since E embeds in H⊗A. The four contractions are independent: E contains h x_j⊗1−h⊗x_j with h=1. A map 1→0 would require the whole H⊗a for some a∈A to belong to ker μ with zero Z-coordinate, forcing a=0 by evaluating at the empty word. A map R→1 or R→0 must have all remaining crossing coefficients zero and is therefore zero. All three endomorphism rings are scalar. For E, a linear operator B on A preserving these kernel vectors must satisfy x_j B(1)=B(x_j) in the free word space for each j. Degree two then forces B(1) scalar and B scalar. The injectivity of the projection from E proves the assertion about its endomorphisms. For H the universal P_y row gives the scalar conclusion immediately. This also verifies the indecomposability used above.

The interaction succeeds at a_R and a₁ in a way independent vertices could not. The values of the left K₀-module Ext⁴_D(S_aR,τU_•) are (n,m,1). Its structure maps are precisely those of the injective I_R. Here τ denotes the Auslander–Reiten translate, the vector dual of the cokernel of the dual projective presentation. At a₁ the values are (4,1,0) and the module is I₁. For instance at U₁ its horizontal term on y is the traceless hyperplane in the m×m matrices, and its quotient in degree four is one-dimensional. More generally the old rank-four evaluation into a projective P is (D_k τU_i)(P)=Ext⁴_D(S_ai,P) by its own final presentation. The dependence among the 4m composites cannot be discarded while retaining these particular coefficient dimensions.

## A fourth extension from a new simple

For an auxiliary represented by F_h→G_h, old→new Hom is the ordinary coinduction setup. The inflated projective iK(−,h) has a three-term resolution on the representables of F_h,G_h,U_h. Consequently RHom_Γ(iK,S_x') is the right K-module of dual P_x multiplicities concentrated in degree two. At an old rank-three simple S_t' it is the right K-module of dual G_h top multiplicities there, concentrated in degree one. The duals are important: the arrows on all these modules are opposite to the maps of the original presentation multiplicities. This assertion can be read directly off the representable resolution and the lifted maps of presentations. Derived inflation-adjunction gives Ext⁴_Γ(iT,S_x')=Ext²_K(T,Ext²_Γ(iK,S_x')) for a right K-module T, and at rank three it gives Ext⁴_Γ(iT,S_t')=Ext³_K(T,Ext¹_Γ(iK,S_t')).

For K=K₀ the right multiplicity module at x is P_R=D_k I_R. The right simple at R has projective resolution

    0 → P₀^r → P₁^m → P_R → S_R → 0.

Hence dim Ext²_(right K₀)(S_R,P_R) ≥ rn−m², equal to 3356 as a lower bound when R=4 (m=40). This rules out dimension three for the old algebra with just these new objects. The resulting left-module statement is dim Ext²_(K₀)(I_R,S_R)≥rn−m²; the final S_R here is the left simple at R.

## Adding the generator of the syzygy multiplicities

One can try a new source v with radical I_R as a left K₀-module. On the old vertices its presentation uses one copy of P_x and every incoming arrow needed for the desired coefficient maps. Taking every arrow incident at x gives the usual universal presentation. Its maps to U_R,U₁,U₀ realize all elements of the P_x multiplicity spaces. In K the extended syzygy multiplicity object is then projective-injective; the previous fourth group disappears. But the three c_r arrows from (first R,0) occur only in G_v. At this old simple the right multiplicity module is three copies of the right simple at v. Its dual left simple has projective cover with radical I_R and has projective dimension three by the previous bound. A new simple therefore has a fourth extension to this old target.

There is a smaller choice. Use d,β, all m arrows from y and the three r arrows from z to x, omitting the first block. The left top multiplicities at y now give the module V_y with value m at v and restriction I₁ at the old nodes. It has a projective presentation with kernel

    0 → H_y → P_v^m → V_y → 0,      H_y = ker(I_R^m → I₁).

The map is evaluation on the basis of the m arrows. It is onto the old I₁: at node 1 the universal coefficients supply the whole one-dimensional space, and at 0 the four contraction coefficients are independent. The bound quiver K₀ has global dimension two. For any left K₀-module Z, dim Ext²(Z,S_R)≤r dim Z(0) by its composition factors and the simple resolutions. Thus, writing e=rn−m²,

    dim Ext²_(K₀)(H_y,S_R) ≥ m e−4r >0.

The module H_y, supported on the old successor-closed block, has projective dimension two also over the enlargement. Consequently V_y has projective dimension three. Its dual right target at y has injective dimension three, producing a fourth extension from a new simple. The same estimate works with a subimage of I₁ of dimension at most 4 at vertex zero when measuring the kernel.

## Making every terminal top multiplicity have projective dimension one

There is a second way to resolve these targets. Let B be the hereditary star with a center F and two leaves y,z, with m arrows y→F and three arrows z→F. Consider its representations W for which the common arrow maps embed W_y⊂W_F⊗H and W_z⊂W_F⊗Z, with fixed bases used for the dual labels if needed. The new D-module has first syzygy P_x^{dim W_F}, top P_q and P_b both with multiplicity dim W_F, and top multiplicities

    G_y(W)=(W_F⊗H)/W_y,       G_z(W)=(W_F⊗Z)/W_z.

The coefficient maps give the attached presentation. Every such module has Ext¹ to each mark equal to zero because its q-component is d times the identity. The stable maps are precisely the maps of these B-representations by the same presentation calculation. Under this correspondence the three old U's are represented by

    M_R = I_F^B,
    M₁  = ker((I_F^B)^m → I_y^B),
    M₀  = ker((I_F^B)^n → (I_y^B)^4 ⊕ I_z^B),

where the evaluation maps use the original presentation coefficients. For any W the vector dual of Ext⁴_D(S_ai,τU(W)) is Hom_B(W,M_i): evaluation of the last differential at W uses the leaf inclusions exactly as in these kernels. Thus on any full coefficient category containing the M_i the three fourth-extension functors are injective covariantly.

Use all three B-projectives v,w_y,w_z as further auxiliary objects. Their F-spaces are k,H*,Z*, respectively. At w_y only the y-relation subspace is nonzero, the line on the identity tensor, and similarly at w_z. For the full coefficient category K they represent W_F,W_y,W_z by covariant maps into W. Thus the P_x multiplicity object is projective. Each of the y,z top multiplicity objects now has a length-one projective resolution, for example

    0 → K(w_y,−) → K(v,−)^m → G_y → 0.

All these new-to-old fourth-extension tests therefore vanish. However K itself has global dimension at least four. Indeed Hom_B(M_i,P) vanishes for every indecomposable B-projective P. For a map to the center projective each leaf's arrow images must vanish. For a map to a leaf projective the other leaf's images must vanish. In each M_i the y-arrow images and the z-arrow images each span the whole center, since the two embedded leaf spaces have codimensions at most 4 and 1 inside F^m and F³, respectively, with m>4 and 3>1. Thus K is triangular from the projective subcategory (the outward star v→w_y,w_z) to K₀. Its crossing columns at v,w_y,w_z are I_R,H_y,H_z as left K₀-modules, where H_z=ker(I_R³→I₀) for the corresponding three coordinate maps. The maps from I_R³ onto its image suffice for the bound.

The outward-star simple at v has a two-term projective resolution with first term m copies of w_y and three copies of w_z. Its derived induction into the crossing bimodule is therefore the two-term complex H_y^m⊕H_z³→I_R in degrees −1,0. The triangular derived Hom formula from this source into the old K₀-simple S_R gives its fourth extension as

    coker[Ext²_(K₀)(I_R,S_R) → Ext²_(K₀)(H_y^m⊕H_z³,S_R)].

This uses only the two terms and gl.dim K₀=2. The dimension is at least m(m e−4r)−nr, which is positive for every R≥4. Since K-inflation is homological, the full enlargement Γ retains this fourth extension between new simples. An arbitrary larger interacting auxiliary category containing these objects is not decided by this calculation.

## Sources

The disk normal form and its projective-support corner are the December 5 15:28 note. The two terminal Yoneda factors and exact dimensions are in the December 5 15:57 and 16:28 disk notes. The pullback category, its three-term projective resolution on the new objects and the derived adjunctions are in the December 5 15:02 note on a hereditary algebra of morphisms; the projective resolution and homological inflation arguments used here apply to the displayed finite bound quivers as well.

The [old-module approximation test](2026-12-05-223632-an-old-module-obstructs-the-three-disk-syzygies.md) gives a separate witness for the same three-syzygy generator.
