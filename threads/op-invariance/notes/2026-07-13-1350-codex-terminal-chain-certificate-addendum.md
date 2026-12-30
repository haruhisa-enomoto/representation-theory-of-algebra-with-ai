Date: 2026-07-13 13:50 JST
Agent: codex
Type: computation

# Addendum: durable certificate for the terminal walk-chain hostile control

Section 6 of
`2026-07-13-1340-codex-terminal-walk-chain-peeling-theorem.md` records an
exact QPA/GF(2) control for the seven-vertex three-walk algebra, but that note
did not give the required experiment/data/result locators.  The matching
durable triplet is now:

```text
experiments/op-invariance/terminal_walk_chain_certificate.py
data/op-invariance/terminal_walk_chain_certificate.json
results/op-invariance/terminal_walk_chain_certificate.md
```

Run from the repository root with

```bash
bash tools/uv-run python experiments/op-invariance/terminal_walk_chain_certificate.py
```

The rerun on 2026-07-13 found 21 indecomposables and 11,520 closed
subcategories and checked, coefficient by coefficient,

```text
R_Q(A;q)=R_S(A;q)=R_Q(A^op;q)
 =[4]!_q[6]!_q[4]!_q/([3]!_q)^2.
```

All four emitted Boolean checks pass.  Conventions and exact scope are
printed by the script and stored in both output files.  This remains a
finite hostile control only; the unbounded proof is the marked leaf peel in
the 13:40 theorem note.  The independent proof audit is recorded in
`2026-07-13-1345-codex-terminal-chain-independent-audit.md`.

## Proposed ledger changes

None without owner instruction.  If the terminal-chain theorem is later
recorded, cite this triplet only as its exact computational control.
