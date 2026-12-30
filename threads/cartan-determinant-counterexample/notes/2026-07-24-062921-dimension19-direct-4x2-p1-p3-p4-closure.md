# Dimension-19 direct-`(4,2)` P1/P3/P4 closure

Date: 2026-07-24T06:29:21+09:00
Agent: codex, with exact computation by `dim19_p9p11_second_audit` and
`direct42_p3_residual_theory`, and packaging and boundary audits by
`p3_packaging_design` and `qpa_boundary_audit`
Status: proved/agent for P1 and P4; verified-computationally for P3

## Outcome

Let `A` be a split basic finite-dimensional algebra with repository Cartan
matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and two arrows `1->0`. The radical-layer profiles

```text
P1=(4,2)|(2,2)|(1,1)|(1,2)|(2,0),
P4=(4,2)|(2,3)|(1,1)|(1,1)|(2,0)
```

are impossible over every field. Over `GF(2)`, the profile

```text
P3=(4,2)|(2,2)|(3,1)|(1,2)
```

always has infinite global dimension.

The two field-independent exclusions reduce the arbitrary-field
dimension-19 frontier from `30` to `28` profiles. They first reduce the
binary frontier from `21` to `19`; the exact P3 closure then reduces it to
`18`.

## Quotient-dual flag notation

Let `U` and `V` be the arrow spaces from `0` to `1` and from `1` to `0`,
respectively, so `dim U=4` and `dim V=2`. Write `H_{d,i}` for the
quotient-dual degree-`d` path space starting at vertex `i`. Removing either
the first or last arrow gives the universal flag compatibility inclusions.
Set

```text
P=H_{3,0} <= U tensor V tensor U,
Q=H_{3,1}=kq <= V tensor U tensor V,
W_i=H_{4,i},  Z_0=H_{5,0}.
```

These are quotient-dual spaces, not chosen primal radical-layer bases. Every
filtered algebra with the indicated associated-graded profile has this flag,
so higher relation tails cannot repair a contradiction among these
inclusions.

## P1 is impossible over every field

Here `dim P=1` and `dim W_1=2`. Since

```text
W_1 <= Q tensor U,
```

there is a two-plane `L<=U` with `W_1=q tensor L`. The other flag
inclusion is `W_1<=V tensor P`. Define the first-factor contraction space

```text
S(q)={ (phi tensor id)(q) : phi in V* } <= U tensor V.
```

Contracting `W_1<=V tensor P` gives `S(q) tensor L<=P`. Since `q` is
nonzero, `lambda(q)=dim S(q)>=1`, and therefore

```text
dim(S(q) tensor L)=2 lambda(q)>=2.
```

This contradicts `dim P=1`. No purity, characteristic, or algebraic-closure
assumption is used.

## P4 is impossible over every field

Here `Q`, `W_0`, and `W_1` are lines while `dim Z_0=2`. The degree-four
compatibility gives nonzero `a,ell in U` such that

```text
W_0=k(a tensor q),   W_1=k(q tensor ell).
```

Consequently

```text
Z_0 <= (W_0 tensor U) intersect (U tensor W_1)
    = (ka tensor kq tensor U) intersect (U tensor kq tensor kell)
    = k(a tensor q tensor ell),
```

a line. This contradicts `dim Z_0=2`, again without a field assumption.

## Exact P3 homogeneous and tail census over `GF(2)`

The `65,535` nonzero tensors in `V tensor U tensor V` form exactly `21`
orbits under `GL(4,2) x GL(2,2)`. Only the orbit of `q=1` is realized; it
has size `45` and stabilizer order `2,688`. Its fixed slice has `245`
flags. The exact stabilizer quotient has six homogeneous orbits, with full
orbit sizes

```text
315, 630, 630, 1,890, 3,780, 3,780,
```

which sum to all `11,025` raw homogeneous flags.

Every homogeneous representative has `18` raw quadratic-to-quartic tail
coordinates. Cubic arrow lifts have ranks `5,7,5,6,7,6`, leaving
`28,672` gauge cosets. Quotienting by the exact homogeneous stabilizers
gives `1,552` filtered flag-tail candidate orbits. In the stated exclusive
priority, their exact counts are:

