# Fourteen-complex graded tensor search

Date: 2026-09-13T15:54:38+09:00
Agent: /root
Status: verified-computationally, at the scopes below; a separate all-field proof closes all tensor powers and shifts

## Results

Over GF(2), use A_2 and the ten complexes of the
[graded-ordering note](../../threads/boundedness-counterexample/notes/2026-09-13-151449-graded-tensor-word-ordering.md),
enlarged by K_m-up and K_m-down for m=1,2 as defined in the
[middle-arrow note](../../threads/boundedness-counterexample/notes/2026-09-13-155438-middle-arrow-obstruction-to-projective-class-certificates.md).

The QPA calculation gives algebra dimension nine, simple projective
dimensions (3,2,1,0), and all 196 ordered-pair Hom profiles in degrees
−1,0,1. No other Hom degree can occur between these two-term complexes.
All fourteen have End_K=k and zero positive self-Hom. Each new
Kronecker complex has self-profile (0,1,0); C has (2,1,0).

Completed exact decisions:

| Scope | Result |
| --- | --- |
| Fourteen source types, arbitrary integer shifts | No five-member compatible family; maximum four |
| All 196 unshifted tensor-square words | No seventeen-member compatible family; maximum sixteen |
| Tensor-square words shifted by −1,0,1, retaining at least eight projective tensor stalks at shift zero | No seventeen-member compatible family |

The unshifted graph has 196 vertices and 9,991 edges. The Rust clique
decision exhausted 1,172,796 search nodes. The projective tensor stalks
supply sixteen mutually compatible, nonisomorphic objects, so the bound
is attained. The local shifted decision covered 39,203 missing-anchor
subsets of size zero through eight, with 473 surviving extra vertices.

The full tensor-square solver with unrestricted shifts was interrupted
after 1,807.7 seconds and returned `unknown`. It is not a negative solver
certificate. The separate
[graded Euler proof](../../threads/boundedness-counterexample/notes/2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md)
now closes all tensor powers and all shifts of this fourteen-object
family over every field. Its final section also extends the source to
both Kronecker families at every index m≥1, by an explicit Hom formula
and potential. That stronger statement is proved algebraically, not
enumerated here. Arbitrary complexes over A_2 remain outside its scope.

The new graded certificate computes the 588 coefficient-degree-zero
chain-map dimensions in shifts −1,0,1, using representations of the
hereditary degree cover, and checks the potential

    5φ=(0,−3,−3,−3,0,−1,−2,−2,0,−1,1,−2,0,−1).

The proof note establishes field independence of these dimensions by
reducing the intertwining equations to equalities and forced zeros of
scalar variables. The passage from this finite certificate to the
all-power bound is an algebraic proof, not a larger finite search.

## Exactness of the shift encoding

For source types i,j let d_ij be the highest nonzero Hom degree, or mark
it absent when total Hom is zero. Graded Künneth gives the highest Hom
degree between tensor words by summing coordinate degrees, unless a
coordinate has zero total Hom. Words u[s],v[t] are compatible exactly
when both defined inequalities hold:

    d(u,v)≤t−s,    d(v,u)≤s−t.

For a selected family of m length-l words, these are integer difference
constraints with edge weights at most l. If feasible, there is no
positive directed cycle. Add a virtual source with zero-weight edges
to all selected vertices and take longest-path potentials. A longest
path can be made simple, giving heights in [0,l(m−1)]. This proves the
finite normalization covers every integer shift assignment. The source
search therefore needs only heights 0,...,4. A seventeen-object
tensor-square search needs only heights 0,...,32. The solver was stopped
once the stronger graded proof made this decision unnecessary.

An object cannot occur twice with different shifts in a presilting
family, because its identity would give positive Hom in one direction.
Thus selecting each word type at most once loses no basic family.

## Manifest and regeneration

Program:
[middle-arrow-tensor-pool.py](../../experiments/boundedness-counterexample/middle-arrow-tensor-pool.py).
Shared code:
[graded_square_zero_qpa.py](../../lib/graded_square_zero_qpa.py),
[graded_tensor_words.py](../../lib/graded_tensor_words.py), and
[presilting_window_qpa.py](../../lib/presilting_window_qpa.py).
All algebra and graded-Hom computations use QPA through the tensor-window
model. Python handles support arithmetic and graph construction; Z3
decides finite shift constraints.

Backend: qpa-rust 0.1.0, Python 3.12.11, Z3 5.0.0. Right modules,
paths composed left to right, row-action matrices, cohomological
degrees zero and one. Runtime versions are also stored in each output.
The profile computation and anchor search were promoted from their
completed scratch runs, preserving the original commands and output
times. The source and unshifted decisions were checked through the
promoted command-line program. No broad Hom computation was repeated
merely to compare output bytes.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py profiles
uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py source
mkdir -p .research-scratch/boundedness-counterexample/middle-arrow-replay
rustc -O experiments/boundedness-counterexample/tensor-word-capacity/max_clique.rs -o .research-scratch/boundedness-counterexample/middle-arrow-replay/max-clique
uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py unshifted --clique-solver .research-scratch/boundedness-counterexample/middle-arrow-replay/max-clique
uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py near-projectives
```

The unrestricted-shift decision has an uncapped reproducer, retained
for reproducibility but unnecessary after the proof:

```bash
uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py all-shifts
```

This reproducer uses integer arithmetic without auxiliary cuts. The
interrupted scratch run instead used signed seven-bit differences on heights
0,...,32, which cannot overflow; it adds the checked source bound as
row/column cuts and the ten-object theorem as another valid cut. The
mathematical decision problem is the same.

Local outputs under `data/boundedness-counterexample/middle-arrow-tensor-pool/`:

- `profiles.json`: all presentations and graded profiles;
- `source.json`: exact source decision and runtime provenance;
- `unshifted.clq`, `unshifted.json`: full graph and clique decision;
- `near-projectives.json`: completed shifted anchor-neighborhood decision.
- `graded-ordering.json`: scalar-chain-map profiles and the rational potential;
- `all-shifts-interrupted.json`: interrupted solver status and reason.

The graded certificate is regenerated by

```bash
uv run python experiments/boundedness-counterexample/middle-arrow-graded-ordering.py
```

Focused shared-code tests:

```bash
uv run pytest tests/test_graded_tensor_words.py tests/test_graded_square_zero_qpa.py -q
```

Seven tests passed, including shift-sign checks, zero-Hom tensor factors,
the negative-Euler complex, new Kronecker complexes, and the failed
hereditary comparison's positive self-Hom, and the distinction between
full Hom and coefficient-degree-zero chain maps.
