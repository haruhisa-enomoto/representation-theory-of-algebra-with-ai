# Nonstandard `D9` minimal negative quotients still repair orientation

Date: 2026-08-10T15:31:31+09:00

Agent: codex

## Status

The connected principal-minor census through size eight, all 45 minimal
negative blocks, the eight ideal-quotient Hom matrices, and the exact
transition factorizations are verified-computationally over `GF(2)`.  The
reduction to connected minimal blocks and the implication from nonnilpotent
transition to infinite global dimension are proved/agent using Claims 81 and
82.  No Cartan counterexample is obtained.

## 1. Why the omitted side is the correct next test

Claim 89 closes every determinant-compatible selected pair in the
nonstandard type `(D9,1/3,1)` host.  But choosing only two of 45 stable
objects leaves an enormous omitted transition graph, so recurrence is not
surprising.  Finite relative dimension becomes more plausible when the
generator contains almost the whole stable category.

Write the stable indecomposables as `X_0,...,X_44` in the mesh coordinates of
Claim 89.  For an omitted set `J`, put

```text
N_J=A direct_sum direct_sum_(i notin J) X_i,
Gamma_J=End_A(N_J)^op.
```

Claims 77 and 82 give

```text
det C(Gamma_J)=det M[J,J],
I+F_J=M[J,J]D_J,
```

where `D_J` is the Hom matrix of the ideal quotient on the omitted objects
and `F_J` is the nonnegative relative-kernel transition matrix.  Thus the
target is a negative principal mesh block for which `F_J` is nilpotent,
equivalently `D_J` has the opposite orientation.

## 2. First negative principal blocks

Give the mesh matrix its undirected support graph.  If `J` is disconnected,
`M[J,J]` is block diagonal after reordering, so its determinant is the
product over connected components.  A minimal negative set is therefore
connected.

Exact enumeration of connected subsets gives

```text
size 1: 45 sets, all determinant 1;
size 2: 125 sets, all determinant 1;
size 3: 445 sets, all determinant 1;
size 4: 1,725 sets, all determinant 1;
size 5: 6,955 determinant 1 and 9 determinant 2;
size 6: 120 determinant 0 and 28,095 determinant 1;
size 7: 760 determinant 0, 111,670 determinant 1, 160 determinant 2;
size 8: 45 determinant -1, 2,970 determinant 0,
        435,435 determinant 1, 1,930 determinant 2.
```

Consequently no principal minor of size at most seven is negative.  At size
eight there are exactly 45 negative blocks, all connected and all of
determinant `-1`.  Under translation and exchange of the two `D9` fork
vertices they form eight orbits, of sizes `5,5,5,5,5,10,5,5`, represented by

```text
[0,1,2,10,19,28,36,38]
[1,2,3,10,12,20,29,38]
[2,3,4,12,21,30,38,40]
[3,4,5,12,14,22,31,40]
[4,5,6,14,23,32,40,42]
[5,6,14,16,24,25,33,42]
[5,6,15,16,17,24,33,42]
[6,7,8,15,24,33,43,44].
```

## 3. Direct quotient computation

For each representative `J`, the verifier computes every space

```text
Hom_A(X_i,X_j) /
{maps factoring through projectives or some X_t with t notin J}
```

exactly over `GF(2)`.  It uses QPA Hom bases and the linear span of all
compositions through the selected objects, rather than constructing a
40-summand universal approximation.  These dimensions form `D_J`.

The proved factorization `I+F_J=M[J,J]D_J` then recovers the exact transition
matrix.  In all eight orbits,

```text
det M[J,J] = -1,
det D_J = +1,
det(I+F_J) = -1,
F_J is not nilpotent.
```

Every support graph therefore contains a directed cycle.  Claim 81 implies

```text
gldim Gamma_J = infinity
```

for all 45 minimal negative omitted sets.  These are rank-40 algebras: three
projective summands and 37 selected stable summands.

The maintained verifier and result are

- [`verify.py`](../../../experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py),
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md).

The ignored machine output is
`data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json`,
schema `nonstandard-rfs-d9-negative-screen-v2`.

## 4. Strategic consequence

The `D9` host has now failed at both structurally opposite first targets:

1. the smallest selected sets capable of determinant `-1` (all eighty
   selected pairs, Claim 89);
2. the smallest omitted quotients capable of determinant `-1` (all 45
   omitted eights, this note).

In the second regime the failure is especially categorical: every negative
mesh orientation is paired with a positive ideal-quotient Cartan orientation,
forcing a transition cycle by the exact factorization.  Merely enlarging the
same RFS mesh is therefore showing diminishing value.

The better next move is to attack the mechanism itself: either prove that the
relevant finite RFS ideal quotients always have positive Cartan orientation,
or leave RFS meshes for a non-RFS algebraic triangulated category whose ideal
quotient already has determinant `-1`.  A cyclic higher-Gorenstein realization
with such a quotient remains the most direct counterexample compiler.

## Canonical implications

- The first negative principal blocks of the nonstandard `D9` stable mesh
  occur at size eight; there are exactly 45, in eight symmetry orbits.
- Every corresponding ideal quotient has Cartan determinant `+1`, so every
  relative transition is nonnilpotent and all 45 rank-40 negative
  endomorphism algebras have infinite global dimension.
- Together with Claim 89, the first viable small-generator and
  near-complete-generator regimes both fail; further RFS work should be a
  family theorem, not a larger subset census.
