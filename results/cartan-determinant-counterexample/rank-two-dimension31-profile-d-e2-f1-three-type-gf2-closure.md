# Dimension-31 profile-D `e2/f1` three-type `GF(2)` closure

Date: 2026-07-25T02:44:25+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and grading implications);
verified-computationally (complete finite census and bounded QPA checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, the complete
invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,1,1,0,5)
```

contains three cubic types, represented by

```text
q=69632, 139264, 278528.
```

No compatible algebra in this stratum has global dimension at most four.
This closes the three types in the active bounded search, raising the
profile-D total to 120 of 252 and leaving 132.

## Exact census and target gate

The complete capacity, stabilizer, and tail census is

```text
raw quadratic pairs                            5,208,651
capacity-valid pairs                               1,157
labeled homogeneous flags                          1,799
homogeneous flag orbits                              284
tail classes modulo arrow lifts                   30,976.
```

No linear PBW shortcut is used. The maintained exact truncated two-sided
ideal leaves 2,240 dimension-31 classes. Rebuilding each as an untruncated
QPA quotient gives 692 target classes with repository Cartan matrix
`[[6,5],[11,9]]`; the other 1,548 have `[[7,5],[10,9]]`.

The 692 target classes split as

```text
quadratic top-socle recurrence                 682
positive arrow-weight grading                    7
ungraded bounded-QPA residual                    3.
```

The first 689 have infinite global dimension. In each of the final three,
QPA finds a nonzero nonprojective fifth syzygy of the first right simple,
with dimension vectors

```text
[171,316], [111,206], [111,206].
```

These three computations certify only `gldim>4`, which is exactly the
required exclusion for the current profile-D box.

## Computation record

The machine-readable evidence uses the prefix
`rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2` under
`data/cartan-determinant-counterexample`
and consists of the capacity, homogeneous, top-socle, exact-validity,
QPA-filter, residual-grading, and bounded-QPA records.

The stratum-specific programs are in
[`rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2/).
Exact validity and target filtering reuse
[`rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2/);
the saturated top-socle stage reuses the shared profile-D program.

The exact commands, from the repository root, are

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2
GENERIC=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2
SHARED=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2

uv run python $BOX/capacity.py
uv run python $BOX/homogeneous.py
uv run python $SHARED/top_socle.py \
  --flags ${DATA}-homogeneous.json --output ${DATA}-top-socle.json
uv run python $GENERIC/direct_validity.py \
  --flags ${DATA}-homogeneous.json --top-socle ${DATA}-top-socle.json \
  --workers 8 --output ${DATA}-direct-validity.json
uv run python tools/research_preflight.py --profile qpa
uv run python $GENERIC/qpa_filter.py \
  --flags ${DATA}-homogeneous.json \
  --validity ${DATA}-direct-validity.json \
  --output ${DATA}-qpa-filter.json
uv run python $GENERIC/residual_gradings.py \
  --flags ${DATA}-homogeneous.json \
  --validity ${DATA}-qpa-filter.json \
  --output ${DATA}-residual-gradings.json
uv run python $BOX/bounded_qpa.py \
  --flags ${DATA}-homogeneous.json \
  --gradings ${DATA}-residual-gradings.json \
  --output ${DATA}-bounded-qpa.json
uv run python $BOX/verify.py
```

The QPA stages use the Python `qpa` binding / `qpa-rust` 0.1.0 over
`GF(2)`. Paths multiply left-to-right; bounded resolutions use right
modules. The exact cross-artifact verifier and the three-case bounded-QPA
rerun both pass.

## Remaining scope

Exactly 132 profile-D cubic types remain in the binary `gldim<=4` search.
Other coefficient fields remain separate scopes.
