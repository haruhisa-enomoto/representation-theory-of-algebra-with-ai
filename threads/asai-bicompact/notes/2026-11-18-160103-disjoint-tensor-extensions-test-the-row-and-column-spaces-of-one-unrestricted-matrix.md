# Disjoint tensor extensions test the row and column spaces of one unrestricted matrix

Date: 2026-11-18T16:01:03+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let E,P,Q be finite spaces over a field. Let L,R⊆End(E) be commuting unital algebras. Choose an L-invariant subspace S⊆E⊗P and an R-invariant subspace T⊆E⊗Q, with the actions on E. Identify reordered tensor factors by the canonical permutations and assume

    (S⊗Q) ∩ (T⊗P) = 0                  in E⊗P⊗Q.

For arbitrary vector spaces U,V choose a linear map g:U→E⊗V. Its column space C_g is im g. Its row space B_g⊆E⊗U* is the image of V* under contraction with g. Write RC_g and LB_g for the respective spans under the two algebras. Call a nonzero g a witness if

    (RC_g⊗P) ∩ (S⊗V) = 0,               (LB_g⊗Q) ∩ (T⊗U*) = 0.

**Theorem.** Asai over every field is equivalent to finite detection in this test over every field. There are no module relations on g: in a basis of E its components are arbitrary linear maps U→V. Over each fixed field the original Asai assertion is equivalent to the test over its finite extensions as in the split reductions. For the implication from this test to a failing ordinary pair, no splitting assumptions or extension of the chosen field are needed. Both the disjointness of the tensor extensions and the two intersections for a witness are exact Hom computations.

## Images between projectives and injectives

Use any finite triangular algebra Ω with full upstream and downstream idempotents e,f, and write G=Ωe, J=D_k(fΩ). Let E=Hom_Ω(G,J). Postcomposition by End_Ω(J) acts on the left of E and precomposition by End_Ω(G) acts on its right. Write L,R for their respective operator images in End_k(E); they commute. For any multiplicity spaces U,V, a map G⊗U→J⊗V is precisely a tuple g:U→E⊗V. This follows by finite presentation of G and its fixed finite size. The image W_g is generated upstream and cogenerated downstream.

Every normalized Ω-module W occurs this way, also in infinite dimension. Choose an epimorphism G⊗U→W by upstream generation. For an embedding use J⊗V=Hom_k(fΩ,V) with V=fW. The map w↦[a↦aw] into this coinduced injective is monic by downstream cogeneration. This construction avoids any finiteness condition on the row or column multiplicities. When W is finite both U and V can be finite. Conversely a nonzero g has nonzero image, finite when U and V are finite.

For two such maps x,y, identify Hom_Ω(W_x,W_y) with its image in Hom_Ω(G⊗U_x,J⊗V_y) by composing with the first epimorphism and the second monomorphism. This image is precisely the intersection

    {b x : b∈Hom_Ω(J⊗V_x,J⊗V_y)}
       ∩ {y a : a∈Hom_Ω(G⊗U_x,G⊗U_y)} .

In fact any map of the middle images has both lifts, by projectivity of G⊗U_x and injectivity of J⊗V_y. Conversely any map in the intersection vanishes on ker x and takes values in im y, which gives a unique middle map. This also applies to infinite U,V: the indicated projectives are free sums of a summand of the regular module, and the coinduced injectives are injective by exact vector-space dual Hom into V.

In tensors, b x is a sum of terms obtained by applying an element of L on E and postcomposing the component maps by V_x→V_y. Likewise y a applies R on E and precomposes by U_x→U_y. One obtains exactly these spans because G and J are finite, and pure matrices with one fixed diagonal operator generate the corresponding map spaces even for arbitrary U_x,V_y. If x is finite, the first space is (L B_x)⊗V_y, and the second is (R C_y)⊗U_x*. Indeed U_x is finite, so the images of its basis can be lifted independently in U_y, and the finitely many source rows of x supply exactly the available postcompositions. If y is finite and x arbitrary, the corresponding two spaces are (L B_x)⊗V_y and (R C_y)⊗U_x*, since V_y and U_y are finite. In the latter case arbitrary elements of U_x* and V_x* enter as the linear functionals on the infinite spaces. These descriptions require one finite endpoint, as holds for every Hom test here.

## The actual two tests

For an ordinary failing pair take the [triangular reduction to its two ends](2026-11-18-155944-a-projective-quotient-and-an-injective-embedding-characterize-the-hereditary-witnesses.md#images-of-maps-between-the-two-lists). Its incoming test M is generated upstream and its outgoing test N cogenerated downstream. Replace M by the quotient by the intersection of the kernels of all its maps to J. This quotient embeds into a finite power of J and is still generated upstream. Every map from M to a normalized witness factors through it. Replace N by its submodule generated upstream, which retains downstream cogeneration. Every map from a normalized witness to N factors through that submodule. The new cross-Hom injects into the original one by the quotient and inclusion, so it is zero. Realize the two resulting finite modules as W_x,W_y. Put P=U_x*, Q=V_y, S=L B_x and T=R C_y. The intersection formula gives the three equalities in the theorem. Every arbitrary or finite ordinary witness has the specified tensor data, and every tensor witness recovers an ordinary witness of the same finiteness kind by its image.

Conversely take any L,R,E,S,T as in the statement. Form Ω with upstream R, downstream Lᵒᵖ, and mixed bimodule E*. Its actions are precomposition by the respective operators, with the left action from Lᵒᵖ and the right action from R. Commutation gives the bimodule identity. The coefficient Hom_Ω(G,J) identifies with E and the two composition actions are exactly L and R. Realize S as the row space of a finite x by taking U_x=P*, V_x=S* and the tuple adjoint to the inclusion S→E⊗P. Realize T as the column space of y by taking U_y=T, V_y=Q and the specified inclusion. Invariance ensures L B_x=S and R C_y=T.

To the incoming module W_x append all upstream simple modules, and to the outgoing W_y append all downstream simples. This keeps cross-Hom zero: W_y is cogenerated downstream and W_x generated upstream. The appended simples force every common orthogonal, in arbitrary dimension, to be generated upstream and cogenerated downstream. Indeed its maximal quotient away from the upstream vertices and maximal submodule away from the downstream vertices must vanish, since the radical of a finite-dimensional algebra is nilpotent. On normalized modules the two extra vanishings hold automatically. The image computation now identifies both witness questions exactly. The [arbitrary-dimensional common-orthogonal criterion](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes) turns an infinite-only g into an ordinary bicompact failure. Conversely the split triangular reduction and finite-extension descent account for all ordinary failures over a fixed field.

## A finite rank calculation on a chosen tuple

For finite U,V, each equality is injectivity of a fixed projection on an evaluated image. For example let ψ be the quotient (E⊗P)→(E⊗P)/S. The incoming condition says that ψ⊗1_V has zero kernel on RC_g⊗P. Equivalently, the linear map obtained by applying it after the evaluation R⊗U⊗P→E⊗V⊗P has the same rank as the unprojected evaluation. The outgoing equality has the same form on U* with the row evaluation from L⊗V*⊗Q and quotient by T. Thus each test compares two ranks of explicit linear matrices in the same unrestricted tuple. A special tuple can have low rank in an unprojected evaluation, so existence in one rank stratum does not by itself give a witness at the generic ranks.

## Canonical implications

The task can be expressed using only a pair of commuting finite operator algebras and two finite subspaces whose tensor extensions are disjoint. A prospective witness is one unrestricted tuple of linear maps, with its column span tested against the first subspace and its row span against the second. The outstanding step is finite detection for these two simultaneous rank equalities.
