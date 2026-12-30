# Attachment rank and hereditary deformation obstructions on closed fibres

Date: 2026-11-18T12:47:57+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Use the arithmetic spread of a hypothetical failing bicompact pair on a hereditary one-point extension by L=⊕L_i, as in the [large Hom and Ext criterion](2026-11-18-124423-large-hom-and-ext-on-one-hereditary-summand-of-every-closed-witness.md). For a geometric closed-fibre finite witness (V,Y,f), take any indecomposable direct-sum decomposition of its old part Y. For each summand Y_j let P_ij be the image of

    V → Hom_H(L_i,Y_j),      v ↦ pr_j f(−⊗v)|_{L_i}.

These spaces depend on the chosen decomposition. For each j pullback of extensions along the attaching maps defines

    Φ_j : Ext¹_H(Y_j,Y_j) → ⊕_i Hom_k(P_ij,Ext¹_H(L_i,Y_j)).

**Theorem.** For every integer b, after an arithmetic localization independent of the witness dimensions, every nonzero finite geometric witness on every closed fibre has a summand Y_j with Φ_j nonsurjective and with

    dim P_ij > b,        dim Ext¹_H(L_i,Y_j) > b

for some single i. This holds for each chosen decomposition. In particular all such witnesses have source dimension greater than b. In the stable-brick test equivalent to every-field Asai, L is a single wild regular brick, and this summand Y_j is wild regular.

Writing Z for the old part of the outgoing finite test, there is also an indecomposable old summand Y_l with dim Hom_H(Y_l,Z)>b on a dense open for each b. The two conclusions can be imposed on the same dense open. The indices j and l can differ. A finite witness can be chosen there with at most dim M_s+dim Z₀ old isomorphism classes, in the notation of the [summand and multiplicity bound](2026-11-18-124715-bounding-old-summand-types-and-source-multiplicities.md).

## Lifting the attachment that occurs in a witness

Fix an old summand Y_j on a closed fibre. Suppose for each i either dim P_ij≤b or dim Ext¹(L_i,Y_j)≤b. Assign the first kind to I and the remaining indices to its complement. Inside Y_j take T to be the sum of the images of bases of the actual spaces P_ij for i∈I. Then dim T≤b Σ_{i∈I}dim L_i. Take C to be the quotient of Y_j by the common kernel of all maps Y_j→τL_i for i outside I. Hereditary duality bounds dim C by b Σ_{i∉I}dim τL_i. Include the H-map T→C in the bounded parameters.

Stratify these bounded triples by the vertex ranks of the composite and the dimensions of Hom(L_i,T) on I and Hom(C,τL_i) on its complement. By generic flatness the strata are flat on one arithmetic localization independent of the middle dimensions. For each middle dimension parametrize diagrams T↪Y_j↠C with their fixed composite by vertex splittings and the independent affine spaces of hereditary arrows, exactly as in the linked large Hom and Ext proof. On the open where dim Hom(Y_j,τL_i)=dim Hom(C,τL_i) for i outside I, all Hom(L_i,Y_j) on that complement form vector bundles by the Euler formula. For indices in I use variables for the attachments into T, where Hom(L_i,T) forms a vector bundle by the bounded stratification. All the actual attachments on I factor through T. Their parametrization therefore reaches the prescribed witness point without imposing a bound on the full space Hom(L_i,Y_j).

## Surjective pullback permits lifting in arbitrary rank

There is a second flat family through the given summand and attachments whenever Φ_j is surjective. Choose bases d_{ia} of P_ij, and for the moment let these maps and Y_j vary. For a finite acyclic quiver there is one independent equation for each entry of each arrow commutativity condition on each d_{ia}. For the arrow h:v→w the equation reads

    Y_h d_{ia,v} − d_{ia,w} (L_i)_h = 0.

The dimensions of the ambient affine spaces and the number of equations can vary with the point under consideration. In the fibrewise relative Jacobian, variations of the d_{ia} alone give the image of the hereditary Hom differential for each pair (L_i,Y_j). Its cokernel is Ext¹(L_i,Y_j). Variations of the Y_h, projected to those cokernels, give the tuple of pullbacks of the old self-extension of Y_j. All self-extensions occur because the arrow entries of the hereditary representation are free and modulo changes of vertex bases their first-order variations give Ext¹(Y_j,Y_j). Equivalently, a self-extension represented by cocycles t_h pulls back along d_{ia} to the arrow cocycles t_h d_{ia,v}. These observations identify the remaining Jacobian cokernel with coker Φ_j.

If Φ_j is surjective, a relative Jacobian minor of size the number of scalar equations is invertible at the point. The open defined by that minor is smooth over the arithmetic base by the affine Jacobian criterion. Add free scalar matrices expressing V→P_ij in the selected bases, and form the actual attachment by composition. Independence of the selected maps at the original point suffices. The attachment equations continue to hold on this smooth family, irrespective of the ranks reached nearby.

Now suppose each old summand either had the bounded alternative of the first construction for all i, or had surjective Φ_j. The product of the corresponding flat families parametrizes a direct sum with all the actual attachments. Both Hom vanishings defining the witness are open on that product, and its image is open on the base by flatness and finite presentation. The closed point would give a finite generic geometric witness, contradicting the generic bicompact pair. All localizations independent of the variable ranks were taken just for the finitely many bounded triples. This proves the assertion on Φ_j and the two large dimensions. For a single wild regular L, a preprojective cannot receive these coefficient maps and a preinjective cannot map to τL, giving the stated location. Existence of closed-fibre witnesses follows from the spread of the equal-class certificates and finite-field Asai.

## Maps to the outgoing test

There are no old-only closed witnesses on the dense open just constructed. If the incoming source is zero, Hom(M,N)=0 either makes the source simple a common orthogonal or a pure source submodule of N excludes every positive-source witness, by the [block test](2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md). Thus the open with forced positive-source closed witnesses in a failure has dim M_s>0. Localize once to keep the spaces specifying dim M_s and dim Z₀ of constant dimension.

Apply the summand and multiplicity bound to an alleged closed witness with dim Hom_H(Y_l,Z)≤b on all its indecomposable old summands. The source dimension of a geometric witness on that same fibre would be at most a fixed integer B(dim M_s,dim Z₀,b), independent of its old dimensions and of the field. The first part of the theorem at this integer excludes even one such witness on a dense open. This gives the second assertion. The unconditional summand bound can be applied to any of the existing witnesses on these fibres.
