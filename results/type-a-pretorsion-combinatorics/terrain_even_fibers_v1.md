# Computation: even-vertex terrain fibers and right-covered survivors

Date: 2026-08-11T23:55:05+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For every path-edge-free terrain-like graph `G` on `[m]`, retain its
one-based even vertices and compress `2i` to `i`; call the induced terrain
graph `H`.  The computation exhaustively determines, for every such `H`, the
signed fiber sum

```text
Z_m(H)=sum_(G|even=H) (-1)^|E(G)|
```

and the critical set of the greedy coordinate matching which scans every
non-even-even nonpath edge.  The closed scope is every `2<=m<=8`: respectively
`1,2,7,38,295,3098,42271` terrain cores in `1,1,2,2,8,8,56` fibers.

Independently, for every graph on `[r]`, `1<=r<=5`, the computation checks a
one-sided neighbor criterion for the Froese--Renken permutation map.  On all
terrain-like graphs in the same scope it verifies the resulting explicit
bijection from right-covered terrain graphs to the full Han--Zeng Genocchi
permutation class of order `2r-2`.  This covers respectively
`1,2,8,64,1024` arbitrary graphs and `1,2,8,56,608` terrain-like graphs.

## Conventions and encoding

A graph is terrain-like when

```text
{a,c},{b,d} in E and a<b<c<d  =>  {a,d} in E.
```

A terrain core contains no path edge `{i,i+1}`.  A graph on `[r]` is
right-covered when every `i<r` has a neighbor `j>i`.  Edge sets are integer
bit masks in lexicographic edge order.  The Froese--Renken map starts with
`(1,2)(3,4)...` and executes the value transposition `(2a,2b-1)` for each
one-based edge `{a,b}`, in an outer-to-inner valid order.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py`
- Backend: exhaustive Python bit-mask and permutation enumeration
- Python: 3.12.11
- Exact command from repository root:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py --max-m 8 --max-r 5 > data/type-a-pretorsion-combinatorics/terrain_even_fibers_v1.json
  ```

- Deterministic; no seed or sampling.
- A published Froese--Renken six-vertex figure is included as a convention
  fixture and reproduces the permutation `4,1,11,3,9,2,8,7,10,5,12,6`.

## Output

- Machine-readable artifact:
  `data/type-a-pretorsion-combinatorics/terrain_even_fibers_v1.json`
- Verifier:
  `experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py`

The decisive fiber rows are:

```text
m                  2  3  4  5  6  7   8
# fibers           1  1  2  2  8  8  56
# nonzero fibers   1  0  1  0  3  0  17
nonzero value      1  - -1  -  1  -  -1
```

The right-covered terrain counts for `r=1,2,3,4,5` are
`1,1,3,17,155`; in every row the explicit images are exactly the full
Han--Zeng Genocchi class.

## Result

Verified-computationally for every `2<=m<=8`:

```text
Z_(2r+1)(H)=0,
Z_(2r)(H)=(-1)^(r-1) if H is right-covered, and 0 otherwise.
```

The restricted coordinate matching is perfect in every zero fiber and leaves
exactly one critical graph in every nonzero fiber.  Thus the same matching
realizes the displayed signed identity throughout the verified scope.

Verified-computationally for every graph on `[r]`, `r<=5`:

```text
Pi(G)(2i-1)=2i  iff  i has no neighbor to its right.
```

For terrain-like `G`, deleting the forced entries of `Pi(G)` and applying the
recorded row shuffle maps the right-covered subfamily bijectively onto all
Han--Zeng Genocchi permutations of order `2r-2`.

The neighbor criterion and right-covered bijection also have all-rank proofs;
their finite verification is a convention and implementation check.  The
signed fiber identity remains conjectural outside `m<=8`.

## Canonical implications

The right-covered terrain/ordinary-Genocchi bijection is promoted as an
all-rank proved/agent theorem.  The even-vertex signed-fiber identity replaces
the less structural global critical-count pattern as the primary open QNEG
statement, with exact computational scope `m<=8`.
