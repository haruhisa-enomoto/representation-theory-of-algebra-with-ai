# Computation: local dimension-five embedding-dimension frontier

Date: 2026-07-21T14:52:24+09:00
Agent: codex
Status: verified-computationally

## Question

Let A be a split local five-dimensional algebra over GF(2), and write

~~~text
e = dim_GF(2) J/J^2
~~~

for its embedding dimension. Can A have a basic self-orthogonal right module
with two indecomposable summands?

The earlier relation-plane computation covered the radical-layer dimensions
(2,2) through indecomposable summand dimension five. This computation
classifies and searches:

- all algebras with radical-layer dimensions (3,1), through summand
  dimension four; and
- all algebras with radical-layer dimensions (2,1,1), through summand
  dimension five.

## Classification of the finite lists

If e=3, then dim J^2=1 and J^3=0. After choosing a basis of J/J^2 and a
generator of J^2, multiplication is a nonzero bilinear form

~~~text
B : (J/J^2) x (J/J^2) -> J^2.
~~~

Over GF(2), this is a nonzero 3-by-3 binary matrix. Change of basis acts by
congruence B -> g^T B g. The program generates all 168 elements of GL(3,2);
their action partitions the 511 nonzero matrices into 11 orbits of sizes

~~~text
7, 42, 7, 21, 84, 14, 168, 28, 42, 42, 56.
~~~

The least binary representatives are

~~~text
001, 002, 00a, 00b, 00c, 013, 014, 054, 056, 057, 062.
~~~

Thus the 11 searched presentations exhaust the isomorphism classes in this
radical-layer stratum.

Now suppose e=2 and J^3 is nonzero. Then the radical layers have dimensions
(2,1,1) and J^4=0. Choose x,y modulo J^2, w modulo J^3, and nonzero z in
J^3. The multiplication data have the form

~~~text
x_i x_j = B_ij w + C_ij z,
x_i w = L_i z,
w x_i = R_i z.
~~~

Associativity is exactly

~~~text
B_ij R_k = B_jk L_i
~~~

for every i,j,k. Direct enumeration gives only three nonzero leading triples:

~~~text
(B,L,R) = (1,1,1), (8,2,2), (f,3,3)
~~~

in hexadecimal row-major encoding. They are one GL(2,2)-orbit. Normalize to
B_00=L_0=R_0=1 with every other leading entry zero. The correction matrix C
is arbitrary, while replacing w by w+z normalizes C_00=0. Exactly eight
normalized masks remain, and all eight were searched. This exhausts the
radical-layer-(2,1,1) stratum.

If e=2 and J^3=0, the radical layers are (2,2), already exhausted by the 35
relation planes in boundedness-counterexample:4.

## Implementation and all-degree certification

- Program:
  experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa
- Backend: source-faithful Rust QPA port, qpa-core=0.1.0 and qpa-gbnp=0.1.0
- Toolchain: cargo 1.89.0 and rustc 1.89.0
- Field and side: GF(2), finitely generated right modules
- Exact commands and encodings: experiment README

The test suite pins the 11 congruence orbits, their coverage of all 511
nonzero forms, and the three associative leading triples in the
Loewy-length-four classification. QPA independently verifies that every
presentation has dimension five.

For every enumerated indecomposable M, the program tests Ext^1(M,M), closes
Omega(M) under indecomposable syzygy types, and tests Ext^1(X,M) for every
type X in the closure. Dimension shifting certifies every positive self-Ext
degree. Every pair is then tested in both cross directions using the same
closures. A closure is unresolved if it exceeds 128 types or syzygy dimension
256.

## Outputs

The three-loop orbit computation contains 1,376 indecomposable-module
occurrences through dimension four. It finds no self-orthogonal module at all:

~~~text
processed_algebras=11
self_orthogonal_modules=0
unresolved_modules=0
candidate_pairs=0
~~~

Artifact and byte-identical regeneration hash:

~~~text
44d2992a29239a35b4b566a95c1ad3a3f0cadca36b2500a96fd183ca7b32a29f  local-dimension5-three-loop-form-orbits-gf2.tsv
~~~

The Loewy-length-four computation contains 178 indecomposable-module
occurrences through dimension five:

~~~text
processed_algebras=8
self_orthogonal_modules=12
unresolved_modules=0
candidate_pairs=0
~~~

Artifact and byte-identical regeneration hash:

~~~text
45bb0be22f555937427306ff531a87e6ebe2bf650ca8d8eccfd56c2eb463b92e  local-dimension5-two-loop-loewy-four-gf2.tsv
~~~

## Result

For every split local five-dimensional GF(2)-algebra with e=2, no basic
self-orthogonal right module with at least two indecomposable summands exists
when every summand has total dimension at most five.

For every such algebra with e=3, no nonzero self-orthogonal indecomposable
right module exists through total dimension four. In particular, no
boundedness witness exists in that summand-dimension range.

## Canonical implications

The only split local dimension-five stratum not yet excluded through summand
dimension five is e=3. Through summand dimension four, the entire split local
dimension-five class is excluded: e=1 is representation-finite, e=2 is
covered above, e=3 is covered by the 11 form orbits, and e=4 is
radical-square-zero.
