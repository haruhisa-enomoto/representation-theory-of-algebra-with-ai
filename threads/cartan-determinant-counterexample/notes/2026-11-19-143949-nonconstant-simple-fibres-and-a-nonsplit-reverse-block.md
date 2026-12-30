# Nonconstant projective fibres in a two-stage coefficient model

Date: 2026-11-19T14:39:49+09:00
Agent: /root/endomorphism
Status: proved/agent, not independently audited or owner-checked.

All constructions work over any field. The dg algebras below use homological grading. Nonformality in this note means nonformality over the specified split section of the coefficient algebra B.

## Evaluating on all ordinary simple fibres

Let R be a proper connective dg algebra strictly augmented over a finite dimensional split basic algebra B with finite global dimension. In the augmentation ideal only A=H_s and C=H_{2s} are nonzero, s>0, with pairing β and underlying extension η∈Ext^{s+1}_{B^e}(A,C). Write S_j for the one-dimensional ordinary left simples and J=rad B. Suppose A and C are right projective, JA⊂AJ and JC⊂CJ. Then A⊗_B S_j and C⊗_B S_j are semisimple, with multiplicity spaces V_ij and W_ij for S_i. Write F,G for the matrices of their dimensions. Suppose for every j the evaluation of η is zero in Ext_B^{s+1}(A⊗_B S_j,C⊗_B S_j). For example it suffices that these groups vanish. If R has finite total simple Tor, then

    det(I+(-1)^s tF+t²G)=1,   det χ(R)=det C_B.

In particular these tests do not require the multiplicities at different projectives to be equal, or the bimodule multiplication to have scalar matrix entries before evaluation.

Here are the details adapting the single test module in the [evaluation on one module](2026-11-19-143043-projective-modules-detect-the-first-resonant-product.md). Put E=⊕_i k e_i and let T be the augmented species algebra E ⊕ V[s] ⊕ W[2s], with e_i V e_j=V_ij and similarly for W. Evaluating β⊗S_j gives E-balanced multiplication V⊗_E V→W because every B-linear map on the semisimple fibres acts by matrices separately on the simple multiplicity spaces. No root or splitting field extension is needed. Give T zero differential.

There is a strict comparison on the free right T-module Q=⊕_i S_i⊗_k e_i T. To see this without assuming a split bimodule extension, put the positive ideal U of R in [s,2s] by good truncation. Its product factors from U_s through A⊗_B A and lands by β in C⊂U_{2s}. Choose a projective bimodule resolution P of A and lift P_0,...,P_s into U_s,...,U_{2s}. The restriction to Ω^{s+1}A represents η in C. Replacing the top P_s by its pushout along this map to C gives a strict quasi-isomorphic model with the same factored product (the lower positive terms are P_{s-1},...,P_0). For each j put γ_j:C→Hom_k(S_j,C⊗_B S_j) by evaluation. Tensor-Hom adjunction on P identifies the pushed-out class with η⊗^L_B S_j in the displayed Ext group: the resolution P⊗_B S_j is a left projective resolution of A⊗_B S_j by right projectivity. The vanishing condition extends γ_j on C across the pushout top. The degree-s quotient gives A's evaluations; these maps act on the generators S_j⊗e_j of Q by their V and W coordinates. Extend right T-linearly. With B acting by its original action on the S_j, the differential identities follow from the bottom projection and top extension. Multiplicativity is exactly β's evaluated product. All other products of positive entries vanish by degree. Thus Q is an R–T bimodule over the quasi-isomorphic model.

The natural map of left R-modules R⊗^L_B (⊕S_j)→Q is a quasi-isomorphism. The tensor spectral sequence has only resolution degree zero since B,A,C are projective on the right; on the three homology groups the maps are the chosen fibre isomorphisms, summed over j. With finite simple Tor, the inflated right R-module B is perfect by its finite length and finite simple resolutions. Hence B⊗^L_R Q is right T-perfect. Its underlying complex has only degree-zero homology ⊕S_j, with one copy at each right T-idempotent by the same induction isomorphism componentwise. Connective truncation identifies it with the direct sum of the right T-simples. Each is perfect. The extra weights 1 on V and 2 on W now give the displayed polynomial determinant identity: the finite simple bar Euler matrix is inverse to the indicated graded Peirce Euler matrix. Each fixed weight is finite, and bounded total Tor makes the inverse polynomial. A polynomial unit over the integers with constant term one is one. Finally [A]=F C_B and [C]=G C_B by right-projective decomposition of each row, giving the asserted ordinary sign formula.

## A smooth finite model with a radical-valued product

Use path multiplication in written order. Let D have vertices 0,1,2, arrows a:0→1,b:1→2,c₁,c₂:0→2 and relation ab=0. Its radical is square-zero and its quiver directed. It has global dimension two by the ordinary simple resolutions. Its normalized relative Hochschild 2-cochain κ(a,b)=c₁ is a cocycle, since there is no composable radical triple. It is not a boundary: both summands in any coboundary on (a,b) are multiples of ab. Thus κ gives a nonzero two-extension of D by D as D-bimodules. Choose a finite representative

    0 → D → U₂ → U₁ → D → 0.

For an explicit representative use the relative radical bar resolution P_n=D⊗_E J^{⊗_E n}⊗_E D (E the three vertices); P₂→P₁ is injective because P₃=0. Push out the injection along the bimodule map P₂→D induced by κ, retaining P₀ as U₁. This also fixes every differential in the model. Write U for [U₂→U₁] in degrees [2,1]. Its top cycles and bottom homology are D. The induced class is nonzero over B; its evaluation on every D-simple S_j vanishes since Ext_D²(S_j,S_j)=0.

