# Two further dimension-31 profile-D binary closures

Date: 2026-07-25T01:16:59+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite presentation and capacity censuses)

## Result and scope

In the 252-orbit binary profile-D cubic frontier of Claim 125, the complete
invariant strata

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,3,1,2,5)
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,2,0,6)
```

contain respectively four and one cubic orbits. Every presentation in both
strata is impossible or has infinite global dimension.

Together with Claim 126 and the preceding five-type closure, this closes
112 of 252 profile-D cubic types over `GF(2)`. Exactly 140 remain: seven of
`e`-rank one and 133 of `e`-rank two.

## Four-type `(2,3,1,2,5)` stratum

Complete homogeneous enumeration gives

```text
raw quadratic pairs                                  403,620
capacity-valid quadratic pairs                            21
homogeneous flags before stabilizers                      147
homogeneous flag orbits                                   105
tail classes modulo cubic arrow lifts                   5,728.
```

One cubic type is empty. Exact degree-five PBW flatness has rank five on all
105 flag orbits, leaving 179 valid classes:

```text
74 flags with two valid classes,
31 flags with one valid class.
```

The PBW equations agree with the maintained exact truncated ideal on 1,059
targeted tails. Every valid class has an arrow-lift-saturated quadratic
top-socle witness, hence a same-simple second-syzygy summand over the algebra
or its opposite. QPA 0.1.0 checks all 179 representatives as admissible
dimension-31 quotients of Loewy length six with repository Cartan matrix
`[[6,5],[11,9]]`.

The artifacts are

- `homogeneous`;
- `top-socle`;
- `validity`; and
- `QPA`.

## Single-type `(2,2,2,0,6)` stratum

This stratum has representative `q=67584`, of orbit size 3,360. There are
651 choices for each quadratic space, hence 423,801 pairs. Exactly one pair
has a universal cubic intersection containing the forced six-plane:

```text
E=[8,4,2,1],
F=[128,64,16,4,2,1].
```

Its universal cubic intersection equals the forced space and has dimension
six. It therefore contains no required seven-plane. The complete homogeneous
box is empty, so there are no tails or QPA cases.

The unique-pair certificate is
`capacity.json`.

## Programs and conventions

The two `e2/f3` homogeneous programs and shared PBW/top-socle/QPA stages are
in
[`rank-two-dimension31-profile-d-e2-f3-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f3-gf2/).
The empty-box capacity program is
[`e2_f2_ea2_s0_r6_capacity.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-gf2/e2_f2_ea2_s0_r6_capacity.py).

For either `e2/f3` homogeneous output, run

```text
uv run python <homogeneous-program> \
  --cubic <profile-d-cubic-types.json> --output <homogeneous.json>
uv run python <shared-dir>/top_socle.py \
  --flags <homogeneous.json> --output <top-socle.json>
uv run python <shared-dir>/validity.py \
  --flags <homogeneous.json> --top-socle <top-socle.json> \
  --output <validity.json>
uv run python tools/research_preflight.py --profile qpa
uv run python <shared-dir>/qpa_audit.py \
  --flags <homogeneous.json> --validity <validity.json> \
  --output <qpa.json>
```

Run the capacity census as

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-gf2/e2_f2_ea2_s0_r6_capacity.py \
  --cubic <profile-d-cubic-types.json> --output <capacity.json>
```

The computations use Python 3.12.11 and, where applicable, `qpa` 0.1.0 over
`GF(2)`. Paths use the repository left-to-right convention. QPA performs
quotient and Cartan checks only. All enumerations are deterministic.

## Remaining scope

Exactly 140 profile-D cubic types remain over `GF(2)`. The next measured box
is the two-type stratum `(2,2,2,1,5)`. Other coefficient fields remain
separate scopes.
