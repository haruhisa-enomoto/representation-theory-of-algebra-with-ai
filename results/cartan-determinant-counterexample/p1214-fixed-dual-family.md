# Computation: P1214 orbit-9 fixed-dual family closure

Date: 2026-07-29T19:23:36+09:00

Agent: codex

Status: verified-computationally

## Question and scope

For the ninth terminal homogeneous orbit of the binary rank-two profile

```text
D31-S046-(4,2)-P1214
Cartan matrix       ((6,5),(11,9))
arrow counts        (4,2)
radical layers      (4,2);(2,6);(5,2);(2,2);(2,1);(1,0)
```

determine exactly whether one relation stays nonzero modulo `RI+IR` and is
arrow-annihilated throughout the complete filtered tail family. The scope is
all `2^24` same-parity `GF(2)` tail assignments in this one homogeneous
orbit.

## Conventions and encoding

- Field: `GF(2)`.
- Path multiplication: left-to-right.
- The certificate is on right modules.
- Paths and functionals are bit-packed in the ordered bipartite word bases.
- The asserted Loewy length is seven.
- A nonflat tail is a radical-profile mismatch; a flat tail with the
  certified right self block has infinite global dimension by Claims 41 and
  43.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/verify_p1214_fixed_dual_family.py`
- Reusable implementation:
  `lib/cartan_rank_two/filtered_family.py`
- Backend: exact Python integer linear algebra over `GF(2)`; no QPA call.
- Python: `3.12.11`
- Z3: `5.0.0`
- Nondeterminism: none.
- Exact command from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify_p1214_fixed_dual_family.py \
  --output data/cartan-determinant-counterexample/p1214-fixed-dual-family.json
```

## Output

- Local machine-readable artifact:
  `data/cartan-determinant-counterexample/p1214-fixed-dual-family.json`
- Certificate/verifier: the program above and the maintained P1214
  compact-cover regression in `tests/test_cartan_filtered_family.py`.
- Decisive invariants:

```text
tail coordinates                         24
raw assignments                    16777216
independent flatness equations             8
terminal-flat assignments              65536
ideal rows / rank                  3759 / 1577
RI+IR rows / homogeneous rank     13512 / 4636
rank at flat tail x=2^23                  4637
witness relation                  (1,4,128)
degree-four block dimension                64
coefficient vectors / span rank       82 / 59
separating functional                      128
nonzero channel residuals                    0
```

The flatness equations are

```text
x1=x2=x6=x9=x10=x13=x14=0,
x3+x22=0.
```

The `RI+IR` constant-rank equations add `x23=0`, so the flat tail `x=2^23`
is an exact falsifier to the former global-rank transfer.

## Result

The functional `128` annihilates every constant and every tail-effect
coefficient of the degree-four start-1 projection of `RI+IR`, while it takes
value one on the fixed relation `(1,4,128)`. All four right annihilation
channels of that relation reduce identically to zero in the universal ideal
chart.

Therefore every terminal-flat specialization has a nonzero right
relation-socle self block. All `2^24` raw assignments are exactly partitioned
as profile mismatches or infinite-global-dimension algebras, and the orbit
closes before tail enumeration. This result is confined to P1214 homogeneous
orbit 9; P1214 orbit 10 and the rest of the profile are not settled here.

## Canonical implications

- Claim 41 gains the fixed coefficient-dual minimality certificate, which
  does not require constant `rank(RI+IR)`.
- The maintained family screen can skip the live `65,536`-representative
  orbit-9 census.
- The certified binary dimension-30 frontier is unchanged until every D31
  profile is closed.
