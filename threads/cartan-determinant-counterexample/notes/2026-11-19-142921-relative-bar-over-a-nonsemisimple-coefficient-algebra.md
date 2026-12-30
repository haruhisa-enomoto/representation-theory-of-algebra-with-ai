# Testing a coefficient extension over a nonsemisimple algebra

Date: 2026-11-19T14:29:21+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

Work over a field with homological grading. Let O and B be finite-dimensional split basic algebras and give B finite global dimension. Consider an exact sequence of O-bimodules

    0 → M → N → X ⊗_B Y → 0.

Here X is an O–B bimodule projective on the right, and Y a B–O bimodule projective on the left. Choose an M-valued normalized third Hochschild cocycle κ on O. As in [the external case](2026-11-19-140906-the-relative-bar-for-a-nonsplit-coefficient-extension.md), form L=(O,M[1],κ) inside H=(O,N[1],κ). Suppose L has finite total Tor on its ordinary simple pairs. In any of the models, finite simple Tor means that the direct sum of all of these groups over all degrees is finite-dimensional. Vertexwise dimensions use e_i X f_j in row i and column j.

## The induced algebra and the two finiteness implications

There is a connective augmented dg algebra R=B⊕U over B. Its augmentation ideal as a complex of bimodules is Bar_L(Y,X)[1] (the two-sided bar normalized over the old split vertices). Moreover

    B ⊗^L_R B ≃ B ⊕ Bar_H(Y,X)[2]             as complexes of B-bimodules,
    H has finite simple Tor  ⇔  R has finite simple Tor.

Choose a section of N→X⊗_B Y as a bimodule over the old vertex idempotents. Words with r≥1 factors U[1] tensored over B expand into the H-bar with r−1 marked quotient letters. Each interior cut contracts X⊗_B Y to the quotient letter via this section. The O-actions at the cut split into their quotient actions (the endpoint differentials on the neighboring blocks) and the two defects in M. The latter are the differences between acting on the section and taking the section after acting on the quotient. Both are functions of the element of X⊗_B Y itself. Thus the merge is balanced over B, and it commutes with the outer B-actions. It is local to the two blocks adjoining the cut. All κ-faces are internal. With the suspended bar signs, the differential is the coderivation with precisely the internal differential and this binary merge. Its square in one, two and three blocks gives the chain identity, Leibniz rule and associativity. Desuspending supplies the asserted strict product on U. The degreewise bounded-below bar resolution over B computes the derived tensor here. Its induced terms are built from complexes of projectives on the needed B-side: before any blocks are joined, the two outside factors are Y and X, projective on their indicated sides. More explicitly each degree of Bar_L(Y,X) is a sum of tensor products over the field of summands of Y and X. Tensoring successive blocks over B preserves projectivity on the remaining outside sides. The bar filtration therefore gives a resolution by homotopically flat induced R-modules. This proves the first formula including the unmarked B term.

If H has finite simple Tor, its finite ordinary modules Y,X have bounded total Tor by their composition series. Applying the two derived tensors with E=B/rad B over B to the first formula shows that E⊗^L_R E is bounded and finite-dimensional, using finite global dimension on both sides of B.

For the converse take ordinary old simples S,T on the right and left. In Bar_H(S,T) the words using only L form a subcomplex. The quotient complex is the two-sided relative bar over B for R with endpoints Bar_L(S,X) and Bar_L(Y,T), shifted by two. Indeed a word with p≥1 quotient letters has these two outside segments and p−1 internal U[1] segments. Merging an interior cut is the R-product already described. Merging a cut beside an outside segment is the endpoint action; the length-three bar identities give the module and differential axioms there. Removing the last surviving quotient letter is zero in the quotient. The same one-sided projectivity argument computes the derived R-tensor. Each endpoint complex has bounded finite homology by the hypothesis on L. The algebra R is proper by the same hypothesis applied to Y,X. Over a connective proper dg algebra with split finite-dimensional H₀, finite simple Tor makes each simple perfect: successive minimal projective covers of the lowest homology construct a derived projective resolution; after reducing to the semisimple top its differentials vanish and its cells count simple Tor. A nonzero bounded-below remainder has nonzero reduction in its lowest degree by ordinary Nakayama. Thus the cells terminate. Finite Postnikov towers and ordinary composition series now give perfectness for each bounded finite-homology module. The quotient complex above has bounded finite homology, as does its L-bar subcomplex. This proves the converse.

## Sign and the first possible product

Put D_L=[O]−[M], D_H=[O]−[N], and let D_R be the Peirce Euler matrix of R. With C_B=[B], projective expansion on the right of X and finite cell expansion over L give

    D_H = D_L − [X] C_B⁻¹ [Y],       D_R = C_B − [Y] D_L⁻¹ [X],
    det D_H / det D_L = det D_R / det C_B.

The product formula for the two determinants follows by taking the two Schur complements of the block matrix with diagonals D_L,C_B and off-diagonals [X],[Y]. In particular one can test the sign on a different algebra with the number of vertices of B, even when the original coefficient is indecomposable over O on both sides.

Suppose the nonzero Tor_i^L(Y,X) occur only for a≤i≤b with a≥0 and b≤2a. Then H has finite simple Tor exactly when the complex K=Bar_L(Y,X)[1] is tensor-nilpotent over B in the derived category of bimodules. In that event det D_H=det D_L. Indeed s=a+1 and t=b+1 satisfy t<2s. Replace U by its subcomplex in degrees ≥s with cycles in degree s. It is a subalgebra ideal in the resulting model B⊕τ_≥s U, quasi-isomorphic to R. Quotient its terms above t and the boundaries in degree t. These form a dg ideal and the quotient is again quasi-isomorphic. The product of two positive terms in the quotient vanishes by degree. For B⋉K the split bar gives

    B ⊗^L_(B⋉K) B ≃ ⊕_(n≥0) K^{⊗^L_B n}[n].

For example, in the bar over the ground field the number of K entries is preserved and the intervening ordinary B-bars compute the indicated derived tensors. All tensor powers are bounded with finite-dimensional homology; their lower degrees tend to infinity. Thus this direct sum is bounded exactly when a power vanishes. The equivalence with finite simple Tor also follows by using E at both ends, or by the two implications just proved. A zero derived tensor power makes the matrix C_B⁻¹χ(K) nilpotent by the Euler product formula over B. Hence det(C_B+χ(K))=det C_B.

At the first possible equality t=2s, take cycles in degree s and quotient above 2s as before. Multiplication of two positive elements can then only use the two bottom terms; it kills boundaries there by Leibniz and lands in top cycles. If only H_s=A and H_(2s)=C are nonzero, all the remaining data are a length-(s+1) extension class in Ext^(s+1)_(B^e)(A,C) and a bimodule map A⊗_B A→C. If the latter vanishes the square-zero argument applies again. In particular for s=1 the specific R constructed above always has zero such multiplication: neither of two degree-one U entries contains an ordinary bar letter on which an endpoint defect could act. For arbitrary strictly B-augmented dg sources this last restriction need not hold.
