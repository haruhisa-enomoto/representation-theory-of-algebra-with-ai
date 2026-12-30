# A projective quotient and an injective embedding characterize the hereditary witnesses

Date: 2026-11-18T15:59:44+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Consider a geometric basic triangular algebra Ω with upstream diagonal A, downstream diagonal C, and mixed bimodule H. Use left modules and form the bipartite hereditary quiver Q on its two vertex sets with dim f_j H e_i arrows i→j. Write X|Q for restriction to the spaces at the vertices and to a basis of all mixed elements. Put

    P = (⊕_i Ω e_i)|Q,          J = (⊕_j D_k(f_j Ω))|Q .

Thus P is the restriction of the upstream projectives and J the restriction of the downstream injectives. For Q-modules write Gen(P) for quotients of direct sums of P and Cogen(J) for submodules of products of J. In finite dimension one may use finite sums on both ends. Restriction identifies the category of Ω-modules generated upstream and cogenerated downstream, in arbitrary dimension, with the full subcategory

    Gen(P) ∩ Cogen(J)       of representations of Q.

For the triangular algebra of the simple partition of an actual bicompact test, let M,N also denote the restricted hereditary tests. They satisfy Hom_Q(M,N)=0. The common orthogonals of the original algebra are exactly the nonzero modules in

    Gen(P) ∩ Cogen(J) ∩ M^⊥ ∩ {}^⊥N .

Both the finite and the arbitrary-dimensional equivalence hold. In particular full Asai over every field is equivalent to finite detection in these hereditary intersections over the geometric fields and finite extensions arising in the triangular reduction. Over a split basic triangular test with the indicated partition the comparison itself works over its given field.

**Every-field case.** On each wild component of Q suppose the regular summands of the restricted upstream projectives have rigid direct sum, and separately the regular summands of the restricted downstream injectives have rigid direct sum. Then the given bicompact pair is functorially finite. The test puts no restriction on the transjective summands, or on the Hom and Ext between the two lists. More generally an arbitrary geometric linear exact fully faithful embedding of a given algebra into a finite hereditary module category can be used with the projectives at the simple tops and injectives at the simple socles allowed for its common orthogonals. The same separate rigidity criterion on their images suffices.

## Images of maps between the two lists

If X is generated upstream and Y cogenerated downstream as Ω-modules, any Q-map X|Q→Y|Q is Ω-linear. For an upstream generator c, the upstream commutation error is killed by all mixed elements since each product hc is again a linear combination of mixed basis elements. Downstream cogeneration kills this error. Downstream commutation follows by writing each downstream vector of X as a sum of mixed-arrow images and expanding dh for each downstream generator d. The argument works in arbitrary dimensions. It applies in particular to any map between a sum of upstream projectives and a product of downstream injectives. The product carries the componentwise Ω-action, and testing coordinates shows it is still cogenerated downstream.

A normalized Ω-module W is a quotient of a sum of the upstream projectives, using generators of its top, and it embeds in a product of downstream injectives. For the latter, all finite injectives at the downstream vertices together detect every nonzero submodule by cogeneration and injectivity, also for infinite W. For example maps to D_k(f_j Ω) are functionals on f_j W. Applied to all vectors and all their Ω-translates they have zero common kernel. These operations agree with restriction to Q since the mixed quiver keeps each vertex space.

Conversely, compose a Q-epimorphism P^(I)→X with a Q-monomorphism X→J^L. This composite is Ω-linear on the chosen endpoints by the first paragraph. Its image has an Ω-structure and underlying Q-module X. It is generated upstream as a quotient and cogenerated downstream as a submodule. Every Q-map between such middle modules is Ω-linear, including an identity comparing two structures. This proves the full-subcategory identification with no restriction on either diagonal action.

