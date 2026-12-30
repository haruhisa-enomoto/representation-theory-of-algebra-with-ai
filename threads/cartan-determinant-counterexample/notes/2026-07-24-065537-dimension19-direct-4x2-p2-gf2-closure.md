# Dimension-19 direct-`(4,2)` P2 closure over `GF(2)`

Date: 2026-07-24T06:55:37+09:00
Agent: codex, with exact computation by `direct42_p2_compression` and
independent audit by `dim19_p9p11_second_audit`
Status: verified-computationally

## Outcome

Let `A` be a split basic algebra over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and two arrows `1->0`. The radical-layer profile

```text
P2=(4,2)|(2,2)|(2,1)|(1,2)|(1,0)
```

always has infinite global dimension.

This closes one exact finite-field stratum. It has no arbitrary-field
consequence by itself. Together with claims 79--80, it leaves `17` profiles
in the binary dimension-19 frontier, while the arbitrary-field frontier
remains `28`.

## Homogeneous cover

The `65,535` nonzero cubic tensors in `V tensor U tensor V` form exactly
`21` orbits under `GL(4,2) x GL(2,2)`. Only the orbit of `q=1` supports a
P2 flag. It has orbit size `45` and stabilizer order `2,688`. The fixed
slice contains `2,667` flags, which form `22` exact stabilizer orbits. Their
full-group weights sum to

```text
45 * 2,667 = 120,015
```

raw homogeneous flags.

Eighteen homogeneous representatives have `18` raw tail coordinates and
four have `20`. Cubic arrow lifts have rank `6` on every representative.

## Exact filtered admissibility

The possible tails occur from quadratic relations into degree four and from
minimal cubic relations into degree five. The only visible compatibility
conditions come from degree-three dependencies among quadratic products and
minimal cubic relations: their induced tails must vanish against the
degree-five quotient. Since `H_6=0`, no higher obstruction survives.

The exact binary equation systems have the following distributions:

| Quantity | Distribution over the 22 homogeneous orbits |
| --- | --- |
| obstruction rank | `3:2`, `5:4`, `6:12`, `7:4` |
| admissible raw-tail dimension | `15:2`, `13:8`, `12:12` |
| admissible dimension modulo arrow gauge | `9:2`, `7:8`, `6:12` |

Thus there are `2,816` admissible gauge cosets on the `22` homogeneous
representatives. They contain `180,224` admissible raw representative tails
and cover `572,866,560` raw flag-tail assignments after restoring the
homogeneous-orbit weights.

The `2,816` cosets are a complete cover, not a count of pairwise
nonisomorphic filtered algebras: homogeneous-stabilizer duplicates are
deliberately retained.

## Exact tail screens

Using the exclusive priority path-length grading, other positive integral
arrow grading, quadratic top-socle obstruction, then residual, the cover
splits as follows:

| Certificate | Gauge cosets | Raw representative tails | Full raw flag-tail weight |
| --- | ---: | ---: | ---: |
| path-length grading | 22 | 1,408 | 7,680,960 |
| other positive arrow weight | 1,519 | 97,216 | 342,296,640 |
| quadratic top-socle | 1,263 | 80,832 | 211,276,800 |
| residual | 12 | 768 | 11,612,160 |
| **total** | **2,816** | **180,224** | **572,866,560** |

All `12` residual cosets lie over homogeneous orbits `19` and `22`, with
counts `8` and `4`.

## QPA closure

The compact certificate stores all `12` residual relation-component
presentations. On QPA right modules over the direct algebra:

```text
8 cases: S_1 | Omega^2(S_1),
4 cases: N_i | Omega(M) and M | Omega(N_i).
```

In the last four cases, `M` is the same nonprojective indecomposable module
of dimension vector `(1,2)`. In arrow order `(a,b,c,d,x,y)`,

```text
a=b=c=d=0,  x=(0,1)^T,  y=(1,0)^T.
```

The presentation-dependent modules `N_i` have dimension vector `(5,8)`.
Every recurrence is a positive-depth closed cycle of nonprojective syzygy
summands, so every residual has infinite global dimension.

The verifier first reconstructs every stored relation list from the
enumeration certificate's minimal relations, tail slots, and canonical tail
bits. It then rebuilds all `12` quotients and checks admissibility, dimension
`19`, Loewy length `6`, QPA row-projective Cartan matrix
`[[4,7],[3,5]]`, its repository transpose `[[4,3],[7,5]]`, and all `16`
recorded cycle edges.

The engine is the `qpa` Python binding, distribution `qpa-rust 0.1.0`, over
`GF(2)`, using right modules and left-to-right path multiplication.

## Verification

From the repository root:

```text
p2_run_dir=.research-scratch/cartan-determinant-counterexample/p2-direct42-replay
mkdir -p "$p2_run_dir"

uv run python tools/research_preflight.py --profile qpa

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p2-enumeration-gf2.py \
  --output "$p2_run_dir/enumeration-verification.json"

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p2-cycles-gf2.py \
  --output "$p2_run_dir/cycle-verification.json"
```

The compact tail-cover replay took `390.24` seconds. A targeted replay also
recomputed the `21` cubic tensor orbits, all `2,667` valid fixed-slice
flags, and the `22` homogeneous orbits. The linked compact QPA replay took
`0.29` seconds inside the verifier. The original discovery stages took
`350.57` seconds for homogeneous compression, `0.07` seconds for the
admissibility equations, `57.95` seconds for the tail screens, and `4.68`
seconds for QPA witness discovery. No hashes are required.

## Canonical implications

- Close direct-`(4,2)` P2 over `GF(2)`.
- Set the binary dimension-19 frontier to `17` profiles.
- Keep the arbitrary-field dimension-19 frontier at `28` profiles.
- Use direct-`(4,2)` P8 as the next binary pilot: among the genuinely new
  profiles it has the smallest estimated homogeneous workload.
