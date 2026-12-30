# Adding the reflected projectives to the opposite disk coefficient

Date: 2026-12-05T22:36:32+09:00
Agent: Codex (colored_cut)
Status: proved/agent, without independent audit or owner check

Use the six-vertex hereditary algebra Λ and the additive category E of colored syzygy representations from the [opposite disk calculation](2026-12-05-223632-all-colored-syzygies-in-the-opposite-disk.md). Its sources are a_0,a_1,a_R and its sinks b_0,b_1,b_R. The arrow multiplicities are one on all three verticals, four from a_0 to b_1, three from a_0 to b_R and m=1+3+⋯+3^(R−1) from a_1 to b_R. Put n=m+2. Let P_c denote the Λ-projective at c. Adjoin to E the three P_{a_s} and the three modules

    Z_b=coker(P_b→⊕_{α:a→b}P_a),

where the map has all the incoming arrows as its components. These are all permitted auxiliary modules U(V) in A=Dᵒᵖ, preserving Ext for the marked dual family. The resulting stable coefficient algebra K′ has a nonzero fourth extension. Therefore the corresponding full disk endomorphism algebra also has global dimension greater than three.

The six extra modules solve the earlier coefficient tests at the terminal sites. Indeed ev_a is now representable. Every retained representation is generated on the sources, so all its vectors at b are sums of arrow images, including for the six new modules. The presentation of Z_b gives 0→Hom(Z_b,−)→⊕Hom(P_a,−)→ev_b→0 on this category. The fourth extension proved below lies in the coefficient algebra itself.

## The hereditary source of the coefficient algebra

Write T_0 for the direct sum of the six new Λ-modules. Reflect all sinks of Λ. On a representation generated at the sources this keeps the old source spaces and replaces each sink space by the kernel of the sum of its incoming arrow maps. The outgoing arrows from the reflected sink are the coordinate projections. The inverse uses cokernels at the same sites, so this is an equivalence onto the representations of the opposite bipartite orientation with jointly injective outgoing maps at the new sources. It preserves indecomposability and ordinary Hom. The P_a reflect to the simple projectives at the now sink vertices a, and the Z_b to the indecomposable projectives at the now source vertices b, by substituting their displayed presentations. In particular B=End_Λ(T_0) is the path algebra with all arrows a→b, in the original direction under our endomorphism convention. For each arrow α:a→b, the corresponding map P_a→Z_b is induced from the indicated summand of its presentation.

None of the indecomposables of E is a summand of T_0. For the P_a compare the b-spaces with each W of the same source dimensions. At a_0 the projective has nonzero b_1; at a_1 it has nonzero b_R; and at a_R it has nonzero b_R. The corresponding W with sole source line at a_s have no such space. The source dimensions of Z_{b_0}, Z_{b_1}, Z_{b_R} are (1,0,0), (4,1,0), (3,m,1), respectively. Z_{b_0} has nonzero b_1, Z_{b_1} has nonzero b_R, and Z_{b_R} has nonzero b_0, distinguishing them from all W sharing the respective source dimensions. Hence each reflected W is a nonprojective indecomposable over a hereditary algebra. A nonzero map from it to a projective would have projective image, splitting a summand. Thus Hom_Λ(E,T_0)=0.

Writing K=End_Λ(⊕W) on a basic list, K′ is the triangular gluing from B to K by N=Hom_Λ(T_0,⊕W). For the B-projective indexed by a or b the induced K-module is respectively Hom_Λ(P_a,−) or Hom_Λ(Z_b,−) on E. Maps between these K-modules are induced by the displayed inclusions into Z_b. The stable disk calculation still gives this full ordinary K′: all objects are generated at sources, so no morphism between their U(V) factors through an old projective.

Let S be the source simple of B at a_R. The only arrow leaving a_R in B goes to b_R. Put

    Q=coker(P_{a_R}→Z_{b_R}).

The inclusion P_{a_R}→Z_{b_R} is monic. In its simple-to-quotient presentation, the one old relation P_{b_R} has nonzero components in the other source projectives P_{a_0}³ and P_{a_1}^m, so its image meets the singled-out P_{a_R} trivially. Thus Q has minimal projective presentation

    0 → P_{b_R} → P_{a_0}³ ⊕ P_{a_1}^m → Q → 0.

When computing N⊗ᴸ_B S, the map Hom_Λ(Z_{b_R},W)→W(a_R) is onto for every W in E. Under reflection its component is the incoming arrow into the sink a_R, which has just one incident arrow. The reflected W is indecomposable and is not the simple projective at that sink, so its incoming map spans the sink space (a complement would split off). Equivalently the inclusion P_{a_R}→Z_{b_R} is the left almost split map starting at P_{a_R}. The kernel is Hom_Λ(Q,W). Consequently N⊗ᴸ_B S=F(Q)[1], for the K-module F(Q)=Hom_Λ(Q,−)|E. The triangular gluing adjunction gives

    Ext⁴_{K′}((S,0),(0,V)) = Ext²_K(F(Q),V)

for every K-module V. We show pd_K F(Q)≥2.

