# The first-order shifted-Hom function and a common face of two module polytopes

Date: 2026-12-07T02:08:06+09:00

Agent: OpenAI Codex, irrational weights discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work with a split basic E-finite A over an algebraically closed field. For covered integral g,h write E(g,h)=dim Hom_K(U_g,U_h[1]). Separate positive homogeneity defines E for rational weights. The two support-function formulas give separate sublinearity and the bounds

    |E(x,y)−E(x',y)| ≤ D ‖y‖₁ ‖x−x'‖∞,
    |E(x,y)−E(x,y')| ≤ D ‖x‖₁ ‖y−y'‖∞,

where D=dim A. Thus E extends uniquely to a jointly continuous, separately sublinear function on real weights, with E(x,x)=0 and E≥0 everywhere. For every real θ there is a compact convex set P_θ of nonnegative dimension vectors in θ⊥, containing 0, such that for t↓0,

    E(θ+t a, θ+t b)/t → max_{z∈P_θ} (b−a)·z,

uniformly for a,b in compact sets. The common set P_θ has a concrete description in every sequence of integral approximants g_j/r_j→θ with r_j>0 going to infinity. The submodule polytopes of H⁻¹νU_{g_j} divided by r_j converge in Hausdorff distance to one fixed K_N, and the quotient polytopes of H⁰U_{g_j} divided by r_j converge to one fixed K_M. Their exposed faces satisfy

    P_θ = {z∈K_N : θ·z=0} = {z∈K_M : θ·z=0}.

The functions θ are nonpositive and nonnegative on the respective bodies. The assertion identifies the full faces, including their absolute normalized sizes. It does not identify the other faces of the two bodies. In particular the symmetric tangent is the seminorm h↦max_{z∈P_θ} h·z−min_{z∈P_θ} h·z.

## Convex proof of a directed tangent formula

Write H_1 and H_2 for the right directional derivatives of E in the first and second slot at (θ,θ), respectively. These exist by one-variable convexity, are sublinear, positively homogeneous and nonnegative. Along any t_j↓0 the quotients G_j(a,b)=E(θ+t_j a,θ+t_j b)/t_j have a locally uniform subsequential limit G, by the Lipschitz bounds and E(θ,θ)=0. The limit is globally Lipschitz separately in each variable with constants depending only on θ,D and n, because on every fixed compact set the local constants bound by the same limiting constant as t_j→0. Also G(a,0)=H_1(a), G(0,b)=H_2(b), G(a,a)=0, and G is nonnegative and separately convex.

For fixed b the recession slope of G(·,b) in any direction d is H_1(d): subtract G(s d,0) at large s, using the uniform Lipschitz bound on the fixed offset in each slot. Convexity along lines therefore gives G(a+d,b)−G(a,b)≤H_1(d). The other variable satisfies the analogous H_2 bound. Comparing to the diagonal gives G(a,b)≤min(H_1(a−b),H_2(b−a)). Its two axis values force H_2(d)=H_1(−d) for all d. Put H=H_1.

For a fixed u and s>0>r, express 0 between r and s in the second slot. Convexity and diagonal vanishing give G(su,ru)≥(s−r)H(u). The preceding upper bound gives equality. For any u where H is differentiable, put ℓ=∇H(u). The recession bounds compare arbitrary a,b with this antipodal pair:

    G(a,b) ≥ G(su,−su)−H(su−a)−H(su+b).

As s→∞ the right side tends to ℓ·(a−b) by differentiability and positive homogeneity. Smooth points of a finite convex function are dense. Taking smooth u tending to a−b shows the supremum of these lower bounds is H(a−b), since ∇H(u)·u=H(u) and the gradients are uniformly bounded. Consequently G(a,b)=H(a−b)=H_2(b−a). This identifies every subsequential limit and proves uniform convergence on compacts.

## The two normalized module polytopes

The support functions of the two normalized polytopes at x and −x are E(g_j/r_j,x) and E(x,g_j/r_j), respectively. They tend locally uniformly to E(θ,x) and E(x,θ). The bodies are bounded uniformly, so the limits uniquely define K_N,K_M in the Hausdorff topology. Since E(θ,θ)=0 and both contain 0, their faces exposed by θ and −θ have zero weight. The standard directional derivative of a compact support function gives H_2(b)=max_{z∈(K_N)_θ} b·z and H_1(a)=max_{z∈(K_M)_{−θ}} (−a)·z. The identity H_2(b)=H_1(−b) identifies the two faces and proves the theorem.

If P_θ=0 and θ is missing with all proper Jasso reductions brick-finite, every sequence of primitive integral g_j tending projectively to θ and of unbounded q_j=‖g_j‖ satisfies q_j dist(g_j,ℝθ)→∞. Otherwise choose g_j=t_jθ+ε_j h_j with unit h_j and q_j|ε_j| bounded. Since θ is outside the closed Asai interval of U_{g_j}, there is a submodule of N_{g_j} with positive θ-weight or quotient of M_{g_j} with negative θ-weight. Strict integral margins at g_j force its length to be ≥1/|ε_j| and thus ≥c q_j, while its normalized absolute θ-weight divided by q_j tends to zero by the opposite test at g_j and t_j≈q_j. Its vector after scaling by q_j therefore has a nonzero subsequential limit in the appropriate zero face, contradicting P_θ=0.

If the width of P_θ in transverse direction h is nonzero, a single chamber cannot contain pairs of vectors θ+s_j a_j h+o(s_j), θ+s_j b_j h+o(s_j) with s_j↓0, bounded a_j,b_j and liminf |a_j−b_j|>0: the symmetric shifted Hom vanishes on such a pair, contradicting the displayed tangent formula. Thus the relative mesh size tends to zero on every compact radial annulus in such a tangent direction. Exact periodic contracting local charts carrying actual chambers cannot have a positive-width real eigendirection: choose two distinct jointly covered points on the corresponding line through θ, then iterate the period. This last application requires that such a chamber interval exists on that line, as it does in rank three by total disconnectedness of the missing set and total irrationality of θ (no facet hyperplane contains the line).
