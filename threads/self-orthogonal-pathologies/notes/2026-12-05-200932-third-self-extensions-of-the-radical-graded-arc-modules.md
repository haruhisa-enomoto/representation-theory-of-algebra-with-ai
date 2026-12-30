# Third self-extensions of the radical-graded ARC modules

Date: 2026-12-05T20:09:32+09:00
Agent: Codex (graded_192, constructing agent)
Status: verified-computationally over ℚ for the two modules and degrees 1–3 below. The interval global-dimension formula is proved/agent, without independent audit or owner check.

Let Λ and N be the six-vertex rational algebra and its eight-dimensional module in the [presentation](../../../results/auslander-reiten-counterexample/arc-192-presentation.md). Let B=gr_JΛ and Y=gr_JN, where J is the radical and the module filtration is NJᵖ. Put Z=Ω²_B Y with its minimal grading. Over ℚ the following table holds separately for X=Y and X=Z. The shift ⟨2⟩ places degree d in degree d+2.

| Group | Degree 1 | Degree 2 | Degree 3 |
|---|---:|---:|---:|
| Ext_B(X,X) | 0 | 1 | 1 |
| Ext_gr B(X,X) | 0 | 0 | 1 |
| Ext_gr B(X,X⟨2⟩) | 0 | 1 | 0 |

The numbers are verified-computationally for exactly these two modules in degrees one through three over ℚ. The quadratic presentation and passage between graded Ext and the finite interval have the following elementary proofs.

Take the terms of shortest length in each defining relation of Λ. The only alteration removes the quartic term in relation 80, leaving a₂₇a₆−a₂₇a₇. The resulting quadratic algebra has the natural epimorphism to gr_JΛ since its relations hold in the radical-associated graded and the arrows generate. Its QPA dimension is 192, equal to dim Λ, so this epimorphism is an isomorphism.

In the bases of N assign the degree lists (1,2), (2,3), (0), (1), (0), (1) at vertices 0 through 5 respectively. Every nonzero arrow-matrix entry raises degree by one. The vectors at sites 2 and 4 generate in degree zero. The arrows a₁₆ and a₂₀ reach sites 3 and 5, a₁₂ from site 2 and a₁₃ from site 3 span site 0, and a₈ takes that whole space isomorphically to site 1. Consequently NJᵖ is precisely the span of the vectors of degree at least p. The same matrices on these degrees define gr_JN.

For the finite graded computation use the cover on degrees [0,8] with one copy of each quadratic relation spanning three adjacent levels. Restriction of a graded projective resolution of a nonnegatively supported module is exact and takes each projective generated in this interval to the interval projective at its generator. Higher generators give zero. Hom into any target supported in the interval agrees before and after restriction. Projective covers and minimality are preserved through the upper cutoff. The ungraded QPA dimension of Ω²_B(Y) is 120; after this cutoff its dimensions in degrees 2 through 6 are 10,31,42,29,8 and vanish elsewhere in the interval. Their sum 120 shows that all of this second syzygy is present. Its upward translate by two fits as well. These facts justify the comparisons in the table. In particular the degree-preserving third self-extension is already nonzero in the four-level interval containing Y. Z has width four and Loewy length five. It requires five levels.

Indeed the algebra of every full interval of w+1 levels in this particular quadratic B has global dimension exactly w. The directed levels give the upper bound. Retaining just the loop t=a₁₀ at vertex 2 gives the radical-square-zero line algebra on w+1 degrees: set all other arrows and idempotents away from vertex 2 to zero in the presentation. Conversely restriction to the spaces at the selected sites, with action of t, is an exact functor because t²=0. Its composite with inflation from the line algebra is the identity. Yoneda extensions over that algebra therefore inject into those over the full interval. The successive syzygies of its first simple run to the last simple, giving a nonzero w-th extension. Thus the minimal full interval supporting Z has global dimension four in addition to the third self-extension obstruction. These statements concern Y and its second syzygy; no high-syzygy computation is claimed.

[Verifier and certificate manifest](../../../results/self-orthogonal-pathologies/arc-192-radical-graded.md) · [Degree-zero loops in the original algebra](2026-12-05-200552-two-forced-degree-zero-loops-in-the-192-dimensional-arc-example.md).
