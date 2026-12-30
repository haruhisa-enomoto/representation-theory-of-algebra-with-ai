Date: 2026-07-15T09:24:47+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, exact-euler-characteristics, translation-quiver-realizability

# Independent reproof of the terminal sink-SCC theorem

## Outcome

The sink-SCC theorem, ancestor-cone locality, and kept/deleted grading
correction in
`2026-07-15-091402-codex-terminal-wall-charge-sink-scc-collapse-and-a3-internal-cancellation.md`
survive an independent proof audit.  The exact inward-`A3` certificate also
reproduces the stated `0/8` shore asymmetry and four internal toggle pairs.

Accordingly row 70 may be used unconditionally at `proved/agent`, with

```text
independently reproved: codex 2026-07-15.
```

This audit does not prove universal terminal-charge balance.

## 1. Ancestor-cone locality

Fix `t` in a packet `D` and let `C` be the vertices of `D` which have a
directed path to `t`.  If `x` lies in `C` and `y->x` is an internal arrow of
`D`, then `y` also lies in `C`; hence the incoming middle of `x` is unchanged
after restriction from `D` to `C`.

If the factor translate `tau_D x` is retained, the incoming middle is nonzero.
Choose `y->x`.  Exact translation incidence gives `tau x->y`, so

```text
tau x -> y -> x -> ... -> t.
```

Thus `tau x` lies in `C` as well.  Every term of the positive-part ladder is
therefore unchanged inductively, including whether it reaches the factor
projective wall.  This closes the translate-outside-the-cone caveat exactly at
the stated translation-incidence scope.

## 2. Sink-SCC alternating sum

Let `K_1,...,K_s` be the sink components of the condensation DAG of
`Gamma[C]`.  The ancestor cones of selected dead endpoints cover `C` exactly
when the selection meets every `K_i`: necessity follows because a sink cannot
reach another component, while sufficiency follows because every component of
a finite DAG reaches a sink.

The cone-cover alternating sum factors over SCCs.  In a sink component it is

```text
sum_(empty != U subset Dead(C) intersect K_i)(-1)^|U|=-1
```

when that intersection is nonempty.  Dead vertices in a nonsink component are
unconstrained and contribute `(1-1)^m=0` when `m>0`.  Therefore

```text
mu(C) != 0
iff every sink SCC contains a dead vertex
    and no nonsink SCC contains one,

mu(C)=(-1)^s
```

in the surviving case.  No independence or realizability hypothesis beyond
the already computed dead set enters this finite-digraph step.

## 3. Kept-size grading

For the deleted-size polynomial `F`, Theorem M has terms

```text
mu(C)x^|C|(1+x)^(n-|zone(C)|).
```

The kept profile is `LP(q)=q^n F(q^-1)`.  At `q=-1`, only full-zone terms
survive and each contributes

```text
(-1)^n mu(C)(-1)^|C|.
```

Hence the global factor `(-1)^n` in the audited note is necessary.  It cancels
from the reversal comparison because reversal preserves `n`.

## 4. Exact certificate audit

A read-only check of
`data/op-invariance/terminal_wall_charge_scc_probe.json` gives:

```text
all four A2/A3 orientations: zero SCC-formula failures;
all four: LP(-1)=(-1)^n times the full-zone charge;
inward A3 terminal wall counts: Q/S = 0/8.
```

On the S shore the terminal masks are

```text
19,22,27,30,51,54,59,62.
```

XOR with `8=2^3` gives the four pairs

```text
19<->27, 22<->30, 51<->59, 54<->62.
```

Every term has `mu=-1`, dead set `{1}`, and sink-SCC set `{{1}}`; each pair
has opposite signed charge.  Thus the vertex-`3` toggle certificate and the
failure of direct cross-shore term matching are exact.

## Status

- Ancestor-cone locality, the sink-SCC formula, and the grading correction are
  independently reproved at `proved/agent`.
- The A2/A3 certificate is independently re-read and its exact assertions
  checked.
- Same-shore Morse cancellation beyond the displayed `A3` control, critical
  packet classification, and reversal of the critical residue remain open.

## Proposed ledger changes

- Add `independently reproved: codex 2026-07-15` to row 70.
- Make no further claim about universal terminal-charge balance.
