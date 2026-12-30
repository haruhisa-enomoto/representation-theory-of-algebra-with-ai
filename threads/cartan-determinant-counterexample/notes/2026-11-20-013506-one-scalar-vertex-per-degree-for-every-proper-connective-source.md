# One scalar vertex per degree realizes every split basic proper connective source

Date: 2026-11-20T01:35:06+09:00
Agent: /root
Status: proved/agent, unaudited.

Let R be a proper connective dg category on finitely many generators Y₁,…,Yₙ over a field k. Use cohomological degrees. Suppose the matrix algebra of their degree-zero maps is finite-dimensional split basic with the indicated primitive idempotents, and all Hom cohomology lies in [−r,0]. Then there is an ordinary split basic finite-dimensional algebra A on n+r simples with

    det C(A) = det(χ Hom_R(Y_i,Y_j)),
    gldim A < ∞  ⇔  R is smooth over k.

One can use any upper bound r on the amplitude by adjoining extra isolated scalars if necessary. The mixed complex of A is the sum of that of R and r copies of the scalar mixed complex in the derived category of mixed complexes. The Ext groups between the original simples are preserved in all degrees. An augmented proper minimal A∞ category with these properties gives the same construction through its dg enhancement. Neither an ordinary cover of H⁰R nor finite global dimension of H⁰R is needed.

## Removing the most negative degree

Write W=⊕Y_i and assume r≥1. Adjoin one exceptional object Q by the upper triangular dg category with Hom(Q,Y_i)=0, Hom(Q,Q)=k and

    Hom(Y_i,Q) = L_i = D_k Hom_R(W,Y_i)[r−1].

The dual of the representable functor supplies the right module and all compositions. The cohomology of L_i lies in [1−r,1]. Set V_i=H^(−r) Hom_R(W,Y_i), so H¹L_i=D_k V_i. Choose the universal extension class c_i:Y_i→V_i⊗Q[1] corresponding to the identity in V_i⊗D_kV_i. Take its fiber X_i. Thus there is a triangle

    V_i⊗Q → X_i → Y_i → V_i⊗Q[1].

The X_i and Q generate the same perfect category as the Y_i and Q. Hom(Q,X_i) has cohomology V_i in degree zero alone. Applying Hom(−,Q) to the triangle, the connecting map V_i*→H¹L_i is an isomorphism. Hence Hom^p(X_i,Q)=H^pL_i for p≤0, and it vanishes for p>0. Also Hom^p(X_i,Y_j)=Hom_R^p(Y_i,Y_j) at every p.

Apply Hom(X_i,−) to the triangle for X_j. Above zero all terms giving Hom^p(X_i,X_j) vanish. Below −r they also vanish. At p=−r the only possible group is the kernel of

    Hom_R^(−r)(Y_i,Y_j) → V_j ⊗ D_k Hom_R⁰(W,Y_i).

Under the preceding identifications this sends h to the linear map u↦h∘u on Hom_R⁰(W,Y_i). This description follows by evaluating c_j on the composite. The projection W→Y_i has a right inverse, so evaluation there detects every h. The map is injective, including at r=1. Thus the category on X₁,…,Xₙ,Q has amplitude at most r−1.

On degree-zero endomorphisms of the old positions, quotienting out Q gives a surjection onto H⁰R: the next term in the same long exact sequence uses Hom¹(X_i,Q)=0. Its kernel consists of maps factoring through Q. Every degree-zero map X_i→Q factors through X_i→Y_i, since H⁰L_i→Hom⁰(X_i,Q) is an isomorphism. Every composite Q→X_i→Q therefore vanishes. In the full degree-zero algebra the ideal of crossing maps and their products consequently has cube zero, and its quotient is H⁰R×k. This shows that each of the n+1 generators is primitive and that their entire semisimple quotient is k^(n+1). It also supplies the new augmentations when one passes to a nonpositive dg model. Properness follows from the triangles and finite cohomology of the modules used.

Repeat until amplitude zero. A dg endomorphism algebra with cohomology only in degree zero is quasi-isomorphic to its ordinary H⁰ algebra by nonpositive truncation and the projection to cohomology. This gives A. The construction uses representatives of identities in finite-dimensional dual pairings. In a finite minimal A∞ presentation one may form the dual Yoneda module and the displayed two-term twisted complexes, and transfer to cohomology between stages.

