Date: 2026-07-16T15:31:59+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: hammocks, mesh-ladders, graded-cancellation

# The hereditary D4 grade current sees exactly the compulsory characteristic end walls

## Outcome

The positive grade current in
`2026-07-16-152728-codex-source-hammock-bigraded-current.md` can be aligned
exactly with the length-two coordinate resolution from claim 99.

In the old labels

```text
P_1=4,        I_0=2,        I_2=3,
```

where `P_1` is the central simple projective of
`B=k(0->1<-2)` and `I_0,I_2` are its two outer simple injectives.  Label `1`
is the new simple injective in the deleted composition hammock.  Direct exact
enumeration gives the following family-level toggle laws:

```text
Q-closed family: coordinate 4 is freely toggleable;
S-closed family: coordinates 1,2,3 are freely toggleable.       (0.1)
```

No other coordinate is freely toggleable on the corresponding side.  Hence,
with `A_Q,B_S in N[x,z]`, one has

```text
F_Q=(1+x)A_Q,
F_S=(1+z)(1+x)^2 B_S.                                      (0.2)
```

The factorization from the parent note is therefore equivalently

```text
A_Q-(1+z)(1+x)B_S=z(z-x)P_(D4),                           (0.3)
```

where `P_(D4)` is the explicit all-positive polynomial in that note.

The coordinates in (0.1) are not accidental.  The tensorwise obstruction was

```text
0 -> Hom_B(I_0 direct-sum I_2,-)
  -> Hom_B(I_1,-)
  -> Hom_B(P_1,-)
  -> D rad_B(-,I_1) -> 0.                                (0.4)
```

Thus the unique Q-free old endpoint is precisely the rightmost representable
coordinate `P_1`, while the two S-free old endpoints are precisely the two
left-wall summands `I_0,I_2`.  The remaining S-free factor `(1+z)` is the new
simple-injective toggle supplied by the source-deletion recurrence itself.

This gives the first direct anatomical evidence for the proposed
totalization: after the new simple-injective factor is separated, the
unmatched Boolean endpoint factors of the closure families are exactly the
endpoint objects in the complete Iyama characteristic.  The interior term
`I_1` is not freely toggleable and must be carried through the characteristic;
it cannot be replaced by an endpoint state swap, consistently with the
maximum-matching failure in the parent note.

The same permanent verifier now records all freely toggleable coordinates:

```text
experiments/op-invariance/source_hammock_bigraded_current.py
data/op-invariance/source_hammock_bigraded_current.json
results/op-invariance/source_hammock_bigraded_current.md.
```

## Status and next use

- `verified-computationally`: the exact toggle laws (0.1), the factorizations
  (0.2)--(0.3), and uniqueness of the listed free coordinates.
- `proved/agent`: the categorical identification of labels `4,2,3` with the
  three endpoint objects in (0.4), using the fixed claim-99 ordering.
- `open`: a chain-level derivation of (0.3) from (0.4), and the universal
  packet comparison.

The next construction should treat a complete old arrow-image
characteristic as a filtered Boolean/Koszul row: simple projective and simple
injective endpoint summands contribute the free factors, while interior
representables carry the differential.  Equation (0.3) is the exact D4
normalization such a construction must reproduce before any universal
Iyama-ladder argument is attempted.

## Proposed ledger changes

1. Refine the source-hammock current checkpoint by recording that, on the D4
   tensor obstruction, its free endpoint factors are exactly the objects in
   the compulsory length-two characteristic plus the new simple injective.
2. Keep a chain-level derivation from the characteristic open; do not infer it
   from polynomial factorization alone.
