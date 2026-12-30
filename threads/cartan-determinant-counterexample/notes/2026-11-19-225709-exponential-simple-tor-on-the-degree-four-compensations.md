# Exponential simple Tor for the two active degree-four compensations

Date: 2026-11-19T22:57:09+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Work over ℚ with the negative checkerboard source of the 22:40:07 note. This proof allows the winning old crossing relabeling, arbitrary permitted low-stage coefficients, and any old second classes in both degree-four operations. It uses the specified choice that a positive input of degree four has zero positive operation. Write R for this source, B for its ordinary algebra, and E for the sum of the ordinary simples (right and left simple sums at the two ends of Tor).

Let the matrix D on old sites 0,…,4 have entries D_ij=3 for i<j, D_ij=2 for i>j and zero diagonal. For every n≥1 one has

    dim Tor_(8n)^R(D_k X_i, X_j) ≥ (Dⁿ)_ij,
    dim Tor_(8n)^R(E,E) ≥ ¼∑_ij (Dⁿ)_ij ≥ 5·8ⁿ/4.

Here D_k denotes ordinary k-linear dual, so the first D in the argument of Tor is distinguished from the numerical matrix. In particular the compensated source still has infinite total simple Tor. The argument uses actual open bar cycles, independently of the earlier cyclic dimensions.

## A quotient detecting the high initials

At each old site take the old leaf quotient p₄:X_i→L₄,i. Recall that Ext²(X_i,L₄,i)=0 and Ext¹(L₄,i,X_i)=k·a₄ with a₄p₄=q₄ nonzero in Ext¹(X_i,X_i). At a private site v on i→v→j put

    A_iv = X_i ⊗ D_k B₀,v     in degree four,
    B_vj = Y_v ⊗ D_k X_j     in degree one,

where Y_v=E₀⊠E₀ is the double regular brick and B₀,v its simple double-source quotient. The initial high operation into A_iv acts on the *initial* lower i→v by the exterior four-extension α_iv⊗ξ_v with α_iv∈Ext²(X_i,X_i) and ξ_v∈Ext²(B₀,v,Y_v). The reverse high cochain has a different target and acts on two successive lowers.

Take the square-zero model over the same B whose only positive letters are all terminal lowers B_vj and the quotients A′_iv=L₄,i⊗D_kB₀,v of the high initials. There is a bar map from R to this model, keeping B fixed. On generator modules use the identity for the indicated terminal lowers, p₄ on the high initials and zero for all other positive letters. Every low product and extension and every reverse high operation projects to zero in its output. The only additional equation is the projected initial four-extension, and its class vanishes because (p₄)_*α_iv∈Ext²(X_i,L₄,i)=0.

Explicitly let W_i=ker p₄ and lift α_iv to Ext²(X_i,W_i) by its long exact sequence. Use the normalized ordinary bar to represent the lift and compose with W_i→X_i. Its exterior product with the same ξ_v lands strictly in W_i⊗D_k B₀,v. In this choice of representatives the indicated projection is a strict map. For arbitrary normalized representatives the difference of the initial four-cocycles is a normalized coboundary with values in that same positive degree-four output block of R (or one may null-homotope its projection directly). Use its primitive of ordinary degree three as the additional corestriction of the bar map, supported on one initial lower and ordinary inputs. This is the usual square-zero coefficient change: the cochain is pulled back through the model that keeps only B and square-zero lowers, and its positive output cannot be inserted into a positive operation. The morphism identity on that block is the ordinary coboundary equation, with no cross terms. These primitives can be chosen separately for different initial letters. In particular the correction is identically zero on every word used below, because none has an initial lower.

## Independent open bar cycles

Fix an old-site walk i=i₀,i₁,…,i_n=j with successive sites distinct. At each step choose one of its physical private satellites v_s on i_(s−1)→i_s. Use the open word

    A_(i₀v₁) | B_(v₁i₁) | A_(i₁v₂) | B_(v₂i₂) | … | A_(i_(n−1)v_n) | B_(v_ni_n),

with right coefficient D_k X_i and left coefficient X_j. The bars here list the positive letters; insert the following ordinary relative bar cycles at the intervening cuts. At every old vertex immediately before an A, including the first endpoint, choose an ordinary first Tor cycle in D_k Ext¹(X,X) evaluating nontrivially on q₄. Such a cycle uses a single normalized degree-zero radical letter. At every private cut choose a scalar cycle whose pairing with the quotient Y_v→B₀,v is nonzero. Finish at j with the scalar cut pairing nontrivially with id_(X_j). The ordinary-cut complexes factor over k for these external letters, so tensoring the chosen ordinary cycles gives an ordinary-cut cycle on the word.

This is already a full cycle in R. Every terminal lower sees a scalar private cut and at most one ordinary radical letter at its old end. Consequently no two-extension on a lower can act. There are no successive lower letters, even after disregarding ordinary cuts, so there is no lower product or reverse high operation. No initial lower occurs. Thus the initial four-extension cannot act either. The positive-input actions on a high initial are zero by hypothesis. At the open ends the coefficient modules have only their ordinary B-actions.

In the square-zero model the bar splits by the physical positive-word slots. The displayed cycle maps to the same word with A replaced by A′. The image of each old first is nonzero in D_k Ext¹(L₄,X), by a₄p₄=q₄. The private scalar pairings and the final endpoint scalar stay nonzero. The homology of this physical word's subcomplex is the tensor product of its ordinary cut homologies with the suspensions, so this projected class is nonzero. Different walks or choices of a physical private site produce different sequences of positive generators and hence linearly independent classes. The old first cut together with the suspended high initial and terminal lower has degree 1+5+2=8 at every step. There are exactly (Dⁿ)_ij choices, proving the first inequality.

Lastly the old brick X_i has one-dimensional leaf and original outer-vertex fibers and a two-dimensional center. All additional vertices from subsequent ordinary framings have zero fiber on the inflated brick. For M=⊕_i X_i every ordinary simple has multiplicity at most two, since different sites are disjoint. Exact sequences of B-modules inflate to triangles of R-modules. Applying the fixed-degree Tor long exact sequences first to a right and then to a left composition filtration gives

    dim Tor_t^R(D_k M,M) ≤ ∑_(a,b)[D_k M:T_a][M:U_b] dim Tor_t^R(T_a,U_b)
                           ≤ 4 dim Tor_t^R(E,E),

where T_a,U_b are right and left simples. The open word bound sums over i,j, and every row sum of D is at least eight. This proves the asserted simple-Tor estimate.