## Euler matrix and homological properties

In the order Y₁,…,Yₙ,Q the enlarged Euler matrix is triangular by blocks and its new diagonal entry is 1. Passing to the X_i adds dim V_i times [Q] to each [Y_i], an integral unitriangular congruence. More explicitly, if S is the previous matrix in source-row convention, v_i=dim V_i, and l_i=(−1)^(r−1)Σ_j S_ji, the new matrix is

    [ S+(l+v)vᵀ    l+v ]
    [       vᵀ       1 ].

Taking its scalar Schur complement recovers S entry by entry. At the last stage χ Hom is the ordinary Cartan matrix in this convention. This proves the signed equality.

If R is smooth, every proper one-sided R-module is perfect, by tensoring a finite construction of its diagonal with the module. In particular the dual Yoneda gluing module is perfect. The triangular diagonal then has a finite construction from the two block diagonals and this gluing module. Conversely the quotient killing Q is homological: a bar word with endpoints in R cannot pass through Q and return. Derived base change on both sides sends a perfect enlarged diagonal to the perfect diagonal of R. Smoothness is therefore equivalent in the two categories. It is invariant under the change of generators. For the final ordinary algebra with split semisimple quotient, smoothness is equivalent to finite global dimension. Additivity of mixed complexes for triangular categories yields the mixed-complex assertion at each step. For reduced mixed complexes, take the cone on the vertex inclusion. The quotient killing Q sends X_i to Y_i and Q to zero. Under triangular additivity its kernel on the full mixed complexes is the scalar mixed complex of Q, and its kernel on the vertex mixed complexes is the same scalar summand with the identity map. Taking cones gives the assertion for the reductions.

For the endpoint statement inflate the old simple right modules across the triangular quotient, giving them value zero on Q. Inflation is fully faithful on derived categories by the same homological quotient. Evaluating an inflated simple S_j on X_i gives its value on Y_i, by the fiber triangle, hence k in degree zero for i=j and zero otherwise. It is zero on Q. In the connective model for the new endomorphism category, such a module is its degree-zero simple by the ordinary cohomology truncation. Iterating proves the claimed Ext preservation.

For amplitude one the earlier [Hochschild scalar multiplication table](2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md) remains useful: it gives affine structure constants on the whole class space and ordinary dimensions at a chosen embedding. The present argument applies to arbitrary finite amplitude with nonsemisimple H⁰. In particular a smooth such source with Euler determinant −1 gives a Cartan determinant counterexample without a further strict-cover hypothesis. Conversely a split basic ordinary counterexample is itself such a source of amplitude zero. The two existence problems are therefore equivalent in the split basic case.

## Negative units invisible to arbitrarily many initial cyclic tests

For each positive odd d take the one-object graded algebra R=k⊕V[d], with V in cohomological degree −d, where dim V=2 and V²=0. It has Euler determinant −1. In characteristic zero the reduced cyclic complex has no terms below cyclic degree d and its degree-d group is V. Indeed the singleton words in V have zero differential and every word of two or more radical letters has cyclic degree at least 2d+1. The scalar-vertex construction gives an ordinary split basic algebra with d+1 simples and determinant −1 whose first nonzero reduced cyclic group is exactly in degree d, where it has dimension two. The old simple has Ext dimension 2ⁿ in degree (d+1)n, since its reduced bar is the zero-differential tensor coalgebra on suspended V. Every such algebra has infinite global dimension. Thus any prescribed finite list of initial reduced cyclic vanishings is compatible with an ordinary negative unit of infinite global dimension.

More generally, for the higher constructions in this thread one can place independent determinant-adjusting B-bimodules in any odd homological degree s. Their signed matrix contribution remains minus their Peirce dimensions. A fifth-degree or higher summand and operations taking values in it cannot change reduced cyclic homology through degree s−2, by filtering the cyclic complex by occurrences of the new letter (it first occurs at s). Degree s−1 is also unchanged since the relative homology there and in degree s−2 is zero. At s=5 the degree-four projection is therefore an isomorphism. In degree five the single new coefficient contributes HH₀(B,F), which is zero for the external modules of unequal projective and simple endpoints used here. This moves their low mixed-arm obstructions out of those degrees. Smoothness still has to be established on the whole source; for the zero-cochain split extension an old nonperfect simple remains an obstruction.
