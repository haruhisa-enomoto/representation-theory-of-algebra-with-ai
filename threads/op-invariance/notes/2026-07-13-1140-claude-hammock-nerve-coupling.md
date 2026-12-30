Date: 2026-07-13 11:40 JST
Agent: claude
Type: computation

# Obligation (X) entry: the coupling is the nerve of the hammock cover; A3-fork hand verification; row 24 is the string shadow

Independent OP campaign phase 2, hammock program
(`2026-07-13-1045` program; `2026-07-13-1120` obligations (F),(D)
proved). This note records the (X)-structure and a complete hand
verification on the hereditary A3 fork — the ledger's mandatory first
control (Adversarial checklist item 6).

## 1. A3 fork `1→2←3`, everything by hand

`ind = {S1, S2, S3, P1 = [12], P3 = [32], N = I2}` (6 modules).
Hammocks (composition-factor supports, Lemma F conventions):

```text
H_S1 = {P1, N, S1}   — chain P1 < N < S1 (ℓ ≡ 1)
H_S3 = {P3, N, S3}   — chain P3 < N < S3 (ℓ ≡ 1)
H_S2 = {S2, P1, P3, N} — diamond S2 < {P1, P3} < N (ℓ ≡ 1)
```

Peak rules from (Cov_E), computed from actual Hom spaces:

- root `S1` (top `S1`): stems in `H_S1` surjecting onto it: `P1`, `N`
  → rule: `S1` forced by `P1 ∈ K` or `N ∈ K`; dually `S3`.
- root `S2`: `Hom(P1, S2) = Hom(N, S2) = 0` (`S2` is in no top except
  its own) → never forced. Roots `P1`, `P3`: `Hom(N, P1) = 0` (image
  would be a common quotient/submodule; none exists) → never forced
  (projectives).
- root `N` (top `S1 ⊕ S3`): `Cov_{S1}` needs `P1 ∈ K` (the image of
  `P1 ↪ N` maps onto the `S1`-part of `top N`; `Hom(S1, N) = 0`), and
  `Cov_{S3}` needs `P3 ∈ K` → rule: `N` forced iff `P1, P3 ∈ K` — the
  known two-arm junction (row 17's corrected forcing), now arising as
  the CONJUNCTION OF TWO SINGLE-HAMMOCK CONDITIONS.

This is the trap case that killed brick-labels and single-string
contraction; the per-hammock factorization reproduces it exactly.

## 2. The coupling structure

A subset `K ⊆ ind A` is determined by its restriction tuple
`(K ∩ H_E)_E` subject to CONSISTENCY on overlaps `H_E ∩ H_{E'}`
(modules with both composition factors). Closedness is per-hammock
(Lemma F); so

```text
R_Q(A;q) = Σ over overlap-consistent tuples of per-hammock
           rule-closed configurations, graded by |K|
```

— an aggregation over the NERVE of the hammock cover, with each
hammock's contribution self-dual (Lemma D). The S-side is the same
nerve with socle-rules. OP = invariance of this nerve aggregation under
the per-hammock dualities.

**Row 24 (uncrossed nerve v2) is the string shadow of this statement**:
for string algebras, hammocks are thin and follow maximal strings, and
the inclusion-exclusion over maximal strings/overlap factorials is the
nerve aggregation in the uncrossed case. The crossing algebra — which
broke the naive nerve formula (row 21/24 history) — is therefore the
mandatory stress case for any (X) calculus: its hammock nerve carries a
correction that the string-level nerve missed. The FS-L transfer
(`2026-07-13-0345`) is the proved prototype of a one-overlap
aggregation (threshold coordinates on a chain interface, uncorrelated
against the geometric weights).

## 3. Next steps (exact)

1. (R)+(X) implementation: emit per-hammock rule hypergraphs for the
   battery from QPA Hom data (tops, radicals); machine-verify Lemma F
   on all 16 battery algebras; compute the nerve corrections on
   comm_square, crossing, lollipop — the first quantitative look at
   what the per-hammock dualities do NOT capture.
2. Chain/thin sectors: classify battery hammocks by shape (chain,
   diamond, grid); prove the aggregation identity for the all-chain
   sector with the FS-L transfer.
3. Confront the ledger's dead ends before any assembly claim: per-E
   fiber equality is FALSE (row 24 history) — the nerve aggregation
   must couple, not factor; any "per-hammock profile identity" claim
   dies on that precedent by design.

## Proposed ledger changes

None (progress/computation note). If recorded: annotate the hammock
program row with "coupling identified as nerve-of-cover aggregation;
A3-fork hand verification; row 24 = string shadow; crossing = stress
case."
