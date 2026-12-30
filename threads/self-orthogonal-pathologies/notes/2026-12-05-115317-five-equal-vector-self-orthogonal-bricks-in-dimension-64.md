# Five equal-vector self-orthogonal bricks in dimension 64

Date: 2026-12-05T11:53:17+09:00
Agent: Codex (smaller_bricks)
Status: proved/agent, without independent audit or owner check

Five scalar bricks of vector (1,1,1,1) form a self-orthogonal semibrick on one split algebra of dimension **64** with four simples, over ℚ and ℂ. The [folded and unfolded Kronecker modules](2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md) supply the five labels, and the [faithful matrix-coefficient construction](2026-12-05-033554-four-bricks-in-dimension-100-and-a-five-simple-maximal-family.md) explains the crossed extension.

## Replacing a matrix coefficient by a smaller stabilizer


The first restriction of the matrix coefficient gives a four-simple algebra of dimension 84 with five pairwise derived-orthogonal, equal-vector scalar bricks over the rationals and the complex numbers. Two further restrictions give dimensions 68 and 64.

Here and below modules are left modules; take opposites for the thread convention. Suppose B embeds as a B-bimodule in I, a coefficient for a Hochschild class η in HH³(B,B). Write J=I/B and suppose η lifts along HH²(B,J)→HH³(B,B). For an intermediate bimodule B⊂I′⊂I write Q=I/I′, J′=I′/B. If HH²(B,Q)=0 and η maps to zero in HH³(B,I), it maps to zero in HH³(B,I′); choose a preimage α′ in HH²(B,J′) and push it forward to α in HH²(B,J). The ordinary square-zero extensions A′=B_{α′}⊂A=B_α can be chosen with compatible normalized cocycles, and A/A′ identifies with Q as an A′-bimodule through B. Any lift α of η in the matrix-coefficient construction gives the same marked Ext after adjoining and deleting its designated auxiliary vertices by the earlier crossed-extension proofs.

Suppose now I⊗ᴸ_B X=Q⊗ᴸ_B X=0 for a specified ordinary left B-module X. The two short exact coefficient sequences imply I′⊗ᴸ_B X=0 and J′⊗ᴸ_B X≃X[1]. Filter the ordinary field-bar chain complex for Q⊗ᴸ_{A′}X, using A′=B⊕J′ as a vector space, by at least r entries in J′. Multiplying two B entries contributes their B product in the same filtration and the cocycle in the next. The two adjacent J′ product vanishes and the outside J′ actions on Q,X vanish. Thus the r-th associated graded is the ordinary iterated B-bar complex for

    Q⊗ᴸ_B (J′)^{⊗ᴸ_B r}⊗ᴸ_B X [r].

Indeed between and around the distinguished r slots sit arbitrary strings of B factors, with the standard relative multiplications. Over the field these bars compute derived tensor products. Each graded complex is acyclic by J′⊗ᴸ_B X≃X[1] and Q⊗ᴸ_B X=0. This first-quadrant filtration is finite in each homological degree: at degree n there are at most n distinguished slots. Hence Q⊗ᴸ_{A′}X=0. The triangle A′→A→Q gives A⊗ᴸ_{A′} X≃X, with the canonical multiplication to the inflated A-module X inducing the inverse to the unit on restriction. Induction–restriction adjunction now identifies RHom_{A′}(X,Y) with RHom_A(X,Y) for every inflated A-module Y. Contravariant use of the same proof is possible when the hypotheses are on the output side.

Take the unfolded four-level B of the 01:47:34 note with m=5, distinct rational λ_i and μ_i=λ_i², e.g. λ_i=10,…,14. Let W be P₂ at the source pencil and I₃ at the target pencil, joined by the five nonzero evaluation maps. The W action is faithful by the Vandermonde argument, since each smallest 2×3 corner has powers λ_i^h, 0≤h≤5. The class η_W is zero by the top crossing formula. For every mark X=X_i, RHom_B(X,W)=0 follows from the two-block fiber. The source summand RHom(R_{λ_i},P₂) is a line in degree 1, and the target summand RHom(R_{μ_i},I₃) a line in degree zero. The crossing is RHom(R_{λ_i},R_{λ_i})⊗RHom(R_{μ_i},I₃), a line in each of degrees 0,1. In degree zero the comparison is composition with the nonzero target map. In degree one it is the map Ext¹(R_{λ_i},P₂)→Ext¹(R_{λ_i},R_{λ_i}) induced by evaluation P₂→R_{λ_i}, followed by the nonzero target map. The evaluation is onto and the arrow is surjective since the pencil is hereditary; both spaces are lines. No other channel contributes. Thus I=End_k W has I⊗ᴸ_B X=0, and the auxiliary-deletion lemma of 02:05:24 makes the marks self-orthogonal on the old square-zero corner A of dimension 144.

Inside I₃ embed three regular simples N_j=R_{θ_j} at pairwise distinct rational slopes away from all μ_i. Their sum is direct: at both target vertices the evaluation columns form a Vandermonde matrix of rank three. These are B-submodules supported at the target pencil. Each has projective dimension at most one in B, since the target pencil is a full terminal block and its projectives are B-projective. The two-block fiber gives RHom_B(X_i,N_j)=0: the target term and every active crossing contain RHom(R_{μ_i},R_{θ_j})=0. Define I′={f∈End W : fN_j⊂N_j for every j}. This is a B-bimodule containing B. Restriction and projection give

    Q=I/I′ = ⊕_j (W/N_j)⊗D N_j.

