# A27 relation-source coefficient-transfer handoff

Date: 2026-09-05T23:53:09+09:00
Agent: Codex
Status: open mathematical repair requested by formalization

## Exact obstruction

In frozen Proposition `prop:6-4`, Step 4, the eight-object source `A27/F01`
has the relation

```text
a1 b2 = g1 d1.
```

The surrounding proof excludes the ten maximal branch tests: four have an
internal witness from this relation, two contradict relative atomicity, and
four are the crown cases `C06`–`C09`. What is not yet justified is the
load-bearing implication

```text
exclusion of those ten branch tests
  => every coefficient-projection bad triple vanishes
  => the A27 occurrence is cleaving.
```

This is the exact natural-language proof needed before formalization may
continue.

## Why the existing results do not close it

Frozen `body.tex:1132–1148` defines a factorization alternative for a source
with relations to be a bad triple from Lemma `lem:3-3`. But
`body.tex:4542–4551` applies the ten-row maximal-branch list as though it were
already the complete bad-triple list.

The Python function `final_source.py:branch_conditions()` and its Lean replay
`FiniteCertificate.SeparatedAndFinal.checkF01` enumerate maximal outgoing and
incoming branch comparisons. They check 24 raw paths, 23 normal classes, and
the split `4 + 2 + 4 = 10`; they do not enumerate all dependent tuples
`(p, theta, q, r)` in equation `(3.1)`, nor prove naturality of coefficient
projection.

The compiled generic reduction
`TreeCriterion.badTripleCoefficientsVanish` cannot be invoked: it assumes a
`TreePathBasisPresentation.path_unique`, while the two literal A27 paths
`a1 b2` and `g1 d1` are distinct raw paths with equal evaluation. The equality
is exactly the defining relation, so this is not a Lean typing accident.

## Already formalized inputs

- `A27Source` is the exact 23-class thin linear category.
- `A27Occurrence` maps every normal class to a literal nonzero ray-basis
  vector and respects the diamond relation.
- `A27OccurrenceConditions` types the four relation-witness rows, the two
  atomic rows, and the four residual rows.
- `A27.not_atomicFactorizationAlternative` excludes the atomic rows.
- `A27.not_factorizationAlternative` excludes `C06`–`C09` by extendable
  crowns.
- `A27.RepresentationEmbedding.source_representationInfinite` proves that the
  bound source is representation-infinite.

Thus the requested repair should concern only coefficient naturality for this
one relation source; it need not revisit the representation-infinite source
or the crowns.

## Acceptable repair shapes

Any of the following would be enough, provided all directions are proved.

1. A one-relation analogue of Lemma `lem:3-4`: choose normal words for A27,
   run the minimal-bad-triple cancellation argument, and show that the only
   non-tree cancellation event is the central relation, which supplies one of
   the four internal witnesses.
2. A direct exhaustive theorem for A27: every nonzero bad-triple equality in
   the ray linearization either has its middle vector in the source image or
   yields one of the six external factorization rows (two atomic and four
   residual).
3. A different explicit Hom-bifunctor retraction whose naturality follows
   without the ten-row reduction.

The proof must address arbitrary typed ambient ray-basis vectors `theta`, not
only source-path images, and must cover both source variables. Merely rerunning
the existing `checkF01` is insufficient because that checker establishes the
ten maximal branches but not their bad-triple exhaustiveness.

## Evidence status and paper revision

No counterexample is known, and the intended reduction looks plausible.
Nevertheless the implication is presently `open`, not proved. The later paper
revision should distinguish the finite enumeration from the human lemma that
reduces every bad triple to a maximal branch in the presence of the diamond
relation.

## Canonical implications

- Step 3's crown exclusions remain proved and are not reopened.
- Step 4's A27 cleaving conclusion is not yet formally established.
- The formalization worker stops here under the owner's role-separation rule
  and resumes only from a supplied mathematical repair.
