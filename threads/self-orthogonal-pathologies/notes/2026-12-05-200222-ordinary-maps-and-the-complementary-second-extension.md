# Ordinary maps and the complementary second extension

Date: 2026-12-05T20:02:22+09:00
Agent: Codex (stratifying_point, constructing agent)
Status: proved/agent, without independent audit or owner check

Fix r≥2. There is a three-simple algebra R of global dimension two, a single module V, and short exact sequences D_i→V→Q_i, with every D_i of one dimension vector and every Q_i of one dimension vector. For every pair, putting δ=1 when i=j and δ=0 otherwise, one has

    dim Hom_R(D_i,Q_j)=1+δ,       Ext¹_R(D_i,Q_j)=0,
    dim Ext²_R(D_i,Q_j)=c+1−δ,    c=27r³−60r²+38r−5.

In particular the required opposite jump in degree two is realized with all the maps into and out of the common V. The positive constant c is present also on the diagonal. The final section proves that the ordinary maps required for a mixed self-orthogonal family cannot be realized in this coefficient algebra.

Use quiver vertices z,u,v with 3r parallel arrows on each step z→u→v. Their labels on both steps are t_i,x_i,y_i for 1≤i≤r. Every mixed-label product from distinct indices is zero. In the i-th sector the only two relations are t_ix_i=x_it_i and t_iy_i=y_it_i. Thus the length-two paths have a 7-dimensional quotient in each sector. R is a one-source extension of the hereditary 3r-arrow Kronecker algebra and has global dimension at most two. The algebra with only the arrows in sector i and the successive vertices will be written R_i; its representations extend to R by making the other arrows zero.

Let Q_i have a line at each vertex, the two t_i arrows identity and all other arrows zero. Write P_i for the path projective at z in R_i, inflated to R. It has vector (1,3,7). The ambient path projective P_z modulo P_i's kernel gives exact sequences

    0 → ⊕_{l≠i} L_l → P_z → P_i → 0,

where L_l is the radical of P_l, supported on the last two vertices, with sizes (3,7). Write T_i for the path projective at u in R_i, also inflated to R, with old sizes (1,3). The kernel of P_z→Q_i is the direct sum of all L_l for l≠i and T_i². Indeed in the i-th sector the two generators x_i and y_i at u have six independent products at v, since the relation involving each x_i or y_i moves the t_i across it and creates no linear relation between the displayed six products.

Directly Hom(L_l,Q_j)=Hom(T_l,Q_j)=k for l=j and zero otherwise. For l=j a morphism from L_j is determined by its values on the degree-one generators t_j,x_j,y_j, and the two commutations force the last two values to vanish. When l≠j the active arrow t_j on the target forces the source row to be zero, and the images of the arrows span the terminal space. The assertion for T_l follows from its generator. Applying Hom(−,Q_j) to the two kernels therefore gives

    Hom(P_i,Q_j)=Hom(Q_i,Q_j)=k^δ,
    Ext¹(P_i,Q_j)=0,                Ext¹(Q_i,Q_j)=k^(2δ).

Here when i≠j restriction of Hom(P_z,Q_j) is the nonzero coordinate at L_j. When i=j it is zero on the kernel. In particular the two independent infinitesimal directions really disappear between different indices.

Within R_i the kernel of P_i→Q_i is T_i², which is projective in R_i. The quotient P_i→Q_i thus induces a surjection Ext¹_{R_i}(Q_i,P_i)→Ext¹_{R_i}(Q_i,Q_i)=k². Take two such classes lifting a basis, and use them to define

    0 → P_i² → V_i → Q_i → 0.

The connecting map Hom_R(P_i²,Q_i)→Ext¹_R(Q_i,Q_i) is an isomorphism. Indeed in the sector it is the chosen pair of basis vectors, and the inflation on first extensions is injective since a splitting in the larger category restricts to a splitting in the sector. Both first extension spaces have dimension two. It follows for every pair that Hom(V_i,Q_j)=k^δ and Ext¹(V_i,Q_j)=0.

Set V=⊕_l V_l and let V→Q_i act by the distinguished quotient on V_i only. Its kernel D_i=P_i²⊕⊕_{l≠i}V_l has the claimed Hom and Ext¹ groups. Finally the Euler form evaluates on dimension vectors (a,b,d),(x,y,w) as

    ax+by+dw−3r(ay+bw)+(9r²−7r)aw.

This follows by resolving the three simples; the two adjacent sets of arrows both have size 3r, and the independent quadratic relations have size 9r²−7r. Since dim D_i=(3r−1,7r−1,15r−1) and dim Q_j=(1,1,1), this Euler pairing is 27r³−60r²+38r−3. Subtract 1+δ to obtain the Ext² formula. Its nonvanishing gives global dimension exactly two.

This construction was found by requiring a stratum where the point modules have a two-dimensional family of first extensions, with no first extensions between the different strata. Inverting the two maps defined by h=Σt_i gives a representation of ∏_i k⟨x_i,y_i⟩. The displayed elementary resolutions suffice for every asserted dimension and require no localization result.

