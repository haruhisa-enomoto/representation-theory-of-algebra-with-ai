# Rank-four Newton degree-two cap certificate

## Result

The verifier certifies the finite compatible-core statement used in the
arbitrary-phase Newton degree-two cap theorem.  After exact opposite-pair
cancellation, two marked alternating blocks cut the residue word into at most
three constant tails.  The complete endpoint, packet, sign, zero/positive,
and parity data give `1350` finite profiles.

Each profile is an exact polynomial of total degree at most four in at most
three nonnegative tail half-lengths.  The verifier obtains all coefficients by
`34566` exact finite-difference evaluations and deduplicates the result to
`600` quartics after homogenization.

For every homogeneous quartic `F`, it finds `0<=N<=13` such that

```text
(t+x_1+...+x_d)^N F(t,x_1,...,x_d)
```

has only nonnegative monomial coefficients.  Hence `F(1,x)>=0` for every real
`x_i>=0`.  All `600` quartics are certified.  The smallest compatible-core
constant is `116`; the smallest coefficient in a successful certificate is
`28/3`.

## Reproduction

From the repository root, run:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_degree_two_newton.py
```

The expected output is preserved at
`rank_four_degree_two_newton_v1.json`.

## Scope

This is a closed exact certificate for all reduced compatible two-block
cores.  It has no bound on path rank, number of phases, or tail lengths.  The
mathematical reduction from arbitrary phase words uses Claim 78's
degree-three nonnegativity and is given in the accompanying theorem note.
