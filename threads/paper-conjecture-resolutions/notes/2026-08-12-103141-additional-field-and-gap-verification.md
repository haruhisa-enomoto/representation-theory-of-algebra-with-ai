# Additional-field and GAP/QPA verification of the Gorsky--Williams counterexample

Date: 2026-08-12T10:31:41+09:00
Agent: GPT-5.6 Sol
Status: verified-computationally over `Q`, `GF(4)`, `GF(5)`, and `GF(7)`;
the prior `GF(2)` and `GF(3)` verification remains in force

## Scope

The existing Gorsky--Williams counterexample for `A=kQ/(a d)` was checked
over four additional coefficient fields:

```text
Q, GF(4), GF(5), GF(7).
```

No assertion of field independence is made.  Together with the preceding
checks over `GF(2)` and `GF(3)`, the recorded computational scope is exactly
`Q`, `GF(2)`, `GF(3)`, `GF(4)`, `GF(5)`, and `GF(7)`.

## Completeness of the module catalog

The separated quiver has a `D5` component on
`{0+,1+,1-,2-,3-}` and isolated vertices `0-`, `2+`, and `3+`, hence
`20+3=23` positive roots.  The separated-quiver correspondence for a
radical-square-zero algebra retains the representations generated at every
radical-copy vertex `i-`.  Among the indecomposable separated-quiver
representations this excludes precisely the four simples at
`0-`, `1-`, `2-`, and `3-`.  Thus the exact count is

```text
20 + 3 - 4 = 19.
```

This certifies completeness after the verifiers check that their 19 matrix
modules are pairwise nonisomorphic and indecomposable.

## Python/QPA verification

The certificate records 19 integral matrix representatives.  The maintained
Python verifier reconstructs these modules over the selected field and
checks:

- their recorded dimension, top, and socle vectors;
- indecomposability through `dim End(M) - dim rad End(M) = 1`;
- agreement with the complete Auslander--Reiten-knitted census over each
  finite field;
- all 64 support-`tau`-tilting pairs and 128 Hasse edges;
- all 698 maximal green sequences and 83 rank-two polygons;
- the 70 square-equivalence classes and 112 elementary deformation edges;
- summand inclusion for the two recorded witnesses; and
- nonreachability of the target class from the source class.

The complete decisive computation passed over each of `Q`, `GF(4)`, `GF(5)`,
and `GF(7)`.  The rational run uses the explicit catalog because QPA's
irreducible-neighbor routines are finite-field methods.

## Standalone GAP/QPA verification

The file
[`verify-gorsky-williams-counterexample-gap.g`](../../../experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g)
is a self-contained standard GAP/QPA reproducer.  It does not read the Python
program or the JSON certificate.  It constructs the algebra and the 19 module
matrices directly, carries out the Hom and `DTr` calculations in QPA, and
performs the finite poset and path combinatorics in GAP.

The script passed over `Q`, `GF(4)`, `GF(5)`, and `GF(7)` with GAP 4.11.1 and
QPA 1.36.  A preceding version had already passed the same full calculation
over `GF(2)` and `GF(3)`; those completed computations were not repeated.

The decisive output is identical for all six recorded fields:

```text
dim A = 8
indecomposable modules = 19
support-tau-tilting pairs = 64
Hasse edges = 128
maximal green sequences = 698
rank-two polygons = 83 = 35 squares + 44 oriented + 4 unoriented
square-equivalence classes = 70
elementary deformation edges = 112
classes reachable from the source = 9
summ(source) contains summ(target) = true
target reachable from source = false
```

## Canonical implications

- Expand claim 6 from `GF(2), GF(3)` to the exact six-field scope
  `Q, GF(2), GF(3), GF(4), GF(5), GF(7)`.
- Add the standalone GAP/QPA verifier to the evidence package and manuscript
  ancillary files.
