# Four simples and a contravariantly finite infinite self-orthogonal family of length four

Date: 2026-12-04T12:56:30+09:00
Agent: Codex (exact_layers, constructing agent)
Status: proved/agent, without independent audit or owner check

Use k=ℚ and a sequence λ_i=1/(i+2) for i≥1. All λ_i are distinct and no two differ by 1. The category below is Hom-finite, abelian, a length category with four simple isomorphism types, and every object has at most four semisimple layers. The distinguished family consists of indecomposables of composition length four, is contravariantly finite, and has all mutual positive extensions zero. Taking opposites gives the covariant example. In particular the finite-simple hypothesis fails even for ordinary composition length.

## The three-vertex category

Use covariant quiver representations. For a nonempty finite set F of indices and N≥0, use the chain of vertices 0,1,2. The arrows 0→1 are a_l and h_{ln}; the arrows 1→2 are b,c,d_{ln}, where l∈F and 0≤n≤N. Write a=Σ_{l∈F}a_l and set h_{l,N+1}=0. The algebra B_{F,N} has the following quadratic relations (rightmost arrow acts first):

    r_l   = (c−λ_l b)a_l − b h_{l0},
    s_ln  = d_{ln} a − b h_{ln},
    t_ln  = b h_{l,n+1} − (c−λ_l b) h_{ln} − d_{ln} a_l.

The relations are independent. The coefficients of c h_{ln} force all t-coefficients to vanish, those of c a_l force the r-coefficients to vanish, and then those of b h_{ln} force the s-coefficients to vanish. There are no paths of length three. Enlarging F and N gives a quotient map back by erasing the new arrows. Each new relation projects to the relation with the same label when present and to zero otherwise. Let C₀ be the union of the finite module categories under inflation. Concretely, its objects are finite diagrams with finite support among the arrow labels that satisfy the displayed relations, including the zero tail. Kernels, images and cokernels are computed vertexwise and have finite support. This is a Hom-finite length abelian category with three simple types. Every diagram is filtered by its vertex spaces.

For i∈F let U_i have space k at every vertex, a_i=b=1, c=λ_i and every other arrow zero. Then Hom(U_i,U_j) is k for i=j and is zero otherwise, by commutation with b,c and the a_l. We prove

    Ext^p_{C₀}(U_i,U_j)=0 for all p>0, all i,j.

For two fixed objects, Yoneda Ext in the union is the filtered colimit of Yoneda Ext over the finite stages containing them. Each extension and each finite zigzag identifying two extensions uses only finitely many objects and maps. The inclusions are fully faithful and preserve and reflect exact sequences on old objects.

At each stage use the length-two projective resolution of a representation X with terms in homological degrees 0,1,2 indexed by vertices, arrows and independent relations, respectively. For an arrow v→w the corresponding summand is P_w⊗X_v, and for a relation the summand is P_2⊗X_0. The arrow differential is the difference of path multiplication and action on X. For each relation the quadratic differential sums the two cuts of each length-two word with its coefficient. Exactness can also be seen at vertex 2: sorting the vertex-0 terms by paths, the dependencies among products of two arrows are precisely the displayed independent relations, and vertex 2 is a sink. Explicitly, split the degree-one term at vertex 2 into (length-two paths before imposing relations) ⊗ X_0 and (arrows 1→2) ⊗ X_1. In the kernel of the arrow differential the first component must belong to the relations ⊗ X_0, the second component is then fixed by cancellation at vertex 1 of the degree-zero term, and cancellation at vertex 2 follows from the relations on X. At vertex 1 the arrow differential is injective on the copies for arrows out of 0. At each vertex the cokernel is X via action along paths. This also proves the resolution directly.

Applying Hom into Y, the degree-one differential on each quadratic word βα is Y_β δη_α + δη_β X_α. The projections of vertex projectives and of the arrow and relation spaces give chain maps from the new resolution of an inflated X to the inflated old resolution lifting the identity. Hence on all three Hom terms inclusion into the next stage extends coordinates by zero. For degree two this follows from the projection rule on the three sets of relation labels. After passing to the filtered colimit, all the variable and relation coordinates have finite support in l,n.

