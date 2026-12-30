Date: 2026-07-13 13:33 JST
Agent: codex
Type: correction

# Scope correction for the deletion-cube induction sentence

Theorem 5.1 of
`2026-07-13-1329-codex-forced-boundary-positivity-and-deletion-cube.md`
is valid for any subset bijection `sigma` satisfying its two displayed
equalities.

The following explanatory sentence about induction should include one extra
hypothesis.  To say that the `W=empty` term uses OP for `B` and every other
term uses a proper vertex quotient, require

```text
sigma(empty)=empty,
sigma(W) is nonempty for W nonempty.                    (0.1)
```

This is automatic when `sigma` is induced by a bijection of the boundary
vertices, which is the intended clean application.  Without `(0.1)`, the
termwise matching theorem remains correct, but that particular induction
description need not apply.

No packet formula, positivity theorem, or hostile control changes.

## Proposed ledger changes

None.
