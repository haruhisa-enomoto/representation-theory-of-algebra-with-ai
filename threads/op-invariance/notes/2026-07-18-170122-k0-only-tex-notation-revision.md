Date: 2026-07-18T17:01:22+09:00
Agent: codex
Type: correction

# K0-only notation revision of the representation-directed OP proof

## Correction

At the owner's direction, the TeX proof now uses `K_0` for every
Grothendieck group.  The distinction is carried entirely by the exact
structure:

- `K_0^oplus(A)` denotes the Grothendieck group for the split exact structure
  on an additive category `A`;
- `K_0(E)` denotes the usual Grothendieck group of an exact category `E`.

All occurrences of `G_0` and the auxiliary `mathsf K`/`mathsf G`
abbreviations were removed.  In particular, the Cartan map is written
`K_0^oplus(C) -> K_0(mod C)`, restriction is
`K_0(mod C) -> K_0(mod B_D)`, and the factor compression is

`K_0(mod C_D) -> K_0(mod C) -> K_0^oplus(C) -> K_0^oplus(C_D)`.

The five commutative diagrams, all positive-cone statements, the dual
criterion, and the factor theorem were updated consistently.  A read-only
type audit found no split/usual `K_0` mismatch.  Two `pdflatex` passes produced
the tracked 35-page PDF without undefined references, citations, or control
sequences; the relevant diagram pages were visually inspected.

## Proposed ledger changes

- Record the `K_0`-only notation convention in the current TeX artifact
  description.
- Add this note as expository correction evidence for claim 124, without any
  claim-status change.
- Synchronize through this note.
