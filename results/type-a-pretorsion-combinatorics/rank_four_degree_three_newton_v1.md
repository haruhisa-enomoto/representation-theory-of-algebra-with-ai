# Rank-four Newton degree-three cap certificate

## Result

The verifier certifies the finite compatible-core statement used in the
arbitrary-phase Newton degree-three cap theorem.  After exact
opposite-pair cancellation, three marked alternating blocks cut the residue
word into at most four constant tails.  Packet location, block signs, tail
signs, zero/positive endpoint modes, and coordinate parities give `12150`
finite profiles.

Each profile is an exact polynomial of total degree at most three in at most
four nonnegative tail half-lengths.  The verifier obtains all coefficients by
`320262` exact finite-difference evaluations and deduplicates the result to
`5160` homogeneous cubics after introducing a homogenizing variable `t`.

For every homogeneous cubic `F`, it finds `0<=N<=19` such that

```text
(t+x_1+...+x_d)^N F(t,x_1,...,x_d)
```

has only nonnegative monomial coefficients.  Since the multiplying factor is
positive when `t=1`, this proves `F(1,x)>=0` for every real `x_i>=0`.  All
`5160` cubics are certified.  The distribution of the least successful
exponents is recorded in the machine-readable output.

The smallest compatible-core constant is `166`; none is negative.  Lower
ordinary or Newton coefficients of the cubics themselves may be negative, so
homogenized cone positivity, rather than coefficientwise positivity, is
essential.

## Reproduction

From the repository root, run:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_degree_three_newton.py
```

The expected output is preserved at
`rank_four_degree_three_newton_v1.json`.

## Scope

This is a closed exact certificate for all reduced compatible three-block
cores.  It has no bound on path rank, number of phases, or tail lengths.  The
mathematical reduction from arbitrary phase words uses Claim 77's
degree-four nonnegativity and is given in the accompanying theorem note.
