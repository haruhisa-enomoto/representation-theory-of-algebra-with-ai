# Seven further small fixed-tip cells

Date: 2026-07-23T02:21:23+09:00
Agent: codex

## Purpose

The first determinant-negative fixed-tip variety in this thread was not a
counterexample because `S0` recurred in `Omega^2(S0)` at all twelve points.
The next search selected seven distinct small monomial seeds, each of
dimension at most 13, Loewy length at least four, determinant `-1`, and with a
strictly degree-lowering tail available on a minimal tip of length at least
three.

The detailed coefficient boxes, conventions, program, and per-point output
are recorded in
[`seven-small-fixed-tip-cells-gf2.md`](../../../results/cartan-determinant-counterexample/seven-small-fixed-tip-cells-gf2.md).

## Exact outcome

The seven `GF(2)` boxes have 76 ambient coefficient assignments.  Comparing
QPA's actual completely reduced Gröbner tips and nontips leaves 20 fixed-tip
points.  Four of those are nonadmissible; the remaining 16 all have Cartan
determinant `-1`.  Nine of the 16 are genuinely inhomogeneous.

For each admissible point, QPA decomposed the second syzygies of both simple
right modules and checked summands by module isomorphism.  Every point has a
simple `S` with

```text
S | Omega^2(S).
```

If `pd(S)` were finite, passing to the second syzygy would lower it by two,
whereas a direct summand cannot have larger projective dimension than the
ambient module.  The displayed recurrence is therefore an exact certificate
that `pd(S)=infinity`.  All 16 algebras have infinite global dimension.

## Search consequence

Merely adding a shorter tail to a long monomial tip does not break the
observed obstruction in these smallest cells.  The next seed-selection pass
therefore uses a stronger discriminator: compute `Omega^2` for both simples
of each determinant-negative monomial seed, retain seeds without a recurring
simple in either orientation, and only then enumerate their coefficient
varieties.  A fixed-tip locus that turns out to be entirely homogeneous is
excluded by Wilson's graded theorem before deeper resolutions.

## Canonical implications

- [`cartan-determinant-counterexample:6`](../CLAIMS.md#6-seven-further-small-fixed-tip-cells-over-gf2)
  records the exact closed scope.
- The campaign remains active; there is no surviving candidate in these
  cells.
