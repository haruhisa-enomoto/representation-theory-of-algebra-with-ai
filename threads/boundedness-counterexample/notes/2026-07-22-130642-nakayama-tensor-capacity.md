# Complete Nakayama source pools have tensor-square capacity equal to tensor rank

Date: 2026-07-22T13:06:42+09:00
Agent: codex

## Motivation

Enomoto's explicit representation-finite Nakayama examples contain many
non-(co)tilting self-orthogonal modules and rich one-way Ext relations.  For
the Kupisch series `[5,6,5,6,6,6]`, the Wakamatsu relation is even
nontransitive.  This makes their complete self-orthogonal pools natural tests
of the exact tensor-word mechanism in claim 20.

These are the same four source algebras used for rank compression in claim
12, but the operation tested here is different: no vertices are identified.
All self-orthogonal indecomposables are used as tensor letters.

## Exact result

QPA enumerates respectively 15, 17, 14, and 34 indecomposables for the
Kupisch series

```text
[3,4,4,4], [5,6,6], [3,4,3,4], [5,6,5,6,6,6].
```

The complete self-orthogonal pools have 9, 10, 10, and 20 elementary types.
All positive and strong directed relations were computed with exact finite
syzygy closures.  There are no unresolved checks and no exotic residues.

The unrestricted tensor-square graphs have `(vertices,edges)`

```text
(81,1800), (100,1330), (100,2982), (400,46792).
```

Exact clique decisions exclude targets 17, 10, 17, and 37.  Since the tensor
products of indecomposable projectives give cliques of sizes 16, 9, 16, and
36, the four exact clique numbers equal the corresponding tensor-algebra
ranks.  The hard rank-six decision visits 840,157,517 nodes in 782.666074
seconds.

Detailed commands, row counts, data files, and limitations are in
[`nakayama-tensor-capacity-gf2.md`](../../../results/boundedness-counterexample/nakayama-tensor-capacity-gf2.md).

## Interpretation

Nontransitivity of the one-way Ext relation does not by itself create excess
tensor-word capacity.  In the richest complete pool here, 20 elementary
letters still produce maximum tensor-square clique 36, exactly rank squared.

## Canonical implications

- Claim 20 is exact-tensor-square negative on the complete self-orthogonal
  pools of all four recorded Nakayama source algebras.
- Do not repeat word length two on these sources.  Reopen them only for a
  justified longer-word test or a changed module construction.