For the ordinary test M_Ω is generated upstream and N_Ω cogenerated downstream by the simple-class partition. Hence all three Hom spaces M→N, M→W and W→N are unchanged on restriction for normalized W. Applying the [triangular restriction through the simple partition](2026-11-18-131721-a-triangular-subalgebra-preserves-both-orthogonality-tests.md#generation-cogeneration-and-reconstruction) proves the witness statement, including an arbitrary original reverse block. The annihilators of H in the diagonal actions can first be removed as in that reduction.

## Lifting the two maps

Assume a bicompact pair fails over the geometric field. Spread the algebra, the hereditary quiver, the two projective and injective lists, the tests and their equal-class certificates. On every geometric closed fibre a finite common orthogonal W exists. Its restriction X has both Hom vanishings and occurs in a diagram of hereditary modules

    ⊕_i P_i^(n_i) → X → ⊕_j J_j^(m_j),

where P_i,J_j are the individual restrictions, the first map is surjective and the second injective. Prescribe the multiplicities occurring at this point. The hereditary families for arbitrary diagrams with free composite through these two lists exist in Dynkin or Euclidean components, and on wild components with the two separate regular rigidity assumptions. They are open over one arithmetic localization. Keep the first map surjective, the second injective and the two hereditary test Hom spaces zero on the open containing the witness. A geometric generic point gives a nonzero finite hereditary module in the same intersection, hence an ordinary finite witness by the image calculation. This is impossible. [Hereditary diagrams with two prescribed ends](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md#both-attachments-to-a-hereditary-algebra) and [finite-field specialization and descent](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion).

For the stated variant let F:mod Λ→mod H' be exact and fully faithful with H' hereditary. Choose the ordinary projectives at all simples which can occur in the top of a common orthogonal and the ordinary injectives at those allowed in its socle. For an actual failure these choices can always use the complement of the fixed socle classes of N and the complement of the fixed top classes of M respectively. The excluded simples have fixed injections into N or surjections from M that persist after spreading. The [injective cogenerator argument](2026-11-18-155817-exact-fully-faithful-embeddings-transfer-arithmetic-families-of-modules-and-maps.md#spreading-the-embedding-with-a-single-injective-cogenerator) keeps F exact and fully faithful in all geometric fibres. At a finite closed-fibre witness apply F to its projective quotient and injective embedding. Lift the resulting two hereditary maps and both test Hom vanishings by the same families. Their composite at the geometric generic point is F of a Λ-map between the two sums by full faithfulness. F takes the image of this map to the middle of the diagram by exactness. That image is therefore a nonzero finite Λ-witness. This argument only needs the nonzero image at the generic point and allows F to identify dimension vectors of distinct Λ-modules.

## A one-sided test for quotient algebras

When F is restriction along a surjection from a finite hereditary algebra H' onto Λ, either end alone suffices. Every quotient of a sum of the restricted Λ-projectives is annihilated by the ideal, and so is every submodule of a sum of the restricted Λ-injectives. Thus regular rigidity of the projectives at the allowed top classes alone, or of the injectives at the allowed socle classes alone, suffices. No extension of the other map is needed.

In this quotient case there is a pointwise obstruction on each end in a failure. For each bound b, on a sufficiently small dense arithmetic open, every finite indecomposable closed-fibre witness W has an allowed projective P_i and an allowed injective J_j such that

    dim Hom_(H')(F P_i,F W)>b,        dim Ext¹_(H')(F P_i,F W)>b,
    dim Hom_(H')(F W,F J_j)>b,        dim Ext¹_(H')(F W,F J_j)>b.

Both fixed modules and F W in these inequalities are wild regular indecomposables. To prove the incoming assertion, if each fixed indecomposable had at least one of its two dimensions bounded, use [the bounded hereditary Hom and Ext families](2026-11-18-124423-large-hom-and-ext-on-one-hereditary-summand-of-every-closed-witness.md#hereditary-modules-with-two-bounded-ends) through F W. The Hom bundles allow choosing its actual surjection from the restricted projectives. Both hereditary test vanishings persist on an open through the chosen surjection. Hereditary duality gives the same argument for the injection into the restricted injectives. Intersect the two arithmetic opens for b. Full faithfulness preserves indecomposability. The tame components have unconditional Hom families and cannot support an indecomposable witness. On a wild component transjective indecomposables force one of Hom and Ext to vanish by directedness and hereditary separation. This gives both assertions for the very same W. With geometric basic Λ the two displayed Hom dimensions are simply its respective vertex dimensions w_i and w_j.

Both first-extension dimensions in this test are linear functions of the ordinary dimension vector w. For example exact full faithfulness makes Hom_(H')(F P_i,F−) exact on mod Λ, and H' is hereditary. The long exact sequence therefore makes Ext¹_(H')(F P_i,F−) exact there as well. Its value has dimension Σ_k w_k dim Ext¹_(H')(F P_i,F S_k) for the ordinary vertex simples S_k. The dual statement uses the injectives. Thus the obstructions above can also be tested by two finite nonnegative integer matrices, determined by the quotient presentation.

## Canonical implications

The full hereditary intersection retains exactly the two original Hom vanishings together with generation and cogeneration by two fixed lists. Separate regular rigidity on the allowed projectives and injectives gives every-field functorial finiteness. For a hereditary quotient the two necessary large Hom and Ext pairs occur on the same indecomposable witness and the extension dimensions can be read from its dimension vector.
