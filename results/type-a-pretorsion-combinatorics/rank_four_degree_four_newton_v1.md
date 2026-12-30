# Rank-four Newton degree-four cap certificate

## Result

The verifier certifies the finite quadratic-cone statement used in the
arbitrary-phase Newton degree-four cap theorem.  It checks `3072` reduced
profiles and all `98304` coordinate-parity chambers by exact integer and
rational arithmetic.

For each chamber, write the five reduced compartment lengths as

```text
n_i = r_i + 2m_i,   r_i in {0,1},   m_i >= 0.
```

The degree-four cap gap is a quadratic polynomial in the `m_i`.  The
certificate proves:

- the `48` distinct Hessians satisfy `H-100I>0`, using `240` exact leading
  principal-minor checks; the smallest checked shifted minor is `86`;
- the exact continuous minimum on the nonnegative orthant is at least
  `-33/2`;
- all `365843` coordinatewise floor/ceiling neighbors of the orthant
  minimizers have nonnegative integral gap; the minimum is `0`.

Since

```text
Q(m) >= -33/2 + 50 ||m-m_*||^2,
```

any negative integral point would have to be one of those floor/ceiling
neighbors.  Therefore every integral reduced profile has nonnegative gap.

The verifier also checks global sign-complement and left-right reversal of
the contracted kernels in `4064` exact entries.  This justifies reducing the
four endpoint-length types and four endpoint-sign types to the `3072`
representative profiles.

## Reproduction

From the repository root, run:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_degree_four_newton.py
```

The expected machine-readable output is preserved at
`rank_four_degree_four_newton_v1.json`.

## Scope

This is a closed finite certificate for the reduced quadratic cone and has no
bound on path rank or number of phases.  The mathematical reduction from an
arbitrary phase word to this cone uses the exact degree-five identities from
Claim 76; it is given in the accompanying theorem note.
