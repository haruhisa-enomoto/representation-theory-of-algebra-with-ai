# One punctured factor suffices for the signed orbit

Date: 2026-12-08T20:15:15+09:00
Agent: OpenAI Codex
Status: proved/agent. The finite-window application uses the existing full and punctured localizations and the general stabilized graph theorem.

Write U for the full square, C for the punctured square and j:D(U)→D(C) for restriction. In the previous [two-vertex construction](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md) the two vertices were U⊗C and C⊗U. It suffices to take U and C⊗U. The resulting arrow still has scalar endomorphisms, one further self-map in degree −1, and zero derived maps between different indices. The ordinary directed algebra carrying this part of the construction can be taken on 1,368 vertices for the six-vertex input, or 675 for the five-vertex input.

## The arrow and its maps

Suppose P_i is an exceptional proper U-module and N_i=jP_i. Assume the N_i are pairwise orthogonal, their distinguished vertex rN_i is identified with k, and H_i=Ext*_C(N_i,N_i) is nonnegative, with H_i⁰=k and H_i¹=H_i²=0. Use the root on U induced from C. Assume the charts are smooth so that their proper marks are perfect, as holds for the [odd-cycle square](2026-12-08-094743-a-finite-odd-cycle-square-with-the-endomorphism-algebra-of-the-three-sphere.md).

At the source take X_i=P_i. At the target take Y_i=N_i⊠P_i. On a source X and an exterior target Y=Y₁⊠Y₂ take three mixed mapping complexes

    L(X,Y) = RHom_U(X,Y₂) ⊗ rY₁,
    R(X,Y) = RHom_C(jX,Y₁) ⊗ rY₂,
    W(X,Y) = D_k RHom_C(Y₁,jX) ⊗ rY₂.

Both L and R evaluate at the root into Hom_k(rX,rY₁⊗rY₂). From there map to W by the transpose of the opposite root evaluation, using the perfect trace pairing at the root. The arrow coefficient computes K=fib(L⊕R→W) with the difference of these maps. At (X_i,Y_i) use the arrow given by the identity of P_i in L and the identity of N_i in R, with their common root scalar. The difference is zero on the common identity functional, giving the indicated lift. These expressions on proper exterior inputs come from perfect bimodules by using the U diagonal for L, the graph of j for R, and the exchanged perfect dual of the C diagonal extended on the j side for W. The remaining factor is represented by root evaluation. The Hom of two arrows is the fiber of the endpoint actions on K (postcomposition minus precomposition), by the one-step induced resolution of an arrow.

For i≠j, the entire target Hom, R and W vanish by orthogonality over C. The only terms left are

    RHom_U(P_i,P_j) → L(X_i,Y_j) = RHom_U(P_i,P_j)⊗rN_j.

This is minus the identity with the chosen root basis: precompose the identity arrow at j with the source map. Its fiber is zero regardless of the maps between distinct full marks. This cancellation is why a second punctured factor can be discarded.

For i=j the endpoint cohomologies are k and H_i, and the three mixed cohomologies are k, H_i and D_k H_i, respectively. In degree zero the map to W is (a,b)↦a−b and the two endpoint scalars act by their difference on the chosen arrow. Thus H⁰K=k. In every positive degree the projection K→R induces an isomorphism on cohomology: W is nonpositive, and the map onto H⁰W is already surjective. Under this projection each positive target class acts by postcomposing the identity of N_i, hence by the identity on H_i. These observations give zero positive self-maps for the arrow. Also H⁻¹K=0 since H_i²=0, and the kernel in degree zero consists of the equal scalars. For the sphere H_i=k⊕k[−3], the degree −3 part of W gives H⁻²K=k and then the single self-map in degree −1. More generally keep H_i nonnegative with scalar H_i⁰ and allow degrees one and two. Then H⁰K is an extension of k by D H_i¹. The endpoint scalars span the chosen arrow, which maps to the common identity in k, and the positive endpoint action still maps isomorphically onto R in every positive degree. The fiber sequence gives Ext¹ of the arrow equal to D H_i¹, no self-maps in degrees ≥2, and a short exact sequence 0→D H_i²→End⁰→k→0. In particular vanishing of H_i¹ alone suffices for the version of ARC with an arbitrary witness. Vanishing of H_i² ensures the scalar endomorphism needed for the one-dimensional version. This calculation only uses cohomology and the action of identities.

## The finite algebra and its successor

Use the compatible finite windows for U,C,j and the chosen root. Form the three coefficients there with the same maps and take their fiber. After localization the induced diagonal is the local diagonal, dualizing a perfect diagonal commutes with base change, and evaluation at a fixed vertex localizes to evaluation at its image. Thus this finite crossing realizes the specified K itself. In particular the unequal-index L-term above is canceled just once. Adding a shifted copy of the entire crossing would introduce a new unequal-index term. The [direct finite coefficient construction](2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md) supplies these diagonal, root and graph identifications.

