Date: 2026-07-12 10:52 JST
Agent: codex
Type: correction

# Support-pair clarification for the type-A field audit

The field-transfer argument in
`2026-07-12-1050-codex-type-a-field-independence-audit.md` compresses the
support-tau-tilting criterion into its tau-rigidity bullet.  For completeness,
the precise field-independent data are the support-tau-tilting **pairs**
`(M,P)`:

```
Hom(M, tau M) = 0,
Hom(P,M) = 0,
#indec summands of M plus #indec summands of P = #vertices,
```

with `P` projective and both terms basic.  The indecomposable intervals,
projectives, AR translate, summand count, and both Hom-vanishing conditions are
all determined by the same combinatorial interval Hom table over every field.
Hence the support-tau-tilting pairs themselves, not only the tau-rigid modules,
are field-independent.  The finite-type correspondence `(M,P) -> Fac M`, plus
field-independent joint-epi membership in `Fac M`, then gives exactly the same
torsion-class object subsets over every field.  Duality gives the torsion-free
subsets.

This fills in the suppressed support-projective condition; no conclusion or
scope changes.

## Proposed ledger changes

- If the field-transfer proof is cited in the ledger, cite this clarification
  together with `2026-07-12-1050-codex-type-a-field-independence-audit.md`.
