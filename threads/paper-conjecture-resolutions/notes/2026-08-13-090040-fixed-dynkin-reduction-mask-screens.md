# Fixed Dynkin-reduction mask screens

Date: 2026-08-13T09:00:40+09:00
Agent: Codex (GPT-5)

## Status

Verified computationally in the exact finite scopes below.  This checkpoint
does not resolve the wild-hereditary no-gap conjecture.

## Method

For a fixed oriented Dynkin quiver `Q₀`, consider every quiver obtained by
replacing a subset of its nonedges by double arrows in a fixed topological
direction.  Igusa--Zhou's characterization of maximal green sequences for
acyclic quivers with multiple edges imposes the survival conditions separately
for each doubled pair.  The verifier therefore propagates, at every `Q₀` seed,
the inclusion-maximal masks of doubled pairs allowed by paths reaching that
seed.  At each terminal length it retains the resulting antichain.

If every mask occurring at length `ℓ+1` is contained in some mask occurring at
length `ℓ`, then every doubled-edge quiver possessing an MGS of length `ℓ+1`
also possesses one of length `ℓ`.  Testing these containments for all adjacent
terminal lengths proves the interval property for all masks simultaneously.
The implementation reconstructs the contribution of each doubled pair from
the current `C`-matrix and uses exact integer mutation.

The simultaneous implementation was compared with the original two-seed
product recursion for every nonempty mask over the displayed `A₄`, `D₄`, and
`A₅` orientations; all length supports agreed.

## Completed exact scopes

For the following standard topological orientations:

```text
A6  0→1→2→3→4→5:                          1,023/1,023, no gaps
D6  0→2←1, 2→3→4→5:                       1,023/1,023, no gaps
E6  0→2←1, 1→5, 2→3→4:                    1,023/1,023, no gaps
A7  0→1→2→3→4→5→6:                       32,767/32,767, no gaps
D7  0→2←1, 2→3→4→5→6:                    32,767/32,767, no gaps
```

The `A₇` reduction had terminal antichains at every length from 7 through 28;
the `D₇` reduction had them at every length from 7 through 42.  The adjacent
mask-containment test succeeded throughout.

For the `E₇` orientation `0→2←1`, `1→6`, `2→3→4→5`, the independent sparse recursion completed
all

```text
C(15,1)+C(15,2)+C(15,3)=575
```

masks with at most three doubled nonedges, again with no gaps.  A subsequent
all-mask simultaneous `E₇` run was stopped before completion.  It is not
evidence for any additional finite scope and left no running process.

Commands:

```text
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simultaneous A 7
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simultaneous D 7
```

The exact conventions, earlier census, verifier, and machine-readable summary
are linked from
[`no-gap-wild-hereditary-screen.md`](../../../results/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.md).

## Boundary

These results cover all placements of multiple edges only over the stated
fixed orientations.  They do not cover every orientation of `A₆`, `D₆`, `E₆`,
`A₇`, or `D₇`, and they do not address simple wild reductions.  Claim 12
therefore remains at its stronger uniform rank-at-most-five scope and is not
broadened by this note.

The owner parked the campaign after this checkpoint.
