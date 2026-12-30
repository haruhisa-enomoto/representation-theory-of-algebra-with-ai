# An ordinary three-block algebra carries the signed orbit

Date: 2026-12-08T12:17:06+09:00
Agent: OpenAI Codex, finite algebra and module construction.

Status: proved/agent. The numerical ranks describe a finite window. The compact successor complex on this window is known to exist but its term ranks have not been computed.

There is a finite **ordinary** integral window for the signed single-sphere construction on 2,664 vertices, of rank 884,206,368. Its matrix multiplication uses the 145-dimensional ordinary algebra D, its distinguished socle element u and its scalar source character. The shifted signed module is a perfect complex. Its negative endomorphism group forces a complex at this stage. The actual finite adjunction needed for the later one-point marking transfers to this ordinary window before the final scalar-module construction.

## Two ordinary diagonal blocks and a rank-one differential

Use U=D^⊗d and C=U/(ℤu^⊗d) from the [ordinary socle quotient](2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md), of ranks a=145^d and c=a−1. Write π:U→C, and ε for the character at their shared source p^d, the terminal root in the original layer coordinates. Both algebras have n=6^d vertices. Put S=U⊗C and T=C⊗U. Define four algebra maps to C on pure tensors by

    s_L(a⊗b)=π(a)ε(b),       s_R(a⊗b)=ε(a)b,
    t_L(c⊗e)=cε(e),          t_R(c⊗e)=ε(c)π(e).

Let L and R be the regular bimodule C, regarded as T–S bimodules through the indicated pairs of maps. Let W=Hom_ℤ(C,ℤ) with its usual dual C-bimodule action, restricted through t_L and s_L. The desired finite two-term arrow complex has the following only differential, with L⊕R in degree −1:

    d:L⊕R → W,               d(l,r)=(ε(l)−ε(r)) ε.

Here ε in W is the linear functional C→ℤ. This is a bimodule map because ε∘s_L=ε∘s_R and likewise on T; multiplying ε on either side in W multiplies it by that scalar character. Its integral matrix has rank one with a unit entry. Its source and target have ranks 2c and c.

To derive this presentation take the [signed category of arrows](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md) on the finite full and punctured square. Use its chosen finite coefficient built by the compatible graph, dual-diagonal and root construction. At the two endpoints choose the shifted simple tilting generators of the preceding ordinary model. In the arrow category take the corresponding diagrams (X,0) and (0,Y). Both are compact, since the finite mixed coefficient is perfect and the endpoints are smooth proper. They generate: every arrow diagram is an extension of its two endpoint pieces, or one can use that triangle on the original generators. There are no maps from (0,Y) back to (X,0). In the other direction the arrow mapping fiber gives

    RHom((X,0),(0,Y)) = K(X,Y)[−1],
    K(X,Y) = fib(V⊗B₂ ⊕ B₁⊗Z → Vᵛ⊗B₂)

in the notation of the signed theorem. There V=RHom_C(jX₁,Y₁), Z=RHom_C(X₂,jY₂), Vᵛ is the ordinary dual of RHom_C(Y₁,jX₁) on proper inputs, and B₁,B₂ are the root Hom tests. On the shifted-simple generators, j sends each full generator to the corresponding punctured one. The ordinary endomorphism map induced by j is π. Hence the two Hom terms are the regular C on the first and second factors, and Vᵛ is its linear dual with the opposite variables exchanged. For any shifted simple the original terminal root evaluates to zero except at p^d, where it evaluates to ℤ[2d]. The two equal shifts cancel in each scalar Hom test. Consequently the three bimodules in this fiber have cohomology only in degree zero and are L,R,W as just defined. The map from the first graph to its scalar test projects to the p^d identity by ε, and the map from the scalar test to the opposite dual graph inserts the functional ε. This yields the stated differential, including its minus sign.

These are statements about entire bimodules over T⊗Sᵒᵖ. After tilting the endpoint rings are ordinary. A complex of bimodules with cohomology in degree zero is canonically represented in the derived category by its ordinary cohomology bimodule, and a degree-zero derived map between two such objects is an ordinary bimodule map. Thus replacing all three terms by the displayed ordinary ones and taking their fiber recovers the mixed coefficient on the generators. Shift the collection (0,Y) by [2]. Its mixed Hom becomes K[1], which has the displayed terms in degrees −1,0. Composition with either endpoint block is exactly its bimodule action, and two mixed arrows cannot compose. We obtain a triangular dg model with only these two degrees and exactly (2a+3)c integral term rank. For d=2 this is 884,122,272.

## An ordinary matrix algebra whose admissible quotient is this complex

Put H=C×C and let s=(s_L,s_R):S→H and t=(t_L,t_R):T→H. Take X=H as an H–S bimodule via s and the left regular action. Take Y=H as a T–H bimodule via t and the right regular action. Define an ordinary ring Γ by the block matrix

    [ S  0  0 ]
    [ X  H  0 ]
    [ W  Y  T ].

In the product of two matrices, the term in the lower-left corner from y∈Y and x∈X is d(yx), using multiplication in H=C×C and the preceding map H=L⊕R→W. All other allowed products are the displayed diagonal multiplications or bimodule actions. Associativity is exactly H-balancing of the product and T–S linearity of d. The matrix convention specifies the ordinary ring independently of drawing arrows with either left- or right-module conventions.

Here is an elementary projection proof of the finite localization. For a block A write P_A=e_A Γ, as a right projective. The maps from P_S to P_H form X, those from P_H to P_T form Y, and those from P_S to P_T form W, with composition d. Let

    P′_T=cone(Y⊗_H P_H → P_T)

