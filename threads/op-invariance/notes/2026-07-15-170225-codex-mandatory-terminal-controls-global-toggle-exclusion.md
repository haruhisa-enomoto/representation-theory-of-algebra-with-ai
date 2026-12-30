Date: 2026-07-15T17:02:25+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: global-coordinate-toggles, fixed-face-ownership, higher-anchors

# The mandatory crossing, loop, D4, and D5 controls cannot contain the first residual terminal sector

## Outcome

None of the mandatory crossing, loop-with-two-exits, hereditary `D4`, or
hereditary `D5` controls can supply the first terminal-wall sector surviving
the known global-coordinate contractions.

There are two different reasons.

1. The crossing, hereditary `D4`, and hereditary `D5` AR quivers are
   representation-directed.  The repaired two-shore source-projective toggle
   theorem therefore contracts their terminal wall charges separately on Q
   and S.
2. The cyclic loop control is outside that theorem, but its frozen exact
   certificate has full-family Q toggles `1,2`, full-family S toggles `4,5`,
   no positive raw anchor, and no relay.  Its two wall currents therefore
   contract before owner allocation or anchor transport.

Thus these controls are not merely positive examples: they are structurally
incapable of hosting the requested residue.  A first surviving sector must be
AR-cyclic and must have no global sign-reversing coordinate on at least one
shore.  Any anchor reservation must also leave a noncontractible residual.

This is a terminal-wall conclusion.  Wall-free terminal terms remain governed
by the established cross-shore translation bijection; no same-shore statement
about arbitrary wall-free terms is asserted here.

## 1. Acyclic-source barrier

Let `Gamma` be a finite acyclic loop-free exact translation-incidence quiver
such that every tau-defined vertex has a nonempty incoming middle.  The
corrected source theorem in
`2026-07-15-102655-codex-source-toggle-proof-repair-and-two-shore-minus-one-theorem.md`
proves that every graph source `p` is projective, all its arrow targets are
projective, and

```text
C |-> C triangle {p}
```

is a fixed-point-free sign-reversing involution on the terminal wall packets.
Exact incidence transports the nonempty-mesh hypothesis under reversal, so
the same argument applies independently to the S shore.  Consequently every
representation-directed exact control satisfying these mesh hypotheses has
zero Q and S terminal wall charge before any owner or anchor construction.

Hereditary Dynkin `D4` and `D5` are representation-directed, so this excludes
both hereditary mandatory controls uniformly.  It also excludes the
nonhereditary crossing control once its exact AR-arrow acyclicity is checked.

## 2. Exact crossing and D4 source certificates

The persistent split meshes in

```text
data/op-invariance/ladder_law_full_verification_v1.json
```

give the following exact source rows:

| control/shore | graph sources | source arrows | projective wall |
|---|---|---|---|
| crossing Q | `3,4` | `3->0, 4->0` | `0,1,2,3,4` |
| crossing S | `6,7` | `6->5, 7->5` | `1,2,5,6,7` |
| D4 Q | `1,2,3` | `1->0, 2->0, 3->0` | `0,1,2,3` |
| D4 S | `4` | `4->5, 4->6, 4->7` | `4,5,6,7` |

On all four rows the certificate verifies exact translation incidence,
nonempty incoming middles at every tau-defined vertex, arrow acyclicity, and
that every source and every source target is projective.  For example the
crossing Q topological order is

```text
3,4,0,9,2,10,1,8,11,12,5,6,7,
```

and the reverse order begins `6,7,5`.  Hence the hypotheses of Section 1 are
literal, not inferred from the crossing algebra's defining quiver.

The already enumerated hereditary `D4` Q terminal family has 96 wall terms.
Direct inspection of the frozen terminal certificate checks all 96 vertices
under each of the toggles `1,2,3`, with no failure.  Its stored S terminal
family is empty.  These finite checks corroborate the structural theorem but
are not used in place of it.

## 3. The cyclic loop is removed by a different exact mechanism

The loop-with-two-exits control has an AR cycle, so Section 1 does not apply.
The exact relay certificate instead records

```text
Q wall terms: 192,     global Q toggles: 1,2,
S wall terms:   8,     global S toggles: 4,5,
positive raw anchors: 0,
selected relays:       0.
```

The compatible Nakayama pairs are `(1,4)` and `(2,5)`, but no cross-shore
choice is needed for scalar charge: either displayed coordinate on each shore
pairs the whole family internally.  Because the anchor set is empty, there is
no anchor-relative complement which could break these pairs.  Owner branching
and higher allocation therefore never become terminal-charge gates on this
control.

## 4. Exact certificate and boundary

The targeted verifier is

```text
experiments/op-invariance/terminal_mandatory_controls_exclusion.py
data/op-invariance/terminal_mandatory_controls_exclusion.json
results/op-invariance/terminal_mandatory_controls_exclusion.md
```

run by

```text
uv run python experiments/op-invariance/terminal_mandatory_controls_exclusion.py
```

It reads only the three established exact artifacts named in its JSON,
checks their hashes, verifies the crossing/D4 graph hypotheses and D4 terminal
toggles, and asserts the loop counts, global coordinates, and empty-anchor
data.  Python byte-compilation and `git diff --check` pass.

This is not a new algebra census and it does not find the first surviving
sector.  It proves a precise search boundary:

- crossing and every representation-directed hereditary control are excluded
  by the two-shore source theorem;
- the mandatory cyclic loop is excluded by explicit full-family toggles;
- a next candidate must be AR-cyclic, lack a global wall-terminal coordinate
  on at least one shore, evade special signed total/TQ transport, and retain a
  noncontractible residue after anchors;
- only after those tests can simple owners, radical-direction absorption, and
  genuine multi-owner allocation become relevant.

The oriented raw-versus-relay two-cell problem remains a possible gate for a
reusable higher-anchor theorem, but none of these four controls makes it
necessary for terminal-charge cancellation.

## Proposed ledger changes

1. Under O10, record that the mandatory crossing/loop/hereditary-D4/D5
   controls cannot supply the first post-toggle residual: crossing/D4/D5 are
   removed by the two-shore acyclic-source theorem, and loop by its exact
   full-family coordinates with empty anchors.
2. Narrow the next discriminator to an AR-cyclic actual algebra with no global
   terminal-wall coordinate on at least one shore and with a noncontractible
   anchor-relative residue.
3. Treat the exact source labels and loop counts as a scoped verification of
   the existing global-toggle mechanism; no new universal terminal theorem,
   weak OP theorem, graded OP theorem, or counterexample is claimed.
