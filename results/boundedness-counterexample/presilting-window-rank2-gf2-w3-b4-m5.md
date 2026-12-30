# Computation: the four-term window over the sixteen rank-two finite-global-dimension orbits, with module stalks

Date: 2026-09-02T07:46:20+09:00
Agent: claude
Status: verified-computationally

## Question and scope

Extension of
[presilting-window-rank2-gf2-w2-b4.md](presilting-window-rank2-gf2-w2-b4.md)
from the window `[0,2]` to the window `[0,3]`, with the same sixteen orbit
representatives of `boundedness-counterexample:37` over `GF(2)`, and with the
minimal projective resolutions of small self-orthogonal modules placed as
additional objects.

Exact scope, per orbit:

- every minimal complex of indecomposable projectives supported in a window
  of length at most four with at most four indecomposable projective summands
  in total (the 90 shapes of length at most three plus 16 shapes of length
  four), enumerated and reduced exactly as in the window-two record, with
  rigidity now decided through `Ext_B^1`, `Ext_B^2`, `Ext_B^3` over
  `B=A (x) R_3`;
- every indecomposable right `A`-module of total dimension at most 5,
  completed by the indecomposable injectives and the first AR translates of
  the simples, tested for all positive self-Ext (degrees one to three, the
  global dimension), and, when self-orthogonal, nonprojective, and of
  projective dimension at most 3, placed through its minimal projective
  resolution;
- every rigid indecomposable placed at every offset inside `[0,3]`, and the
  exact compatibility graph computed.

Candidate totals over the 16 orbits: 209,152 differentials after symmetry
reduction (24,384 of them of length four), 76,472 indecomposable and tested
for rigidity.  Per orbit, 100 indecomposable modules with completion, four
nonprojective self-orthogonal ones, all four of projective dimension at most
three.

## Conventions and encoding

As in the window-two record, with `N=3`; the line algebra has four vertices
and `dim B = 84`.  Module stalks: a self-orthogonal module `M` of projective
dimension `p` is the complex `P_p -> ... -> P_0` of its minimal projective
resolution, placed with its first term at offset `o`, that is the object
`M[-(o+p)]`; a placement isomorphic to an object already in the complex pool
is skipped.

## Implementation

- Program: `experiments/boundedness-counterexample/presilting-window-rank2-python-qpa.py`
  (the standalone version at repository commit 3320296f; the current version
  delegates the same computation to `lib/presilting_window_qpa.py`)
- Backend and version: `qpa` Python binding of the Rust QPA port, package
  `qpa-rust` 0.1.0, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root (one process per orbit, run in
  parallel):

```bash
uv run python tools/research_preflight.py --profile qpa
for k in 4 5 6 7 12 13 14 15 21 22 24 25 44 46 51 52; do
  uv run python experiments/boundedness-counterexample/presilting-window-rank2-python-qpa.py \
    --orbits $k --window 3 --multiplicity-bound 4 --module-bound 5 \
    --output data/boundedness-counterexample/presilting-window/w3-b4-orbit$k.json
done
```

- Deterministic; no seeds.  Wall time about 1,100--1,600 s per orbit.

## Output

- Machine-readable artifacts: `data/boundedness-counterexample/presilting-window/w3-b4-orbit<k>.json`
  and the merged file
  `data/boundedness-counterexample/presilting-window-rank2-gf2-w3-b4-m5.json`.
- Decisive invariants, identical in every orbit: rigid types 6, module
  stalks placed 3 (the two injectives and one first AR translate, all of
  projective dimension three; the other translate, of projective dimension
  one, coincides with a two-term type), placed objects 23, compatible edges
  18, maximum clique 2, `counterexample: false`.

## Result

No complex of support length three or four with at most four projective
summands is rigid and indecomposable in any orbit; the rigid pool is again
the two projective stalks and the four two-term complexes of the window-two
record.  With the three module stalks added, the 23 placed objects have 18
compatible pairs and clique number 2.  The only edges involving module
stalks are the two module-level pairs already known from claim 37 (the two
injectives, and one injective with the first AR translate), both at the same
offset.  Hence no basic presilting object with three summands exists in this
scope.  Objects with larger presentations remain outside it.
