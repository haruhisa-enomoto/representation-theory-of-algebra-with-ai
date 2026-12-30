# Computation: P1214 orbit-10 affine-relation family closure

Date: 2026-07-29T19:52:06+09:00

Agent: codex

Status: verified-computationally

## Question and scope

For the tenth terminal homogeneous orbit of the binary rank-two profile

```text
D31-S046-(4,2)-P1214
Cartan matrix       ((6,5),(11,9))
arrow counts        (4,2)
radical layers      (4,2);(2,6);(5,2);(2,2);(2,1);(1,0)
```

determine exactly whether one affine defining relation stays nonzero modulo
`RI+IR` and is arrow-annihilated throughout the complete filtered-tail family.
The scope is all `2^24` same-parity `GF(2)` tail assignments in this one
homogeneous orbit.

## Conventions and encoding

- Field: `GF(2)`.
- Path multiplication: left-to-right.
- The certificate is on right modules.
- Paths are bit-packed in the ordered bipartite word bases.
- The asserted Loewy length is seven.
- A nonflat tail is a radical-profile mismatch; a flat tail with the certified
  right relation-socle block has infinite global dimension by Claims 41 and
  43.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/verify_p1214_affine_relation_family.py`
- Reusable implementation:
  `lib/cartan_rank_two/filtered_family.py`
- Backend: exact Python integer linear algebra over `GF(2)`; no QPA call.
- Python: `3.12.11`
- Z3: `5.0.0`
- Nondeterminism: none.
- Exact command from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify_p1214_affine_relation_family.py \
  --output data/cartan-determinant-counterexample/p1214-affine-relation-family.json
```

## Output

- Local machine-readable artifact:
  `data/cartan-determinant-counterexample/p1214-affine-relation-family.json`
- Certificate/verifier: the program above and the maintained P1214 orbit-10
  compact-cover regression in `tests/test_cartan_filtered_family.py`.
- Decisive invariants:

```text
tail coordinates                         24
raw assignments                    16777216
independent flatness equations             7
terminal-flat assignments             131072
ideal rows / rank                  3758 / 1577
RI+IR rows / homogeneous rank     13506 / 4637
affine witness leading term        (0,3,2048)
affine witness tails        x22(0,5,2^42)+x23(0,5,2^40)
right annihilation channels                  8
nonzero channel residuals                     1
residual polynomial                         x23
```

The flatness equations are

```text
x1=x5=x9=x10=x14=x15=x23=0.
```

They are also exactly the residual equations for the `RI+IR` unit-pivot
chart, so `rank(RI+IR)=4637` throughout the flat locus.

## Result

Let

```text
c(x)=(0,3,2048)+x22(0,5,2^42)+x23(0,5,2^40).
```

Reduction modulo the exact `RI+IR` chart has a coordinate identically equal
to one, so `c(x)` is a nonzero minimal-relation class at every flat tail. Of
its eight right annihilation channels, seven reduce identically to zero and
the remaining channel reduces to the single polynomial `x23`; flatness
therefore annihilates it.

Independently, the coordinate functional `2048` on the degree-three start-zero
block annihilates all 32 constant/effect projections of `RI+IR`, whose span
has rank 26, and evaluates `c(x)` to one. Exact full relation-socle
computations at the flat tails `0` and `2^22` recover the same right
`0->1` block of rank one, including the specialized affine tail.

Therefore every one of the `2^24` raw assignments is either a
radical-profile mismatch or defines an algebra of infinite global dimension.
Orbit 10 closes before the former `131,072`-representative census. This
result is confined to P1214 homogeneous orbit 10; it does not close the whole
P1214 profile.

## Canonical implications

- Claim 41's flat-family criterion applies to an affine defining relation,
  provided its full affine residue proves minimality and its affine channel
  residues vanish on the flat locus.
- The maintained family screen now tests every affine defining relation,
  rather than only tail-independent relations.
- The live production hunt can bypass the orbit-10 representative census.
