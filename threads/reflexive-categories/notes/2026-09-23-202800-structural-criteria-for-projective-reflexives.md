# Structural criteria for all reflexive modules to be projective

Date: 2026-09-23T20:28:00+09:00
Agent: /root
Status: proved/agent for the radical-square-zero classification and its consequences; proved/literature for the explicitly sourced statements

## Scope and terminology

The owner asks for homological or combinatorial conditions characterizing
ref A=proj A, beyond the formal degree-one-and-two Ext reformulation.
The owner calls this property "ref-rigid" in the present conversation.
Earlier thread records use that phrase for the stronger assertion that
reflexive equivalence forces Morita equivalence. This note writes the
equation ref A=proj A explicitly to avoid changing the meaning of older
results. The owner authorizes mathematical discussion and recording new
results; this is a bounded continuation, not a new campaign.

Algebras and modules are finite-dimensional over a field k, modules are
right modules unless specified, and X*=Hom_A(X,A), with the opposite-side
definition for the second dual. The symbolic proofs below work over every
field. No computational claims or literature-priority claims are made.

## Exact quiver classification when the radical squares to zero

Let Q be a finite quiver, permitting parallel arrows and loops, and let
A=kQ/J², where J denotes the arrow ideal before quotient and the radical
after quotient. Write d⁻(v) and d⁺(v) for the numbers of incoming and
outgoing arrows at v, counted with multiplicity. A loop counts once in
each degree. Put P_v=e_vA and S_v=P_v/P_vJ.

**Theorem.** The indecomposable reflexive right A-modules are precisely
the indecomposable projectives and the simples S_v for which there is an
arrow u→v satisfying

    d⁻(u)>0,   d⁺(u)=1,   d⁻(v)=1,   d⁺(v)>0.           (1)

The simples in (1) are nonprojective. Consequently ref A=proj A exactly
when Q contains no arrow satisfying (1). This is a finite combinatorial
test and does not assume finite representation type.

### Reduction to simples

Every torsionless module N embeds into a finite projective P. Apply the
standard projective-cover decomposition to the epimorphism P→P/N:
after an isomorphism of its domain, it is the direct sum of a projective
cover P(P/N)→P/N and the zero map on a projective Q'. Hence

    N ≅ Ω(P/N) ⊕ Q'.

The minimal syzygy Ω(P/N) lies in P(P/N)J, which is semisimple because
J²=0. Thus every indecomposable torsionless module is simple or
projective. In particular the only possible nonprojective indecomposable
reflexives are nonprojective simples. This reduction also appears in
Ringel's proof of Proposition 5.4, arXiv:2004.12208v1, local source
`references/items/arxiv/2004.12208v1/source/arxiv-source.tex`, lines 825–843.

### The two duals of a nonprojective simple

Assume d⁺(v)>0, so S_v is nonprojective. A right-module map S_v→A is
determined by an element z satisfying ze_v=z and zJ=0. Since v is
not a sink, the possible z are
exactly the linear combinations of arrows ending at v. Therefore, as
a left module,

    S_v* ≅ ⊕_{α:u→v} L_u,                               (2)

where L_u=Ae_u/Je_u is the left simple at u and arrows index the direct
sum, including multiplicities.

For the left simple L_u, its dual is the subspace of e_uA killed by
left multiplication by J. It has a basis consisting of all arrows
starting at u and, precisely when u is a source, also e_u. Thus

    dim_k L_u* = d⁺(u) + 1_{d⁻(u)=0},
    dim_k S_v** = Σ_{α:u→v} (d⁺(u) + 1_{d⁻(u)=0}).     (3)

If d⁻(v)=0 then S_v*=0 and S_v is not reflexive. Otherwise an incoming
arrow gives an embedding S_v→A, so evaluation S_v→S_v** is injective.
Each summand on the right of (3) contributes at least one. Equality
dim S_v**=1 is therefore equivalent to there being a unique incoming
arrow u→v, its being the only outgoing arrow from u, and u not being
a source. Together with the assumption that v is not a sink, these
are exactly (1). Injectivity and equality of dimensions verify the
actual evaluation map. This proves the theorem.

The condition is invariant under reversing all arrows, as expected from
the duality between ref A and ref Aᵒᵖ. It handles loops and parallel
arrows without additional cases.

### The source condition is essential

For the line 1→2→3 with J²=0, the simple S_2 has S_2*=L_1 and
S_2**=P_1 of dimension two. It is not reflexive. In contrast, for
1→2→3→4 with J²=0, S_3 is nonprojective and reflexive: its predecessor
2 is not a source.

A search also located Jeremy Rickard's 24 December 2018 MathOverflow
answer, "Existence of non-trivial reflexive modules",
https://mathoverflow.net/questions/310181/existence-of-non-trivial-reflexive-modules.
It gives a radical-square-zero example of global dimension three with
projective reflexives. A comment sketches a nearby single-arrow test
without the source exclusion. The proof above is independent evidence
for the precise statement used here; that comment is not cited as a
theorem with the full scope of (1). No claim of novelty follows from
this source comparison.

## Arbitrarily large finite global dimension