| Certificate | Candidate orbits | Gauge cosets | Full raw flag-tail weight |
| --- | ---: | ---: | ---: |
| path-length grading | 6 | 6 | 957,600 |
| positive integral arrow weight | 1,459 | 25,606 | 2,713,908,960 |
| quadratic top-socle | 65 | 2,460 | 111,404,160 |
| residual | 22 | 600 | 63,866,880 |
| **total** | **1,552** | **28,672** | **2,890,137,600** |

The candidate-orbit wording is deliberate: this is the exact broad filtered
parameter box, and an invalid candidate is harmless. Every algebra realizing
P3 is represented. The final validity gate reconstructs the `22` residuals
and proves that all of them are admissible dimension-19 presentations with

```text
H2,H3,H4,H5=(2,2),(3,1),(1,2),(0,0)
```

and `J^5=0`. They occur over homogeneous orbits `1,3,4,6` with counts
`1,4,5,12`.

## Compact QPA closure of the residual

The compact certificate stores an exact presentation and only the needed
syzygy-summand witnesses for each residual. On QPA right modules:

```text
8 cases:  S_1 | Omega^2(S_1),
4 cases:  S_1 | Omega^3(S_1),
10 cases: N_i | Omega(M) and M | Omega(N_i).
```

In the last ten cases the same nonprojective indecomposable module `M` of
dimension vector `(1,2)` works throughout. With arrow order
`(a,b,c,d,x,y)`,

```text
a=b=d=y=0,   c=[0 1],   x=[[1],[0]].
```

The modules `N_i` have dimension vector `(2,3)` and tail-dependent matrices.
Thus every residual contains a positive-depth closed cycle of nonprojective
syzygy summands and has infinite global dimension.

The verifier reconstructs all `22` quotients, checks admissibility,
dimension `19`, Loewy length `5`, QPA row-projective Cartan matrix
`[[4,7],[3,5]]` and its repository transpose `[[4,3],[7,5]]`, and replays
all `32` recorded cycle edges. The engine is the `qpa` Python binding,
distribution `qpa-rust 0.1.0`, over `GF(2)`, using right modules and
left-to-right path multiplication.

## Reproduction

From the repository root:

```text
p3_run_dir=.research-scratch/cartan-determinant-counterexample/p3-direct42-replay
mkdir -p "$p3_run_dir"

uv run python tools/research_preflight.py --profile qpa

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p3-homogeneous-gf2.py \
  --output "$p3_run_dir/homogeneous.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p3-tails-gf2.py \
  --homogeneous "$p3_run_dir/homogeneous.json" \
  --output "$p3_run_dir/tails.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
summarize-rank-two-dimension19-direct-4x2-p3-gf2.py \
  --homogeneous "$p3_run_dir/homogeneous.json" \
  --tails "$p3_run_dir/tails.json" \
  --output "$p3_run_dir/enumeration-summary.json"

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p3-cycles-gf2.py \
  --output "$p3_run_dir/cycle-verification.json"
```

The clean packaging replay took `31.55` seconds for the homogeneous stage,
`399.91` seconds for the exact tail stage, `15.42` seconds for the summary
and validity gate, and `0.63` seconds inside the compact QPA verifier. The
detailed tail artifact is reproducible and disposable; the checked-in
enumeration summary and cycle certificate are the durable evidence. No
hashes are required.

The recurring cubic tensor actions, contraction supports, exact stabilizer,
and tail-coordinate conversions now live in the tested
`lib/cartan_rank_two/cubic_lines.py` interface. All `19` rank-two library
tests pass.

## Canonical implications

- Close direct-`(4,2)` P1 and P4 over every field.
- Close direct-`(4,2)` P3 over `GF(2)`.
- Set the arbitrary-field dimension-19 frontier to `28` profiles.
- Set the binary dimension-19 frontier to `18` profiles.
- Continue the modified strategy with the next economical direct-`(4,2)`
  profile.
