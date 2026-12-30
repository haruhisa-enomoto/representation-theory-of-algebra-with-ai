# Computation: Auslander-regular connected linear Nakayama census

Date: 2026-08-12T19:02:47+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

The experiment enumerates every connected linear Nakayama algebra with between
one and fourteen simple modules and tests Auslander regularity.  The rank-fourteen
stratum contains all `742900` connected Kupisch series.  It also compares the
result with the initially plausible OEIS `A092422`/`A092423` guess and with
the proved bivariate generating-function recurrence.

## Conventions and encoding

For rank `n`, a connected Kupisch series satisfies `c_n=1`, `c_i>=2` for
`i<n`, and `c_i<=c_(i+1)+1`.  The program generates these series through the
equivalent monotone co-Kupisch parent map `g`.  Its primary regularity test is
bijectivity of the inverse Auslander--Reiten map, with right-module interval
conventions matching arXiv:2604.02146v1.

Two cross-checks are included:

- the recursive `2`-Gorenstein/leaf-pruning test agrees on every object through
  rank fourteen;
- the Coxeter leading-position test agrees on every object through rank eleven;
- the generating-function coefficient recurrence agrees with the direct
  census through rank fourteen, including its refinement by the number of
  nonroot nonleaves in the parent tree.

## Implementation

- Program: `experiments/paper-conjecture-resolutions/linear_nakayama_auslander_regular_enumeration.py`
- Backend: CPython 3.12 through the repository `uv` environment; standard
  library exact integer arithmetic
- Exact command from the repository root:

```text
UV_CACHE_DIR=.research-scratch/uv-cache uv run python experiments/paper-conjecture-resolutions/linear_nakayama_auslander_regular_enumeration.py --max-rank 14 --coxeter-audit-max-rank 11 --output data/paper-conjecture-resolutions/linear-nakayama-auslander-regular-rank-14.json
```

- Nondeterminism: none

## Output

- Local machine-readable artifact:
  `data/paper-conjecture-resolutions/linear-nakayama-auslander-regular-rank-14.json`
- Decisive invariants: zero recursive-test mismatches through rank fourteen and
  zero Coxeter-test mismatches through rank eleven; the output field
  `all_functional_equation_triangles_match` is `true`

## Result

The exact numbers for ranks `1,...,14` are

```text
1, 1, 2, 4, 9, 21, 50, 121, 297, 736, 1836, 4605, 11603, 29344.
```

The totals agree with OEIS `A092423` only through rank ten.  The first total
discrepancy is rank eleven: the exact count is `1836`, whereas the shifted
OEIS value is `1837`.  The proposed global-dimension refinement by reversal of
`A092422` already fails at rank seven.  Thus the OEIS recurrence is refuted as
the unrestricted enumeration formula.

The proved functional equation in
`threads/paper-conjecture-resolutions/notes/2026-08-12-190247-linear-nakayama-enumeration-functional-equation.md`
reproduces every total above.  Its coefficient recurrence also gives the next
sixteen totals, through rank thirty, without enumerating Kupisch series.

## Canonical implications

The computation independently audits the unrestricted generating-function
proof through rank fourteen and closes the false OEIS route.  The unrestricted
formula itself is proved combinatorially in the cited thread note, not by this
finite census.
