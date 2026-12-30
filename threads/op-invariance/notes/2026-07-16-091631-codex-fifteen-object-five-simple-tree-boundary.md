Date: 2026-07-16T09:16:31+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, D4-branch, Tits-roots

# The fifteen-object five-simple tree boundary

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed finite-dimensional `k`-algebra with exactly
> fifteen indecomposable modules and five simple modules. If the underlying
> graph of its ordinary quiver is a tree, then graded OP holds.

The only new boundary presentation is the one-in/three-out four-arm star with
exactly one surviving length-two composite. It lies in the proved
in-degree-one monomial class with a length-one three-arm branch (claim 5a).
The exact root and finite-field control is

```text
experiments/op-invariance/representation_directed_n15_five_tree.py
data/op-invariance/representation_directed_n15_five_tree.json
results/op-invariance/representation_directed_n15_five_tree.md.           (0.1)
```

## 1. Tree reduction

The five-vertex Dynkin trees `A_5,D_5` are covered by the Dynkin-quiver-
quotient theorem. The remaining tree is the four-arm star.

If two arrows enter and two leave the center, the ideal is encoded by the
`2 x 2` zero-one matrix of surviving in-arm/out-arm composites. Passage to
the opposite transposes the matrix. Every `2 x 2` zero-one matrix is
row-column permutation equivalent to its transpose, so every balanced bound
star is self-opposite and satisfies graded OP.

If all four arrows point the same way, the wedge count is six and equality in
the fifteen-object simple/arrow/wedge bound forces `rad^2 A=0`. It remains,
up to opposite, to take the asymmetric orientation

```text
0 -> 1 -> 2,3,4.                                           (1.1)
```

Leaf permutation shows that the presentation is determined by the number
`c=0,1,2,3` of surviving composites.

## 2. Exact root screen

For (1.1), the weak-positive additive Tits-root closure gives

| surviving composites `c` | positive-root closure | boundary verdict |
|---:|---:|---|
| 0 | 14 | below the `n=15` layer |
| 1 | 15 | unique new boundary case |
| 2 | 19 | excluded |
| 3 | 24 | excluded (the hereditary affine star is not directed) |

For a representation-directed algebra the root closure is exhaustive, by the
descent proved in the six-simple tree note. Thus only `c=1` can occur at
fifteen objects.

Choose `0->1->2` as the surviving path. The fifteen roots split as

```text
the twelve hereditary D_4 roots on vertices 1,2,3,4,
(1,0,0,0,0), (1,1,0,0,0), (1,1,1,0,0).                    (2.1)
```

The last three vectors are realized by `S_0`, the arrow module on `0->1`, and
the path module on `0->1->2`. The first twelve are the standard hereditary
`D_4` modules, including the highest-root module of dimension
`(0,2,1,1,1)`. This gives the field-independent module decomposition

```text
ind A = ind kD_4 disjoint-union {S_0,M(0->1),M(0->1->2)}.  (2.2)
```

The quiver is monomial, has in-degree at most one, has no oriented cycle, and
its only three-arm branch has arms of length one. It is therefore in the exact
scope of claim 5a, which proves graded OP. The GF(2)/GF(3) controls in (0.1)
independently give

```text
R_Q=R_S=[2]_q[4]_q^3[6]_q,                                (2.3)

coeff=[1,5,14,30,52,76,97,109,109,97,76,52,30,14,5,1].    (2.4)
```

Equation (2.3) is recorded at the verified finite-field scope; the arbitrary
algebraically closed field OP conclusion uses claim 5a.

## 3. Correction to the earlier small-size proof

`2026-07-16-072705-codex-thirteen-indecomposable-representation-directed-op-theorem.md`
states that the zero-composite asymmetric radical-square-zero star has twelve
indecomposables. The correct number is fourteen: in addition to the twelve
simple/arrow/same-handed-wedge modules, it contains

1. the thin full outgoing-star module on vertices `1,2,3,4`; and
2. the hereditary `D_4` highest-root module of dimension `(0,2,1,1,1)`.

This correction does not weaken the thirteen-object theorem: fourteen still
excludes the presentation from the `n=13` layer. It also agrees with the
fourteen-object proof, where the radical-square-zero asymmetric star was
already allowed and covered by claim 4. No durable claim statement is
invalidated.

## 4. Remaining first-size boundary

Claims 82--84 and the theorem above leave only connected five-simple cyclic
algebras and connected algebras with at most four simples at `n=15`.

## Proposed ledger changes

1. Add the five-simple tree theorem as a durable claim or merge it into the
   eventual complete fifteen-object theorem.
2. Record the corrected zero-composite star count `14`; no existing claim
   status changes.
3. Narrow the live five-simple task to the cyclic graph/relation zone.
