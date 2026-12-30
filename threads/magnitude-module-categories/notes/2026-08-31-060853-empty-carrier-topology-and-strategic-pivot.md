# Branching-empty carrier topology and strategic pivot

Date: 2026-08-31T06:08:53+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claim 70.  This note classifies the branching-empty hook-cut blocks
which are incident with mixed hooks in the exact 748-state corpus.  The
classification is `verified-computationally` in that scope only.  It refutes
the proposed simple-path model for empty carriers and narrows the carrier
isolation evidence to four through-carrier occurrences.  No universal
isolation or branching-block positivity theorem is proved.

## 1. Empty carriers are not alternating paths

For an empty carrier record

```text
(o,m,b,n00,n22,i,e),
```

where `o` is its number of arrow orbits, `m` its number of retained nonmixed
two-meshes, `b` the first Betti number of its orbit--mesh incidence
multigraph, `n00,n22` its two-mesh type counts, and `i,e` the incoming and
outgoing mixed-hook multiplicities.  Among the 92 empty carriers incident
with a mixed hook, the verifier finds 20 different profiles.  The ranges are

```text
1 <= o <= 4,       0 <= m <= 6,       0 <= b <= 3,
0 <= i <= 6,       0 <= e <= 4.
```

In particular an empty carrier can contain genuine incidence cycles and can
have several parallel entrances or exits.  Thus it cannot in general be
encoded by one alternating word of type `00`, type `22`, and mixed switches.
Any proof which suppresses empty carriers must retain their internal
arrow-orbit incidence and mixed-hook multiplicities.

The complete 20-row profile is stored in the schema-4 machine-readable
output under

```text
hook_cut_branching_blocks.empty_carrier_profile.
```

## 2. There are only four through-carrier occurrences

Only four empty carriers have both positive incoming and positive outgoing
mixed-hook multiplicity.

1. In `incidence_6_28_terminal_0`, the carrier has two arrow orbits, one
   type `00` and one type `22` two-mesh, Betti number one, two incoming hooks,
   and one outgoing hook.  Its predecessor and successor are the same
   weight-two branching block of type profile `33,12,02,03`.
2. In `incidence_6_35_terminal_0`, the same carrier topology returns to the
   same weight-two branching block of type profile `00,12,03,13`.
3. In `incidence_6_48_terminal_0`, a one-orbit carrier with no retained
   two-mesh lies between two branching-empty blocks.  It has two incoming
   and three outgoing hook occurrences.
4. In `s5_S5_11.12.23.31_rad3+aa_terminal_0`, a one-orbit carrier with no
   retained two-mesh leaves a weight-six branching block of type profile
   `02,03,03,12,12,13` and enters a branching-empty block.  It has three
   incoming and four outgoing occurrences.

Consequently the zero reduced edge count in Claim 70 is not a consequence of
there being no empty through-carriers.  Empty through-carriers exist, and one
can even leave a branching block; in the exact corpus they either return to
the same positive block or terminate without reaching another branching
block.

Evidence and regeneration:

- [`verify_arrow_orbit_mesh_hall.py`](../../../experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py)
- [`arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)
- local machine-readable output
  `data/magnitude-module-categories/arrow-orbit-mesh-hall.json`

The conventions are the source-faithful `qpa` Python binding 0.1.0, `GF(2)`,
right modules, left-to-right path composition, and uncapped knitting.

## 3. Consequence for the proof search

Brenner's translated-map switch theorem does not attach directly to the
upper and lower arms of one mesh.  If `theta` denotes arrow translation, the
same-mesh upper arm is `theta(g)`, whereas the direct translate in Brenner's
theorem is represented after two arrow-translation steps, `theta^2(g)`.
Therefore the richer carrier topology forces a proof based on that theorem
to retain whole polarity histories along the arrow orbits.  A local
`00`/`22` word or a raw block order cannot supply carrier isolation.

Carrier isolation remains a legitimate secondary theorem, but it no longer
has the best expected value as the primary route.  Even if proved, it would
not control serial type `33` or type `00` defects inside one branching block.
The primary local target should revert to Claim 69's degree-ranked
exceptional-core inequality: contract distinct-index ranked continuations
and charge every residual monochromatic defect to an aligned positive unit
or an actual Auslander--Reiten boundary exit.  The mixed-hook carrier problem
should be revisited only if that block-internal argument needs boundary
separation.

## Canonical implications

- Refute the simple alternating-path model for branching-empty carriers.
- Preserve the four exact through-carrier examples as regression fixtures.
- Keep mixed-hook carrier isolation as a secondary, not primary, target.
- Return the live proof search to the degree-ranked exceptional-core
  inequality inside one branching block.
