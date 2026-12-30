# Rank-two Kronecker-return exclusion

Date: 2026-07-21T15:24:42+09:00
Agent: codex
Status: verified-computationally

## Statement

Let Q have parallel arrows a,b:1->2 and one return arrow c:2->1. For every
subset S of the quadratic paths ac,bc,ca,cb, set

~~~text
A_S = GF(2)Q / (every cubic path, S).
~~~

Across all 16 labeled presentations, there is no basic self-orthogonal right
A_S-module having at least three indecomposable summands when every summand
has total dimension at most six.

Every A_S is representation-infinite because the separated quiver of its
radical-square-zero quotient contains a Kronecker component.

## Evidence

The maintained Rust/QPA scanner enumerated 657 indecomposable-module
occurrences, certified 69 self-orthogonal occurrences by finite
indecomposable syzygy closure, and found 38 all-degree compatible pairs.
None of the compatibility graphs contains a triangle. No closure was
unresolved at the 128-type bound.

Two complete output files were byte-identical with SHA-256

~~~text
840a2276c40c1103b8a1ead3cfe1e2cd24b53814ea81685b528c082382203e43
~~~

Full scope, commands, mask encoding, and results are in
results/boundedness-counterexample/rank2-kronecker-return-rad3.md.

## Canonical implications

This excludes a new multiple-arrow rank-two mechanism through summand
dimension six. Compatible pairs exist throughout the family, but their
failure to form a triangle is the exact obstruction.
