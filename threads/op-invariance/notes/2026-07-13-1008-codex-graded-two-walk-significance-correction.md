Date: 2026-07-13 10:08 JST
Agent: codex
Type: correction

# Significance correction to the graded two-walk scope audit

This is a mandatory correction to the significance assessment in
`2026-07-13-1001-codex-graded-two-walk-scope-audit-and-socle-repair.md`.
The formula and the S-side socle-poset repair in that note are unchanged.

## The OP class was already covered

Although `A_{k,e,m}` itself has indegree two at `z_1`, its opposite has
indegree at most one everywhere and no oriented cycle.  It is a string
algebra in the exact scope of ledger row 3 / Theorem `thm:main` of
`paper/op_invariance/op_theorem.tex`.  Applying that theorem to
`A_{k,e,m}^op` and using

```text
R_Q(A) = R_S(A^op),   R_S(A) = R_Q(A^op)
```

already proves OP, and indeed the same closed product formula, for
`A_{k,e,m}`.  At the branch vertex of the opposite, the two outgoing
nonzero path lengths are `k` and `e-1`, giving the Gaussian factor

```text
Gauss(k+e+1,k+1)_q;
```

the remaining one-arm vertex factors multiply to the chain factors in the
socle-poset proof of the preceding note.

Therefore the commits `f67b837`, `e054054`, `5f792bd` and the repair note do
**not** enlarge the already proved OP class.  They should not be advertised
as a new class theorem beyond ledger row 3 (closed under taking opposites).

## What is genuinely new

The substantive gain is method-level and row-24-local:

1. an independent graded two-walk gluing proof of the factorial-ratio nerve
   formula for an unbounded all-one-sense interface;
2. an explicit direct-sum/peak-conjunction transfer for arbitrarily many
   two-peak roots;
3. the beta-universal eigenvector identity, which is a plausible composable
   interface tensor for extensions beyond the in-degree-one theorem; and
4. the elementary socle-poset proof, which repairs the false opposite
   isomorphism without invoking row 3.

This is real progress toward the *mechanism* conjectured in ledger row 24,
but it gives no new logical coverage of string PV (row 25) or general OP.
The next genuinely enlarging step is the mixed-sense identity (TBI) stated in
the preceding audit for a sign word not reducible, on either side, to the
in-degree-one theorem; after that, arbitrary no-band string data still need
the higher-interface/crossing tensor identity.

## Proposed ledger changes

None without owner instruction.  If this result is later recorded, describe
it as a new proof mechanism / proved sector of the row-24 nerve identity, not
as a new OP algebra class.
