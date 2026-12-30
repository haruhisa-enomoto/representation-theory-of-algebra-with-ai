# D03--D04 union-relative-arrow occurrence handoff

Date: 2026-09-07T11:10:39+09:00
Agent: Codex
Status: open mathematical gap; formalization stopped

## Precise obstruction

For one bounded diamond on objects `{t,y,z,x}`, each of its six displayed
rays is proved relative in the full subcategory on those four objects. The
D03--D04 separated-source contradiction is applied instead to the
deduplicated union of the object sets of two or three diamonds. Its compiled
Lean input is

```text
FiniteSeparatedOccurrence.RelativeData S T
  (unionArrows [embedding₁, embedding₂, ...])
```

and this requires every displayed union edge to be an actual relative arrow
in the enlarged full subcategory `T`.

Relativity does not formally pass from a smaller full subcategory to a larger
one. A displayed arrow of the first diamond could, a priori, factor through
an object which belongs only to the second or third diamond. Such an object
was invisible when relative atomicity was proved on the first four-object
set.

## Why the available repair does not yet close it

The repaired overlap statement says that the induced relative quivers agree
on shared objects. This excludes a mismatch between the two displayed
six-arrow quivers on a pair of shared vertices and is now formalized by
`D03D04.BoundedDiamondOverlap`.

It does not exclude a factorization

```text
U → W → V
```

where `U,V` belong to the first diamond and `W` is a new object of the
second or third diamond. The fact that a selected arm segment is full
controls endpoint radical layers; it does not, without an additional
argument, imply relative atomicity after adjoining `W`. Likewise, the
already compiled assertion that no chosen diamond arm has another internal
object concerns the chosen path and does not automatically rule out every
alternative factorization of the same ray through an outside diamond object.

Therefore the frozen argument at `body.tex:4911–4946` has not yet supplied
the occurrence required by its separated-graph test. A non-Dynkin graph on
the six displayed arrows is not an ambient contradiction until this
relative-arrow occurrence is justified (or a different coefficient
retraction is constructed which does not require enlarged-subcategory
relativity).

## Required natural-language repair

A repair may take either of two forms.

1. Prove union-relative atomicity: for every surviving two- or three-diamond
   overlap, each deduplicated displayed arrow remains relative in the full
   subcategory on the union of all displayed objects. The proof must rule out
   factorizations through every newly adjoined object and should identify
   which earlier fullness, cancellation, or Proposition 6.4 statement does
   the work.

2. Replace the occurrence interface: construct a coefficient-projection
   Hom-bifunctor retraction for the D03--D04 radical-square-zero source using
   the displayed morphisms even when some are not relative in the union.
   This must include the linear-independence and naturality argument currently
   supplied automatically by relative-arrow coordinates.

For Lean, the preferred first repair should conclude an actual
`FiniteSeparatedOccurrence.RelativeData` for the union edge list. Once that
object is available, all rejected D03 rows, all 210 D04 rows, and the ambient
representation-finiteness contradictions are already compiled.

## Manuscript revision direction

The later paper revision should not say only that the separated graph is
non-Dynkin. It must explicitly justify that the displayed union graph occurs
as the radical-square-zero plus/minus source used by the transfer theorem.
In particular, it should state why adjoining the other diamond objects does
not destroy relative atomicity of any displayed edge, or it should state and
prove the alternative retraction described above.

## Preserved completed work

This gap does not reopen:

- the 18-to-seven D03 certificate;
- the 625-pattern D03 completeness theorem;
- the identical-image ray-level uniqueness result;
- the two common-endpoint contradictions at their retained-data boundaries;
- the 210-row D04 census and 9,604-pattern completeness theorem;
- the typed Tits witnesses; or
- the generic relative-arrow occurrence transfer.

It blocks only their instantiation on the actual union of a diamond
collection.

## Canonical implications

- Proposition 7.1(3) remains unformalized at the actual separated-source
  occurrence step.
- Formalization must remain stopped until a natural-language repair supplies
  union-relative atomicity or an alternative occurrence retraction.
