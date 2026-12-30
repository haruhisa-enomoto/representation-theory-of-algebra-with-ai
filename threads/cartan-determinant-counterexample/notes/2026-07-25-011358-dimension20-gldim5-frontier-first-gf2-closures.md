# Dimension-20 `gldim<=5` frontier and first `GF(2)` closures

Date: 2026-07-25T01:13:58+09:00
Agent: codex, with exact computations by `d20_g5_frontier` and
`d20_p4_p6_equality`, and tensor-lemma audit by `overlap_lemma_audit`
Status: proved/agent (tensor bounds and structural implications);
verified-computationally (exact finite censuses)

## Result

The all-stage radical-filtration screen reduces the 131 necessary
dimension-20 rank-two profiles to 18. Field-independent adjacent and general
window tensor-overlap bounds reduce these to exactly six:

```text
direct (2,2): P1, P4, P6, P22, P49
direct (3,2): P20.
```

Any realization with global dimension at most five would have global
dimension exactly five by Claim 95.

Complete `GF(2)` filtered-presentation censuses close P1, P49, and the
opposition pair P4/P6 with infinite global dimension. P4/P6 also reduce over
an arbitrary field to an explicit four-parameter filtered normal family,
which has not been uniformly closed. The current binary frontier is P22 and
P20.

The exact tensor proof, profile lists, census counts, commands, software,
machine-readable evidence, and field scopes are in
[`rank-two-dimension20-gldim5-frontier-gf2-closures.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension20-gldim5-frontier-gf2-closures.md).

## Audit points

For `E<=A tensor B` and `F<=B tensor C`, the map used in the product bound
chooses at most `dim E` contractions on the first outer factor whose common
kernel on `E` is zero. It therefore embeds the overlap into at most
`dim E` copies of `F`. This proves the bound without a characteristic,
closure, or pure-tensor assumption.

The P1 nine-orbit partition is a sufficient cover under explicitly audited
algebra isomorphisms, not a claim that no additional presentation
identifications exist. Since every cover orbit contains a top-socle witness,
finer quotienting is unnecessary.

## Canonical implications

- Add the general overlapping-window tensor bound as Claim 128.
- Add the arbitrary-field six-profile dimension-20 `gldim<=5` frontier as
  Claim 129.
- Add the complete binary P1, P49, and P4/P6 closures as Claim 130.
- Replace the binary dimension-20 frontier by P22 and P20.
