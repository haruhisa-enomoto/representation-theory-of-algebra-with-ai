# Computation: rigid complexes with zero or non-primitive Grothendieck class over the sixteen rank-two orbits

Date: 2026-09-02T10:21:07+09:00
Agent: claude
Status: verified-computationally

## Question and scope

By `boundedness-counterexample:52`(d), a rigid indecomposable object of
`K^b(proj-A)` whose class in `K_0` is zero or not primitive is
non-completable, and in rank two every summand of an oversized presilting
object is non-completable.  This run searched for such objects over the
sixteen finite-global-dimension orbit representatives of
`boundedness-counterexample:37` (`GF(2)`), in the window `[0,3]`
(`B=A (x) R_3`, `dim B=84`), under a 1,500-second internal budget and a
1,800-second hard cap per orbit.

Planned per orbit: all three-term shapes of total multiplicity 5 or 6 with
non-primitive class and all four-term shapes of total multiplicity 6 with
class zero, restricted to differential bitmask width at most 16 (164 shapes;
14 wider shapes skipped), ordered cheapest first (wider differential last,
class zero first among equals).  Each shape is enumerated exactly as in
[presilting-window-rank2-gf2-w2-b4.md](presilting-window-rank2-gf2-w2-b4.md)
(transvection reduction, stalk pruning, engine indecomposability and
rigidity through `Ext_B^{1,2,3}`).

Completed scope: in every orbit exactly the first 49 shapes of its cost
order, listed in its checkpoint; the 50th shape was interrupted by the cap.
For orbit 4 these are 40 three-term shapes (totals 5 and 6, twenty of them
with isotypic end terms) and 9 four-term class-zero shapes of total 6.
Totals over the 16 orbits: 274,512 differentials after symmetry reduction,
29,664 indecomposable and tested for rigidity.

## Conventions and encoding

As in the window-two record.  The class of a shape is the alternating sum
of its projective multiplicities; the enumerated complexes sit in
cohomological degrees `0..3`.

## Implementation

- Program: `experiments/boundedness-counterexample/presilting-window-nonprimitive-class-python-qpa.py`
  on `lib/presilting_window_qpa.py`
- Backend and version: `qpa` Python binding of the Rust QPA port, package
  `qpa-rust` 0.1.0, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root (one process per orbit, in parallel):

```bash
uv run python tools/research_preflight.py --profile qpa
for k in 4 5 6 7 12 13 14 15 21 22 24 25 44 46 51 52; do
  timeout 1800 uv run python experiments/boundedness-counterexample/presilting-window-nonprimitive-class-python-qpa.py \
    --orbits $k --window 3 --budget-seconds 1500 \
    --output data/boundedness-counterexample/presilting-window/np-w3-orbit$k.json
done
```

- Deterministic apart from the cut-off, which the checkpoint records
  (completed and unprocessed shapes).  Wall time 30 minutes.

## Output

- Machine-readable artifacts: `data/boundedness-counterexample/presilting-window/np-w3-orbit<k>.json`
  (per shape: class, differential widths, candidates, indecomposables, rigid
  objects, seconds; the list of unprocessed shapes; any object found with
  rebuild data) and the merged file
  `data/boundedness-counterexample/presilting-window-rank2-gf2-np-w3.json`.
- Decisive invariant: `non_completable_rigid_objects_found: 0`.

## Result

No rigid indecomposable complex with zero or non-primitive class exists in
the completed scope.  The four-term class-zero shapes dominate the cost
(the shape `P_0 -> P_0 -> P_0^2 -> P_0^2` alone took 864 s in orbit 4), and
115 planned shapes per orbit remain unprocessed, among them 46 three-term
shapes with isotypic end terms and 31 four-term shapes.  By
`boundedness-counterexample:54`, only three-term shapes with isotypic end
terms can carry a non-completable three-term object, so the mixed-end
three-term shapes in this run were excluded by theory as well; a follow-up
run should process the 46 remaining isotypic-end three-term shapes first.
