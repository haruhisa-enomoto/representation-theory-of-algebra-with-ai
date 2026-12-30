# Two-by-two rank-two radical-cube-zero exclusion

Date: 2026-07-21T23:38:10+09:00
Agent: codex
Status: verified-computationally

## Statement

Over `GF(2)`, consider the quiver with `a,b:1->2` and `c,d:2->1`. Kill every
cubic path and any subset of the eight quadratic paths. Across all 256
monomial presentations, no basic self-orthogonal right module with three
indecomposable summands occurs when every summand has total dimension at most
four. The richest selected mask remains negative through summand dimension
six.

Every positive Ext assertion is certified by a finite indecomposable syzygy
closure. There are no unresolved closures at the recorded 128-type and
dimension-512 bounds. This is a bounded exclusion, not a proof of the
boundedness conjecture.

## Evidence

The maintained program is
`experiments/boundedness-counterexample/rank2-two-by-two-rad3-python-qpa.py`.
It uses `qpa-rust` Python binding version `0.1.0`, Python `3.12.11`, `GF(2)`,
and finitely generated right modules. The exact scope, counts, reproduction
command, and certificate hash are recorded in
`results/boundedness-counterexample/rank2-two-by-two-rad3.md`.

Each algebra is representation-infinite because its radical-square-zero
quotient has two Kronecker components in the separated quiver. This is a cheap
structural certificate; the experiment does not run a representation-finiteness
classifier.

## Canonical implications

The complete small monomial search with two arrows in each direction still
produces compatible pairs but no compatible triple. The campaign should not
continue by merely enlarging the module bound in this family without a new
structural reason.
