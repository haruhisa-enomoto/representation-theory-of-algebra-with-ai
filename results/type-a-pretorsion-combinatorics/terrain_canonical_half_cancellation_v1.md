# Computation: canonical-lift half-cancellation

Date: 2026-08-13T09:22:02+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `TLbar_(2r)` be the path-edge-free terrain graphs on `[2r]`.  Claim 4
associates to every right-covered terrain graph `H` on `[r]` a canonical
sparse lift `L(H)` in `TLbar_(2r)`.  Put

```text
K_r={L(H):H in RCT_r},
P_(2r)(q)=sum_(G in TLbar_(2r))q^|E(G)|,
C_r(q)=sum_(G in K_r)q^|E(G)|
      =q^(r-1)B_(r-1)(1,q^2).
```

This computation tests the stronger, rank-compatible form of the known
equality at `q=-1`:

```text
P_(2r)(q)-C_r(q) in (1+q) N[q],                 (1)
```

and asks whether the complement `TLbar_(2r)\K_r` has a perfect matching in
its one-edge flip graph.

The closed exact scopes are:

- coefficientwise nonnegativity in (1) for every `1<=r<=8`;
- an actual perfect one-edge matching for every `1<=r<=4`.

## Implementation

- Program:
  `experiments/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation.py`
- Backend: exact q-Gandhi recurrences, exhaustive bit-mask terrain
  enumeration, and Hopcroft--Karp maximum matching
- Python: 3.12.11
- Exact command from repository root:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation.py
  ```

- Deterministic; no seed or sampling.

For `r<=4`, the program independently enumerates all terrain graphs,
constructs the canonical lifts, checks their rank polynomials against the two
q-Gandhi recurrences, and matches the complement.  For `r<=8`, it computes
the exact polynomials from those recurrences and verifies (1) coefficient by
coefficient.

## Output

- Machine-readable artifact:
  `data/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation_v1.json`
- Re-verifier:
  `experiments/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation.py`

The JSON artifact contains every quotient coefficient through `r=8` and the
matching-coordinate counts through `r=4`.

## Result

The count-level rows are

```text
 r   #TLbar_(2r)        #K_r       complement/2
 1              1           1                  0
 2              7           1                  3
 3            295           3                146
 4          42271          17              21127
 5       15366679         155            7683262
 6    11860602415        2073         5930300171
 7 17233254330343       38227      8616627146058
 8 43212125903877439    929569  21606062951473935
```

For all eight rows, the exact quotient

```text
A_r(q)=(P_(2r)(q)-q^(r-1)B_(r-1)(1,q^2))/(1+q)
```

has nonnegative integer coefficients.  Except for the empty `r=1`
complement, its minimum coefficient is `1`.

For `r=2,3,4`, exhaustive maximum matching produces respectively

```text
3, 146, 21127
```

one-edge pairs, covering every graph outside `K_r`.  Hence the complement is
not merely parity-balanced in these ranks: its full edge-rank polynomial is
realized by Boolean pairs.

This is a bounded verification.  The all-rank coefficientwise positivity and
the all-rank perfect matching remain open.