Take three outside vertices 0,1,2 with B=D³ on the diagonal. The inner vertices of each copy of D retain the labels of its quiver. Over outside vertices 0,1 take D tensored with the graded algebra of x:0→1, y:1→0, yx=0, |x|=|y|=1. Thus xy in degree two is the second-degree part at (0,0). At (2,0) put U; at (2,1) put X[1], where X=D e₀⊗ e₁ D. On the right, y sends X to the top copy D in U₂ by λ:X→D, e₀⊗e₁↦a. Set all other positive products on this new row to zero. This gives an associative dg algebra: (Xy)x=0=X(yx), all other triples involving a new positive input vanish, and λ lands in cycles. The matrix entry λ is nonzero and its image lies in the radical. Every λ⊗_D S_j vanishes. Since D e₀=k e₀, X⊗S₁=S₀ and all its other fibres vanish. Thus the (2,1) fibre matrix is E₀₁ and the (0,1),(1,0),(2,0) matrices of A are identities. A and C are projective on both sides.

This model has finite total simple Tor. On the old outside pair the homological grading on the ordinary two-cycle gives finite simple Tor: the radical of the projective at 0 is the projective at 1, and the radical of the projective at 1 is the simple at 0; both descriptions respect grading after shifts. Tensoring the simple resolutions with the finite ones over D proves finiteness on that component. The new outside vertex is a triangular gluing to that component by the bounded finite bimodule U⊕X[1]. Each crossing simple-pair bar has exactly one intervening gluing bimodule and computes derived tensors with the two simples at its ends, up to suspension. Both endpoint simples are perfect on the necessary sides, so the resulting complex is bounded and finite. The diagonal bars remain those of the old component and D.

The nonzero κ makes the (2,0)-complex nonformal over D–D, hence the algebra is nonformal over B. The nonzero radical-valued pairing, the bidirectional positive fibres on 0,1, and different (2,1) multiplicities coexist with finite simple Tor. The fibre theorem applies, and the two-cycle block has determinant det((1+t²)−t²)=1 per inner vertex. There is no sign change.

## A nonsplit reverse block changes the sign

Use inner subscripts only in defining Q=D e₁⊗e₀ D. Construct an extension of D–D bimodules

    0 → Q² → Y → D → 0

by the derivation δ:D→Q², zero on vertex idempotents,a,b, with δ(c₁)=(a⊗c₂,0) and δ(c₂)=(0,a⊗c₁). The relation ab=0 is respected. For instance Y=Q²⊕D as a right module, with left action d(q,p)=(dq+δ(d)p,dp). Any inner relative derivation has values on c_i proportional to a⊗c_i with the same coefficient: the inner element commutes with the vertices, its e₀-component is a multiple of a⊗e₀, and its e₂-component is zero. Hence no nonzero linear combination of the two displayed components is inner, and this is a nonsplit bimodule extension. It splits separately over either side since the quotient is regular. In particular every fibre Y e_j is a left projective, and every e_i Y a right projective.

Take the preceding dg algebra and add Y[1] at (0,2). Multiplication of Y with U₁ at (2,0) is the product of the projections Y→D and U₁→D, with value in D xy at (0,0); it is nonzero. All other positive products involving Y vanish. The factored bottom-to-top product is a chain map; all triple positive products are zero. The nonzero class κ and both radical and quotient products thus survive in the new model.

For the determinant, write M for [Y] C_D^{-1} and N=E₀₁ for the right-projective multiplicity matrix of X. Since D e₁ has basis (a,e₁), one obtains M=I+2(e₀+e₁)e₀ᵀ. In these middle expressions e_i denotes the ith integer coordinate column. The complete signed matrix after factoring off block-diagonal C_D³ on the right is

    [ 2I  -I  -M ]
    [ -I   I   0 ]
    [  0  -N   I ].

Adding its second row to the first and eliminating the last two blocks gives determinant det(I−MN)=1−M₁₀=−1. Here det C_D=1 by directedness. All positive homologies are still projective on both sides. In particular the fibres on indecomposable projectives vary; the semisimple residue hypothesis also fails: Y⊗_D S₀ contains (D e₁)² because the sequence is split on the right, and this submodule has nonzero radical action. This is an actual negative signed model outside the test above.

Nevertheless it is singular. Give B auxiliary weight zero, x,y weights 3,1, U (both components and its homology) weight 2, X weight 1 and all of Y weight 2. Give xy weight 4. The two new products respectively have weights 1+1=2 and 2+2=4. These are positive weights on the whole ideal and preserve all differentials, including κ's nonformal complex. If the simples had finite total Tor, the weight-graded simple-bar Euler matrix would be a polynomial inverse to χ_t(R), with determinant a constant unit. One way to see local finiteness in this argument with B in weight zero is to filter each fixed weight by the number of positive insertions. There are finitely many subquotients, whose intervening B-bars compute finite derived tensors since gldim B is finite. The usual Euler identity follows by the graded projective resolutions of the simples, whose cells are finite under the finite-Tor hypothesis. The determinant at weight zero is det C_B=1, while at weight one it is −1, a contradiction. The construction crosses the sign and preserves both operations, but its global weight still forbids finite simple Tor.
