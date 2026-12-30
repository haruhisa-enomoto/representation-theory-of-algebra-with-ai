# Wild concealed-canonical algebras fail the two-middle bound

Date: 2026-09-10T01:43:56+09:00
Agent: /root

Status: proved/agent corollary of the checked preprojective-component
theorem of Meltzer. This excludes a construction class for AUS-047;
it is not a resolution of that question.

Let k be algebraically closed, X a wild weighted projective line, T a
tilting bundle, and Σ=End(T). Then α(Σ)≥3, counting all indecomposable
almost split middle summands with multiplicity.

Meltzer, *Auslander–Reiten components for concealed-canonical algebras*,
Colloquium Mathematicum 71 (1996), 183–202, Theorem 4.1, p. 189,
gives a decomposition T=T_P⊕T_1 with the following properties:
T_1^⊥ is the module category of a connected wild hereditary algebra H;
T_P is a preprojective tilting object there; and the preprojective
component of End(T_P) is a full component of Γ(Σ).
The algebraically closed and right-module conventions are on pp. 184–185.
The original theorem was visually checked on PDF page 7. The reusable
derivative is `references/derived/text/meltzer-ar-concealed-canonical.txt`,
PDF pages 1–12; the Benson original is
`maths-papers/ma/meltzer/Auslander-Reiten-components-for-concealed-canonical-algebras.pdf`.

Write H=kQ up to Morita equivalence. The preprojective component of a
preprojective tilt of H has a tail of the repetition quiver ZQ: translating
beyond the finitely many summands of the tilting module leaves the
hereditary preprojective meshes unchanged. More explicitly, sufficiently
far preprojectives X, τX and their middle summands have Ext¹_H(T_P,−)=0;
the preprojective tilting equivalence identifies their almost split
meshes with the corresponding meshes of End(T_P). The finite initial
boundary changes the locations of projectives, not these tail meshes.

Some vertex of Q has total incident-arrow count at least three, with
parallel arrows counted separately. Otherwise its connected underlying
multigraph would be a path, a cycle, or the two-edge Kronecker graph.
These give finite or tame hereditary type, contradicting wildness.
In a sufficiently distant repetition mesh at this vertex, the number
of middle summands is exactly that incident-arrow count. Thus the
preprojective component of End(T_P), and consequently the same full
component of Γ(Σ), contains a sequence with at least three middle
summands.

This argument uses a component, not a quotient or corner monotonicity
claim for α. The result does not concern every quasitilted algebra.
In particular, the fact that the regular components of a wild
concealed-canonical algebra have type Z A∞ cannot supply its global
two-middle bound: the preprojective component already prevents it.

## Canonical implications

Wild concealed-canonical algebras cannot realize a counterexample to
AUS-047 whose premise is α≤2. The finite-boundary construction search
therefore stays with extensions of the graded exterior bases. Allocation
43 and all resolution totals are unchanged.