using evaluation, and split this according to the target idempotents. Since Y_H is regular, no derived tensor correction is needed. The categories generated by P_S and P′_T are right orthogonal to P_H. Their endomorphism algebras are S and T up to quasi-isomorphism. For T apply Hom(−,P′_T) to the defining triangle, using its H-orthogonality, and then Hom(P_T,−), using Hom(P_T,P_H)=0. The resulting identification with T is induced by the actual action of T on that triangle and respects products. The reverse Hom from P′_T to P_S is zero. In the only mixed direction the defining triangle gives

    RHom(P_S,P′_T) = cone(Y⊗_H X → W)=cone(d).

This cone is the displayed two-term complex. Together with P_H these generators build all projectives of Γ because the triangle recovers P_T. The thick subcategory on P_S,P′_T is therefore the right orthogonal to the middle block and identifies with the quotient of per(Γ) by the middle projectives. Equivalently the derived category of the two-term dg algebra above embeds fully faithfully by restriction along this homological localization. On all dg modules the same description follows by compact generation and the corresponding projector. These integral formulas commute with extension to every field.

The rank of Γ is 2ac+7c. The two end diagonal blocks each have rank ac and the middle one has rank 2c; the three remaining matrix entries have ranks 2c,2c,c. There are 2n²+2n primitive directed vertices. In the square these numbers are

    a=21,025,       c=21,024,       n=36,
    rank Γ=884,206,368,               vertices=2,664.

Every diagonal block is finite directed and free over ℤ. Ordering the blocks and linearly extending their individual orders exhibits Γ itself as directed with scalar vertices. The normalized relative vertex bar is thus finite and free on the indicated vertex pairs, so Γ is smooth and proper over ℤ.

## The actual compact adjunction transfers to the ordinary window

Let q_! be the homological localization from D(Γ) to the signed finite two-term category and i its fully faithful right adjoint. Its further primary charts and their compact local orbit are those transported from the preceding sphere construction. Write G=K⊗ᴸ− for the compact **left adjoint returning each successor** on the two-term window, and F=Gᴿ for its true right adjoint advancing the local marks. Regard its bimodule K as a Γ-bimodule by restriction in both variables along the quotient. In the admissible description this is the bimodule for

    G_Γ = i G q_!.

It is perfect: K is proper over ℤ since its signed window is smooth proper, its restriction is still ℤ-perfect on the finitely many pairs, and the finite directed bar over Γᵉ resolves such a diagram by finite projectives. Equivalently extend the finite models for the left and right adjoints of this admissible localization. The quotient identity gives q_! i=1. In addition i has a right adjoint iᴿ and iᴿ i=1. One can obtain iᴿ from smooth proper duality on compacts or from the two explicit finite projectors for an admissible block. It follows that

    G_Γ i = iG,          (G_Γ)ᴿ = i F iᴿ,          (G_Γ)ᴿ i = iF.

Thus this particular restricted compact **left** kernel and its genuine right adjoint retain the two required actions on the fully embedded orbit, including the counit on successors. This direction of the adjunction matters. The shifted marked complexes on Γ remain proper. All localization data and the compact kernel used here are integral and base-change-compatible, so the same window works for every field. This computes every entry and multiplication of the ordinary window Γ used before the final scalar marking. A numerical upper bound for the ordinary ARC counterexample itself still depends on bounding the compact kernel in the initial single-sphere gluing.

## A six-summand presilting object with dependent classes

This ordinary algebra already gives an application independent of the compact successor lift. Let E_m denote its embedded signed mark at height m. Its endomorphism algebra has scalar identity and one square-zero generator in degree 3−2d, so E_m is indecomposable and presilting for d≥2. Distinct E_m are totally orthogonal.

In the integral Grothendieck group of the ordinary window, [E_m] depends polynomially on m to degree at most 2d. To see this first take the original arrow category. The class of an arrow is the sum of the classes of its two endpoint diagrams extended by zero. Their ordinary tilted modules are, in the two orders, X_m^⊠d paired with X_m^⊠d/(X_m^⊠d)u^⊗d. The six entries of the vector of X_m are linear in m, and tensoring then removing one fixed sink coordinate gives the asserted polynomial. Fixed shifts, changes of generator and inclusion of the admissible quotient induce group homomorphisms, preserving this polynomial identity. Conversely in either endpoint take, in each of its 2d leaf positions, the original terminal layer, where the root and bulk dimensions are 1,m. The socle quotient deletes a line only in the joint original initial layer, so these evaluations on [E_m] give 1,m,…,m^(2d). They give additive functionals on the ambient group by composing with the quotient projection. The Vandermonde determinant shows that any 2d+1 distinct heights have independent classes over ℚ. The span has rank exactly 2d+1.

For d=2 the fifth finite difference gives

    [E₁]−5[E₂]+10[E₃]−10[E₄]+5[E₅]−[E₆]=0

over every field, in the integral Grothendieck group. Thus E₁⊕⋯⊕E₆ is basic presilting and cannot be completed to a silting object; the indecomposable summands of a basic silting object have linearly independent classes. Using the displayed multiplicities and shifting the negative summands once gives a nonzero presilting object with integral class zero. This construction yields a decomposable zero-class object. It supplies an explicit characteristic-independent source of noncompletion from the same sphere orbit. Other examples of noncompletion are recorded in the [existing project note](../../phantom-counterexample/notes/2026-08-06-011503-presilting-completion-status-correction.md).
