# Coxeter recurrence does not force relative boundary thinness

Date: 2026-08-23

Agent: Codex (GPT-5.6)

## Result

A fixed simply-laced Coxeter-word witness shows that the combinatorics imported
from the quotient/submodule equidistribution paper is insufficient by itself to
prove that a simple-composition row is one on every relative projective and
injective boundary object.

The graph has edges

```text
12, 23, 34, 41, 25, 35,
```

the reduced word is

```text
1232534253423,
```

and the selected positions are

```text
1,2,3,5,7,8,10,11,12.
```

This selected subword is the unique subword of its length representing its
Coxeter-group element.  It is therefore simultaneously the lexicographically
first and the reverse-lexicographically last reduced support of that element,
which is stronger than the two canonicality conditions supplied by quotient
and submodule closure.

For source position `1`, the AR-word mixed-coordinate recurrence gives

```text
(1,1,1,0,1,0,1,1,0,2,1,1,0).
```

Its positive support is exactly the selected set, but position `10` is both a
relative projective and a relative injective position and has value `2`.

This is an obstruction only to a proof from the abstract Coxeter-word data.  It
is not claimed to be realizable as the AR word of an algebra.  Any successful
proof must use an additional module-category realizability input.

## Verification

Run from the repository root:

```bash
uv run python experiments/magnitude-module-categories/verify_coxeter_thin_boundary_obstruction.py \
  --output data/magnitude-module-categories/coxeter-thin-boundary-obstruction.json
```

The verifier uses only Python's standard library and exact integer matrices for
the simply-laced geometric representation.  It checks reducedness by inversion
root positivity, enumerates all same-length subwords to certify uniqueness,
computes the mixed-coordinate recurrence, identifies its support, and checks
the relative projective/injective boundary values.

The local machine-readable output is
`data/magnitude-module-categories/coxeter-thin-boundary-obstruction.json`.
