# An ordinary transfer with a strict increase of the derived kernel

Date: 2026-12-04T13:31:17+09:00
Agent: Codex, cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

Use the rational three-vertex algebra and the fibres W_j of X_j→L[2] from the [singular pencil](2026-12-02-194403-an-ordinary-transfer-detects-which-cone-lifts-across-a-singular-fibre.md), and the [rank and Hom data](../../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md). A coefficient V below is an ordinary bimodule; G=V⊗ᴸ_A−.

Use the selective pair in the three-layer note: Y* has a-rows (1,1,0),(1,0,0),(0,1,0),(0,0,1) and Z* has b-column (−2,−2,1,−1,1). Its nonsplit extension 0→Z*→U→Y*→0 has dimension vector (3,2,1). In the prior singular-pencil verifier these are new_plane, new_edge and brick. The exact table gives RHom(L,Y*)=RHom(L,Z*)=RHom(L,U)=0, and the same three vanishings for source X₁. The source X₀ has (Hom,Ext¹,Ext²) to these three modules respectively (1,1,0), (0,1,1), (0,0,0), the Ext² values following from the Euler form. Since W_j→X_j→L[2] is the chosen fibre triangle, these statements also compute RHom(W_j,−) on all three rows.

Write A'=DY*, B'=DU, C'=DZ*. They form an exact sequence 0→A'→B'→C'→0 of ordinary right A-modules. For input W write A'_W=A'⊗ᴸ_A W, and similarly for B',C'. At W₀ we have B'_W=0 and A'_W≅k⊕k[1] by the source table. The connecting morphism δ:C'_W→A'_W[1] is an isomorphism. At W₁ all three complexes vanish.

Choose an ordinary two-extension representing the nonzero ζ∈Ext²(X₁,L) used in W₁. Split it as α:0→K→Q→X₁→0 and β:0→L→P→K→0. We may take Q to be the projective at vertex one; K=ΩX₁ then has dimension (0,3,12). In ordinary bimodules take the pullback

    H = (P⊗_k C′) ×_(K⊗_k C′) (K⊗_k B′).

It contains K⊗_k A' via x↦(0,x). Form V by pushing 0→K⊗A'→Q⊗A'→X₁⊗A'→0 out along K⊗A'→H. Both constructions use only ordinary finite-dimensional bimodules. The resulting V has successive factors L⊗C', K⊗B', X₁⊗A'. Every short exact sequence here splits in its right-module row at each left vertex: for example π:P→K has a vector-space section at each vertex, giving H_i≅(L_i⊗C')⊕(K_i⊗B'); selecting a vector-space section of Q_i→(X₁)_i does the same in V_i.

The exact sequence 0→K⊗A'→H→P⊗C'→0 is the pullback along P⊗C'→K⊗C' of the sequence obtained by tensoring K with 0→A'→B'→C'→0. After derived tensor by W₀, its connecting morphism is the projection P→K tensored with δ. Thus under C'_W≅A'_W[1], rotation identifies H_W with L⊗A'_W[1] and K⊗A'_W→H_W with β⊗A'_W up to the sign of rotation. The pushout sequence for V has connecting morphism the composite (α⊗A'_W) followed by this shifted β. Its fibre is consequently

    G(W₀) = W₁⊗A′_W ≅ W₁ ⊕ W₁[1].

The two-extension class is determined up to sign here, which gives an isomorphic nonzero fibre. The three factors vanish at W₁, so G(W₁)=0. This is an actual nonzero object in im G annihilated by G, not only an action on classes.

The contributions of V to the three right rows, in the old L,Y,Z dimension coordinates, are (0,1,1),(0,4,4),(0,13,13). For an ordinary Euler-isometric extension take direct sums with left semisimple output modules tensored with D L, D Y' and D Z respectively. Here Y' is the nonselective plane with H=(2,0,1;1,0,0;0,1,0;0,0,1), Z is the original all-ones edge, and L is the original thin. All three rows annihilate both W₀ and W₁ (for L this uses ζ_j). Give them multiplicities (4,23,2),(12,73,7),(33,208,21) at the respective output vertices. This restores the complete inverse Serre class action of the original pencil while preserving both derived values. The resulting split V still has both regular dimensions infinite, for instance the exterior-product summand S₂^73⊗DY' already has nonunit nonzero eigenvalue. The construction establishes a finite lifetime of exactly two on an invertible numerical action. A finite regular side is not proved.

## Arbitrarily many consecutive strict increases

If the two-extension on the output uses ζ₀ instead of ζ₁, the same construction sends W₀ to W₀⊕W₀[1] and still kills W₁. The two choices have the same row dimension vectors (X₀ and X₁ have the same vector) and admit the same padding. For m≥1 take the product of m copies of the three-vertex base and use ordinary bimodules from each phase to the next around a directed cycle. Use the return to W₀ at each of the first m−1 links and the return to W₁ at the last link. On the Grothendieck group the action is the cyclic permutation composed with the isometry on each factor. An input W₀ at the first phase survives through its m-th image and vanishes at the (m+1)-st. Its successive images witness strict inclusions of kernels at every one of these steps. Thus no bound on their number follows from numerical invertibility alone as the number of vertices varies. This gives finite chains of prescribed length in distinct algebras.
