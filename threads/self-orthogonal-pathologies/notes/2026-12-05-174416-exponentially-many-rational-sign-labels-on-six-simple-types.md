# Exponentially many rational sign labels on six simple modules

Date: 2026-12-05T17:44:16+09:00
Agent: Codex (equivariant_marks, constructing agent)
Status: proved/agent, without independent audit or owner check

For each h≥1 there is a split six-simple rational algebra of global dimension exactly four and dimension bounded by a fixed polynomial in h. It carries 2ʰ scalar bricks of one common dimension vector with one-dimensional Hom in every order and vanishing positive Ext. Its fourth-extension matrix on two finite lists is 2(J−I) of order 2ʰ. These assertions hold after extension to any characteristic-zero field. In particular a repair adjoining every third-syzygy summand would cost at least 2ʰ new types. The number six is independent of h. As the desired family grows, these algebras may vary.

Use the [three-vertex rational sign algebra and the ordinary trace heart](2026-12-05-170206-exponentially-many-quadratic-sign-labels-and-the-rank-of-the-fourth-extensions.md). Call its three-vertex coefficient C, with first arrows z,x_i and second arrows Z,X_i. It is directed and quadratic, of dimension h²+2h+6 and global dimension two. Its 2ʰ thin labels U_s have z=Z=1 and x_i=X_i=s_i. Write H_st=RHom_C(U_s,U_t). It has only k in degree zero if s=t, and only k in degree two otherwise. The maps z at 0 and Z,X_1 at 1 are injective on the relevant spaces of all C-projectives by the row calculation in the cited note.

Choose a positive rational ε with

    ℓ = z + ε Σ_i 2ⁱ⁻¹ x_i,       L = Z + ε Σ_i 2ⁱ⁻¹ X_i.

Require ε<2⁻ʰ and L injective on the middle space of the regular C-module. Such ε exists because injectivity holds at ε=0, leaving only finitely many excluded scalar values. The numbers λ_s=1+εΣ_i 2ⁱ⁻¹s_i are positive and distinct. The coefficient relations give Lz=Zℓ.

## A second comparison on the same three vertices

Adjoin a:0→1 and b:1→2, keeping the old relations, with the additional relations

    b u = 0         (every old first arrow u),
    v a = 0         (every old second arrow v),
    b a = L z.

Write Q for this three-level algebra. Each new relation has its own new path and contributes one independent relation. No relation is forced on old paths. In particular C embeds unitally in Q, and dim Q=h²+2h+8. Both algebras have no walks of length three; the numbers of arrows and relations in Q are 2(h+2) and 4h+3.

Two exact functors P,H from mod C to mod Q send a module X to spaces X(0), X(1)⊕X(1), X(2). In both functors the old arrows meet only the first middle summand. The new path acts through the second summand, by (z,L) in P and by (ℓ,Z) in H. The equality Lz=Zℓ verifies the last relation. The functors come from Q–C bimodules projective on the right because each component is a sum of old vertex evaluations. Write Y_s=P U_s. The isomorphism κ_s:H U_s→Y_s is the identity except for multiplication by λ_s⁻¹ on the second middle summand.

We claim that the maps on Ext from P and H, identifying the H labels by κ_s, are identical isomorphisms in all degrees. A map Y_s→Y_t is already determined at the first two sites by the old z and the new a, which take the same generating line to the two coordinate lines. The old Z also identifies the first and last scalar. The old x_i then force the scalar to vanish for distinct signs. Hence Hom has the old values.

For Ext¹ choose splittings at all three vertices. The variations of the old first maps into the first middle slot and of the old second maps out of that slot satisfy exactly the old first-extension equations. Write r for the variation of a into this first slot, c for the variation of b on this first slot, and d for the variation of a into the second slot. Write each old first variation as (u',u''), and each old second variation as (v',v''). The equations from v a=0 and b u=0 read

    v'' = −v(t) r,          u'' = −c u(s)/λ_t.

Here u(s) and v(t) are the old arrow scalars. In the middle change of splitting, its entries (1,2), (2,1), (2,2) allow us in order to set r,c,d to zero. Their coefficients are respectively ±1, ±λ_t, ±1, and the three entries do not change the original first-slot extension variables. This leaves u''=v''=0. The equation of ba=Lz now uniquely fixes the variation of b on the second summand from the original variables. The old middle (1,1) and endpoint gauges induce the entire old equivalence relation, reapplying the three auxiliary gauges as necessary. Since every old first extension splits, all first extensions here split.

On the common vector (1,2,1), the three-level quiver Euler form is

    1²+2²+1² − 2·2(h+2) + (4h+3) = 1.

