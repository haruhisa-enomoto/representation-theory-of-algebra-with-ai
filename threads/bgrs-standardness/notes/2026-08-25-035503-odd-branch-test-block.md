Date: 2026-08-25T03:55:03+09:00
Agent: codex
Type: theory obstruction

# The smallest formal odd multi-port block

## A four-column test

The core-wall matching property and triangular stable support do not by
themselves exclude odd torsion.  Consider four correction columns and the
integral matrix

```text
M = [  1  1  0  0 ]     core wall 1
    [  0  0  1  1 ]     core wall 2
    [ -1  1 -1  0 ]     stable triangle 1
    [ -1  0 -1  1 ]     stable triangle 2.
```

The two wall rows form a matching: each column occurs in exactly one wall
row.  Each stable row has three unit entries, exactly as in a first-layer
gate.  Nevertheless

```text
det(M)=-3,
SNF(M)=diag(1,1,1,3).                                    (1)
```

Indeed the wall equations eliminate `x_2=-x_1` and `x_4=-x_3`; the two
stable rows then become

```text
[ -2 -1 ]
[ -1 -2 ],                                                (2)
```

whose determinant is `3`.  Dually, the row weights `(1,1,2,2)` give a
nonzero kernel vector for `M^T` modulo `3`.

Evidence status: **verified-computationally** for this displayed finite
matrix, and also immediate from the two-by-two elimination in (2).  The exact
check used SymPy's determinant and Smith-normal-form routines over `ZZ`.

## Meaning for the campaign

This is not claimed to be realizable by a representation-finite ray
category.  It is a falsification fixture for overly formal arguments.  In
particular, none of the following alone proves the desired odd-primary
vanishing:

- stable `H_1` is free;
- the core walls form a matching;
- stable rows have three signed unit faces; or
- every individual wall equation has a unit pivot before stable
  elimination.

The mod-three dual vector describes three same-oriented sheets after the
usual unfolding.  Therefore a successful ray-geometric proof must show that
such a multi-port branch either

1. has a comparison chord and reduces;
2. defines a cleaving affine/closed-chain source; or
3. forces its incident factorization contexts to coincide, turning (1) into
   a genuine order-three power return and hence the already excluded higher
   bicycle residue.

The positive grade and the uniqueness of the upper source at fixed output
are the extra properties available for this step.  They are not encoded in
the abstract matrix `M`.

## Canonical implications

- Keep (1) as the minimal regression test for the cyclic-gluing lemma.
- Any future proof which concludes "only two-torsion" directly from matching
  plus stable freeness is incomplete unless it explicitly rules out this
  block by ray factorization geometry.
