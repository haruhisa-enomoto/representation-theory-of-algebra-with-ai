# Stratum GS-1: two-vertex three-arrow Loewy-4 homogeneous GF(2) sieve

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding), package version 0.1.0, right
modules, path products left to right, field GF(2).
Program: `experiments/gorenstein-symmetry-counterexample/stratum1-two-vertex-three-arrow-loewy4-gf2.py`
Invocation (per quiver, sharded):
`uv run python experiments/gorenstein-symmetry-counterexample/stratum1-two-vertex-three-arrow-loewy4-gf2.py --quiver {L|T} --bound 8 --cap 200 --shard-index i --shard-count n --output ... --progress ...`
Data: `data/gorenstein-symmetry-counterexample/stratum1-quiver-{L,T}-three-arrow-loewy4-gf2.json`

## Question

Does any two-vertex three-arrow GF(2) algebra of Loewy length exactly 4 with
length-homogeneous relations have exactly one finite self-injective
dimension (a Gorenstein symmetry counterexample)?

## Method

`id(_A A)` is the projective dimension of the direct sum of all
indecomposable injective right `A`-modules; `id(A_A)` is the same over
`A^op`. Both are run as bounded minimal syzygy iterations (bound 8,
dimension cap 200). Termination on both sides certifies an
Iwanaga--Gorenstein algebra (equal values enforced; a mismatch would abort
the run by Zaks's audited equality). Termination on exactly one side with
the other side witnessed nonprojective past that value would be a
counterexample candidate. No side terminating is recorded as undecided.

## Scope and counts

All length-homogeneous ideals `J^4 <= I <= J^2` with quotient Loewy length
exactly 4, up to the opposite-algebra involution, excluding visibly
monomial presentations (theory: monomial algebras have finite finitistic
dimension on both sides, hence satisfy Gorenstein symmetry).

| quiver | ideal pairs | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `[L]` loop + two-cycle | 1223 | 512 | 40 | 292 | 379 | 4 | 375 | 0 |
| `[T]` double + return | 428 | 130 | 25 | 68 | 205 | 7 | 198 | 0 |

Gorenstein self-injective dimension values: `[L]` 0,0,1,1; `[T]`
1,1,1,1,1,3,3. Algebra dimensions ranged over 8--17.

Undecided stop profiles: `[L]` 352 both-sides-capped, 22 both-sides-bound,
1 mixed; `[T]` 139 both-sides-capped, 59 both-sides-bound.

## Outcome

No counterexample candidate in this stratum. The undecided rows have no
side terminating within bound 8 / cap 200; they are consistent with both
self-injective dimensions being infinite, which makes Gorenstein symmetry
hold vacuously, but this is not certified.

## Escalation E-1

Program: `experiments/gorenstein-symmetry-counterexample/escalate-undecided.py`
(bound 18, cap 400, `--exclude-double-capped`).
Data: `data/gorenstein-symmetry-counterexample/escalation1-quiver-{L,T}-slow-growth-bound18-cap400.json`

Of the 573 undecided rows, 491 had both sides at the dimension cap already
by step 8 (syzygy dimensions grow roughly geometrically; deepening the bound
cannot decide them by termination). The remaining 82 slow-growth rows
(`[L]` 23, `[T]` 59) were rerun at bound 18 / cap 400. All 82 stayed
undecided; 0 candidates, 0 new Gorenstein rows. Stop profiles: 63 rows hit
cap 400 on both sides (final syzygy dimensions up to 768); 19 rows (`[L]` 7,
`[T]` 12) ran the full 18 steps on both sides with small syzygies (final
dimensions 4--6), consistent with eventually periodic syzygies, i.e. both
self-injective dimensions infinite and Gorenstein symmetry vacuously true.

Conclusion: within this stratum no algebra has exactly one side terminating
through depth 18. The stratum is closed at this depth.
