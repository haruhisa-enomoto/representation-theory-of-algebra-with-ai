# The two-middle quotient question and its self-injective case

Date: 2026-09-09T23:02:10+09:00
Agent: /root

Status: active allocation; proved/agent for the self-injective case below.
The general target remains unresolved. This is not a campaign resolution.

## Allocation and exact target

The owner requested a fresh conjecture-resolution goal after AUS-051,
with free selection from the recorded pool. Union allocation 43 selects
the substantive indecomposable-summand interpretation already retained
in AUS-047. For an Artin algebra A, let α(A) be the largest number of
indecomposable middle summands, counted with multiplicity and including
projectives, in its almost split sequences. Let P be indecomposable
projective, let U be a nonzero indecomposable direct summand of rad P,
and suppose C=P/U is nonprojective. The target is:

    α(A)≤2  ⇒  α(C)≤1.

A complete proof in Artin scope or an explicit certified counterexample
resolves this allocation. A counterexample over C is sufficient; bounded
AR sampling cannot establish the global hypothesis. The owner's whole
parallel-classical-pool exclusion and other allocated-work exclusions
remain binding. Free pivots persist. No token budget or computation cap
was specified. The campaign returns on resolution, an owner dependency,
or a precise obstruction with no worthwhile in-scope continuation.

## Source and eligibility

The source is M. Auslander and I. Reiten, *Uniserial functors*, in
*Representation Theory II*, Lecture Notes in Mathematics 832 (1980),
1–47, DOI 10.1007/BFb0088457, p. 32, the question following Theorem 4.6.
The original page image was checked. Its wording only says “summand”; the
[earlier correction](2026-09-09-205500-two-middle-question-summand-ambiguity.md)
refutes that literal formulation using a decomposable U. The present
allocation does not count that correction as a solution. Indecomposability
is explicit in the preceding Lemma 4.5 and Corollary 3.8 and was already
retained in the dossier as the substantive unresolved interpretation.

The internal dossier, claim catalog and notes contain no resolution of
this interpretation. AUS-069's exterior-algebra result answers the
separate extension of Theorem 4.6, and AUS-051 answers a separate
preprojective-partition converse. Neither is reallocated here.

The existing same-day source citation report is reused:
`data/auslander-questions/citations/uniserial-functors.json`. OpenAlex
returned ten records, merged to nine works; Semantic Scholar was
rate-limited. The checked Butler–Ringel and Suárez-Álvarez passages
concern stronger hypotheses or finite-type string structure. The fresh
Yin–Liu paper, *Artin algebras of small representation bound*,
arXiv:2608.11743v1, main.tex lines 146–168, explicitly studies finite
representation bounds, so its scope does not remove the infinite-type
gap here. Focused title and statement searches found no matching
resolution. This is limited coverage, not proof of current openness or
publication novelty.

The source's Corollary 3.8, p. 26, proves the conclusion when the stable
representable Hom(−,C) has finite length and α≤2 on its support.
Theorem 3.7, pp. 25–26, shows that its ascending socle part is uniserial
under the global hypothesis. In infinite type that does not identify
the whole finitely presented functor with that part; this is the
specific missing step in extending the printed proof.

## Self-injective case

**Proposition.** The allocated implication holds for every self-injective
Artin algebra.

**Proof.** An indecomposable projective-injective has simple socle.
Every nonzero submodule meets it, so its nonzero radical is indecomposable.
Thus U=rad P and C is simple.

For any nonsimple indecomposable projective-injective Q, the standard
almost split sequence is

    0→rad Q→Q⊕(rad Q/soc Q)→Q/soc Q→0.

The hypothesis α(A)≤2 forces its heart rad Q/soc Q to have at most
one indecomposable summand. The stable almost split middle at Q/soc Q
therefore has at most one summand. Syzygy is an equivalence of the
stable category and preserves its almost split triangles, so the same
stable count holds at Ω(Q/soc Q)=soc Q. Every nonprojective simple C
occurs as soc Q for its indecomposable injective envelope Q.

If the almost split sequence ending at C has no projective middle
summand, its ordinary count equals that stable count, and is at most
one. If it has a projective-injective middle summand Q', irreducibility
of Q'→C identifies C with Q'/soc Q': the minimal left almost split
map out of Q' is that quotient. Since C is simple, Q' has length two.
The displayed sequence for Q' then has zero heart and middle Q' alone.
Its uniqueness gives α(C)=1. This proves the proposition. ∎

The standard projective-injective sequence is recalled in the checked
[exterior-algebra note](2026-09-07-222824-exterior-algebras-with-two-middle-summands.md),
including its source locator. The proof above works with division residue
rings and Artin duality; it does not assume the field is algebraically closed.
This is a proper positive class and does not complete the allocation.

## Initial construction direction

A counterexample must therefore be nonself-injective. Initial disposable
QPA probes attach a source vertex to the exterior algebra on three
generators using cyclic modules and their direct sums. The tested
quotients have indecomposable almost split middle terms. These are
finite diagnostic observations, not a global α bound or a durable
computational theorem. The next construction uses noncyclic syzygies
of the simple module; the original self-injective positive case is kept
separate from properties of these extensions.

## Canonical implications

Record allocation 43 with the explicit indecomposable-summand scope.
The self-injective positive case narrows possible counterexamples.
There are still 31 union resolutions; the renewed goal remains active.
