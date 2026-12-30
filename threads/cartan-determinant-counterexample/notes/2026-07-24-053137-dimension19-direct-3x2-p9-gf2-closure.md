# Dimension-19 direct-`(3,2)` P9 closure over `GF(2)`

Date: 2026-07-24T05:31:37+09:00
Agent: codex, with exact computation by `direct32_theory_audit` and
`p9_residual_theory`, and independent audit by `p9_closure_audit`
Status: verified-computationally

## Outcome

Let `A` be a split basic algebra over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and three arrows `0->1` and two arrows `1->0`. The final binary
direct-`(3,2)` radical-layer profile

```text
P9=(3,2)|(3,3)|(4,1)|(0,1)
```

has infinite global dimension.

Together with claims 75--77, this completes the direct-`(3,2)` stratum over
`GF(2)`. The binary dimension-19 frontier drops from `22` to `21` profiles.
The arbitrary-field frontier remains `30`.

## Exact homogeneous compression

Write `U=(GF(2)^3)*` and `V=(GF(2)^2)*`. The cubic and quartic
quotient-dual data have the form

```text
Q=kq <= V tensor U tensor V,
W1=k(q tensor ell),  ell in U nonzero.
```

If `L(q)` and `R(q)` are the two contraction spaces and `V_R(q)` is the
right exterior support, the exact incidence conditions are

```text
L(q) <= E,
R(q)+(V_R(q) tensor kell) <= F,
L(q) tensor kell <= P <= (E tensor U) intersect (U tensor F),
```

where `dim E=dim F=3` and `dim P=4`. These formulas are
characteristic-free; the finite orbit counts below are specific to `GF(2)`.

Of the `28,665` nonzero labeled pairs `(q,ell)`, exactly `5,145` satisfy
the capacity conditions. They form `22` orbits under
`GL(3,2) x GL(2,2)`. Enumerating flags only over these representatives gives
`252,020` local flags. Orbit weights recover all
`18,032,931` labeled homogeneous flags exactly, and the exact stabilizer
quotient has `35,403` homogeneous orbits.

No raw 18-million-element orbit batch was used.

## Tail gauge and inexpensive exclusions

The only filtered parameter is the three-dimensional space

```text
T = Hom(R1,W1) ~= (V tensor U)/F.
```

If `V_L(q)` denotes the left exterior support, cubic arrow lifts have exact
image

```text
G=(F+V_L(q) tensor U+V tensor kell)/F.
```

Its rank distribution on the `35,403` homogeneous representatives is

```text
rank 1: 31,797
rank 2:  2,974
rank 3:    632.
```

All eight raw tails over every representative were quotiented first by this
gauge and then by the exact homogeneous stabilizer. This gives `132,045`
filtered flag-tail candidate orbits. The exclusive certificate categories
are:

| Category | Candidate orbits | Expanded labeled flag-tail weight |
|---|---:|---:|
| exact quadratic top-socle | 124,168 | 128,738,610 |
| path-length grading | 1,354 | 4,322,934 |
| positive integral arrow weight | 4,340 | 7,472,430 |
| residual | 2,183 | 3,729,474 |
| **total** | **132,045** | **144,263,448** |

The candidate-orbit wording matters: the broad tail box is an exact
presentation parameter space, and the validity gate is applied explicitly
to the residual rather than asserting that every one of the `132,045`
candidates realizes P9. Every orbit that does realize P9 is nevertheless
excluded by the displayed certificates or the residual computation below.

## Residual QPA certificate

Exact filtered two-sided ideal closure with `J^5=0` gives dimension `19` for
all `2,183` residuals. The compact certificate records an explicit binary
presentation and a closed syzygy-summand cycle for every residual:

```text
2,160  scalar/simple cross-cycles through Omega-depth 3
   11  simple self-recurrences through Omega-depth 4
   11  fixed mixed-module self-recurrences
    1  explicit matrix-module self-recurrence (class 2137)
---------------------------------------------------------
2,183  residual presentations.
```

There are `1,917` direct-side and `266` opposite-side witnesses. The cycle
length distribution is `2,052` one-module cycles and `131` two-module
cycles.

For a recorded edge

```text
N | Omega^d(M),  d>0,
```

QPA rechecks the direct-summand inclusion exactly. Following a closed cycle
would strictly lower finite projective dimension by the positive sum of the
edge depths and return to the initial nonprojective module, a contradiction.
An opposite-algebra witness has the same consequence because finite global
dimension is invariant under opposition.

The durable verifier reconstructs all `2,183` presentations, checks
admissibility, dimension `19`, Loewy length `5`, QPA row-projective Cartan
matrix `[[4,7],[3,5]]` and its repository transpose `[[4,3],[7,5]]`, and
then replays only the recorded modules and `2,314` cycle edges. The promoted
replay completed in `9.41` seconds with eight workers and left no residual.
The engine was the `qpa` Python binding, distribution `qpa-rust 0.1.0`,
over `GF(2)`, using right modules and left-to-right path multiplication.

## Reproduction

From the repository root:

```text
p9_run_dir=.research-scratch/cartan-determinant-counterexample/p9-durable-replay
mkdir -p "$p9_run_dir"

uv run python tools/research_preflight.py --profile qpa

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p9-homogeneous-gf2.py \
  --full-quotient --quiet \
  --output "$p9_run_dir/homogeneous.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p9-tails-gf2.py \
  --homogeneous "$p9_run_dir/homogeneous.json" \
  --workers 8 --quiet \
  --output "$p9_run_dir/tails.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
summarize-rank-two-dimension19-direct-3x2-p9-gf2.py \
  --homogeneous "$p9_run_dir/homogeneous.json" \
  --tails "$p9_run_dir/tails.json" \
  --output "$p9_run_dir/enumeration-summary.json"

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p9-cycles-gf2.py \
  --workers 8 \
  --output "$p9_run_dir/cycle-verification.json"
```

The clean promoted replay took `18.95` seconds for the homogeneous quotient,
`66.67` seconds for the tail screen, `2.58` seconds for the summary audit,
and `9.41` seconds for the compact QPA certificate. The detailed tail output
is about `200 MB` and is disposable; the checked-in enumeration summary and
cycle certificate are sufficient durable artifacts. No hashes are required.

The recurring conversion between filtered binary relation components and
QPA quotients now lives in the tested `lib/cartan_rank_two/qpa.py` API.

## Canonical implications

- Close P9 over `GF(2)`.
- Close the complete dimension-19 direct-`(3,2)` stratum over `GF(2)`.
- Set the binary dimension-19 frontier to `21` profiles.
- Make no new arbitrary-field conclusion from this finite-field census.
