# A negative algebra with two-sided, one-sided and trace-invisible off-diagonal outputs

Date: 2026-11-19T15:11:54+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Work with the five-subspace star and its brick X of central dimension two with leaf images e₁,e₁,e₂,e₂,e₁+e₂. The star is hereditary. P_ij means X_i⊗DX_j. Let U be the submodule on central ke₁ and leaves 1,2; put L=X/U. Let Z be the submodule on central ke₂ and leaves 3,4. Write f:X→L and g:Z→X. Then L and Z are bricks, and

    Hom(X,L)=Hom(Z,X)=k,    Hom(L,X)=Hom(X,Z)=Hom(L,Z)=0.

For the first two equalities note the quotient sends the surviving three leaf images to its one-dimensional central space and the inclusion is determined by its line. The reverse vanishings follow by the brick property of X applied to this proper quotient and submodule. For Hom(L,Z), leaf 5 survives in L and is absent in Z, forcing the central map to vanish. In the Euler pairing with rows X,L and columns X,Z the entries are [[−1,−1],[−1,0]]. In the other directions χ(X,L)=χ(Z,X)=0 by the dimension-vector formula. In particular Ext¹(X,L)=Ext¹(Z,X)=k, and their reverse Ext¹ groups also have dimension one, while Ext¹(L,Z)=0.

## Modules and operations

Take B a product of three copies of the star. The bottom A consists of all six P_ij for i≠j. Let W_ij=L_i⊗DZ_j. The primary top at 23 and 32 is P_ij. It is L₁⊗DX_j at 12,13 and X_i⊗DZ₁ at 21,31. In addition add W₁₃ and W₃₂. Products through three distinct vertices land nontrivially in each indicated primary top, using evaluation at the middle X followed by f on the left or Dg on the right as specified. At 13,32 also give this product the natural W coordinate (apply f and Dg). Pick nonzero η at each off-diagonal output; all choices are allowed in the singularity proof. Existence follows by hereditary Künneth and the displayed Ext dimensions. These bimodules and operations have the strict finite two-extension realization of [the external two-extension construction](2026-11-19-143709-isolated-nonzero-products-on-a-cycle-of-external-bimodules.md).

At each diagonal take P_ii and the two tops Q_i^a=S₁⊗DZ_i^a and Q_i^b=S₃⊗DZ_i^b. The submodule Z_i^a has central ke₂ and the first d_i of leaves 3,4. Likewise Z_i^b has central ke₁ and the first h_i of leaves 1,2. Use (d_i,h_i)=(2,0),(0,0),(0,2) in components 1,2,3. Send both reciprocal products to P_ii by evaluation; on one of the two reciprocal products at each component also use the natural X→S_l and Z_i^{a,b}→X to give both Q coordinates. The scalar incidence matrix is nonsingular in characteristic zero with all coefficients equal to one; a varying nonzero scalar can be used over fields with more than two elements. The determinant and singularity conclusions are characteristic-independent.

## The determinant

Let D_i=C_Bi+[P_ii]+[Q_i^a]+[Q_i^b]. In leaf-first coordinates C_Bi is the identity with an extra 1 in the last row below each leaf column. Let K_i be the matrix with entries vᵀ D_i⁻¹ u for columns u=X,L and rows v=X,Z. Direct multiplication gives

    det D_i = −1, −6, −1,
    K₁=[[1,0],[0,2]], K₂=[[5/6,1/2],[1/3,1]], K₃=[[1,2],[1,7]].

These are rational calculations on integral dimension matrices. Add the off-diagonal blocks by the rank-update matrix M, using left X,L and right X,Z at each component. At each mixed block subtract P for the bottom and add the listed primary, then W at 13,32. The final factor I+M diag(K_i) is

    [ 1  0 −5/6 −1/2 −1 −2 ]
    [ 0  1  5/6  1/2  2  9 ]
    [−1  2    1    0  0  0 ]
    [ 0  0    0    1  0  0 ]
    [−1  2    0    0  1  0 ]
    [ 0  0  1/3    1  0  1 ].

Its determinant is 1/6 and the determinant lemma gives −1 for the whole Peirce Euler matrix.

If the primary η components are all nonzero the dg algebra has no strictly positive auxiliary grading with weight-zero semisimple top. Use the tree inner correction from [the external two-extension construction](2026-11-19-143709-isolated-nonzero-products-on-a-cycle-of-external-bimodules.md) to make B fixed. In blocks 13 and 32 the primary maps onto W by the quotient or the submodule dual; Hom(W,primary)=0 by the corresponding reverse Hom vanishing above. Thus W is the invariant summand under automorphisms of the top (the off-diagonal maps are triangular), and the induced action on the primary quotient is scalar. At each edge η to this primary, by naturality, forces the weight on the primary quotient to equal the bottom weight. The nonzero product into that quotient gives all the strict-triangle weight equalities w_ij=w_ik+w_kj. They force w_23+w_32=0, incompatible with positivity before the inner correction since its vertex terms cancel around this pair.

