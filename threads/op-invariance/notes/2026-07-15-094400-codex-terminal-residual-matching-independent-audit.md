Date: 2026-07-15T09:44:00+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, signed-morse-matching

# Independent audit of the residual-coordinate terminal matching

## Verdict

The ordered residual-coordinate theorem in
`2026-07-15-093925-codex-terminal-wall-residual-matching-and-first-toggle-obstruction.md`
is correct.  I independently checked its signed matching and lexicographic
acyclicity proof, inspected the implementation, and reran the permanent
verifier.  The theorem is a universal reduction of terminal wall charge to an
unmatched critical residue; it is not a proof that the residue is empty.

The exact inward-`A3` pairing, projective-only lollipop/Nakayama residues, and
the loop-with-two-exits obstruction to the raw pointwise first-toggle rule all
reproduce.  Wall-priority stagewise matching is perfect on the seven-control
battery, but universal perfectness remains `open`.

## 1. Proof audit

Let `F` be a signed subset family with

```text
epsilon(C)=(-1)^(|C|+sigma(C)).
```

At coordinate `v_i`, pair the still-unmatched endpoints of every Boolean edge
whose `sigma` parities agree.  Each endpoint has at most one partner at that
stage, and endpoints are removed after pairing, so the selected edges form an
involution.  Toggling one coordinate changes `|C|` by one while preserving
`sigma` parity, hence reverses the sign.  Removing all pairs therefore leaves
exactly the signed critical residue.

The lexicographic acyclicity argument is also valid.  In a directed alternating
cycle after reversing matched edges, choose the least stage `i` of a matched
edge on the cycle.  Every cycle vertex is incident with its unique matched
edge on the cycle, so every such vertex survived until at least stage `i`.
Consequently no unmatched upward cycle edge can have coordinate below `i`:
its two endpoints would have been paired at that earlier stage.  A downward
matched `v_i` edge removes the `v_i` bit, so some upward edge must restore it;
both endpoints of that edge survived to stage `i`, where they would have been
the unique `v_i` pair.  This contradicts that the edge was unmatched.  The
argument works independently in the two parity fibers of `sigma`.

For the terminal family, taking `sigma(C)=s(C)` is exact.  Requiring both
endpoints to be terminal wall packets certifies full zone, wall contact, and
the complete sink-SCC admissibility condition; equal `s` parity is precisely
the remaining sign condition.  No unproved hammock-stability assertion is
hidden in this application.

The stated sufficient projective-toggle criterion is correct as well.  A
projective singleton source SCC with an outgoing arrow is dead-free and
nonsink.  If deleting it leaves the retained dead set and sink SCCs unchanged,
then `s` is unchanged; the separate full-zone and residual-wall hypotheses
put both endpoints in the terminal family, so their charges cancel.

## 2. Independent computational check

I ran

```text
uv run python -m py_compile experiments/op-invariance/terminal_wall_charge_scc_probe.py
uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py
```

The run returned zero sink-SCC failures, inward-`A3` wall counts `0/8`, four
vertex-`3` pairs, and wall charges `0/0`.  The stored lollipop summary again
has no Q critical packet and exactly the two S/reversed critical packets before
full-characteristic continuation, after which the critical set is empty.

Inspection of
`data/op-invariance/terminal_wall_charge_scc_probe.json` also confirms the
minimal loop-with-two-exits family.  For the spectator-free member, masks
`1009` and `2033` legally toggle vertex `10`, while mask `1017` first toggles
vertex `3` back to `1009`; mask `2041=1017 union {10}` retains full zone and
wall contact but has empty death set and coefficient zero.  Thus the pointwise
map is genuinely noninvolutive for exact ladder data, rather than failing only
an auxiliary ordering convention.

## 3. Exact status

- `proved/agent`, independently reproved: ordered residual-coordinate
  sign-reversing matching and reduction to critical charge.
- `proved/agent`, independently checked: the hammock-inert projective-toggle
  sufficient criterion.
- `verified-computationally`: wall-priority full-characteristic matching is
  perfect on the seven stated exact controls and both orientations.
- `refuted`: the unqualified pointwise first-legal tau-characteristic rule.
- `open`: universal wall-priority perfectness, terminal wall-charge balance,
  and scalar OP at `q=-1`.

## Proposed ledger changes

- Adopt the parent note's proposed extension of row 70, adding
  `independently reproved: codex 2026-07-15` for the residual-coordinate
  matching theorem and retaining the critical-residue/perfectness gap.
- Record the exact pointwise first-toggle obstruction as `refuted` and the
  seven-control wall-priority result only as `verified-computationally`.
