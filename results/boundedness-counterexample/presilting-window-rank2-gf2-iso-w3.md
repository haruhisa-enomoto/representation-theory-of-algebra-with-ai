# Computation: three-term complexes with isotypic end terms and the completability certificate over the sixteen rank-two orbits

Date: 2026-09-02T12:24:45+09:00
Agent: claude
Status: verified-computationally

## Question and scope

By `boundedness-counterexample:54` a non-completable three-term presilting
object over a rank-two algebra has isotypic first and last terms, and by
`boundedness-counterexample:56` a three-term rigid object is certified
partial silting as soon as its top cohomology leaves the torsion classes of
the descending two-term mutation chain on its side.  This run enumerated,
over the sixteen finite-global-dimension orbit representatives of
`boundedness-counterexample:37` (`GF(2)`, window `[0,3]`), all minimal
three-term complexes of projectives whose first and last terms are isotypic
and whose total multiplicity is 5 or 6, any Grothendieck class, with
differential width at most 16 (168 shapes per orbit; 16 wider shapes
skipped), cheapest first under a 1,500-second internal budget and a
1,800-second cap, and applied the certificate to every rigid indecomposable
found, using both descending chains computed to depth 8 in the module
category.

Completed scope: per orbit the first 42 or 43 shapes of its cost order,
listed in the checkpoint (totals 5 and 6; 20 of them with non-primitive
class in orbit 4); 133,680 candidates after symmetry reduction, 43,148
indecomposable and tested for rigidity through the tensor model.

## Conventions and encoding

As in [presilting-window-rank2-gf2-w2-b4.md](presilting-window-rank2-gf2-w2-b4.md).
The descending chains are computed as support `tau`-tilting modules in
`mod-A`: at each step the older summand `X` is replaced by the cokernel of
its minimal left `add M'`-approximation into the remaining summand `M'`,
the approximation being a lift of a basis of `Hom(X,M')` modulo the action
of the radical of `End(M')`; the torsion class of each element is `Fac` of
its module, and membership is decided by the trace test (surjectivity of
the universal map from a direct sum of copies of the generator).  The first
two steps agree with the same mutations computed as cones in the tensor
model, and the certificate was validated on all rigid objects of claim 50
in orbit 4, every one of which it certifies partial silting at depth at
most four (the two-term ones at steps 3 and 4, the three-term ones by a
single-vertex top cohomology or at step 2).

Chains in orbit 4: side 0 has new `tau`-rigid modules of dimension vectors
`(k+2, 2k+3)` for `k=1..8`, side 1 has `(k+3, k+4)`; the chains are
infinite as expected for `tau`-tilting infinite hosts.

## Implementation

- Program: `experiments/boundedness-counterexample/presilting-window-isotypic-three-term-python-qpa.py`
  on `lib/presilting_window_qpa.py` (this run used the library before the
  claim-57 prefilter was added; the prefilter only removes non-rigid
  candidates and does not change the rigid pool)
- Backend and version: `qpa` Python binding of the Rust QPA port, package
  `qpa-rust` 0.1.0, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root (one process per orbit, in parallel):

```bash
uv run python tools/research_preflight.py --profile qpa
for k in 4 5 6 7 12 13 14 15 21 22 24 25 44 46 51 52; do
  timeout 1800 uv run python -u experiments/boundedness-counterexample/presilting-window-isotypic-three-term-python-qpa.py \
    --orbits $k --chain-depth 8 --budget-seconds 1500 \
    --output data/boundedness-counterexample/presilting-window/iso-w3-orbit$k.json
done
```

- Deterministic apart from the cut-off, recorded in the checkpoint.  Wall
  time about 1,510--1,680 s per orbit.

## Output

- Machine-readable artifacts: `data/boundedness-counterexample/presilting-window/iso-w3-orbit<k>.json`
  (chains with dimension vectors, completed shapes with counts and
  verdicts, unprocessed shapes, any rigid object with rebuild data and its
  certificate) and the merged file
  `data/boundedness-counterexample/presilting-window-rank2-gf2-iso-w3.json`.
- Decisive invariants: `rigid_found_total: 0`, `survivors_total: 0`.

## Result

No three-term complex with isotypic end terms and total multiplicity 5 or
6 in the completed shapes is rigid and indecomposable, so the certificate
was never needed there.  Together with claim 48 (total at most 4) this
says that rigid three-term complexes over these hosts need at least seven
projective summands in the completed range, which is where the mutation
cones of claim 50 live; all of those are certified partial silting.  The
126 remaining shapes per orbit (totals 5 and 6, wider differentials) are
unprocessed.
