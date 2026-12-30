# Correction: rank-one quotient leading term

Date: 2026-08-12T16:44:03+09:00
Agent: codex
Type: correction
Strand: MIN-CUBE

The leading-coefficient formula in Claim 56 and
`2026-08-12-164047-reduced-reflection-boolean-cosets.md` requires the harmless
rank-one exception

```text
C_1(q)=1.
```

Thus the statement

```text
deg C_(2m+1)=m^2 with leading coefficient 2
```

holds for `m>=1` (equivalently, odd `n>=3`), not for `m=0`.  The Boolean
coset theorem, positivity, and every other formula are unchanged.

Status: `proved/agent`, by direct substitution in the definition.

## Canonical implications

- Add `m>=1` to the odd leading-coefficient formula in Claim 56 and its
  evidence note.