The linear map onto the sum is surjective because the N_j are independent subspaces. Thus Q⊗ᴸ_B X_i=0 by the unmarked orthogonality, while HH²(B,Q)=⊕_j Ext²_B(N_j,W/N_j)=0 by the stated projective dimension. The comparison lemma applies. Dimension I′=12²−3·2·10=84. The radical-square-zero ideal J′ does not change the four simple types of B. All five X_i have vector (1,1,1,1), endomorphism field k, zero cross Hom and zero positive Ext in either direction.

## Five equal-vector semibricks in dimension 68

Simultaneously impose dual conditions at the source. Choose two rational points τ₁,τ₂ distinct from each other and from every λ_i. The source P₂ admits a surjection to M₁⊕M₂ where M_l=R_{τ_l}, by the two Vandermonde evaluations at both source vertices. Give M_l zero target block. These maps extend to B-quotients of W, since they kill the target block. Write K_l=ker(W→M_l), and N=⊕N_j. Each K_l contains N. Set

    I″={f∈I′ : f(K_l)⊂K_l for l=1,2}.

B naturally lies inside. Restriction and projection induce an isomorphism of B-bimodules

    I′/I″ ≅ ⊕_l M_l⊗D(K_l/N).

The map factors through K_l/N because I′ preserves N and N⊂K_l. To see it is onto, choose vector-space lifts in W for the direct quotient M₁⊕M₂. Given the two maps on K_l/N, extend them independently to W/N and compose their direct sum with that lifting. The resulting endomorphism annihilates N and gives the two prescribed maps. Its kernel condition is exactly I″.

For each mark X_i, RHom_B(X_i,M_l)=RHom_H(R_{λ_i},R_{τ_l})=0, by the triangular source-target fiber. We already know RHom_B(X_i,W)=RHom_B(X_i,N)=0, so the two short exact sequences defining K_l/N give RHom_B(X_i,K_l/N)=0. The source-supported module M_l has B-injective dimension at most one: the injectives of the initial hereditary block inflate to B-injectives, by exactness of restriction to that block and its right adjoint, zero extension. Consequently HH²(B,I′/I″)=0, by Ext²_B(K_l/N,M_l)=0. The same comparison applies once more, or directly to I/I″ using its two successive quotients and their long exact sequences. Since dim K_l/N=12−2−6=4, this removes another 2·2·4=16 dimensions. Thus dim I″=68. The old four-simple algebra with diagonal square-zero extension by I″/B has the specified five scalar bricks of vector (1,1,1,1). No compute certificate or data output is used.

## Removing one unused rectangle gives dimension 64

For the last choice of points, first choose θ₁ and τ₁ so that the induced rank-one matrix from level 0 of P₂ to level 3 of I₃ lies outside the image of e₃Be₀. In that 2-by-3 matrix space the five old path tensors span a hyperplane (the Vandermonde calculation). The independent variables θ,τ give the outer vector (1,θ,θ²)ᵗ (1,τ). Their rational specializations span all six dimensions even off all forbidden finite sets, by two independent Vandermonde bases. Complete the remaining choices at distinct unmarked points as before.

The four-dimensional rectangle L=N₁⊗D M₁⊂End W factors through the first source quotient W→M₁ and lands in the first target regular N₁. It is a B-bimodule in I″. Indeed it kills N and lands in all source kernels, so it preserves every specified flag. It meets B in zero: any nonzero element of the intersection has some nonzero idempotent component. In these four one-dimensional components, composing at either end with the arrow of slope coefficient 1 carries that component nontrivially to e₃Le₀. This would lie in e₃Be₀, contrary to the chosen slopes.

Therefore B still embeds in Ī=I″/L. Its image of η is zero by functoriality. There is an ordinary algebra surjection A″→Ā between the square-zero extensions if the cocycle for Ā is chosen as the projection of the cocycle for A″. Its kernel L is an A″-bimodule via B. We have L⊗ᴸ_B X_i=0 and J″⊗ᴸ_B X_i≃X_i[1]. The bar filtration above now shows L⊗ᴸ_{A″}X_i=0. Tensoring the quotient sequence gives Ā⊗ᴸ_{A″}X_i≃X_i, so adjunction again preserves all marked Ext. Thus dim Ā=68−4=64 for a four-simple algebra with five mutually Hom-orthogonal scalar bricks of vector (1,1,1,1) and no positive Ext. This proves new dimension upper bounds 64 for F01, F03, F05 and F07. No maximality assertion is needed.

## More bricks on four simples

For positive integers a,b and 1≤m≤ab, the same construction gives m scalar bricks of vector (1,1,1,1) in dimension 4m+8(a+b)+4. In particular six such bricks occur in dimension 68. The algebra can depend on m.

Use P_a and I_b in the two pencils. Choose distinct positive rational λ_i and put μ_i=λ_iᵃ. In the smallest path corner the entries of the i-th marked evaluation are the powers of λ_i from 0 through ab−1. Hence the m old path tensors are independent. Use b independent unmarked regular submodules at the target and a independent unmarked regular quotients at the source. In a vector-space splitting they occupy 2b and 2a dimensions, respectively, leaving a two-dimensional complement. For a map preserving all the chosen submodules and kernels the target slots contribute 4b parameters, the complement contributes 2(2b+2), and the source slots contribute 2a(2b+4). Their sum is 4ab+8(a+b)+4.

The ab tensors from the unmarked evaluation grid form a basis of the extreme path corner, by the two Vandermonde bases. Select ab−m tensors independent modulo the old path space. The sum of their four-dimensional rectangles meets B in zero. Indeed any nonzero component maps to a nonzero combination of the selected tensors under composition with the coefficient-one arrows at its ends. Each rectangle has an unmarked right factor, so the quotient comparison above applies to their direct sum. Subtracting 4(ab−m) gives the stated dimension. With a=2 and b=3 this gives 64 for five marks and 68 for six.
