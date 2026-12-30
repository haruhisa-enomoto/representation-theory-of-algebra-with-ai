# Computation: rank-two Kronecker-return monomial family

Date: 2026-07-21T15:24:42+09:00
Agent: codex
Status: verified-computationally

## Scope

Let Q have vertices 1,2, parallel arrows a,b:1->2, and a return arrow
c:2->1. Over GF(2), let

~~~text
A_S = GF(2)Q / (every cubic path, S),
~~~

where S is an arbitrary subset of the four quadratic paths

~~~text
ac, bc, ca, cb.
~~~

The computation covers all 16 labeled monomial presentations and every
indecomposable right module of total dimension at most six. Multiple arrows,
nonmonomial quadratic relations, larger modules, and other quivers are outside
the scope.

Every A_S is representation-infinite without a representation-type
calculation. The separated quiver of A_S/J^2 contains the Kronecker component
formed by a and b. Hence A_S/J^2 is representation-infinite, and so is A_S.

## Method

A boundedness counterexample in rank two needs three non-isomorphic
indecomposable summands. For each presentation, the Rust/QPA program
exhaustively enumerates indecomposables through dimension six and certifies
each self-orthogonal module by a finite closure of indecomposable syzygy
types.

For a source M, the program tests Ext^1(M,M), decomposes Omega(M), and closes
the resulting indecomposable types under first syzygy. It tests Ext^1(X,M)
for every type X in the closure. Dimension shifting and additivity then
certify every positive self-Ext degree. The same closure test in both
directions determines whether two certified modules are compatible in every
positive Ext degree.

The vertices of the compatibility graph are the certified self-orthogonal
indecomposables. A basic three-summand module is self-orthogonal exactly when
its three vertices form a triangle. A closure exceeding 128 types is marked
unresolved and is never accepted.

## Implementation

- Program:
  experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa
- Backend: source-faithful Rust QPA port, qpa-core=0.1.0 and qpa-gbnp=0.1.0
- Toolchain: cargo 1.89.0 and rustc 1.89.0
- Field and side: GF(2), finitely generated right modules
- Exact command and mask order: experiment README

The QPA preflight passed in the current session. Four tests pass, including
the new test pinning the quadratic path order and quotient dimensions.

## Output

The 16 presentations contribute 657 indecomposable-module occurrences.
Across them there are 69 self-orthogonal occurrences and 38 compatible
pairs. There is no compatible triangle and no unresolved closure:

~~~text
processed_algebras=16
certified_triples=0
unresolved_modules=0
maximum_indec_modules=92
maximum_self_orthogonal=5
~~~

The two complete runs were byte-identical:

~~~text
840a2276c40c1103b8a1ead3cfe1e2cd24b53814ea81685b528c082382203e43
~~~

Machine-readable artifact:
data/boundedness-counterexample/rank2-kronecker-return-rad3-through-dimension-6.tsv

## Result

No basic self-orthogonal right A_S-module with at least three indecomposable
summands exists in this exact 16-presentation family when every summand has
total dimension at most six.

## Canonical implications

Changing from loops and a two-cycle to a Kronecker-return quiver produces
many all-degree compatible pairs but still no triangle. Extending the same
16 masks to dimension seven has lower expected value than changing the
source of cross-Ext compatibility.
