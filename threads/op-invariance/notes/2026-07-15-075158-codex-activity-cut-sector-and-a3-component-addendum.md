Date: 2026-07-15T07:51:58+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: marked-ideal-factors, nakayama-characteristics, cut-walls

# Addendum: the bounded cut sector and the inward-A3 compensation component

## Purpose

This is an append-only companion to
`2026-07-15-074644-codex-mandatory-mark-activity-boundary.md`, read with its
mesh-display correction
`2026-07-15-074808-codex-mandatory-mark-activity-mesh-display-correction.md`.
It distinguishes the literal internal-activity cells from a possible
external/cut sector and records the exact intersection component containing
the single-mark obstruction from
`2026-07-15-073643-codex-nakayama-boundary-single-mark-obstruction.md`.

## 1. Internal activity versus cuts

For an admissible final packet `B`, the interval

```text
[B minus sigma_B^+, B]
```

is naturally an **internal-activity** cell: its Boolean directions delete
mandatory genuine-shell labels from a fixed admissible top.  By the
mandatory-wall theorem, a nonadmissible packet instead has an intrinsic
`S+` obstruction outside the full extriangulated wall (or the dual `S-`
obstruction).  Such a cut has no genuine shell label, so it cannot occur in
the internal packet `sigma_B^+`.  It is therefore reasonable to ask whether
the failed interval partition is missing an external/cut-activity sector.

The cyclic Nakayama obstruction gives a minimal exact test, but supports only
a signed version of that idea.

## 2. Exact cyclic-Nakayama cut count

For

```text
A=k(1 -a-> 2 -b-> 1)/(aba,bab),
```

the internal plus and minus interval unions each have:

```text
63 distinct members of the 64-element Boolean cube,
5 double-covered members,
1 hole H={0,1}.
```

At the hole, the shell-support hypergraph is

```text
[empty, empty, empty, empty]
```

on both sides.  Thus `H` has four old-undetected objects with no genuine
shell support: exactly four intrinsic cut obstructions outside the full wall.

This makes a cut correction numerically plausible.  If `O_1,...,O_5` are the
five overlap members, the incidence multiplicity of the internal cells is
repaired to the Boolean-cube indicator by

```text
[H] - [O_1] - ... - [O_5].                                  (2.1)
```

Its augmentation is `1-5=-4`, matching the number of cuts.

This numerical match is not yet an incidence theorem.  There is no canonical
assignment of the four cuts to the five overlaps in the present data.

## 3. Unsigned external intervals cannot repair the example

The internal union already contains every Boolean-cube member except `H`.
Consequently, any nontrivial Boolean interval grown upward from `H` meets the
existing internal union.  Adding the singleton cell `{H}` fills the hole but
does not remove any of the five duplicate incidences.  More generally, merely
adjoining unsigned external/cut marks can only preserve or increase overlap;
it cannot disjointize the existing internal cells.

Thus a cut sector could still work in principle only if it also changes
ownership or carries signs—for example, a cut-labelled Cech differential
whose contribution is (2.1).  The exact `-4` charge is a discriminator for
such a construction, not evidence that a canonical differential exists.

## 4. Exact inward-A3 cross-packet compensation

The packet

```text
B={0,1,2}
```

from
`2026-07-15-073643-codex-nakayama-boundary-single-mark-obstruction.md`
has

```text
sigma_B^+={1},       sigma_B^-=empty.
```

It lies in one rank-three connected component of the plus/minus cell-
intersection graph with five packet labels on each shore:

| packet `C` | `sigma_C^+` | `sigma_C^-` |
|---|---|---|
| `{0,1,2}` | `{1}` | `empty` |
| `{0,2,4}` | `{0,2}` | `{4}` |
| `{0,3,4}` | `{0}` | `{3}` |
| `{2,4,5}` | `{2}` | `{5}` |
| `{3,4,5}` | `empty` | `{3,5}` |

Both shores have the mark-size histogram

```text
size 0: 1,       size 1: 3,       size 2: 1.                (4.1)
```

This is the exact cross-packet compensation that the packetwise Nakayama-pair
mechanism cannot supply.  On this disjoint-control component, the
triangular-inversion theorem from the main activity note proves (4.1) from
the common component domain and rank purity.  It does not choose a canonical
pairing of the five packets.

## 5. Scope and status

The updated permanent verifier

```text
uv run python experiments/op-invariance/cumulative_marked_activity_probe.py
```

checks the four-cut hole and records the full A3 component in
`data/op-invariance/cumulative_marked_activity_probe.json`; the human-readable
table is in `results/op-invariance/cumulative_marked_activity_probe.md`.

- The impossibility of repair by merely adjoining unsigned external
  intervals is `proved/agent` for the cyclic-Nakayama witness.
- The four-cut count, five overlaps, one hole, correction augmentation `-4`,
  and A3 five-packet component are `verified-computationally` in the stated
  exact unvalued controls.
- A universal signed cut-incidence complex, universal rank purity, and OP
  remain open.

No longer campaign is opened here.  The bounded conclusion is that literal
internal activity is insufficient, while a future cut sector would have to
be signed or ownership-changing and pass the exact `-4` cyclic test.

## Proposed ledger changes

- Clarify that the canonical intervals are internal-activity cells; intrinsic
  `S+`/`S-` cuts are an external sector absent from `sigma_B^+/-`.
- Record the cyclic-Nakayama discriminator: the unique hole has four empty
  shell-support edges, while the five overlaps require the signed correction
  (2.1) of augmentation `-4`; unsigned external intervals cannot disjointize
  the family.
- Record the exact inward-A3 five-packet component (4.1) as cross-packet
  compensation for the packetwise Nakayama-mark obstruction.
- Keep a signed cut/Cech sector only as a possible future mechanism, not as a
  constructed theorem.
