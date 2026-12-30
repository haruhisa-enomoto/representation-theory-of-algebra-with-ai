# Binary rank-two dimension-31 global-dimension-four closure

Status: proved/agent (frontier and structural implications);
verified-computationally (complete final-stratum census and QPA checks).

Every finite-dimensional split basic algebra `A` over `GF(2)` with exactly
two simple modules, `dim A=31`, and `det C(A)=-1` has
`gldim(A)>4`.

This report starts from the arbitrary-field frontier in Claim 122. Up to the
recorded symmetries, any algebra of global dimension at most four must have
profile C or profile D. Claim 124 already closes profile C over `GF(2)`.
The calculation below completes profile D.

## The profile-D boundary before the final box

Claim 125 gives a complete profile-D frontier of 252 cubic arrow-change
orbits after fixing the quartic factor line. The following already-canonical
claims close the first 250 orbits:

| Claims | cubic types closed |
|---|---:|
| 126 | 102 |
| 127 | 15 |
| 135 | 3 |
| 138 | 8 |
| 143 | 70 |
| 148 | 32 |
| 150 | 15 |
| 152 | 1 |
| 156 | 1 |
| 159 | 3 |
| Total | 250 |

Some of these claims prove infinite global dimension; others only prove
global dimension greater than four. That distinction is retained here.

The final two cubic types form the invariant stratum

```text
(dim e, dim f, dim E_a, intersection rank, forced-P rank)
  = (1,1,0,0,3).
```

## Complete final-stratum census

The exact capacity and stabilizer computation gives

```text
raw quadratic pairs                         62,999,874
pairs containing the forced cubic space        524,706
capacity-valid pairs                            10,290
homogeneous flags before stabilizers            28,470
homogeneous flag orbits                           1,409
tail-gauge classes                              131,584
```

The two cubic types are represented by `q=4096` and `q=8192`:

| `q` | cubic orbit size | stabilizer | flag orbits | tail classes |
|---:|---:|---:|---:|---:|
| 4096 | 420 | 96 | 862 | 78,816 |
| 8192 | 30 | 1,344 | 547 | 52,768 |

The maintained exact filtered two-sided ideals inspect all 131,584 classes
through the terminal degree and retain 23,926 exact survivors:

| `q` | exact survivors | preliminary top-socle | residual |
|---:|---:|---:|---:|
| 4096 | 6,694 | 1,549 | 5,145 |
| 8192 | 17,232 | 1,112 | 16,120 |
| Total | 23,926 | 2,661 | 21,265 |

Untruncated Python QPA then reconstructs every exact survivor. Exactly 1,558
have the target dimension, admissibility, Loewy length, and repository Cartan
matrix

```text
dim A=31,        LL(A)=6,        C(A)=[[6,5],[11,9]].
```

All 1,558 target algebras have `q=4096`. They split into 1,549 top-socle
classes and nine residual classes. The other 22,368 survivors have one of
the following non-target Cartan matrices:

```text
5,136 classes:  [[7,5],[10,9]]
17,232 classes: [[7,6],[9,9]].
```

Thus the entire `q=8192` cubic type has no target-profile realization.

## The nine genuine residuals

The nine target residuals occur at six homogeneous flags:

```text
flags 854,855,856: tails 0 and 4
flags 860,861,862: tail 0.
```

All six zero-tail classes are positively graded. Five use arrow weight
`(1,1,1,1,1,1)` and the sixth uses `(1,1,2,2,1,1)`. The grading implication
therefore excludes finite global dimension permanently.

The remaining three classes are

```text
(flag 854, q=4096, tail 4)
(flag 855, q=4096, tail 4)
(flag 856, q=4096, tail 4).
```

For each, the maintained bounded right-module routine computes the fifth
syzygy of simple `0` and verifies that it is nonprojective:

```text
flag 854: dimvec Omega^5(S_0)=(171,316)
flag 855: dimvec Omega^5(S_0)=(111,206)
flag 856: dimvec Omega^5(S_0)=(111,206).
```

Hence `pd(S_0)>=5` and `gldim(A)>4` in all three cases. This is a bounded
exclusion only; no infinite-global-dimension conclusion is made for these
three algebras. The computation is on right modules; finite-dimensional
algebras have the same left and right global dimension.

The final two cubic types are therefore closed. Together with the claims in
the table, profile D is closed `252/252` over `GF(2)` at the active bound.
Claim 124 closes profile C, so Claim 122 now yields the full theorem stated
at the start.

## Verification and conventions

The complete verifier checks the two-type input, every count and partition,
the two QPA rejection signatures, the exact list of nine residuals, all six
grading witnesses, and all three fifth-syzygy witnesses. It asserts the
canonical prior `250/252` boundary; the claims in the table are the evidence
for that earlier boundary. An independent audit rebuilt all nine residual
quotients and reran the bounded QPA checks.

The coefficient field is `GF(2)`. QPA computations use the Python `qpa`
binding, right modules, and repository left-to-right path multiplication.
The recorded package version is `qpa-rust 0.1.0`.

The durable final-stratum artifacts are:

- `capacity census`;
- `homogeneous orbit census`;
- `top-socle partition`;
- `exact ideal census`;
- `QPA profile gate`;
- `residual gradings`;
- `bounded QPA witnesses`; and
- [`final verifier`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2/verify.py).

## Reproduction

After the maintained QPA preflight, the canonical command sequence is:

```text
uv run python tools/research_preflight.py --profile qpa

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2/capacity.py --stratum e1-f1-ea0-s0-r3 --workers 2 --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-capacity.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2/homogeneous.py --capacity data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-capacity.json --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f3-gf2/top_socle.py --flags data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-top-socle.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2/direct_validity.py --flags data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json --top-socle data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-top-socle.json --workers 8 --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-direct-validity.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2/qpa_filter.py --flags data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json --validity data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-direct-validity.json --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-qpa-filter.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2/residual_gradings.py --flags data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json --validity data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-qpa-filter.json --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-residual-gradings.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2/bounded_qpa.py --flags data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-homogeneous.json --qpa-filter data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-qpa-filter.json --gradings data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-residual-gradings.json --output data/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2-bounded-qpa.json

uv run python experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2/verify.py
```

The exact ideal and QPA stages are the expensive stages. Their completed
artifacts were promoted without redundant reruns; the final verifier checks
their complete scope and consistency.
