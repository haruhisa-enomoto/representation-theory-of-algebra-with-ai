# Campaign: classify convex g-fans of rank four

Status: resolved by agent; exactly 395 classes over every field
Date: 2026-09-06T06:34:55+09:00
Agent: Codex

Resolution: [classification proof](notes/2026-09-06-113456-classification-of-convex-rank-four-g-fans.md),
with complete representatives and checked realizing algebra expressions.
Evidence level: `proved/agent`; not yet owner-checked.

## Authorization

On 2026-09-06 the owner accepted the proposed convex rank-four direction
and requested a new g-fan classification thread and a campaign contract
for dimension four. The subsequent instruction “go for this campaign”
authorized its execution. This is an owner-selected classification problem;
the generic restriction on selecting paper-labelled conjectures does not
replace that explicit direction. The owner approved the target, not a
fixed proof route.

## Exact target

For an arbitrary field `k`, classify all g-fans of basic
finite-dimensional `k`-algebras with four simple isomorphism classes
whose g-polytopes are convex, using the equivalence convention of
Aoki–Higashitani–Iyama–Kase–Mizuno, Papers I–III.

Use right modules and the basis of indecomposable projectives
`[e₁A], …, [e₄A]` of `K₀(proj A) ≅ ℤ⁴`. For a two-term complex
`T = (T⁻¹ → T⁰)`, its g-vector is `[T⁰] − [T⁻¹]`. For each basic
two-term silting complex `T = T₁ ⊕ ⋯ ⊕ T₄`, take the simplex
`conv(0, g(T₁), …, g(T₄))`. Their union `P(A)` must be convex.

An isomorphism is an integral linear isomorphism carrying cones
bijectively to cones and preserving the unordered pair
`{σ₊, −σ₊}` of projective cones. Once projective coordinates are fixed,
this is the action of `S₄ × {±1}`: coordinate permutation and
simultaneous sign reversal. Retain the fan and its distinguished cone
pair throughout classification and deduplication.

The answer must supply representatives, their exact number, realizing
algebras, and a proof of exhaustiveness. If realization depends on the
field, give the precise conditions; field independence is not assumed.
Both connected and disconnected algebras are in scope. A result restricted
to elementary algebras, algebraically closed fields, or a sampled field is
partial unless its extension to the stated scope is proved.

## Scope and working approach

The campaign permits focused literature work, proof development, exact
fan computations, algebra constructions, realization tests, and
nonrealizability proofs supporting the target.

The initial milestone is to reconstruct the rank-three classification,
including its orthant data, 66 candidates, 61 realizations, and five
exclusions, and identify the additional information required in rank four.
The mixed orthants have types 3+1 and 2+2. Investigate both, using
idempotent corners, silting reductions, and mutation constraints when
useful. These are starting methods, not restrictions on better in-scope
arguments. In particular, determination by the rank-three numerical
invariant is a question to test, not an assumption.

General nonconvex rank-three realization and ranks above four may supply
ingredients, but their full resolution is outside this campaign.
Classifying all realizing algebras up to algebra isomorphism and writing
a research-paper manuscript are not required deliverables.

No owner resource cap was specified. Follow the repository's computational
strata and checkpoint discipline: time pilots, partition long work, and
preserve exactness. A bounded diagnostic must identify its incomplete
scope; arbitrary coordinate, ray, mutation-depth, or presentation bounds
cannot support exhaustiveness without a proof that they cover every case.

Use Python or Rust for fan combinatorics, exact lattice geometry,
candidate generation, and orchestration. Actual algebra and module
computations use the QPA engine, normally through `import qpa`, under
AGENTS.md and
COMPUTATIONS.md. Run the QPA preflight before
depending on it. Record coefficient fields, sides, versions, and
presentation conventions; computations over selected fields do not by
themselves prove arbitrary-field statements.

## Resolution standard

Completion requires all of the following:

1. A finite list of pairwise inequivalent rank-four convex g-fans, recorded
   by primitive integral rays and maximal cones with their distinguished
   projective cone pair.
2. For every listed fan, an explicit finite-dimensional algebra and proof
   that its complete g-fan is the listed fan, with field conditions stated.
3. A proof that every g-convex algebra in the target scope has a fan on
   the list, including justification of every enumeration bound and filter.
4. Proofs excluding all remaining candidates in any exhaustive candidate
   set used, and a verified count under the specified equivalence.
5. For load-bearing computation, reproducible commands, exact finite
   scope, machine-readable output or certificates, verification programs,
   software provenance, and a mathematical explanation of completeness.

Record new arguments as `proved/agent` until owner-checked. A computation
has status `verified-computationally` only at its recorded scope; an
unrestricted conclusion requires the accompanying completeness argument.
Audit load-bearing proofs and certificates in proportion to their role.

A counterexample to a proposed invariant, gluing rule, or candidate list
is progress and requires repairing that route. It does not settle the
classification. Likewise, reproducing rank three, finding many rank-four
examples, or proving a proper subcase is not campaign completion.

## Literature status and return conditions

The [baseline note](notes/2026-09-06-063455-classification-baseline-and-rank-four-mandate.md)
records the checked versions and the incomplete forward-citation search.
Complete that check early and revisit novelty before claiming a new
classification. If the exact target is already settled, record the
matching source and scope and return to the owner for a new target; this
mandate does not authorize an unrelated replacement campaign or count a
literature discovery as campaign success.

Otherwise continue while a credible in-scope step has worthwhile expected
value. Return on exact resolution, a precise obstruction with no credible
next in-scope step, clearly diminishing expected value, or a decision
requiring a material change of target, scope, resources, or publication
authority. Failure of one route calls for another in-scope route when one
remains worthwhile.

An unresolved handoff must state the strongest established result, the
exact missing step, conditional dependencies, closed computational scope,
and the next useful decision. Maintain the ledger at coherent checkpoints
and commit only owned paths. Follow the repository's separation of
scratch, experiments, local data, and durable results.
