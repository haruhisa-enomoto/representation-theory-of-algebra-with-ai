# Rational planes and total irrationality of missing weights in rank three

Date: 2026-12-07T01:04:34+09:00

Agent: OpenAI Codex.

Status: proved/agent, pending independent audit and owner check.

Let A be a split basic E-finite algebra over an algebraically closed field. Every missing real ray in a rational two-dimensional space Π supplies a limit of normalized module dimension vectors p in Π^⊥, with zero normalized instability at the missing weight. In rank three this is impossible. Consequently every rational plane of a rank-three E-finite algebra is contained in finitely many two-term silting chambers, and at every missing weight the three coordinates are linearly independent over ℚ.

Fix a representative θ of the missing ray. It is irrational and spans no proper rational subspace of Π. For a covered rational ray of the plane, different from θ or its opposite, choose a presilting representative R. Put M=H⁰R and N=H⁻¹νR. Neither of the following two rational polyhedral cones contains θ:

    {w : w·[S] ≤ 0 for all S⊆N},
    {w : w·[Q] ≥ 0 for all quotients Q of M}.

Indeed if one contained θ it would contain a neighborhood of θ in Π, since a defining rational equality at θ vanishes on all of Π. Choose an integral ray on the other side of θ from [R], close enough that their short sector contains θ. For presilting Z representing it, the first test says Hom(H⁰Z,N)=0, so Hom_K(R,Z[1])=0. The second says Hom(M,H⁻¹νZ)=0, so Hom_K(Z,R[1])=0. These are the weak numerical torsion pair descriptions on a presilting cone. Either vanishing covers the sector by the [one-sided bisection theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md), contrary to the choice of θ.

Fix h∈Π independent of θ. Along a sequence t_j>0 tending to zero take rational rays with scaled representatives w_j=θ+t_j h; they exist by density on that side. Let R_j be presilting on the corresponding ray and write M_j,N_j as above. By failure of the two inequalities there are a submodule X_j of N_j maximizing θ·[X_j], with positive maximum, and a quotient Y_j of M_j minimizing θ·[Y_j], with negative minimum. Since N_j is in the weak w_j-torsion-free class and M_j in the weak w_j-torsion class,

    0 < θ·[X_j] ≤ −t_j h·[X_j],       0 > θ·[Y_j] ≥ −t_j h·[Y_j].

For any finite nonzero Z put D_θ(Z)=2 max_{L⊆Z} θ·[L]−θ·[Z]. By extremality D_θ(X_j)=θ·[X_j] and D_θ(Y_j)=−θ·[Y_j]: a submodule of Y_j with positive θ-weight would produce a quotient of M_j with weight below the chosen minimum. The two defects divided by ordinary length tend to zero. Pass to limits p_−,p_+ of the normalized composition vectors. Both are nonnegative of coordinate sum one, both are perpendicular to θ, and h·p_−≤0≤h·p_+. Take a convex combination p of them perpendicular to h. This is a limit with the same vanishing normalized defect: take sums of copies of X_j and Y_j with length fractions tending to the selected coefficients. The maximum submodule weight is additive on direct sums, by intersecting with one summand and projecting to the other for the upper bound, and taking direct sums of maximizing submodules for equality. Thus p∈Π^⊥ as claimed.

In rank three a nonzero nonnegative vector in the rational line Π^⊥ of coordinate sum one is rational. This contradicts [the rational composition-limit exclusion](2026-11-27-191448-no-rational-composition-limits-at-missing-three-vertex-weights.md), which applies to arbitrary finite modules by its section on normalized module polytopes. If lengths need to diverge, take more equal copies. This proves the assertion on rays. In rank three the fan is locally finite away from zero, since all nonzero Jasso reductions are brick-finite by the rank-two theorem. Compactness of the unit circle of Π gives the finite-chamber assertion. In higher rank Π^⊥ need not be a line, and the argument supplies the stated asymptotic module constraint.
