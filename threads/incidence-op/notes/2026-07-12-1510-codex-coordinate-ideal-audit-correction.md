Date: 2026-07-12 15:10 JST
Agent: codex
Type: correction

# Audit correction to the coordinate-ideal reformulation

This note corrects two record-level points in
`2026-07-12-1500-codex-iyama-coordinate-ideal-reformulation.md`.  It does not
change the theorem or its left/right conventions.

## 1. Exact Iyama line ranges

The earlier note's range `CHAIN.tex:513-529` contains the rejective definition
but stops before the factor/submodule proposition.  The exact local source
locations are:

```text
references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex
  300:       all modules are left modules;
  519-525:   right/left rejective means monic right/epic left approximation;
  534-535:   factor-closed iff right rejective, and
             submodule-closed iff left rejective;
  881-895:   category/idempotent correspondence and Theorem XCB(2);
  913-920:   proof that right rejective iff Gamma e Gamma is projective
             as a left Gamma-module (and the dual left-rejective statement).
```

After passing from Iyama's left-module category convention to the campaign's
right-`A`-module Yoneda convention, the audited conclusion remains

```text
C quotient closed  iff  (Gamma e_C Gamma)_Gamma is projective,
C submodule closed iff  _Gamma(Gamma e_C Gamma) is projective.
```

The direct trace and joint-kernel proofs in the earlier note independently fix
these sides, so the result is not resting on a convention-sensitive reading of
the source.

## 2. Scope of the l-hereditary observation

Read “l-heredity controls only the projective corner” in the earlier note as:
the **defining condition directly constrains** the corner indexed by
indecomposable projective `A`-modules.  It is not a claim that l-heredity can
have no indirect consequences for the remaining Auslander-algebra vertices.

What the `1->2<-3` example proves is the precise no-go actually needed there:
l-heredity, even together with hereditary incidence structure, does not force
an anti-automorphism of the Auslander algebra that permutes primitive
coordinate ideals and exchanges their left/right projectivity tests.  It does
not rule out a subtler aggregate symmetry.

## Proposed ledger changes

- Use the corrected Iyama source ranges above when recording the exact
  coordinate-ideal reformulation.
- Phrase the l-hereditary limitation as a no-go for the stated internal
  coordinate anti-automorphism, not as a denial of all indirect consequences
  of l-heredity.
