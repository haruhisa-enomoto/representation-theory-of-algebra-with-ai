# Rank-four Newton degree-one cap certificate

## Result

The verifier certifies the reduced compatible-core statement used in the
arbitrary-phase Newton degree-one cap theorem.  One marked alternating block
cuts the residue word into an initial segment and a protected tail.  After
opposite-pair cancellation, each unprotected part is constant.  The complete
endpoint, sign, zero/positive, and parity data give `150` profiles and `64`
distinct homogenized quintics.

Of these quintics, `60` already have only nonnegative monomial coefficients.
The remaining four are univariate exceptional families.  Their formal origin
is a one-deviation-phase word; after the coordinate shift `m -> m+1`, each
shifted quintic has only nonnegative coefficients.  The verifier checks both
phase counts exactly: the exceptional origin has one phase and the shifted
base has three.

The smallest coefficient in the successful unshifted and shifted
certificates is `581/60`.  The formal reduced-core constant can be negative
(minimum `-527`), so excluding or bypassing the one-phase origin is essential.

## Reproduction

From the repository root, run:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_degree_one_newton.py
```

The expected output is preserved at
`rank_four_degree_one_newton_v1.json`.

## Scope

This is a closed exact certificate for all reduced compatible one-block
cores.  The mathematical proof also uses Claim 75 for the exceptional case:
if an admissible word descends to the one-phase origin, stop the monotone
deletion sequence when it first reaches three through seven phases.  Claim 75
then supplies positivity.  The full reduction is given in the accompanying
theorem note.
