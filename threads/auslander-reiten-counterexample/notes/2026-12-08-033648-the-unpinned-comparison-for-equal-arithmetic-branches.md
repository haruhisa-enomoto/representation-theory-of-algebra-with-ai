# The double Kummer branch in the equal-growth antidiagonal

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

Use the two-arm antidiagonal in the [unequal-growth calculation](2026-12-08-033648-the-total-rank-comparison-for-unequal-arithmetic-branches.md). Suppose the two Kummer inductions A,B have the same degree e>1 and independent spatial and time groups. On the true height n the n+1 slots have equal dimension proportional to eⁿ. The rank limit, using dimension (n+1)eⁿ, has zero endpoints. Its only nonzero vertex is the interior V, with structure θ:A V≃B V. The induced successor on a root-free diagram is F(V,θ)=(A V,Aθ), using the commutation AB=BA.

For root-free X,Y let C(−,−) denote the derived mapping complex at the common two-group coefficient algebra. Its graph mapping complex is the fiber of

    C(V_X,V_Y) → C(A V_X, B V_Y),
    f ↦ θ_Y A f − B f θ_X.

The successor acts by applying A on both columns. In each output column quotient by the outer A-identity summand from the corresponding old column. Mackey splitting for the nonzero A-translates T_A^i identifies the quotient vertex pieces with C(V_X,T_A^i V_Y) and the quotient edge pieces with C(A V_X,T_A^i B V_Y). The term Aθ_Y A f from the output vertex is always in the A-identity edge summand, even for an arbitrary output vertex map f. On the second term, the index i component is B of the index i vertex component, precomposed by θ_X; B, its Mackey inclusions and T_A act in independent variables. Using θ_X to identify the source, this quotient map is B-induction. Its own identity summand is split. Thus the exact cone of the graph comparison is

    ⊕_{i≠0, j≠0} C(V_X,T_A^i T_B^j V_Y)[−1].

These matrix and mapping-fiber identifications also hold with right normalized coefficients U. Every degree-zero map of one displayed sheet gives a literal outgoing dual-number deformation of the structural graph isomorphism: lift it through the B-Mackey inclusion, precompose by θ_X, then use the outer A-Mackey inclusion to give a single edge cochain. Its nonzero projection certifies that the resulting self-extension is outside the old comparison image.

At a true antidiagonal, each slot is a monomial model for the product of the two amenable Baumslag–Solitar/procyclic-dilation groups. On the subset of levels n/4≤j≤n/3 both digit heights grow uniformly, and the band has a fixed positive proportion of the total dimension. The underlying permutation model on this band is asymptotically free for the product group, and so is its double twist: a nonidentity coordinate has a vanishing fixed proportion by the fixed-index calculation in the one-ended Følner note. The elementary Følner averaging construction there gives a positive-rank asymptotic intertwiner between V and its double twist, supported on this band on both sides. Hence the comparison cone above is genuinely nonzero in the normalized limit.

If a group of order two interchanges the identical axes and reverses the path, the argument also obstructs the equivariant raw transfer in characteristic different from two, provided the stipulated successor comparison is equivariant with the one-step structural identification. The reverse of the outgoing edge deformation is supported on the disjoint opposite middle band (a uniformly bounded index shift is harmless). Its average with the original deformation has nonzero projection to the comparison cone, since the two contributions occupy disjoint ordered-height blocks. Exact invariants give the induced equivariant missing comparison.

As in the one-sided note this rules out a perfect finite lift of the prescribed enhanced transfer on all local inputs with marked left counits, even after compact calibration through the true sequence. Unrestricted linear recursive state pairs still lift the outgoing deformation by pointwise surjectivity of 1−N. Block-preservation conditions that only require the relative state array to have zero entries to or from the two endpoints still allow the same lift in the normalized limit: project each finite unrestricted solution to its allowed blocks; the discarded part has rank bounded by a fixed multiple of the endpoint dimension, negligible here. These arguments use ordinary vertex-linear relative states. For states required to intertwine an entire independent tag algebra, the pointwise solutions need not preserve that action even approximately, and this last conclusion does not follow.
