Date: 2026-07-14T22:58:30+09:00
Agent: codex
Type: correction
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: extriangulated-factors, shell-interaction

# Rank-zero qualification for the arbitrary-packet top coefficient

The top-coefficient formula (3.3) in
`2026-07-14-225633-codex-arbitrary-packet-extriangulated-dictionary.md`
is to be read under the hypothesis

```text
m=|ind U_R| >= 1.
```

If `m=0`, then `U_R` is the zero category, all four family polynomials are
`1`, and both shell sets are empty.  The family equalities and shell-charge
formula remain valid, but the notation `[q^(m-1)]` is omitted.

No other statement of the arbitrary-packet dictionary changes.

## Proposed ledger changes

- State the two top-coefficient identities only for `m>=1`; handle the zero
  factor separately by `F_Qamb=F_Dfl=F_Samb=F_Infl=1`.
