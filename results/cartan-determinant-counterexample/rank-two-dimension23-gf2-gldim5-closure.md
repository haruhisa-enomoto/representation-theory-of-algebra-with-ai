# Rank-two dimension-23 binary global-dimension-five closure

Date: 2026-07-25T04:48:40+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality`
Status: proved/agent (grading, Saorin, top-socle, and syzygy-cycle
implications); verified-computationally (complete finite presentation cover)

## Result

Every finite-dimensional split basic algebra `A` over `GF(2)` with exactly
two simple modules, `dim A=23`, and `det C(A)=-1` has

```text
gldim(A) > 5.
```

The exact Claim-141 arbitrary-field screen leaves five necessary profiles.
Their binary status is now:

| Profile | Binary conclusion | Claim |
|---|---|---:|
| P6 | infinite global dimension | 142 |
| P4 | infinite global dimension | 144 |
| P13 | infinite global dimension | 146 |
| P24 | nonrealizable | 147 |
| P25 | infinite global dimension | 151 |

Thus the full dimension-23 binary frontier is closed. The five
arbitrary-field profiles remain open.

## Exact P25 cover

P25 has repository Cartan matrix and quotient-dual layers

```text
C=[[3,4],[7,9]]
arrows=(3,2)
layers=(3,2);(2,4);(4,2);(0,4).
```

The degree-two, degree-three, and degree-four homogeneous stages contain
respectively

```text
423,801 flags / 590 orbits
391,125 flags / 906 orbits
834,939 flags / 1,387 orbits
```

under `GL(3,2) x GL(2,2)`, of order `1,008`. Every final representative has
eight tail slots. Exact arrow-lift gauge quotienting gives `25,203` filtered
tail classes.

QPA verifies that all `25,203` presentations are admissible algebras of
dimension 23 and Loewy length five, with row-projective Cartan matrix
`[[3,7],[4,9]]`, the transpose of the repository Cartan matrix. The exclusive
first-pass partition is:

| Certificate | Tail classes |
|---|---:|
| Path-length grading | 1,387 |
| Other positive integral grading | 9,061 |
| Quadratic top-socle recurrence | 12,264 |
| Recursive Saorin guard only | 363 |
| Residual before stabilizers | 2,128 |

The first four rows close `23,075` classes. Exact homogeneous-stabilizer
transport identifies another `551` residual classes with closed ones. The
remaining `1,577` classes form `1,037` filtered-isomorphism orbits.

For every remaining orbit, QPA finds and directly reverifies both the access
path and every edge of a reachable syzygy-summand cycle. Their exact
distribution is:

| Cycle length | Isomorphism orbits | Tail-cover weight |
|---:|---:|---:|
| 1 | 9 | 16 |
| 2 | 1,005 | 1,523 |
| 3 | 17 | 28 |
| 4 | 6 | 10 |

The audited partition is therefore

```text
23,075 + 551 + 1,577 = 25,203,
remaining = 0.
```

## Computation record

The canonical machine-readable artifacts are:

- `homogeneous.json`;
- `census.json`;
- `stabilizer.json`;
- `qpa-audit.json`; and
- `cover-audit.json`.

The programs are in
[`p25`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p25/).
The census and QPA work are split into disjoint inclusive ranges; both merge
programs audit contiguity, disjointness, and exhaustion. Run from the
repository root:

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension23-gldim5/p25
BASE=data/cartan-determinant-counterexample/rank-two-dimension23-p25-gf2
WORK=.research-scratch/cartan-determinant-counterexample/\
rank-two-dimension23-gldim5/p25/replay
mkdir -p "$WORK"

uv run python tools/research_preflight.py --profile qpa
uv run python "$BOX/homogeneous.py" --output "$BASE-homogeneous.json"

census_ranges=(
  "01 1 96" "02 97 290" "03 291 471" "04 472 537"
  "05 538 565" "06 566 590" "07 591 612" "08 613 633"
  "09 634 668" "10 669 699" "11 700 718" "12 719 737"
  "13 738 757" "14 758 777" "15 778 797" "16 798 828"
  "17 829 1052" "18 1053 1151" "19 1152 1188"
  "20 1189 1387"
)
for spec in "${census_ranges[@]}"; do
  read -r shard start stop <<< "$spec"
  uv run python "$BOX/census.py" \
    --homogeneous "$BASE-homogeneous.json" \
    --orbit-start "$start" --orbit-stop "$stop" \
    --output "$WORK/census-shard-$shard.json"
done
uv run python "$BOX/merge.py" \
  --shard-dir "$WORK" --output "$BASE-census.json"

uv run python "$BOX/stabilizer.py" \
  --census "$BASE-census.json" --output "$BASE-stabilizer.json"

qpa_ranges=(
  "01 1 56" "02 57 81" "03 82 150" "04 151 215"
  "05 216 263" "06 264 316" "07 317 354" "08 355 381"
  "09 382 409" "10 410 459" "11 460 532" "12 533 562"
  "13 563 634" "14 635 708" "15 709 782" "16 783 852"
  "17 853 925" "18 926 970" "19 971 996" "20 997 1037"
)
for spec in "${qpa_ranges[@]}"; do
  read -r shard start stop <<< "$spec"
  uv run python "$BOX/qpa_audit.py" \
    --census "$BASE-census.json" \
    --stabilizer "$BASE-stabilizer.json" \
    --residual-start "$start" --residual-stop "$stop" \
    --output "$WORK/qpa-shard-$shard.json"
done
uv run python "$BOX/qpa_merge.py" \
  --shard-dir "$WORK" --stabilizer "$BASE-stabilizer.json" \
  --output "$BASE-qpa-audit.json"

uv run python "$BOX/verify.py" \
  --homogeneous "$BASE-homogeneous.json" \
  --census "$BASE-census.json" \
  --stabilizer "$BASE-stabilizer.json" \
  --qpa "$BASE-qpa-audit.json" \
  --output "$BASE-cover-audit.json"
```

The run used Python 3.12.11 and `qpa-rust 0.1.0` over `GF(2)`, with
left-to-right path multiplication and right modules. The canonical verifier,
Ruff, and byte-compilation pass.
