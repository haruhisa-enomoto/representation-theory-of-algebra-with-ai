Date: 2026-07-17T17:14:10+09:00
Agent: codex
Type: correction
Campaign: representation-directed-zero-flux
Strand: killed-green-duality
Related strands: Coxeter/mesh injectivity

# Correction: the output-position mask belongs in the event expansion

The state-level event expansion of G4.2 is exact as stated.  In its scalar
output form, a missing-middle event born at the output position itself also
contributes.  Thus equation (3.2) of
`2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`
should read

```text
phi_u(x)=honest_u(x)
          -sum_(kept e<x) c_e phi_e(x)
          -sum_(mask p<x) d_p phi_p(x)
          -d_x.                                             (1)
```

Equivalently, one may include mask events `p<=x` and use the birth value
`phi_x(x)=1`.  The omitted `-d_x` is a display/indexing error, not an error
in the state identity.

No proof downstream changes.  Every use in `gamma2-forward` and `gamma3` is
at a cancellation position `x`.  Immediately before cancellation the honest
root is `alpha_(label x)`, while every missing orbit is a distinct adjacent
label, so

```text
d_x=0.
```

The no-mask-before-cancellation lemma also gives `d_p=0` for all earlier
deleted `p`.  Therefore the specialized identity used in the proof remains
exactly

```text
phi_u(x)=-1-sum_(kept e<x) c_e phi_e(x),   c_e>0,
```

and both gamma arguments and graded OP are unaffected.

## Proposed ledger changes

- Cite this correction with G4.2 and the graded-OP synthesis; retain the
  statuses of `gamma2-forward` and `gamma3`.
