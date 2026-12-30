# Zero-source and certificate-interface integration

Date: 2026-08-29T10:05:47+09:00
Agent: Codex

## Status

The repaired zero-product occurrence is now integrated into the manuscript at
`proved/agent` level.  The complete bounded calculation remains
`verified-computationally` at the scope of the tracked certificate.  This is
the first manuscript checkpoint of the full refactoring campaign, not a
paper-ready or editorially closed revision.

## Mathematical repair

The zero-product part of Lemma 4.2 no longer uses two occurrence arrows with
the same image `mu` and the same target occurrence.  Its source is now

```text
u -nu-> up,  u -t-> c,  l -mu-> c,
c -nu-> r,   c -t-> d,  ld -mu-> d,
```

with the sole relation on `l -mu-> c -nu-> r`.  The text proves that its other
three paths of length two map to the nonzero elements `t nu`, `t^2`, and
`mu t`.

The dimension vector has value three at `c`, two at `u,d`, and one at the four
leaves.  The manuscript now records arrow-space dimension 22, at most one
relation equation, representation-variety dimension at least 21, group
dimension 21, and orbit dimension at most 20.  It also states the eight
target-label types underlying the ten occurrence-directed branch tests and
proves the corresponding endpoint exclusions before applying occurrence
transfer.

## Common interface

Section 3 now contains a corollary which separates the human occurrence proof
from finite exhaustion.  The human input is:

- an occurrence of a representation-infinite tree source;
- survival of every source path not killed by its path relations;
- no arrow mapping to an identity; and
- the maximal-branch nonfactorizations of the tree criterion.

The conclusion follows from the coefficient-projection criterion and the
Hom-bifunctor retraction.

A second proposition records the single finite-certificate interface for the
fixed diagrams in Sections 4, 6, and 7.  It states the exact totals of the
complete checker and explicitly says that terminal labels do not prove the
ambient mathematical exclusions.  It also excludes the two arbitrary-length
bridge families from the machine boundary.

The appendix has been replaced by a description of the complete
local-obstruction certificate.  It gives a public-repository placeholder and
a plain Python entry point suitable for an eventual article repository; it
does not expose a local checkout path, package-runner command, or Git hash.

## Validation

The complete checker was rerun with Python and ended with

```text
complete_finite_local_delegation PASS
```

Its reported scope was 26 trees, 182 occurrence tests, 175 target-label
signatures, 22 retained alternatives, 160 terminal instances, 24 hereditary
null roots, two relation-bearing path checks, 92 crown directions, six fold
supplement pairs, sixteen diamond-endpoint supplements, the final eight-object
source, and the four-object diamond calculation.

Two `pdflatex` passes completed.  The resulting 69-page PDF has no undefined
reference or citation warning.  The repaired diagram and its continuation on
pages 17--18 were inspected; the six arrows and the separate lower copy
`l_d -> d` are displayed correctly.

## Canonical implications

- The ledger must no longer say that the invalid Lemma 4.2 source is present
  in the manuscript.
- The manuscript now has one declared human/computer interface, but the old
  finite lists in Sections 4, 6, and 7 have not yet all been replaced by
  invocations of it.
- The next revision stratum is the proof refactor of Sections 4, 6, and 7,
  followed by extraction of the shared endpoint and quotient lemmas.
