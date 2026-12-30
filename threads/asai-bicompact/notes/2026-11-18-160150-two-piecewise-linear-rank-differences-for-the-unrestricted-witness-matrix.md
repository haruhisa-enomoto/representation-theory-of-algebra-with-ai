# Two piecewise linear rank differences for the unrestricted witness matrix

Date: 2026-11-18T16:01:50+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [row and column formulation](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md) with commuting actions L,R on a finite nonzero E, subspaces S⊆E⊗P, T⊆E⊗Q and disjoint tensor extensions. Work over the algebraic closure. For a finite matrix space A⊆Hom(D,Y) and nonnegative reals u,v put

    r_A(u,v) = min_(X⊆D) { u(dim D−dim X) + v dim A X } .

The minimum ranges over finitely many integer dimension pairs. Define the column evaluation A_R by its coefficient operators R→E, r↦re, one for each e∈E. Define A_RS by the operators R⊗P→(E⊗P)/S, r⊗p↦re⊗p mod S. On the row side take A_L from L→E and A_LT from L⊗Q→(E⊗Q)/T in the same way. Set

    δ_col(u,v) = dim P · r_(A_R)(u,v) − r_(A_RS)(u,v),
    δ_row(u,v) = dim Q · r_(A_L)(v,u) − r_(A_LT)(v,u).

**Theorem.** Both differences are nonnegative homogeneous rational piecewise linear functions. In positive integer dimensions (u,v), a generic tuple g in each sufficiently divisible multiple of this shape is a witness precisely when both differences vanish at (u,v). A positive real ray with both differences zero therefore gives a finite witness over every field of definition by finite restriction. The possible rays are a finite union of rational polyhedral cones intersected with the positive quadrant. Their determination involves only subspaces of the four fixed evaluation domains.

For a hypothetical infinite-only pair, after one arithmetic localization, every nonzero finite geometric closed-fibre witness g can be reduced to a tuple of sizes u,v for which one of the following inequalities holds with a single ε>0 independent of both sizes:

    r_(A_R)(u,v) − dim R C_g ≥ ε(u+v),
    r_(A_L)(v,u) − dim L B_g ≥ ε(u+v).

Here C_g and B_g are the column and row spaces. When R consists of scalars only the row inequality is possible, and when L consists of scalars only the column inequality is possible. The rank comparisons use the amplified generic maximum at the original ratio.

## Amplified ranks of the four evaluations

For u inputs and v outputs allow an independent matrix in A at each block entry D→Y. For a subspace J⊆D^u let X be the sum of its coordinate projections. Its span under this block space is (AX)^v, and dim J≤u dim X. Conversely J=X^u attains the latter bound. The largest deficiency dim J−dim of its image span, including J=0, is therefore

    h = max_(X⊆D) (u dim X−v dim A X) = u dim D−r_A(u,v).

Every substitution at a common multiple n has rank at most n r_A(u,v) by testing X^(nu). To attain it, append h unrestricted output rows to the block matrix space. Each nonzero subspace now has image span at least its own dimension. The full-column matrix blow-up theorem gives an amplified injective substitution in this enlarged space. Discarding the extra rows loses at most nh ranks, and achieves the stated upper bound. Every multiple of this successful amplification still attains it by direct sums. This uses the geometric blow-up theorem in arbitrary characteristic. [Ivanyos, Qiao and Subrahmanyam, version 6](https://arxiv.org/abs/1512.03531v6) and [the rectangular full-column argument](2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md#why-equality-of-the-bounds-suffices).

For A_R the evaluated matrix on a tuple g has image R C_g. The unprojected matrix for R⊗P has rank dim P times this rank, and projecting gives the matrix for A_RS. On the row side the entries are transposed as maps between multiplicity spaces, so u and v exchange places. Each block substitution in any one of the four evaluation spaces is the image of some tuple g, since e varies over the whole coefficient space. At a common multiple of the four successful amplifications their maximum-rank open subsets have nonempty intersection in the same irreducible affine space of tuples. Impose g≠0 on this open. Its two rank equalities for the witness are exactly the displayed conditions δ_col=δ_row=0. At every further multiple the same conclusion holds. This also proves nonnegativity for rational slopes and hence for real slopes by continuity. The finite list of integer linear forms partitions the quadrant into rational polyhedral cones of linearity. A nonempty common zero locus in the positive quadrant therefore contains a rational ray, proving finite existence as asserted. Special tuples outside these open sets remain possible.

## Uniform rank loss for an actual witness

Reduce a finite witness by replacing U by U/ker g and replacing V by the span of all E*-contractions of its columns. The tuple remains nonzero. Its row space transports along the dual inclusion of (U/ker g)*, and the column space lies in the reduced power of V. Every functional on the reduced V extends to the original V. Hence both original intersections still vanish. The reduced tuple has injective column and row maps, giving u≤(dim E)v and v≤(dim E)u.

In the absence of any finite witness the two differences cannot vanish simultaneously on a positive real ray. On the compact segment u+v=1 with 1/dim E≤u/v≤dim E their maximum consequently has a strictly positive minimum c. Homogeneity gives a lower bound c(u+v) for this maximum in every reduced shape.

Spread the fixed algebras, the evaluations, the original disjointness and the finite tests and equal-class certificates of the associated ordinary failure. On one smaller arithmetic open all four functions agree on all geometric fibres. Indeed each possible pair (dim X,dim AX) belongs to a fixed finite list of possibilities, and its occurrence is constructible by the Grassmannian with the evaluation rank prescribed. A single localization makes the occurrence of every pair agree with its geometric generic value. There is no varying multiplicity in this step. Every closed fibre there still has a finite witness by the [finite-field specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion).

For each such witness, dim P · dim RC_g is its incoming projected rank and is at most r_(A_RS)(u,v), by the upper bound for every substitution. Thus δ_col≤dim P (r_(A_R)−dim RC_g). The analogous outgoing inequality uses dim Q and LB_g. Take ε=c/max(1,dim P,dim Q). At least one claimed gap follows, including when one of P,Q is zero. For scalar R, every reduced g has dim RC_g=u, and the evaluation maximum is u since its domain in the amplified shape has exactly that size. For scalar L the corresponding maximum is v. This proves the two exclusions.

## Canonical implications

For example, let E=k³ with both actions the full diagonal algebra, take P=Q=k and put S=ke₁ and T=ke₂. They have zero intersection. In every positive shape both generic differences are min(u,v), since diagonal evaluation splits into the three independent component matrices and each projection drops one of them. The one-by-one tuple e₃ is nevertheless a witness. Thus the ray criterion alone cannot decide finite existence, already for semisimple commuting actions.

A common zero ray gives a finite witness by a calculation on fixed spaces, independently of any a priori witness-size bound. In the remaining case every finite closed-fibre witness of a failure must have linear loss on its unprojected row or column evaluation relative to the amplified generic tuple. The general question includes these genuinely special ranks.
