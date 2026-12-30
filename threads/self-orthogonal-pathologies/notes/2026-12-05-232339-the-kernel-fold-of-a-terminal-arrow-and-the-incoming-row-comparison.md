# The canonical fold of a terminal arrow and its first failure in the disk

Date: 2026-12-05T23:23:39+09:00
Agent: Codex (terminal_trace_kernel)
Status: proved/agent, without independent audit or owner check

Use covariant diagrams. Let H be the algebra of q→x, B a finite-dimensional algebra, C an H–B bimodule and A their ordinary triangular gluing. A module is written (U,V,f:C⊗_B U→V). Write V=(Q→X), K=ker(Q→X). For a module V define F(V) over R=k[z]/(z²) by the differential on K⊕Q⊕X which takes the first summand into Q by inclusion, takes Q to X by the structure map, and kills X. When Q→X is onto, F(V) is free of rank dim Q. Such a V is a direct sum of the H-injectives I_q=(k→0) and I_x=(k→k), with respective multiplicities dim K and dim X. The fold sends each of these two types to R, and the generator of the map I_x→I_q acts by multiplication by z on R. The reverse H-map space is zero.

There is an exact left adjoint G:mod R→mod H, taking Z to (Z→Z) by multiplication by z. Indeed T=G(R) is free at both vertices as a right R-module, and G=T⊗_R−. An H-map T→V is given by the image a of the q-generator, the image k of its z-multiple, and the image b of the x-generator. Here a∈Q, k∈K and b∈X; the image of the z-multiple of the x-generator must be da. Thus Hom_H(T,V)=F(V) with the displayed z-action. The counit G F(V)→V projects the two copies of K⊕Q⊕X onto Q and X. Its kernel, denoted J(V), has q-row K⊕X, x-row K⊕Q, with arrow (k,x)↦(0,k). These formulas hold without surjectivity.

Give the new triangular algebra the two blocks B,R and the canonical crossing F(C), applying the kernel in right B-modules. Its canonical mark is (U,F(V)) with the map induced by f and the natural comparison F(C)⊗U→F(C⊗U). The comparison exists because K_C⊗U canonically maps into the kernel of the tensored arrow. For two such marks with V_i,V_j injective over H, and their folds free over R, the old-to-new comparison fits into a triangle whose third term is

    RHom_H(Cone(J(C)⊗ᴸ_B U_i → J(V_i)),V_j).

Indeed apply the triangle expressing derived Hom of a triangular module as the fiber from its two block Homs to the crossing Hom. The old and new B-terms are equal. By adjunction the new terminal and crossing terms are computed by G F(V_i) and (G F(C))⊗ᴸ_B U_i with target V_j. For the terminal term this uses self-injectivity of R, and for the crossing term it follows by resolving U_i projectively over B and exactness of G: both target modules F(V_j),V_j are injective. The vertical arrows are precomposition by the counits. Taking their cones first gives the analogous terminal-to-crossing fiber with J in place of GF, by naturality and the exact counit kernel sequences. Taking the fiber in the first variable gives the term displayed.

Write P_i(Z→Z_i)=Cone(Z⊗ᴸ_B U_i→Z_i) for each of the three right B rows Z=K_C,C_q,C_x with the respective evaluations Z_i=K_i,Q_i,X_i. Here a negative cohomology of the cone is dual to a positive extension with field target. When all positive old extensions vanish, in every n>0 the new extension space has dimension

    (k_j+x_j) dim H^(−n)(P_i(K_C→K_i))
      + k_j dim H^(−n)(P_i(C_x→X_i))
      + x_j dim H^(−n)(P_i(C_q→Q_i)),

where k_j=dim K_j, x_j=dim X_j. Indeed RHom_H(−,I_q) takes the dual q-row and RHom_H(−,I_x) the dual x-row. The maps to J(V_i) are block diagonal on those rows. For n=1 these three dimensions are the ordinary nullities of the evaluations, and for n≥2 they are the corresponding Tor_{n−1} dimensions. If k_j,x_j are positive, vanishing of all positive new extensions requires and suffices that all three derived row evaluations are quasi-isomorphic to ordinary injections. The ambient algebra with the dual-number terminal block itself has infinite global dimension, as its terminal projective resolutions restrict to the original dual-number resolutions. The calculation measures what happens on the marks even before any change of field or descent.

For the collapsed disk of weight R₀≥4, take the q,x of the [terminal section](2026-12-05-215843-adjoining-a-section-to-the-terminal-disk-differential.md). The last summand above in degree two is x_j dim Ext²_A(L_i,S_q), by the old triangular formula with terminal injective target S_q=I_q and zero source block. In the [ordinary resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) restricted to the [collapsed projective-support corner](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md), a projective at q=(second colored R₀,0) occurs only in degree 2. It occurs i times, from the unique c₀ generator of the underlying sem-free diagram at (second colored R₀,−2), shifted up two places. Hence this Ext² dimension is i. By the [count of horizontal words](2026-12-05-220728-relations-on-the-section-of-the-terminal-disk.md), x_j=Nj with N=3 Σ_{l=0}^{R₀}(l+1)3^l. In particular the canonical fold gives at least 1641ij second extensions at weight four; this uses the ordinary folded crossing, with no choice of splitting at any mark.

Status: proved/agent, constructing agent terminal_trace_kernel; without independent audit or owner check.
