# Reflection at two vertices with arithmetic coefficients

Date: 2026-12-08T04:40:19+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated results, without independent or owner review.

Let C be a derived module category and K:C→C a self-adjoint enhanced exact functor, with a chosen adjunction. Suppose K is given by a bimodule perfect on both of its one-sided rows. Form the triangular category of arrows f:K V→U. On an arrow take its cofiber Q and transpose U→Q when appropriate as below. The following two operations are inverse:

* From f:K V→U take P=fib(f). The inclusion P→K V transposes to K P→V. The new ordered vertices are (P,V), with first entry the new source.
* From h:K P→V take its transpose P→K V and its cofiber U. The quotient map K V→U is the old arrow.

The two triangles and the two triangle identities give the natural inverse isomorphisms. Both operations use fixed cones, transposes and the compact kernel K and hence give actual finite enhanced formulas on the triangular chart. They preserve compact objects there by the usual two-vertex resolution and one-sided finiteness. Each is the actual left and right adjoint of the other. This gives a direct many-type source of unimodular recurrences independent of any attempted one-step inverse to K itself.

Suppose D_{−1}=0, D₀ nonzero and the maps f_n:K D_{n−1}→D_n are supplied for n≥1, with f₀:0→D₀. Require that the transpose of f_{n−1} identifies D_{n−2}→K D_{n−1} with the fiber map of f_n (for n=1 use f₀). Then the inverse operation above takes E_n=(f_n) to E_{n+1} and its genuine inverse takes E_{n+1} to E_n. Directly in the arrow mapping fiber,

    RHom(E_n,E₀) ≅ RHom_C(D_{n−2},D₀)[−1]     (n≥2).

Indeed the arrow to E₀ has zero source-vertex component, so its mapping fiber is the fiber of RHom_C(D_n,D₀)→RHom_C(K D_{n−1},D₀). The triangle for f_n gives the formula. The mapping complex of E₀ to itself is RHom_C(D₀,D₀). Dually one gets the analogous condition with the arrows into D_{n−2} using dual coefficient marks or the opposite category. Thus a proof of mixed coefficient vanishing and suitable scalar self-maps suffices at the triangular stage. If D₀ alone has positive self-Hom, a compatible signed framing still has to remove it.

For example the symmetric algebra on a two-dimensional vector space W has, in every characteristic, the sequence

    0 → Sym^{n−2}W ⊗ det W → W⊗Sym^{n−1}W → SymⁿW → 0.

For the determinant-one group the first map is alternating coevaluation followed by the preceding multiplication. This realizes the specified reflection on binary forms. It distinguishes the orientation: over an algebraic group, the usual Weyl/costandard vanishing is from a Weyl object to a costandard object, and does not automatically give both orientations for a symmetric power in positive characteristic. More generally T(W)/(q) for a single nondegenerate bilinear tensor q with a nonoverlapping quadratic leading word has the analogous free two-step Koszul sequence. If q supplies the coevaluation, these graded terms have dimensions h₀=1, h₁=dim W and h_n=(dim W)h_{n−1}−h_{n−2}. All formulas use only finitely many fixed operations. Turning the formal example into a proper-module orbit demands a finite coefficient chart on which the mixed mapping complexes actually vanish.

## Finite-index group correspondences cannot supply an expanding line of simple coefficients

For a finite-index inclusion H⊂Γ, the ratios of the dimensions of an absolutely simple module and an absolutely simple composition factor of its restriction or of its induction lie in a fixed finite subset of the positive rationals, independent of the original module. We may work after a splitting field extension when the marks are absolutely simple. Let N be the normal core of H, with index bounded by [Γ:H]!. A simple finite-dimensional Γ-module has a simple N-submodule, and the sum of its at most [Γ:N] distinct Γ-translates is the whole module. Hence its restriction to N is semisimple and its simple N-constituents all have one dimension. Any simple H-subquotient has the same kind of N-constituents. The two dimensions are bounded positive integer multiples of that common N-dimension. For induction, start with the N-constituents of a simple H-module; they have one dimension by the same argument. The N-restriction of the induction is a sum of translates and the preceding comparison applies. For a fixed composite of finite-index restrictions, inductions, isomorphisms and finite sums, the finitely many products of these ratios bound the dimension comparisons with every simple composition factor. Central projections that keep entire simple summands do not create any new ratio.

In particular, suppose the K in the reflection is such an operation of constant rank d on underlying vector spaces, all D_n are absolutely simple, and the displayed triangles are short exact sequences. Then the positive quotients t_n=dim D_{n+1}/dim D_n lie in a fixed finite set. They satisfy t_{n+1}=d−1/t_n. Consequently they are eventually periodic. Over any period the product is a positive rational eigenvalue of the power of the integral transfer matrix with rows (d,−1),(1,0). This matrix has determinant one, so that eigenvalue is an algebraic unit and equals one. The dimensions are bounded. The proof also covers two alternating constant ranks by taking the product of the two determinant-one transfer matrices and adjoining parity to the finite state. Thus an expanding Pell sequence of simple coefficients cannot be obtained in this entire Hecke class, even when the two edge correspondences are distinct commensurations. A construction may instead use nonsimple coefficients or a different finite kernel.
