Date: 2026-07-15T09:08:50+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures, hall-reformulations

# Addendum: status of the long-pivot USO route

This addendum clarifies the strategic status of
`2026-07-15-090607-codex-long-approximation-pivot-independent-audit.md`.
It does not alter the corrections in that audit.

## The reformulation remains an active route

The long-pivot boundary/USO statement has OP-equivalent strength: proving it
for every fixed hull category gives the desired boundary equality, while the
global hull decomposition recovers OP.  That equivalence means the conjecture
is not itself a completion or a reduction to an already weaker theorem.  It
does **not** make the route inert.

The rephrasing exposes genuinely different tools which are absent from the
coefficient identity in its original form:

```text
minimal complementary approximations,
their indecomposable kernels,
finite directed hull-monotone graphs,
termination and critical-pair confluence,
and dual source/sink normal forms.
```

Consequently this remains a legitimate active mechanism.  An independent
proof of its remaining graph statements would prove OP; the point is that
those statements may be more accessible because approximation theory and
rewriting theory can act on them directly.  OP-equivalent strength should be
recorded as a correctness warning against claiming completion, not as a reason
by itself to park the route.

## The two missing fixed-`A` input packages

After the legal balanced-pivot relation has been fixed with the block
disjointness correction, the fixed-algebra route should be organized around
exactly two missing inputs.

1. **Context-stable forward local confluence.**  This is a single reduction
   package: every hereditary non-submodule-boundary corner has a legal outgoing
   balanced approximation-kernel pivot, and whenever two such pivots are
   available, inserting either kernel does not invalidate the approximation
   data needed by the other; the resulting legal branches have a common legal
   descendant.  Thus this package includes the needed forward completeness,
   context stability, and critical-pair joinability.  The raw disjoint-block
   and Schur-complement remarks are heuristics toward this package, not its
   proof.

2. **Reverse/source uniqueness.**  One must prove that each boundary-relevant
   component has exactly one quotient-boundary source.  It would suffice to
   construct a dual terminating confluent cokernel-pivot relation and prove it
   anti-isomorphic to the kernel-pivot graph, or to establish reverse
   uniqueness directly.  Hull admissibility alone does not make edges
   invertible, so forward Newman's lemma supplies only the sink half.

With termination already supplied by strict hull growth, the first package
gives the unique submodule-boundary sink and the second gives the unique
quotient-boundary source.  Those are the two fixed-`A` inputs which would turn
the active reformulation into a proof.

## Canonical and literature status

The raw note
`2026-07-15-08480-chatgpt-independent_new_raw.md` remains noncanonical.  Its
audited formal claims, corrections, computational evidence, and open inputs
are represented only through the audit and this addendum unless a coordinator
later consolidates them.

A limited arXiv check identified nearby mutation theories but no theorem whose
hypotheses visibly match all three features needed here: hereditary idempotent
corners, an arbitrary-complement minimal right-approximation kernel exchange,
and the required fixed-algebra USO/confluence conclusion.  Lada's Auslander-
generator mutation has the mismatches detailed in the audit.  Buan--Hanson--
Marsh, *Mutation of tau-exceptional pairs and sequences*, arXiv:2402.10301,
concerns mutation of tau-exceptional sequences (and, in rank two, comparison
with support-tau-tilting transitivity), not this corner-kernel graph.  This is a
report of the limited search, not a literature nonexistence claim and not a
`proved/literature` assertion.

## Proposed ledger changes

Keep the corrected long-pivot USO mechanism as an active opportunity despite
its OP-equivalent strength.  Display the two missing fixed-`A` input packages
exactly as:

1. context-stable forward local confluence/completeness;
2. reverse/source uniqueness.

Do not cite the raw note as canonical, and do not record a matching literature
theorem from the limited search above.