Take X=U_i and Y=U_j. Write u_l for δa_l, v,w for δb,δc, H_{ln},D_{ln} for δh_{ln},δd_{ln}, and Δ_l=λ_j−λ_l. The three blocks of the differential are

    Δ_l u_l + [i=l](w−λ_l v) − H_{l0},
    D_{ln}−H_{ln},
    H_{l,n+1}−Δ_l H_{ln}−[i=l]D_{ln}.

Eliminate D with the second row. On the last row one gets (L−α_l)H_l, with L the backward shift on finite sequences, (Lx)_n=x_{n+1}, and α_l=Δ_l+[i=l]. If l≠j, both Δ_l and α_l are nonzero. L−α_l is invertible on finite sequences by the finite geometric series on each input. One solves the last row uniquely and then the first row uniquely for u_l, at arbitrary v,w. Only finitely many l are used.

If l=j and i≠j, the first and last rows give H↦(−H_0,LH), an isomorphism from finite sequences onto k plus finite sequences. The variable u_j is free. Thus the whole differential is surjective, with three-dimensional kernel (u_j,v,w). If l=i=j, L−1 is invertible and the first row can be set arbitrarily by w−λ_i v. Again the whole differential is surjective, and now its kernel has dimension two. The previous differential has rank 3−dim Hom(U_i,U_j), precisely these kernel dimensions. This proves vanishing in degrees one and two. Higher Ext already vanishes at every finite stage.

## A fourth vertex supplies right approximations

At (F,N) adjoin one source to B_{F,N} by the module ⊕_{l∈F}U_l. A diagram is (V,Y,(φ_l)), with Y in the old category, V a finite k-space, and maps φ_l:V⊗U_l→Y. Enlarge stages by inflating the old diagram and extending the list of φ_l by zero. Again the union C is a Hom-finite abelian length category. Its four simples are the three old ones and the source simple S=(k,0). At each stage it is a directed four-level algebra, so the vertex filtration gives every object at most four semisimple layers.

Let W_i=(k,U_i,φ_i=1) with other structural maps zero, and let W=add({S}∪{W_i}). These W_i are pairwise nonisomorphic bricks of composition length four, distinguished already on restriction. The source simple S is injective since Hom(−,S) is the dual of evaluation at the source. At a finite stage the projective at the new source maps onto S and also onto W_i. The two respective kernels are the inflations of ⊕_{l∈F}U_l and ⊕_{l∈F, l≠i}U_l. The projective evaluation k=Hom(P_*,W_j) surjects onto Hom from either kernel to W_j: by the brick calculation only l=j can contribute, and on that summand evaluation is the identity. This gives the degree-one vanishings. In higher degree p one obtains a finite direct sum of Ext^{p−1}_{B_{F,N}}(U_l,U_j), since old projectives remain projective. The comparisons are the old base comparisons on existing indices with zero in added indices; the maps of the short exact sequences are induced by projection from the new source projective to the inflated smaller source projective, which projects their kernels in this way. Each finite class therefore dies in a larger stage by the three-vertex calculation. This establishes all-degree self-orthogonality in C.

For a fixed tester Z=(V,Y,φ), take J finite with φ_l=0 for l∉J. Any W_i→Z is a source vector z∈V and an old map U_i→Y equal to φ_i(z,−). When i∉J the latter is zero, all φ_l(z,−) vanish, and the map factors through W_i→S. The evaluations using bases of the finite spaces Hom(S,Z), Hom(W_i,Z) for i∈J form a right W-approximation. Hence W has the asserted approximation property and gives a counterexample at every t≥4.

The separate nilpotent categorical radical hypothesis already fails in the semisimple abelian category of finite-support graded finite-dimensional k-spaces indexed by an infinite set. Its categorical radical is zero, its simple types are all of length one, W=C is functorially finite, and all positive extensions vanish.