Insertion commutes with j and r and induces equivalences onto its image localizations on U and C. Its equivalences on U and C⊗U therefore carry the whole diagram L⊕R→W to its localized version, including the identities specifying the marks. Localizing at the vertex tests in the triangular category localizes the endpoints and extends the crossing bimodule on both sides, by its diagram description. The signed chart thus has the same kind of equivalence onto its image, with compact localization cones. The graph of that equivalence is perfect on the double chart by smoothness. Its singly localized values are perfect as well: evaluation on each finite-window vertex gives a compact local object (apply the localization and the equivalence or its inverse), and the finite window diagonal builds the whole one-sided bimodule from these values. The [general compact adjunction lift after an auxiliary tensor factor](2026-12-05-063438-a-uniform-lift-for-compact-adjunctions-after-exterior-product.md) now gives a genuine successor and returning adjoint; the auxiliary mark has nonpositive self-maps and scalar endomorphisms. This proves the fieldwise ordinary ARC application. The new crossing does not require an unstabilized graph theorem.

For the numerical statement use the [ordinary models of the two squares](2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md). In the rest of the note U,C denote these ordinary windows, π:U→C is the quotient, and ε denotes their compatible source characters. Set H=U×C and T=C⊗U. Define

    s:U→H,           a ↦ (a,πa),
    t:T→H,           c⊗a ↦ (ε(c)a,c ε(a)).

On the finite tilted generators the two direct graph terms are U and C with their left and right actions through the respective projections of t and s. The reversed graph is D_k C, with both actions through the C projections. Indeed j sends the full generator to the punctured generator, inducing π on endomorphisms, and root evaluation selects the source character in each generator with a common shift. Each of the three terms has one unpaired root factor, with that same shift, which a single shift of the target collection absorbs. The difference of the root maps on these generators is therefore the bimodule map

    d:H→D_k C,       (a,c) ↦ (ε(a)−ε(c)) ε.

Up to a common choice of target shift the mixed complex is fib(d). The usual middle-block realization with middle algebra H already gives n²+3n vertices when U and C each have n vertices. One can use a single copy of C for the auxiliary block as follows. Order the blocks U,T,C and use the ordinary lower triangular algebra Γ with entries

    [ U       0     0 ]
    [ H       T     0 ]
    [ D_k C   C     C ].

Here H is a T–U bimodule via t,s, the (3,2) copy of C is a C–T bimodule through the C-component t_C of t, and the (3,1) term uses the quotient π on the right. The only composite to specify sends z⊗h in C⊗_T H to z d(h). It is balanced because d is T–U linear with the indicated actions. All diagonal blocks are split directed, so Γ is a finite directed ordinary algebra.

For the right projectives P_U,P_T,P_C take the map f:P_T→P_C corresponding to 1 in the (3,2) copy of C, and put P'_T=fib(f). The map is T-linear on the two generator blocks via t_C. Maps from P'_T into P_C vanish because precomposition with f identifies End(P_C)=C with Hom(P_T,P_C)=C. Also Hom(P_C,P_T)=0. Applying Hom to the triangle in the two variables now gives REnd(P'_T)≃T by its actual T-action. Maps from P'_T to P_U vanish because both P_T and P_C have zero maps to P_U. Finally

    RHom(P_U,P'_T) = fib(H → D_k C) = fib(d),

because composing with f multiplies by 1 before applying d. Thus P_U and the summands of one shift of P'_T give exactly the two-block dg window, including its bimodule actions. Equivalently, use the strict actions on these complexes and their displayed mixed mapping complex to map the triangular dg category to them; all four Hom comparisons are quasi-isomorphisms.

This full perfect subcategory is admissible. Indeed it is smooth (two smooth endpoint algebras and a perfect crossing) and proper. Restricting Hom from or into any perfect Γ-object gives a proper one-sided module over the subcategory, hence a perfect one by its finite diagonal. These give the right and left adjoints. An endofunctor T₀ on the subcategory with returning left adjoint G₀ can therefore be transported as i T₀ R for the inclusion i with adjoints L⊣i⊣R. Its left adjoint is i G₀ L and its counit on an embedded successor is the old counit. On smooth proper windows all these functors have perfect kernels, by evaluating on finite diagonals. This also works after tensoring with the auxiliary window. It explains how the ordinary block presentation participates in the construction.

If u,c are the dimensions of U,C, the ring Γ has n²+2n vertices and dimension uc+2u+4c. For the [six-vertex rank-109 input](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md) one has n=36, u=11,881 and c=11,880. On this identical input the counts decrease from 2,664 to 1,368 vertices. The [five-vertex rank-100 input](2026-12-08-140113-five-vertices-and-a-single-middle-direct-sum-realize-the-rooted-circle-factor.md) has n=25, u=10,000 and c=9,999. It gives 675 vertices and dimension 100,049,996. These are counts for the ordinary directed algebra before the compact successor is used to form the final ARC algebra. For the subsequent passage from the returned orbit to the module, see [the two square-zero triangles](2026-12-08-201352-two-triangles-from-a-successor-to-an-ordinary-auslander-reiten-witness.md).