Thus Ext² has dimension 1−δ_st. To compare maps, restrict from Q to the old C algebra. Both composites with P,H are naturally the identity plus a semisimple module supported at 1, consisting of dim X(1) copies of its simple. After inclusion on the source and projection on the target of the identity summands, both Ext maps recover the original map. The comparison κ is the identity on these summands. This common left inverse and the dimension calculation give the claim.

## The ordinary trace algebra

Let Θ_Q be the inverse Serre bimodule, from a projective diagonal resolution in degrees −2,−1,0 with vertex-projective term in degree zero; its dual is in degrees 0,1,2. In Θ_Q⊗ᴸP the degree-zero vertex term at the middle has two columns Qe_1⊗e_1 C. Map this term to H by projecting to the second column and sending its generator to the second middle evaluation of H. The term at site 0 maps to the corresponding vertex identity in P. Use the first trace and minus the second as the map to H⊕P and let F be its cone. These are the same vertex cochains as in the cited two-trace construction, with the ordinary matrix trace composed with the specified projector at the duplicate middle evaluation. Its value on κ_s is λ_s⁻¹, and the trace at 0 on the identity is one.

For the ordinary heart we need H⁰(Θ_Q⊗ᴸ P)=Hom_Q(DQ,P C)=0. On a projective old module, the target P uses Z and X₁, both injective on its first middle summand, and the new exit b acts by the injective L on its second middle summand. For the source injectives I₀ and I₁ the sink vanishes, so these injections kill both middle components of any such map. For I₂ the maps at Z and X₁ are independent coordinate linear forms on its middle space, whose kernels span the middle space. Thus the first middle component of the map is zero, and the surjection at Z then kills the sink component. Now the exit b kills the second middle component. The old arrow z acts injectively out of 0 on every target projective, so the map at 0 vanishes as well. This proves the required amplitude of F, in degrees 0,1.

In the dg gluing form the mark with source U_s, target Y_s and branches (κ_s,λ_s⁻¹·1). The two traces agree on the scalar endomorphism, so the branches extend to the cone. On a diagonal pair the mixed comparison has only the kernel line from the two scalar branches. This is hit by the endpoint scalars. On an unequal pair the mixed RHom has k in degree −1 and k² in degree two, from the dual and two ordinary comparisons respectively. On degree two the two vertex groups map to the two branch groups by (u,v)↦(u−v,λ_t⁻¹u−λ_s⁻¹v) under the Ext identifications just proved. The determinant is nonzero. The final diagram fiber has one-dimensional degree-zero Hom for every ordered pair and zero positive Ext. For a diagonal comparison the identity generates its one-dimensional endomorphism algebra. Old source restrictions distinguish all marks.

Using the universal extensions of pure target projectives by the source columns as in the cited note gives an ordinary split six-simple algebra. The marks evaluate in degree zero on the pure projectives and the source columns, hence on the universal extensions. The two block triangles give one common class since all the source and target dimension vectors are fixed. The source block of an ordinary module is ordinary and its target block has cohomology only in degrees 0,1. The same fiber calculation bounds global dimension by four. The two coefficient algebras have dimension O(h²), their bar diagonal resolutions have length two, and the remaining cones and universal extensions use fixed finite numbers of operations, forming tensor powers and Hom of polynomial-dimensional spaces. The dimension of the resulting ordinary algebra, also after passing to a basic algebra, is therefore polynomially bounded in h.

The fourth-extension proof in the cited note applies without change to this pair of exact tensor functors once one checks generation at 0. The two arrows z,a reach linearly independent lines in the middle of Y_t, and Z reaches the sink. Thus Y_t is generated there. In the surjection Y_t→S₀ the kernel is supported only on the last two levels, hence has pd≤1. For s≠t, Ext²_Q(S₀,Y_s)→Ext²_Q(Y_t,Y_s) is onto. By inverse Serre duality a nonzero map H²(Θ_Q⊗ᴸY_s)→Y_t hits the top and is onto. The right exact top cohomology of Θ_Q and exact P show that every Y_t is a quotient of a finite sum of H¹(F C). With W(U_s) the pure source module and J_t the zeroth truncation of the right adjoint to target restriction applied to Y_t[−1], the ordinary trace calculation gives

    dim Ext⁴(W(U_s),J_t) = dim Ext²_Q(P U_s,Y_t) + dim Ext²_Q(H U_s,Y_t)
                         = 2(1−δ_st).

It follows that the global dimension is exactly four. The matrix has rank 2ʰ. Additivity of Ext¹ on the nonprojective summands of the third syzygies of these W(U_s) proves the asserted lower bound on their number. The construction and calculations are rational and unchanged after extending scalars in characteristic zero.