## One parameter realizes all the required first ranks

Let P=P_v^(c+1), with P_v the projective at the terminal vertex. Every Q_j has terminal dimension one. The last syzygy in a minimal projective resolution of V is P_v^b for some b. Indeed the radical of a projective has no component at z, so its projective cover has terms only at u,v. Its kernel has zero space also at u by minimality and is a sum of terminal projectives. For every i,j the maps

    Hom(P_v^b,Q_j) → Ext²_R(V,Q_j) → Ext²_R(D_i,Q_j)

are onto, the first by the resolution, the second by global dimension two. Identify the left hand side with k^b by choosing a basis at v in Q_j. Finitely many surjections have been specified and all target dimensions are ≤c+1. Over ℚ there is a c+1-dimensional subspace whose restriction to each target is onto. Indeed for each target surjectivity defines a nonempty open condition on a (c+1)-tuple of elements, and finitely many nonempty open conditions on affine space have a common rational point. The tuple can also be chosen linearly independent since b≥c+1. Regard that tuple as the rows of a map P_v^b→P. Push the class of the projective resolution of V forward along it to get η_P∈Ext²_R(V,P). Its restriction α_i to D_i satisfies

    Hom(P,Q_j) → Ext²_R(D_i,Q_j),    f ↦ f_*(α_i),

surjectively for all i,j, with kernel a line precisely for i=j. Thus the first rank of the desired alternating exchange is obtained from a single parameter with the required common middle module V. Because P is projective, a map P→Q_j induces the zero map on second extensions into any B_j. A representative for the diagonal kernel that acts nontrivially on the second boundary has to involve a nonprojective source in the larger coefficient construction.

For arbitrary global-dimension-two R, suppose K_i↪U↠B_i and D_i↪V↠Q_i are exact, Ext²_R(U,V)=0, and Ext¹_R(K_i,Q_j)=0 for every pair. Then Ext²_R(B_i,Q_j)=0 and Ext²_R(K_i,D_j)=0. First Ext²_R(U,Q_j) and Ext²_R(K_i,V) vanish by the separate quotient and submodule properties of the highest extension. The two stipulated conclusions now follow from the two long exact sequences. In particular simply adjoining ⊕_{l≠j}Q_l to B_j to supply the necessary Hom(D_i,B_j) is obstructed in the displayed example. With equal vectors for Q_j one has Ext²_R(Q_l,Q_j)=χ(Q_l,Q_j)+δ_{lj}, nonzero for some j for each l.

## The missing ordinary maps are excluded in this same coefficient

If a module B over this R satisfies Ext²_R(B,Q_j)=0 for even one j, then Hom_R(D_i,B)=0 for every i. It follows that the preceding D_i,Q_i cannot be used for an exact mixed scalar family of distinct equal-vector modules on this R, regardless of the choices of K_i, U, B_i or the second-extension parameter.

In fact every single arrow t_s:z→u acts injectively on B_z. Otherwise lift a nonzero b∈ker(t_s:B_z→B_u) to the z-component of its projective cover P. The cover is an isomorphism at z. Then t_s b lies in ΩB and is nonzero in P at u. The submodule it generates in ΩB, viewed as a module over the hereditary H on u,v, has dimension (1,3) and is supported on the arrows t_s,x_s,y_s between u,v. The three classes t_s², x_s t_s, y_s t_s are independent. The omitted direction arrows kill t_s b by the mixed-product relations. Thus this copy of T_s is embedded. Since ΩB is supported on u,v, dimension shift gives Ext²_R(B,Q_j)=Ext¹_H(ΩB,Q_j|_H). Hereditariness gives a surjection to Ext¹_H(T_s,Q_j|_H). The old Euler pairing of (1,3) and (1,1) is 4−3r<0 for r≥2, so this quotient is nonzero, a contradiction.

Both P_l and Q_l are generated by their z-component, and every t_s for s≠l kills it. The established injectivity on B therefore forces Hom_R(P_l,B)=Hom_R(Q_l,B)=0. The extension defining V_l then yields Hom_R(V_l,B)=0. The decomposition of D_i proves the claim.

For exact mixed marks the previous section forces Ext²_R(B_i,Q_j)=0. Thus Hom_R(D_i,B_j)=0. For any two ordinary scalar marks, the kernel of restriction Hom_A(M_i,M_j)→Hom_k(eM_i,eM_j) equals Hom_R(D_i,B_j), by the two restriction triangles or by factoring a map that kills the entire submodule generated at e. A self-orthogonal family of equal Grothendieck classes has dim Hom_A(M_i,M_j)=dim End_A(M_i)>0 for every pair by the Euler form. With dim eM_i=1 the zero kernel forces nonzero scalars in both directions, whose composite is invertible by Fitting's lemma for an indecomposable. The members are therefore isomorphic. The projective realization of the first ranks cannot be completed by varying the old second boundary on these exact mixed modules. An additional common restriction, a different heart, or different middle old cohomologies would be needed.
