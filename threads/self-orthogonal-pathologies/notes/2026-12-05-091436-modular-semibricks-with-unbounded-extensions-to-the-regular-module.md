# Modular semibricks with unbounded extensions to the regular module

Date: 2026-12-05T09:14:36+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Use the [four marked pairs of Kronecker simples](2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md).

## The finite-field folded semibricks have unbounded regular extensions

For the four modular spherical labels of the December 5 03:03:36 note, each resulting self-orthogonal brick X over its ordinary crossed algebra C has Ext_C^i(X,C) nonzero in arbitrarily large degrees. This also holds after every field extension, and excludes every fixed syzygy of these marks as a seed with vanishing positive regular extensions.

More generally take the two-term derived-quotient model Q of that note, with minimal A-infinity algebra H=B⊕U[1], sole extra multiplication m₃, coefficient functor Φ=U⊗ᴸ_B−, and an ordinary marked B-module X with ΦX≅X. Assume B has finite global dimension. For every finite inflated coefficient Y define E_m(Y) as the alternating sum of the dimensions of Hom_Q(X,Y[i]) from i=0 through m. The bar filtration gives

    E_(2L+1)(Y) = (L+1) χ_B(X,Y) + O(1).

Indeed a column with r copies of U[1] has RHom_B(ΦʳX,Y) shifted upwards by 2r. Internal B-bar terms have already been grouped on the split page. The m₃ differential lowers r. Truncating at r≤L gives total Euler characteristic (L+1)χ_B(X,Y). Columns beyond L start at degree 2L+2; boundaries from those columns cannot change degrees below 2L+1 and any possible boundary-edge difference is uniformly bounded. The remaining part of the truncated Euler sum has a bounded number of degrees and terms, because each column has the same fixed width and bounded total dimension. Equivalently use its finite spectral sequence, with all E₁ entries in the strip 2r≤i≤2r+gl.dim B. This also gives a uniform bound on the single-degree dimensions, independent of L.

As a left A-infinity module the negative summand U[1] is a submodule of the regular Q with quotient B: neither m₂ nor m₃ can send a U input to the B output. The long exact sequence therefore gives, with the same linear coefficient, E_(2L+1)(Q)=(L+1)(χ_B(X,B)−χ_B(X,U))+O(1). Shifting U by one changes only bounded endpoint terms. In a partial alternating sum for a triangle, the boundary correction is bounded by the dimensions of the two end terms just estimated. Thus a nonzero Euler difference gives unbounded positive regular extensions over Q. By the idempotent localization triangle, Q as a left C-module is the cone of C e⊗ₖe C→C, since eCe=k. It is consequently a two-term complex of finite C-projectives. Inflated derived Q-modules have the same Hom over C. Bounded Ext_C(X,C) would imply bounded Hom_C(X,Q[*]), a contradiction.

For the folded two-pencil construction X|H=R_a⊕R_b and B=H⋉⊕R_bj⊗D R_aj. Its two-term diagonal triangle gives χ_B(X,V)=χ_H(X|H,V|H), since all χ_H(X|H,R_aj)=0. In the projective-line tilting realization this is −2 times the geometric rank of V|H. The restricted regular B=H⊕T has geometric rank two, since both Kronecker projectives are line bundles and T consists of regulars. The regular coefficient U=ΦB has restricted rank 2d, where d is the degree of the finite pushforward. The slope is 4(d−1), in particular 24 in the degree-seven modular construction. This is an integer Euler calculation, independent of the ground-field characteristic. Dimension shifting proves the stated syzygy consequence. The observation requires the specific folded labels and the positive-degree pushforward; no regular-extension obstruction is asserted for unrelated modular constructions.
