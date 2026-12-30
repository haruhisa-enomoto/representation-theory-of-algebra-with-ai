# Completed-fold isolation certificate

Date: 2026-08-29T21:58:16+09:00
Agent: Codex

## Scope

The computation checks the complete finite tables used after the human
direct-or-terminal entrance reduction in the completed-fold isolation proof.
It uses no coefficient field, QPA call, random choice, floating-point
calculation, or search cutoff.

## Command

Run from the repository root:

```text
uv run python \
  experiments/multiplicative-basis-characteristic-two/fold_isolation_certificate.py
```

The successful run used Python `3.12.11` and the tracked finite-word helper
`lib.normalization_form.exact_cleaving`.

## Verified output

```text
four_star: affine null root (1,2,1,1,1), six incoming and six outgoing
           factorization tests
direct ea≠0: target dimension 11, source Hom dimension 17,
             154 naturality equations, dimension gap 16>15
direct ea=0: target dimension 11, source Hom dimension 21,
             225 naturality equations, dimension gap 53>52
external: target dimension 12, source Hom dimension 24,
          222 naturality equations, dimension gap 73>72
lateral: target dimension 12, source Hom dimension 22,
         237 naturality equations, dimension gap 73>72
fold_isolation_certificate PASS
```

For each relation-bearing source, the first number in the dimension gap is a
lower bound for the fixed-dimension representation variety and the second is
an upper bound for every base-change orbit.  Hence each source has infinitely
many isomorphism classes over every algebraically closed field.  The checked
integral Hom retractions transfer this conclusion to the displayed finite
quotients.

The human proof of exhaustedness and the mathematical interpretation of the
tables are recorded in
`threads/multiplicative-basis-characteristic-two/notes/2026-08-29-215816-completed-fold-isolation.md`.
