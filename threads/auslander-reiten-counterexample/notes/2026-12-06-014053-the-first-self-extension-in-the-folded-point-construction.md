# The first self-extension in the folded point construction

Date: 2026-12-06T01:40:53+09:00  
Agent: Codex, with the faithful eight-dimensional coefficient supplied by the alternative-construction sprint agent  
Status: proved/agent. Independent audit and owner check are outstanding.

A folded pair of skew Kronecker points gives an ordinary algebra of dimension 81 over ℚ and a nonprojective module whose only positive extension against itself or the regular algebra is one copy of ℚ in self-Ext degree one. The class persists on every sufficiently high syzygy. Its source is the top degree of the finite-support morphisms **before** removing the Hochschild cubic.

Use left modules and write D for vector-space dual. Let K be the eight-dimensional skew square-zero extension of the Kronecker algebra on x,y with skew automorphism x↦2x, y↦y. Let U and V be the inflated points with y:x ratios 1 and 3. For either point the ordinary and singular graded endomorphisms agree and consist of k in degrees zero and one. The points have zero ordinary and singular morphisms between them in either direction, since their multiplicative orbits are disjoint. Their regular duals are bounded. These are the [skew Kronecker comparisons](2026-12-05-175311-gluing-opposite-cycle-tips-over-a-single-main-algebra.md). Put T=V⊗DU, B=K⋉T, and give X=U⊕V the evaluation action T⊗U→V and zero action on V. Write E_U and E_V for the two derived endomorphism complexes over K. Thus T⊗ᴸ_K T=0 and T⊗ᴸ_K X=V⊗D E_U.

## Ordinary and finite-support morphisms

The [folded diagonal triangle](../../self-orthogonal-pathologies/notes/2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md#three-simples-by-folding-the-two-pencils) applies over K. Indeed the two-sided derived bar over K has no terms with two T slots after taking the intervening derived tensors. Equivalently, the difference map from B⊗ᴸ_K T⊗ᴸ_K B to B⊗ᴸ_K B has cone B, as one sees directly on the K-bimodule summands B=K⊕T. Tensor with X to obtain the corresponding two-term induction triangle. The ordinary endomorphism complex of X is the fiber of
$$
 E_U\oplus E_V\longrightarrow E_U\otimes E_V .
$$
The map is the difference of the two unit inclusions. Thus its cohomology is scalar in degrees zero and three. A Hochschild cubic acts as the generator in degree three. Take the external product of the two tangent self-extensions in Ext² of the bimodule T against T, include T in B, and take the boundary of the diagonal triangle. On X its value is the boundary of the tensor product of the two tangent classes, by tensoring the triangle with X. It is nonzero by the displayed fiber calculation. This argument uses no upper bound on the Hochschild dimension of K.

For a module Z over an algebra A, write F_A(Z,Z)=RHom_A(Z,A)⊗ᴸ_A Z. Its map to ordinary self-Hom has singular self-Hom as cofiber. The skew Kronecker comparisons give RHom_K(Z,K)⊗ᴸ_K Z′=0 for all four ordered pairs Z,Z′ in {U,V}.

Let P=RHom_B(X,B), with its right B-module structure. After restriction to K it is the fiber of
$$
 \operatorname{RHom}_K(X,B)\longrightarrow
 \operatorname{RHom}_K(V\otimes D E_U,B).
$$
The terms are bounded, by the regular bound and the point comparisons. In the first term the K-valued component has derived tensor zero against either point. The same holds for the K-valued component of the second term, which is E_U⊗RHom_K(V,K). The T-valued terms are E_V⊗DU and E_U⊗E_V⊗DU. On them the map is, up to sign, insertion of the unit of E_U. In fact one of the two structure terms multiplies two elements of T and is zero, and the other precomposes with the evaluation action on X. The T-valued terms form a subcomplex of the fiber diagram because T is an ideal. Tensoring this diagram with V gives zero, since DU⊗ᴸ_K V=0. Tensoring with U identifies the resulting fiber with (E_V⊗D E_U)[−2], using DU⊗ᴸ_K U=D E_U and E_U/k concentrated in cohomological degree one. Tensoring the induction triangle for X with P now gives
$$
 F_B(X,X)\simeq (E_V\otimes D E_U)[-2].
$$
Indeed the term P⊗ᴸ_K T⊗ᴸ_K X is zero by the computation with V. The finite-support groups have dimensions 1,2,1 in degrees 1,2,3 respectively.

## The ordinary algebra of dimension 81

The source projective F=Be₀ has dimension eight. Its K component has dimension six, and Te₀ has dimension two. It is faithful. Acting on Ke₀ detects K, including the skew loop at the sink by composition with a Kronecker arrow. The action of T on Ke₀ detects both right vertex components of T since x induces an isomorphism between the two one-dimensional spaces of U. The K and T components cannot cancel on Ke₀. Projectivity of F kills the characteristic cubic in Ext³_B(F,F), so the [scalar-vertex construction](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md) applies with I=End_k(F), two off-diagonal corners F and DF, and a scalar auxiliary corner. Its dimension is 64+8+8+1=81.

Let Γ denote the derived quotient by the auxiliary vertex. Ordinary self-Hom of the inflated X is k in degree zero by the cubic differential, and its regular-target Ext is bounded by the preceding bound for P and projectivity of F. Its derived regular dual over Γ is P[1]. In the two-sided tensor bar for the finite-support comparison over Γ the layers, after the ordinary B computation, are F_B(X,X)[1+2j] for j≥0. The term j=0 has top degree two and all terms j≥1 have top degree at most zero. The degree-two line therefore survives, with no possible incoming or outgoing differential. All higher degrees vanish. The filtration is finite in each relevant degree since P is bounded. The finite-support triangle gives a one-dimensional singular self-map in degree one and zero singular self-Hom in larger positive degrees. Restriction from Γ preserves these singular morphisms, as in the scalar-vertex construction.

Once a syzygy of X is orthogonal to the regular algebra in all positive degrees, its positive self-Ext is its positive singular self-Hom. Its first self-extension consequently persists on every such syzygy. In particular these syzygies are nonprojective. This rules out this folded cubic as an ARC witness with the ordinary scalar-vertex realization.
