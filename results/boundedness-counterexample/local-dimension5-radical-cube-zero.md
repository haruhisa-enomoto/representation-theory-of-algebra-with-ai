# Computation: local dimension-five radical-cube-zero relation planes

Date: 2026-07-21T14:27:37+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let V be the GF(2)-space with ordered basis x^2, xy, yx, y^2. For every
two-dimensional subspace R of V, form the local algebra

~~~text
A_R = GF(2)<x,y> / (R, every word of length three).
~~~

Can A_R have a basic self-orthogonal right module with at least two
indecomposable summands when every summand has total dimension at most five?

There are exactly [4 choose 2]_2 = 35 labeled relation planes. Every quotient
has vector-space dimension 1+2+2=5 and rank one. The computation covers all
35 planes; it does not identify isomorphic presentations and does not cover
modules having an indecomposable summand of dimension greater than five.

Every A_R is representation-infinite for a cheap structural reason. Its
radical-square-zero quotient has one vertex and two loops, so its separated
quiver is the Kronecker quiver and is representation-infinite. A quotient of
a representation-finite algebra is representation-finite; hence A_R is
representation-infinite. No general representation-type test was run.

## Encoding and implementation

A relation plane is represented by its unique binary reduced-row-echelon
basis. In a hexadecimal row mask, bits 0,1,2,3 select x^2, xy, yx, y^2,
respectively. Thus mask 5 denotes x^2+yx.

- Program:
  experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa
- Backend: source-faithful Rust QPA port, qpa-core=0.1.0 and qpa-gbnp=0.1.0
- Toolchain: cargo 1.89.0 and rustc 1.89.0
- Field and side: GF(2), finitely generated right modules
- Nondeterminism: none
- Exact commands: recorded in the experiment README

The program exhaustively enumerates the indecomposable right modules of total
dimension at most five. For a module M, it first tests Ext^1(M,M). It then
closes Omega(M) under indecomposable syzygy types and tests Ext^1(X,M) for
every type X in that closure. Dimension shifting and additivity certify
Ext^d(M,M)=0 in every positive degree when the closure terminates.

For two certified modules M,N, the same closure test is applied in both
directions. This certifies all four families Ext^d(M,M), Ext^d(M,N),
Ext^d(N,M), and Ext^d(N,N). Since any basic self-orthogonal module with at
least two summands contains such a pair, absence of a pair excludes every
boundedness witness in the recorded module-dimension scope.

A closure is reported as unresolved if it exceeds 128 indecomposable types or
if a syzygy has total dimension greater than 256.

## Verification

The repository QPA preflight passed its exact projective/injective-resolution
fixtures. The relation-plane enumeration test passed and pins the count 35.

Two complete regenerations were byte-identical:

~~~text
2fa8051695cc959f82213cdc7880df0f658c41df2007dfbd55b7fb9dead4426d
~~~

Machine-readable artifact:
data/boundedness-counterexample/local-dimension5-radical-cube-zero-gf2.tsv

The 35 rows contain 1,024 indecomposable-module occurrences in total, ranging
from 17 to 46 for a presentation. Every presentation has exactly two
certified self-orthogonal indecomposables in the searched range. No pair is
compatible, and no closure is unresolved. The decisive summary is:

~~~text
processed_algebras=35
self_orthogonal_modules=70
unresolved_modules=0
candidate_pairs=0
~~~

## Result

No basic self-orthogonal right module with at least two indecomposable
summands exists in this exact 35-presentation family when every indecomposable
summand has total dimension at most five.

## Canonical implications

The homogeneous local dimension-five stratum with Hilbert dimensions
(1,2,2) cannot produce a boundedness counterexample within the recorded
module bound. The next local search should change the multiplication
structure, the Hilbert dimensions, or the module bound rather than repeat a
representation-type prefilter.
