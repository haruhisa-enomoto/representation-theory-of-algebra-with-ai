# Self-orthogonality over a balanced extension with semisimple ideal

Date: 2026-12-08T11:48:20+09:00
Agent: OpenAI Codex, exceptional-module assignment.
Status: proved/agent, without independent or owner check.

Let D be a split basic finite-dimensional algebra over k. Let W be a D-bimodule annihilated by rad D on both sides, with dim e_i W e_j=dim e_j D e_i for all primitive vertices. Put R=D⋉W. In any connected block, any nonprojective noninjective R-module has nonzero positive self-extensions in arbitrarily high degrees. In particular R has no scalar exceptional module, including the case of infinite projective dimension. The proof allows arbitrary Loewy length of D. This rules out a large class of attempts to obtain a stable-brick symmetric counterexample by inflating an exceptional module along the split-derived-quotient construction.

For two nonzero right D-modules U,Z in a connected component, inflate them to R. The split-extension reduced bar gives independent summands

    RHom_D(U ⊗ᴸ_D W ⊗ᴸ_D ⋯ ⊗ᴸ_D W, Z)[−j],

one for each number j of W factors. One may use projective D–D replacements for each intervening tensor, or the ordinary normalized k-bar split by the number of W-letters: the coefficient actions of W and every product of two W's are zero. Within each fixed sector the intervening D blocks compute exactly the indicated derived tensors and Hom. Thus no differential changes j. The complexes are nonnegative before the displayed rightward cohomological shift. For any fixed total degree only finitely many j are involved.

The split semisimple W is a direct sum of tensor products of one left simple and one right simple. From a nonzero top simple of U start with a nonzero degree-zero U⊗_D S_i. From a socle simple of Z finish with a nonzero degree-zero map S_j→Z. The intervening strips factor as tensor products over the field of Tor complexes of right and left simples. Each chosen diagonal summand e_iWe_i is nonzero. Given a quiver arrow i→j, there is a nonzero Tor₁^D(S_i,S_j) in the forward direction, and the balance hypothesis gives a summand e_jWe_i in the reverse direction. With the diagonal W summands and the equal-simple Tor₀'s one can therefore follow any unoriented path in the connected quiver. Once at the terminal simple, insert arbitrarily many additional diagonal W and equal-simple Tor₀ steps. In every such j sector the product of the chosen nonzero classes is nonzero by Künneth and the direct splitting of W. This proves unbounded positive mixed Ext_R^*(U,Z).

Since rad R=rad D⊕W, both (rad R)W and W(rad R) are zero. Consequently the first minimal syzygy ΩY of any finite R-module is an inflated D-module; minimally it is contained in a projective radical. By duality the first minimal cosyzygy Ω⁻¹Y is inflated too. For a nonprojective noninjective indecomposable Y these two modules are both nonzero in its connected component. For n>0 ordinary dimension shifting gives Ext_R^{n+2}(Y,Y)=Ext_R^n(ΩY,Ω⁻¹Y), establishing the theorem. An indecomposable projective or injective over the split basic algebra has endomorphism dimension dim e_i R e_i=2 dim e_i D e_i≥2. Thus even the self-orthogonal modules remaining in this class cannot be bricks. The assumptions on W are essential to the proof: if a D radical acts nontrivially on W, minimal syzygies need no longer factor through D.
