# Self-orthogonal line diagrams over periodic algebras

Date: 2026-12-04T07:57:34+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional bimodule-periodic algebra over a field. For N≥1 let D be the radical-square-zero algebra of the line 0→1→⋯→N, and put C=R⊗D. Define p_N(R) as the supremum of the numbers of nonisomorphic summands of presilting complexes of R-projectives supported in the cochain degrees 0,…,N. Then

    so(C) = N n(R) + p_N(R).

The formula includes infinity. An infinite self-orthogonal family over C exists exactly when there is an infinite mutually presilting family in this one interval over R. A maximal finite self-orthogonal sum consists of all the elementary projective disks and a presilting complex maximal within the interval.

Indeed, if X is self-orthogonal over C, tensoring the period extension with X and evaluating at each vertex shows that every entry of X is R-projective. The proof in the [derived-equivalence example](2026-12-04-075201-derived-equivalent-algebras-with-different-self-orthogonal-families.md#detecting-projectivity-at-the-vertices-of-the-hereditary-line) applies verbatim: the other tensor factor is used only for naturality of the extension and evaluation. Split off the contractible disks from the resulting bounded projective complex. The remaining complex is minimal. Minimal bounded complexes are isomorphic in the homotopy category precisely when they are chain isomorphic, since a homotopy equivalence between minimal complexes becomes an isomorphism on the tops termwise. The disk resolution identifies positive Ext with shifted homotopy maps. Conversely every presilting complex in the interval therefore gives a self-orthogonal module over C; one may take its minimal representative before counting.

There are N n(R) distinct indecomposable disk modules, one per adjacent pair and indecomposable R-projective. They are projective and injective since R is self-injective and, over D, each such disk is the projective at its first vertex and the injective at its second vertex. Thus they can all be adjoined, and every maximal sum includes them. This gives the equality and both family assertions. Also n(C)=(N+1)n(R) since the line is split and its arrow ideal nilpotent. In particular C satisfies module Boundedness in the three-term interval N=2 over every periodic R, by the [three-term presilting bound](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md). The [periodic Boolean example](2026-12-04-075201-derived-equivalent-algebras-with-different-self-orthogonal-families.md) gives infinity for a larger finite interval over a single R.

## A finite-global-dimension consequence

Suppose a finite-dimensional algebra B of global dimension at most two admits an oversized presilting complex P. Then at least one of the following holds.

1. Some algebra of global dimension three admits an oversized self-orthogonal module.
2. Two derived-equivalent algebras of finite global dimension differ on module Boundedness. The algebra satisfying the bound can be chosen of global dimension at most three.

No periodicity is assumed for this implication. Choose [0,N] containing a shift of a minimal representative of P and again take D as above. The ordinary complex diagram over B⊗D formed by P and all N n(B) disks is self-orthogonal and oversized. For positive Ext from a complex of B-projectives into a disk one may use the disk resolution and its contractibility; it is sufficient that the complex be degreewise projective. This is the [finite-interval transfer](../../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md). Replacing D by the path algebra H of the same line gives a derived-equivalent algebra B⊗H. Its global dimension is at most three by the vertex-arrow sequence and the projective dimension bounds on its B-entries. The other tensor algebra also has finite global dimension: its simple modules are B-simples at single vertices of D, with resolutions given by the tensor products of their resolutions in the two factors. If B⊗H violates Boundedness, its global dimension is exactly three by the known bound in global dimension at most two. If it satisfies Boundedness, the derived-equivalent pair gives the second conclusion.

If the input is an infinite mutually presilting family with representatives in a common interval, the same proof gives either an infinite self-orthogonal family in global dimension three or a finite-global-dimension derived equivalence changing existence of an infinite family. The common interval is essential to this argument: each finite subfamily alone gives only the finite alternative.

## Canonical implications

This relates the unresolved global-dimension-two clause in SOP-003 to the remaining finite-global-dimension clauses in SOP-001 and SOP-036. The periodic coefficient formula identifies the entire self-orthogonal module problem on the indicated line algebra, including its finite maximal families and the distinction between unbounded sizes and an actual infinite family.
