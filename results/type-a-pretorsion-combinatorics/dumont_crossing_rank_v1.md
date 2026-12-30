# Dumont crossing-rank certificate

Date: 2026-08-13T17:22:25+09:00
Agent: codex

## Scope and verdict

The deterministic experiment exhausts every strict D-permutation on `[2n]`
for `1<=n<=6`: `10115` permutations in total, including all `2250`
D-cycles.  It verifies objectwise that

```text
ell=cdfall+ucross+lcross,
g=(1-cpeak+ucross+lcross)/2             on D-cycles.
```

Here `ell=K-I-binom(n+1,2)` is the Froese--Renken edge-rank statistic.
The computation also checks the three intermediate identities

```text
I=unest+lnest,
K=cross-row inversions+binom(n,2),
ell=inv-n-2(unest+lnest).
```

This is a bounded independent check of the accompanying all-rank proof, not
the proof itself.

## Exact rows

| `n` | strict D-permutations | D-cycles | D-cycle genus row |
|---:|---:|---:|:---|
| 1 | 1 | 1 | `1` |
| 2 | 2 | 1 | `1` |
| 3 | 8 | 3 | `3` |
| 4 | 56 | 17 | `13,4` |
| 5 | 608 | 155 | `67,73,14,1` |
| 6 | 9440 | 2073 | `381,902,580,187,22,1` |

The full edge-rank distributions are retained in the JSON artifact.

## Cycle-aware master-profile obstruction

The verifier also checks two explicit D-cycles on `[10]`:

```text
(4,1,7,3,8,5,9,2,10,6),   ell=6, genus=1,
(5,1,9,3,6,4,8,2,10,7),   ell=4, genus=0.
```

They have the same complete local profile in Deb--Sokal's second
cycle-aware master polynomial:

```text
A_0:1, A_1:2,
B_(0,0):1, B_(0,1):1, B_(1,0):1,
C_(0,0):1, C_(0,1):1,
D_(0,0):1, D_(1,0):1.
```

Thus that master profile does not determine terrain edge rank or genus,
even on D-cycles.  The JSON field `cycle_master_rank_collision` contains the
machine-readable witness.

## Reproduction

From repository root:

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/dumont_crossing_rank.py \
  --through 6 \
  --output-json \
  data/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.json
```

The recorded run used Python `3.12.11` and took `0.231` seconds.

Artifacts:

- `experiments/type-a-pretorsion-combinatorics/dumont_crossing_rank.py`
- `data/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.json`
