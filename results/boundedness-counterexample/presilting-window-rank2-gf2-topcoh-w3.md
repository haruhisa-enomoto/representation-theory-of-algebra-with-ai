Date: 2026-09-02T14:01:06+09:00
Agent: claude
Thread: boundedness-counterexample
Type: computation

# Candidate top cohomologies of non-completable three-term objects over the sixteen rank-two hosts

## Scope

For each of the sixteen finite-global-dimension orbits of claim 37 over
`GF(2)`, every indecomposable module of total dimension at most six was
enumerated (the engine's indecomposable enumeration by dimension vector),
and filtered by the necessary conditions of claims 54, 57 and 59 for the top
cohomology `N=H^0(X)` of a non-completable three-term presilting object `X`:

1. the top of `N` is a multiple of a single simple (claim 54);
2. `Ext^1(N,N)=0` (claim 57);
3. `Hom(N,tau N) != 0`, so `N` is not `tau`-rigid (claim 59);
4. `N` lies in every torsion class `Fac M_{U_k}` of the descending
   mutation chain `A=U_0>U_1>...>U_{10}` on the side opposite to the top
   of `N` (claims 53 and 56), tested by the trace test `in_fac` through
   chain depth 10.

The counts are exact for the stated scope.  The dimension-seven stage was
started in every orbit and stopped by the thirty-minute cap before
finishing; it is not part of the record.

| orbit | indecomposables, dim <= 6 | single top | rigid | not tau-rigid | survivors | dimension vectors of survivors |
|---|---|---|---|---|---|---|
| 4 | 235 | 120 | 15 | 10 | 6 | (1,2) (2,3) (3,1) (3,2) (3,3) |
| 5 | 141 | 82 | 15 | 9 | 5 | (2,3) (2,4) (3,1) (3,2) (3,3) |
| 6 | 160 | 91 | 20 | 14 | 8 | (1,2) (2,2) (2,3) (3,1) (3,2) (3,3) |
| 7 | 121 | 72 | 15 | 9 | 5 | (2,3) (2,4) (3,1) (3,2) (3,3) |
| 12 | 235 | 120 | 15 | 10 | 6 | (1,3) (2,1) (2,3) (3,2) (3,3) |
| 13 | 141 | 94 | 15 | 10 | 5 | (2,1) (2,3) (2,4) (3,2) (3,3) |
| 14 | 160 | 100 | 20 | 15 | 10 | (1,2) (2,1) (2,2) (2,3) (3,2) (3,3) |
| 15 | 121 | 87 | 15 | 10 | 5 | (2,1) (2,3) (2,4) (3,2) (3,3) |
| 21 | 141 | 94 | 15 | 10 | 5 | (1,2) (2,3) (3,2) (3,3) (4,2) |
| 22 | 87 | 66 | 15 | 9 | 4 | (2,3) (2,4) (3,2) (4,2) |
| 24 | 141 | 82 | 15 | 9 | 5 | (1,3) (2,3) (3,2) (3,3) (4,2) |
| 25 | 87 | 66 | 15 | 9 | 4 | (2,3) (2,4) (3,2) (4,2) |
| 44 | 160 | 100 | 20 | 15 | 10 | (1,2) (2,1) (2,2) (2,3) (3,2) (3,3) |
| 46 | 160 | 91 | 20 | 14 | 8 | (1,3) (2,1) (2,2) (2,3) (3,2) (3,3) |
| 51 | 121 | 72 | 15 | 9 | 5 | (1,3) (2,3) (3,2) (3,3) (4,2) |
| 52 | 121 | 87 | 15 | 10 | 5 | (1,2) (2,3) (3,2) (3,3) (4,2) |

Totals: 2332 indecomposable modules examined, 96 survivors.

## Targeted lifting test (partial, orbit 4 only)

For the survivors of orbit 4 the experiment
`presilting-window-targeted-top-cohomology-python-qpa.py` enumerated
three-term complexes `P^{-2} -> P^{-1} -> P(N)` with `H^0 = N`, the middle
term a multiset of at most three indecomposable projectives, the first term
isotypic with at most three summands (both types were still allowed; claim
60 now fixes the type), `d^{-1}` up to the transvection orbit action with
cokernel isomorphic to `N`, `d^{-2}` ranging over the left kernel masks,
and tested rigidity with the engine.  Closed strata:

- `N` of dimension vector `(1,2)`: 453 orbit representatives of `d^{-1}`,
  none with cokernel `N` (its minimal presentation needs four middle
  summands, outside this stratum).
- `N` of dimension vector `(3,1)`: 495 representatives, one with cokernel
  `N`; 102 indecomposable complexes, none rigid.

The run with middle bound four did not finish a single candidate inside its
budget and was stopped; nothing from it is recorded.  So the question
whether any survivor is the top cohomology of a rigid three-term complex is
open for all 96 survivors except the two strata above.

## Reproduction

```text
uv run python -u experiments/boundedness-counterexample/presilting-window-top-cohomology-candidates-python-qpa.py --orbits <k> --dims 5 6 --chain-depth 10 --budget-seconds 1500 --output data/boundedness-counterexample/presilting-window/topcoh-orbit<k>.json
uv run python -u experiments/boundedness-counterexample/presilting-window-targeted-top-cohomology-python-qpa.py --orbits 4 --dims 6 --middle-bound 3 --first-bound 3 --chain-depth 8 --budget-seconds 1500 --output <file>
```

Checkpoints: `data/boundedness-counterexample/presilting-window/topcoh-orbit<k>.json`
(untracked; each holds the survivors with their dimension vectors, tops,
sides and `dim Hom(N,tau N)`).

## Interpretation

The module-level lemma that would have closed the proof route, "no rigid,
non-`tau`-rigid module with a single simple top lies in the limit torsion
classes", is false over every host.  The obstruction to non-completable
three-term objects, if there is one in rank two, lives in the differential
structure rather than in the top cohomology alone.