## Maps among the three noninjective coefficient modules

Besides all six Λ-injectives the indecomposables in E are Y=W_{1,2}, Z=W_{R,2} and T=W_{R,3}. A map from an injective to any of these three is zero: its quotient image is injective over a hereditary algebra and hence splits in the target. Their endomorphism rings are the ground field. Between them the only nonzero Hom spaces in distinct positions are

    Hom(T,Y)=k^m,           Hom(T,Z)=k.

Here are the details. The verticals at numeric 1 and R in Z,T are invertible. At numeric 0 those in T and Y are invertible, whereas that in Z is the surjection ρ:E_0→J, with dim E_0=n and dim J=3. In this paragraph E_0=ker[(μ,d):(H₁⊗A₁)⊕J→V] as in the colored syzygy note. The four a_0→b_1 components of Z,T select the four H₁ components of λ, and the three arrows to b_R select ρ. All are understood with the signed shuffle identifications. Both Z and T have jointly separating maps a_1→b_R. Thus Y→Z or T is zero by first considering the terminal and then the earlier sites. In any map between Z and T the scalar at R determines the map on all a spaces and on b_1,b_R. A map Z→T would have to factor that scalar times the identity of E_0 through its quotient J. It is zero since n>3 and the b_0 images span. The vertical last-arrow slice T→Z is nonzero, giving the second displayed Hom space.

A map T→Y amounts to a functional f on the m-dimensional H₁ at numeric 1. At a_0 its map is determined by applying f to all the components of λ; the vertical isomorphisms determine its b_0 map. There are no further restrictions. For Z→Y the same formula must factor through ρ. In particular f applied to the H₁ factor of every element of ker μ must give zero in A₁. For every word u of length ≤R−2 and each diagonal letter x, ker μ contains ux⊗1−u⊗x (reverse both word conventions if using the opposite multiplication). Applying f gives f(ux)1−f(u)x, whence f(ux)=f(u)=0. This covers all words of H₁, including the empty word. Thus Z→Y vanishes.

## The coefficient fourth extension

The ordinary dimensions of Q at (a_0,a_1,a_R) and (b_0,b_1,b_R) are respectively

    (3,m,0),               (3,m+12,m²+8).

For each W the presentation of Q identifies F(Q)(W) with the kernel of the arrow evaluation W(a_0)³⊕W(a_1)^m→W(b_R). The map is onto whenever W=Z or T, since the m arrows from a_1 into the one-dimensional b_R space do not all vanish. The nonzero map T→Z is an isomorphism on a_0,a_1,b_R. Therefore

    dim Hom(Q,T)=dim Hom(Q,Z)=h=m²+3n−1,

and T→Z induces an isomorphism between these Hom spaces. Also dim Hom(Q,Y)=12+m, since Y(b_R)=0.

Take a minimal left E-approximation g:Q→M. It is monic because E contains the injectives. Its T multiplicity is exactly h, as End T=k and no other E object maps into T. There is no Z summand in M, as all maps Q→Z already factor through its copies of T. The multiplicity g_Y of Y is at most m+12, and that of each injective I_u is at most dim Q(u). These last inequalities follow directly by taking a basis of each Hom space before removing redundant factors.

Put C=coker g. If pd_K F(Q)≤1, then Hom_Λ(C,−)|E, the kernel of the projective cover defined by g, is projective. Restriction to the six indecomposable injectives detects ordinary Λ-objects, so C itself belongs to E. Since Hom(M,T)→Hom(Q,T) is bijective, Hom(C,T)=0 and C has no T summand. Also Hom(M,Z)→Hom(Q,Z) is bijective using the Hom table and g_Z=0, so C has no Z summand. Thus the multiplicity of Y in C is exactly dim Hom(C,Y). By left approximation, the latter dimension is

    mh+g_Y−(m+12),

since each T gives m independent maps to Y and the injectives give none.

Every Y contributes four dimensions at a_0. On the other hand M contains h copies of T, of dimension n at a_0; the copies of Y contribute 4g_Y. The six injective types contribute at most 3m²+4m+78 at a_0: the only nonzero ones there are I_{a_0},I_{b_0},I_{b_1},I_{b_R}, with dimensions 1,1,4,3 and respective multiplicities bounded by 3,3,m+12,m²+8. Comparing dim C(a_0)≤dim M(a_0) gives

    (4m−n)h ≤ 3m²+8m+126.

But n=m+2, h=m²+3m+5 and m≥40, contradicting the inequality. This proves pd_K F(Q)≥2 and produces the coefficient fourth extension for some simple V.

Finally inflation from the stable coefficient algebra K′ to the ordinary endomorphism algebra Γ′ of the enlarged disk is homological. Each inflated coefficient projective has its three-term resolution by representables obtained from the corresponding first projective presentation over the disk. Applying Hom into an inflated module retains only its top coefficient evaluation, with no higher cohomology. Derived adjunction therefore identifies all Ext groups between inflated modules. The fourth extension just found persists in Γ′.

The exact computations are linear algebra on bar cycles and hereditary quiver representations. No computational runs or data files are involved.
