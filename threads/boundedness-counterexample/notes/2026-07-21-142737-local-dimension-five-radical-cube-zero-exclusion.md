# Local dimension-five radical-cube-zero exclusion

Date: 2026-07-21T14:27:37+09:00
Agent: codex
Status: verified-computationally

## Statement

For every two-dimensional subspace R of
span_GF(2){x^2,xy,yx,y^2}, set

~~~text
A_R = GF(2)<x,y> / (R, every cubic word).
~~~

Across all 35 labeled relation planes, there is no basic self-orthogonal
right A_R-module having at least two indecomposable summands when every
summand has total dimension at most five.

Every A_R is a five-dimensional local rank-one algebra. It is
representation-infinite because its radical-square-zero quotient has the
Kronecker separated quiver.

## Evidence

The maintained Rust/QPA scanner enumerated all indecomposable right modules
through total dimension five, certified positive-degree Ext vanishing by
finite indecomposable syzygy closure, and tested all pairs in both directions.
It processed all 35 relation planes, found 70 self-orthogonal module
occurrences, no compatible pair, and no unresolved closure at the 128-type
and dimension-256 bounds.

Two full certificate regenerations were byte-identical with SHA-256

~~~text
2fa8051695cc959f82213cdc7880df0f658c41df2007dfbd55b7fb9dead4426d
~~~

Full scope, encoding, commands, and verification details are in
results/boundedness-counterexample/local-dimension5-radical-cube-zero.md.

## Canonical implications

This excludes the complete homogeneous local Hilbert-(1,2,2) algebra stratum
over GF(2) through indecomposable summand dimension five. It does not cover
larger modules or other five-dimensional local multiplication structures.
