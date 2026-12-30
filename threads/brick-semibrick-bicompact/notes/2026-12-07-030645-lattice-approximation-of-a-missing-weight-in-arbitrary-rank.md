# A missing ray has no simultaneous approximants of bounded denominator-error product

Date: 2026-12-07T03:06:45+09:00
Agent: OpenAI Codex, sprint lead.
Status: proved/agent, pending independent audit and owner check.

Let A be split basic E-finite over an algebraically closed field, in any rank. Write U_g for the presilting object of an integral class g, M_g=H⁰U_g, N_g=H⁻¹νU_g, and E(g,h)=dim Hom(U_g,U_h[1]). If a unit weight θ is outside the silting fan, every sequence of integral vectors g_j=t_jθ+ε_j with t_j→+∞ satisfies

    t_j ‖ε_j‖ → +∞.

It is enough to use the Euclidean norm and to take t_j to be the orthogonal projection parameter. The conclusion includes every θ with a missing direction, independently of the finiteness of its proper Jasso reductions. In coordinates with a nonzero coordinate normalized to one, it rules out infinitely many simultaneous rational approximations to the remaining coordinates with error O(q⁻²), for any implied constant.

Suppose instead that t_j‖ε_j‖ is bounded on a subsequence. Let K_N(θ),K_M(θ) be the Hausdorff limits of the submodule polytopes of N_{g_j} and the quotient polytopes of M_{g_j}, respectively, after division by t_j. Their zero faces for θ coincide in the compact convex body P_θ. The first-order formula gives E(θ+s a,θ+s b)/s→h_{P_θ}(b−a), uniformly for bounded a,b as s tends to zero from above. The two inputs are from the first-order shifted Hom theorem. We show that the arithmetic bound forces P_θ=0 and that this contradicts the assumption on θ.

Put m_j=⌈C t_j⌉ for a sufficiently large fixed algebra-dependent C. Each nonzero submodule S of N_{g_j} has g_j[S]≤−1; each nonzero quotient Q of M_{g_j} has g_j[Q]≥1. Their lengths are at most (dim A)‖g_j‖₁. Hence for each standard unit vector e_i the integral weight m_j g_j+e_i is compatible with g_j in both directions, by both support tests. The bounds are uniform in i. In particular E(m_j g_j,m_j g_j+e_i)=0. Now put T_j=m_j t_j. Both integral points differ from T_j θ by bounded vectors because m_j ε_j is bounded. Separate positive homogeneity and the tangent formula at scale 1/T_j give

    0 = E(m_j g_j,m_j g_j+e_i)/T_j → h_{P_θ}(e_i).

This holds in every coordinate. As P_θ contains zero and consists of nonnegative vectors, P_θ=0.

For each integral g let C(g) be the closed cone of weights x with x[S]≤0 and x[Q]≥0 for all its submodule and quotient tests. Only finitely many dimension vectors occur. If θ is in the strict interior of these tests for infinitely many g_j, successively select a subsequence such that each later g_j/t_j is in all the previous strict interiors. All its presiltings are pairwise compatible, so their union has at most n indecomposable types. One closed chamber contains them and their limit θ. This contradicts the assumption. Thus, after a further subsequence, select for each j a nonzero S_j or Q_j at which the strict test at θ fails, with one type occurring throughout. The integer margin at g_j and g_j=t_jθ+ε_j force ‖[S_j]‖ or ‖[Q_j]‖ ≥1/‖ε_j‖≥c t_j, and the selected vector divided by t_j has θ-evaluation tending to zero. For example for a submodule, 0≤t_jθ[S_j]≤−1−ε_j[S_j], with ‖[S_j]‖=O(t_j). Compactness then gives a nonzero limit point in the appropriate zero face P_θ. This is impossible.

In particular this argument combines the zero-face obstruction for good rational approximations with the positive-face alternative: in the latter case the bounded offsets of the *multiples* m_j g_j give an incompatible tangent jump at an exactly compatible unit shift. Neither alternative requires a priori control of which chambers contain the primitive approximants.

The common-face and tangent identities are proved in [the first-order formula](2026-12-07-020806-first-order-shifted-hom-and-a-common-exposed-face-of-module-polytopes.md).