For n≥1 let Q_n have vertices 0,...,n and exactly two arrows i→i+1 for
each i<n. Put A_n=kQ_n/J². Every arrow starts at a vertex of outdegree
two, so (1) never occurs and ref A_n=proj A_n. Meanwhile

    Ω S_i ≅ S_{i+1}²  (i<n),       S_n=P_n.

These are minimal projective syzygies, and S_i is nonprojective for
i<n. Therefore pd S_i=n−i, and gl.dim A_n=n. For n=0 take A_0=k.

In particular there is no upper bound on finite global dimension, or on
finitistic dimension, imposed by ref A=proj A. Infinite global dimension
also occurs, for example k[x,y]/(x,y)², as already recorded in claim 7.
These assertions have symbolic proofs, not finite-computation support.

## Structural literature results

### Auslander-type hypotheses

Always gl.dim A≤2 implies ref A=proj A, since every reflexive module is
a second syzygy. Under the two-sided (2,2)-condition the converse holds:
ref A=Ω²(mod A), so ref A=proj A iff gl.dim A≤2. Here the condition
means that the first two terms I⁰,I¹ of the minimal injective resolution
of the regular module have projective dimension at most one, on each side.

Checked source: Norihiro Hanihara, *Reflexive modules and Auslander-type
conditions*, arXiv:2412.19625v1,
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 149–160
for the convention; lines 357–364 and 435–450 for the second-syzygy
criterion; lines 493–505 for its application under (2,2). These facts
were already used in the 13 September Ext-criteria note. The implication
from all second syzygies being projective to global dimension at most
two is elementary dimension shifting.

### Short split local algebras

Let A/J=k, J³=0, e=dim_k J/J², and a=dim_k J². Assume A is not
self-injective. Ringel–Zhang prove that a nonprojective reflexive module
can exist only if

    2≤a≤e−1,

and both the left and right radical modules are solid. Here solid means
that every module endomorphism restricts to scalar multiplication on
the socle. Thus failure of the numerical inequalities, or failure of
either solidity condition, guarantees ref A=proj A. These are necessary
conditions for existence, not a sufficiency theorem in arbitrary Hilbert
type. Nonsemisimple self-injective algebras have all modules reflexive
and must be excluded from this statement.

Checked source: Claus Michael Ringel and Pu Zhang, *Gorenstein-projective
modules over short local algebras*, arXiv:1912.02081v6, Journal of the
London Mathematical Society 106(2) (2022), 528–589,
`references/items/arxiv/1912.02081v6/source/arxiv-source.tex`, lines
120–128 for scope, 199–212 for solidity and Theorem 1.1. The theorem is
stated for left modules; algebra duality transfers existence of a
nonprojective reflexive to the right side.

### An exact dimension-six criterion

Let k be algebraically closed and let A be local with J³=0 and
(dim J/J²,dim J²)=(3,2). Ringel proves that a nonprojective reflexive
module exists if and only if

    J²=soc({}_A A)=soc(A_A)
    and A has no uniform left ideal of length three.    (4)

A finite-length module is uniform exactly when its socle is simple.
Thus negating (4) is an exact structural criterion for ref A=proj A
in this family. The witness in the positive-existence case can be
chosen indecomposable of length three and Loewy length two. The
two-sided regular socles and the left-ideal condition refer to their
actual subspaces in A, not just equality of dimensions.

Checked source: Claus Michael Ringel, *The short local algebras of
dimension 6 with non-projective reflexive modules*, arXiv:2211.16885v2,
12 January 2023; published in Communications in Mathematics and
Statistics 11 (2023), 195–227, doi:10.1007/s40304-023-00343-9.
The versioned source was acquired with
`uv run python tools/fetch_arxiv.py 2211.16885v2 --source-only`.
In `references/items/arxiv/2211.16885v2/source/arxiv-source.tex`, lines
96–104 specify the field, sides and atom conventions; lines 126–144
give Theorem 1.1 and its scope. Lines 107–111 attribute the general
classification question to Ramras in 1971; Ramras's original is not
independently checked here.

### General approximation criterion

There is a general combinatorial formulation in the agemo quiver of
Ringel–Zhang. Its vertices are indecomposable nonprojective modules,
and an arrow Y→X records X=ΩY and Ext¹_A(Y,A)=0. Equivalently,
0→X→P→Y→0 is defined by a minimal left add A-approximation of the
torsionless X. Their dictionary says that the reflexive vertices are
exactly the endpoints of paths of length two. Thus ref A=proj A iff
this quiver has no path of length two. This is useful in a known finite
module category, but constructing this quiver is itself a module-theoretic
problem; it is not a test on the ordinary Gabriel quiver of arbitrary A.

Exact source: arXiv:1912.02081v6, same TeX file, lines 498–606,
especially 539–569 for the arrows and 587–596 for the dictionary.
The section has arbitrary artin-algebra scope.

## Canonical implications

Claim 79 records the exact split radical-square-zero classification and
the absence of a global-dimension bound, at proved/agent. Claim 80 records
the short-local literature boundary and the exact (3,2) criterion at
proved/literature. These give structural answers in specified families;
no general classification of ref A=proj A is asserted. The finite-type
recognition theorem in claim 32 continues to reduce the owner's category
question to this algebra property. The distinction between this property
and the older stronger usage of "ref-rigid" remains explicit.
