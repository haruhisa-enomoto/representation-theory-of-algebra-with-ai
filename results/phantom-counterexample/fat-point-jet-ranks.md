# Computation: two fat-point jet ranks for the phantom candidate scan

Date: 2026-08-05T04:03:16+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For the ten displayed affine points, compute the jet-evaluation ranks for
the two plane linear systems needed in the endpoint table of
`i^*O_X(2F)`:

```text
degree 44, multiplicities (13,14,...,14);
degree 41, multiplicities (12,13,...,13).
```

This is a two-case deterministic calculation.  It does not assert that these
particular points satisfy every generality condition elsewhere in the Krah
construction.  A maximal-rank minor at one point configuration proves that
the same rank holds on a nonempty open subset of the characteristic-zero
configuration space; that open subset can be intersected with Krah's other
nonempty generality loci.

## Conventions and encoding

Work on the affine chart `z=1`.  A homogeneous form of degree `d` is encoded
by the monomials `x^i y^j` with `i+j<=d`.  For a point `(x,y)` of
multiplicity `m`, the rows indexed by `a+b<m` record the coefficient of
`u^a v^b` in `f(x+u,y+v)`.  All matrix arithmetic is over `GF(32003)`.

## Implementation

- Program: [`verify-fat-point-jet-ranks.sage`](../../experiments/phantom-counterexample/verify-fat-point-jet-ranks.sage)
- Backend: SageMath 9.5
- Exact successful command from the repository root:

  ```text
  DOT_SAGE=/tmp/phantom-sage-codex sage experiments/phantom-counterexample/verify-fat-point-jet-ranks.sage data/phantom-counterexample/fat-point-jet-ranks.json
  ```

- The ten points and prime are hard-coded.  There is no randomness.

## Output

- Local machine-readable artifact:
  `data/phantom-counterexample/fat-point-jet-ranks.json`
- The verifier asserts the expected dimensions and ranks before writing.
- Decisive invariants:

  ```text
  |-2F-D_i|:       1036 x 1035, rank 1035, kernel dimension 0;
  |K_X-2F-D_i|:     897 x  903, rank  897, kernel dimension 6.
  ```

## Result

The first matrix has full column rank and the second has full row rank.  A
nonzero maximal minor modulo `32003` is the reduction of a nonzero integral
minor, so the corresponding characteristic-zero generic dimensions are
respectively zero and six.  These are exactly the two otherwise-unresolved
endpoint dimensions used in the self-Ext count for `i^*O_X(2F)`.

## Canonical implications

The calculation supports the exact vector
`dim Ext^*(i^*O_X(2F),i^*O_X(2F))=(1,55,1296,2322,1080)` in the companion
mathematical note.  The conclusion that this object's formal hull is infinite
also has an independent geometric proof from its surviving Picard-family
deformations.
