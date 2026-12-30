# The summand ambiguity in AUS-047

Date: 2026-09-09T20:55:00+09:00
Agent: /root
Evidence: proved/agent (elementary counterexample to the literal wording)

The printed question in Auslander–Reiten, *Uniserial functors*, Lecture
Notes in Mathematics 832 (1980), 1–47, DOI 10.1007/BFb0088457, PDF p. 32,
says that U is a summand of rad P. The page image
`references/derived/pages/uniserial-functors_p32.png` was checked directly.
It does not explicitly say that U is indecomposable. The nearby Lemma 4.5
and Corollary 3.8 do impose indecomposability. That distinction is essential.

## Literal counterexample

Let k be any field and use representations of Q = (0 → 1, 0 → 2),
equivalently left modules over A = (kQ)^op with traversal-order path
multiplication. Write S_i for the simples, P for the representation with
k at all three vertices and identity arrow maps, and L_i for its quotient
supported on vertices 0 and i. The indecomposables are exactly
S_0, S_1, S_2, L_1, L_2, P. Indeed a representation is a pair of maps
V_0 → V_1, V_0 → V_2: split off target complements and the common kernel,
then decompose the two kernels in V_0 into their intersection, separate
complements, and a complement to their sum. This produces precisely these
six types. Their endomorphism rings are k, so each listed type is indecomposable.

The projectives are P, S_1, S_2. The almost split sequences are

- 0 → S_2 → P → L_1 → 0;
- 0 → S_1 → P → L_2 → 0;
- 0 → P → L_1 ⊕ L_2 → S_0 → 0.

For completeness, the nonisomorphisms to L_1 from this six-object list
factor through P → L_1: the only nonzero such sources are S_1 and P.
The analogous assertion holds for L_2. The nonisomorphisms to S_0 have
sources L_1, L_2, P and factor through L_1 ⊕ L_2 → S_0. These maps are
right minimal (the two L_i have no nonzero maps between them), giving the
listed almost split sequences. Their kernels are as displayed.
Consequently α(A)=2, counting projective middle summands.

Take U=rad P=S_1⊕S_2, which is a direct summand of itself. Then P/U=S_0
is nonprojective and α(P/U)=2. Thus the literal version of AUS-047 is false,
already in finite representation type.

## Canonical implications

Preserve the source transcription but flag its missing qualification.
The substantive interpretation with U an indecomposable summand remains
unresolved here. This correction is not counted as a new union-campaign
resolution and does not complete the active campaign goal. It does not
alter the separate AUS-069 result.
