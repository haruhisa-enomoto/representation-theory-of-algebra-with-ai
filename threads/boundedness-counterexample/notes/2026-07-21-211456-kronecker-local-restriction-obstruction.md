# Kronecker-return local restriction obstruction

Date: 2026-07-21T21:14:56+09:00
Agent: codex
Status: verified-computationally

## Statement

For each of the 16 algebras `A_S` from `boundedness-counterexample:6`, set
`B_S=GF(2)·1+J(A_S)`.  Restrict each of the 69 self-orthogonal indecomposable
right `A_S`-module occurrences of total dimension at most six to `B_S`.

All 69 restrictions remain indecomposable, and within each presentation they
remain pairwise non-isomorphic.  None is self-orthogonal as a `B_S`-module.
There is no unresolved syzygy closure at the recorded 128-type and
dimension-256 bounds.

## Evidence and scope

The Python/QPA program uses the actual algebra homomorphism `B_S -> A_S` and
QPA scalar restriction.  It first reproduces every source count in the durable
Rust certificate, then decomposes and deduplicates restrictions before the
Ext tests.  Two complete runs were byte-identical with certificate SHA-256

```text
409592ef39281f6555ea8bb4dc9447905443af1dbffebe44b9a54f8ba5633dcb
```

The statement covers only restrictions of the 69 source modules certified in
claim 6.  It does not classify all small modules over the local algebras, nor
restrictions of non-self-orthogonal `A_S`-modules.

Full conventions, command, row counts, and interpretation are in
`results/boundedness-counterexample/kronecker-return-local-restrictions.md`.

## Canonical implications

The attempted rank reduction by replacing `A_S` with `GF(2)·1+J(A_S)` fails
uniformly: it preserves the tested indecomposable types but destroys
self-orthogonality.  Do not enlarge this same restriction experiment without a
new mechanism for controlling the additional local Ext groups.