## Four low comparisons

The two diagonal comparisons for reciprocal bottom pairs are the scalar incidence and the one-Tor₁ comparison from [the fully active star](2026-11-19-144327-tor-with-every-junction-decorated.md). The two independent cycles in T=Tor₁(DX,X) have opposite covectors at leaves 1,2 and at leaves 3,4, respectively. Restricting the covector at leaf 1 to ke₂ and at leaf 3 to ke₁ detects them separately. This remains true for every chosen d_i,h_i because the lines at the centers stay the same. Each Q has zero ordinary trace and one first derived trace.

In each oriented triangle of bottom letters only the cut at vertex 1 contributes a nonzero ordinary reciprocal top/bottom trace: it lands in P₂₃ or P₃₂, and is an isomorphism on scalars. At the other two cuts the two one-sided primaries have zero ordinary trace because of the reverse Hom vanishing. With one Tor₁ decoration the P cut gives an isomorphism on the two copies of T at the other vertices. A decoration at vertex 1 is instead sent to the two remaining primary cuts. The first map is the push of T by f at a left factor: in the hereditary one-arrow cycles it keeps the components of leaves 3,4 and removes those of leaves 1,2, giving a nonzero functional on the second duplicate pair. The other is the push by Dg at the right factor: restrict the central covectors to ke₂; covectors from the second duplicate pair annihilate e₂ and those from the first do not. These functionals are independent. Thus on the per-triangle one-decoration first-merge spaces the map has an invertible four-dimensional P block and an invertible two-dimensional block for the vertex-1 decoration. The additional W copies give zero in these comparisons: each of their two return segments has no ordinary Tor and begins in degree one. These are computations of the indicated maps on bottom segments prior to quotienting by higher faces, not a claim that all cyclic homology in these degrees vanishes.

## Why an invisible output cannot remove the marked Tor classes

Repeat the bottom walk 2→3→2, with the finite endpoint modules DX₂,X₂. The only extra η target beyond P₂₃,P₃₂ is W₃₂. Impose ker(ev) at each old junction between two bottom letters as in [the fully active star](2026-11-19-144327-tor-with-every-junction-decorated.md). The binary multiplication vanishes identically on this subcomplex, so the diagonal modules never enter it and neither do any of the other edges. An η may turn a bottom into its P or W top; at that point the two adjacent evaluation restrictions are released.

Use length-one projective resolutions of X,L,Z. At a cut with left module of the next letter drawn from X,L and module dual to the preceding right factor drawn from X,Z, the cut complex is the dual of the corresponding dg Hom complex. Into Hom(X,X) include k·id and representatives of the two degree-one extensions. Into each of Hom(L,X), Hom(X,Z), Hom(L,Z) include just representatives of degree-one extensions (the third is zero). Each inclusion is a quasi-isomorphism: the three ordinary Hom groups vanish, negative cohomology vanishes for the modules and the resolutions have length one. These subspaces suffice for all cut maps needed in the restricted complex. Pre- or postcomposing a degree-one representative by another degree-one map is literally zero on length-one projective complexes. For a P output, composing an endomorphism representative with id selects that representative. For a W output the adjoint compositions start in a Hom space with changed endpoint and hence have only degree-one representatives, so are zero. Choosing all η factors as degree-one representatives therefore gives a commuting diagram when projecting all cut complexes onto the duals of these subspaces. The fixed-length restriction is a quasi-isomorphism onto the resulting small complex by filtration by number of top letters, just as in [the fully active star](2026-11-19-144327-tor-with-every-junction-decorated.md); it is also compatible with the square-zero bottom projection.

In the small complex decorate every cut by a nonzero element of T. Any W-output contraction vanishes identically: after lowering a neighboring decoration to degree zero it would have to lie in the dual of Hom(L,X) or Hom(X,Z), which is zero in that degree. Each P-output gives just one bilinear scalar in two successive decorations. Recursively choose the next nonzero decoration in the kernel of that scalar form, possible in dimension two over any field. This gives a cycle detected by its tensor in the square-zero bottom bar. For t periods the fixed endpoint Tor in degree 6t+1 is nonzero. Thus the negative source with the four low comparisons balanced is singular for every choice of η over every field. The argument explains why adding a trace-invisible coefficient, despite its nonzero extension and product, need not increase the effective number of constraints on multiply decorated words.

Agent proof, not independently audited.
